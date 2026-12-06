#!/usr/bin/env python3
"""
TWPA - complete experiment suite (Exp 0-9 + tuning + report) in ONE file.

    Tail-Weighted Private Aggregation for Rare-Attack-Preserving Federated IDS
    (CAN bus: HCRL Car-Hacking, UAV: UAV-IDS-2020, optional extra dataset e.g. ROAD)

Quick start
-----------
    pip install torch opacus scikit-learn scipy pandas

    # 1) smoke test on synthetic data (about 5-15 min) - ALWAYS do this first
    python twpa_experiments.py --quick --exp all --out runs_quick

    # 2) full run on real data (resumable: re-run the same command after a crash)
    python twpa_experiments.py --exp all --out runs_full \
        --can-dir /data/car_hacking --uav-dir /data/uav_ids2020 \
        --workers 6 --device cuda

    # only one experiment
    python twpa_experiments.py --exp 3 --out runs_full --can-dir ... --uav-dir ...

    # only rebuild tables from finished runs
    python twpa_experiments.py --exp report --out runs_full

Experiments
-----------
    0      privacy-budget feasibility table (pure math, no training)
    tune   equal-budget learning-rate grid for every method (validation set)
    1      per-round weight logging (why lambda has no effect)
    2      lambda x w_max sweep + tau sweep
    3      main table: 9 methods x eps {1,2,4,8,inf} x 10 seeds
    4      ablation (every TWPA component) + EMA beta sweep
    5      heterogeneity / scale (K=10,50,100) / client dropout / feature skew
    6      harder extra dataset (e.g. ROAD) - needs --extra-csv
    7      statistics-poisoning attack (malicious clients inflate counts)
    8      communication / computation overhead (run with --device cpu on a Pi)
    9      membership-inference attack (loss-threshold)
    report CSV + Markdown tables, Wilcoxon + Holm + Cohen's d_z

Outputs (in --out)
------------------
    runs.jsonl            one line per finished training run (resume cache)
    specs_<exp>.json      which runs belong to which experiment
    exp0_privacy_budget.csv, tuned.json
    report/<exp>_summary.csv, report/<exp>_significance.csv, report/REPORT.md
    report/exp1_weight_logs.jsonl, report/learning_curves.csv

IMPORTANT design decisions (state them in the paper)
----------------------------------------------------
  * BatchNorm is NOT DP-SGD compatible (mixes examples in a batch); the CNN uses GroupNorm.
  * Privacy accounting uses a Renyi-DP filter at an order alpha* fixed BEFORE training.
    --accounting parallel  : train set D_k and validation set V_k are disjoint, so a record
                             pays EITHER the DP-SGD cost OR the statistics cost (per-record
                             filter, Feldman & Zrnic NeurIPS'21). You must prove this in paper.
    --accounting sequential: conservative sum of both costs (what the current paper claims).
  * Every client is charged for every round (conservative; no client-sampling amplification).
  * DP methods weight clients uniformly by default (--volume-weight uniform) because weighting
    by the private n_k is itself an unaccounted release.
  * Runs whose privacy plan is infeasible are recorded with status "infeasible" (not trained).
"""
import argparse
import copy
import glob
import hashlib
import json
import math
import os
import re
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np

# torch is imported lazily inside workers / functions that need it so that
# "--exp 0" and "--exp report" work quickly.

# =============================================================================
# 1. DEFAULT HYPER-PARAMETERS
# =============================================================================
DEFAULTS = dict(
    rounds=60,            # T communication rounds
    local_epochs=1,       # E  (steps per round = round(E / q))
    q=0.05,               # Poisson sampling rate for local DP-SGD
    clip=1.0,             # C per-example clipping norm
    lr=0.1,               # local learning rate (overwritten by tuning)
    server_lr=1.0,        # eta_g
    delta=1e-5,
    K=10,                 # number of clients
    part=None,            # participation fraction (None -> 1.0 if K<=10 else 0.2)
    partition="dirichlet",  # dirichlet | pathological | feature
    dirichlet=0.1,        # alpha_D
    dropout=0.0,          # probability a selected client drops out in a round
    volume_weight="uniform",  # uniform | nk   (for DP methods)
    # ---- privatized statistics (TWPA, q-FFL) ----
    s=10.0,               # statistics noise multiplier (paper used 2.0 -> infeasible)
    stats_every=10,       # release statistics every R rounds
    Lmax=2.0,
    accounting="parallel",  # parallel | sequential
    # ---- TWPA ----
    lam=0.5, tau=0.5,
    wmax_factor=3.0,      # w_max = factor / m   (None = no upper bound)
    wmin_factor=0.0,
    adaptive_noise=True, rho=0.9, gamma=0.02, W=5,
    sigma_min_frac=0.6,   # sigma_min = frac * sigma_0
    slack=0.15,           # fraction of training budget kept for adaptive noise decay
    ema_beta=0.7,         # EMA smoothing of privatized statistics (0 = off)
    floor=0.05,           # benign priority floor (0 = off)
    warmup=5,             # rounds with lambda = 0 (0 = off)
    robust_stats=False,   # median-of-ratios loss + count clipping (defence, Exp 7)
    # ---- baselines ----
    mu=0.01,              # FedProx
    qffl_q=1.0,           # q-FFL
    focal_gamma=2.0,      # focal loss
    adaclip_quantile=0.5, adaclip_lr=0.2,
    ga_target=0.1, ga_lr=0.2,  # DPSGD-Global-Adapt: target fraction of norms above Z
    # ---- attack (Exp 7) ----
    malicious_frac=0.0, attack_boost=3.0, inflate=10.0,
    # ---- logging ----
    eval_every=10, log_weights=False, mia=False, overhead=False,
)

DP_METHODS = ["dpfedavg", "dpfedavg_adaclip", "dpfedprox", "dpscaffold",
              "dpfedavg_focal", "dpglobaladapt", "dpqffl", "twpa"]
ALL_METHODS = ["fedavg"] + DP_METHODS
STATS_METHODS = {"twpa", "dpqffl"}
METHOD_LABEL = {
    "fedavg": "FedAvg (non-private)", "dpfedavg": "DP-FedAvg",
    "dpfedavg_adaclip": "DP-FedAvg+AdaClip", "dpfedprox": "DP-FedProx",
    "dpscaffold": "DP-SCAFFOLD", "dpfedavg_focal": "DP-FedAvg+Focal",
    "dpglobaladapt": "DPSGD-Global-Adapt", "dpqffl": "DP-qFFL", "twpa": "TWPA (ours)",
}
ORDERS = [1.25, 1.5, 1.75, 2, 2.5, 3, 4, 5, 6, 8, 10, 12, 14, 16, 20, 24, 32, 48, 64, 96, 128]


# =============================================================================
# 2. PRIVACY ACCOUNTING
# =============================================================================
_rdp_cache = {}


def rdp_sgm(q, sigma, steps, alpha):
    """RDP of `steps` compositions of the Poisson-subsampled Gaussian mechanism at order alpha."""
    if sigma <= 0:
        return float("inf")
    key = (round(q, 10), round(sigma, 8), int(steps), alpha)
    if key not in _rdp_cache:
        from opacus.accountants.analysis.rdp import compute_rdp
        _rdp_cache[key] = float(compute_rdp(q=q, noise_multiplier=sigma, steps=int(steps), orders=[alpha])[0])
    return _rdp_cache[key]


def calibrate_static(eps, delta, q, steps_total):
    """Smallest sigma such that the optimal-order RDP->DP conversion gives <= eps (non-adaptive methods)."""
    def eps_of(sig):
        return min(rdp_sgm(q, sig, steps_total, a) + math.log(1 / delta) / (a - 1) for a in ORDERS)
    lo, hi = 0.05, 500.0
    if eps_of(hi) > eps:
        return None
    for _ in range(50):
        mid = (lo + hi) / 2
        if eps_of(mid) > eps:
            lo = mid
        else:
            hi = mid
    return hi


def plan_fixed_alpha(eps, delta, q, steps_per_round, T, n_stats, s, mode, slack):
    """Plan for adaptive methods (Renyi filter at fixed alpha*). Returns dict or None (infeasible)."""
    best = None
    for a in ORDERS:
        B = eps - math.log(1 / delta) / (a - 1)
        if B <= 0:
            continue
        stats_cost = n_stats * a / s ** 2 if (n_stats > 0 and s > 0) else (0.0 if n_stats == 0 else float("inf"))
        if mode == "parallel":
            if stats_cost > B:
                continue
            train_budget = (1 - slack) * B
        else:
            train_budget = (1 - slack) * B - stats_cost
        if train_budget <= 0:
            continue
        lo, hi = 0.05, 500.0
        if T * rdp_sgm(q, hi, steps_per_round, a) > train_budget:
            continue
        for _ in range(50):
            mid = (lo + hi) / 2
            if T * rdp_sgm(q, mid, steps_per_round, a) > train_budget:
                lo = mid
            else:
                hi = mid
        cand = dict(alpha=a, sigma0=hi, B=B, stats_cost=stats_cost, train_budget=train_budget)
        if best is None or cand["sigma0"] < best["sigma0"]:
            best = cand
    return best


def run_exp0(args):
    """Privacy feasibility table: no training."""
    import pandas as pd
    rows = []
    cfg = DEFAULTS
    q, T, E = cfg["q"], args.rounds or cfg["rounds"], cfg["local_epochs"]
    spr = int(round(E / q))
    for eps in [1, 2, 4, 8]:
        sig_static = calibrate_static(eps, cfg["delta"], q, spr * T)
        for s in [2, 5, 8, 10, 15, 20]:
            for every in [1, 5, 10, 20]:
                n_stats = math.ceil(T / every)
                for mode in ["sequential", "parallel"]:
                    p = plan_fixed_alpha(eps, cfg["delta"], q, spr, T, n_stats, s, mode, cfg["slack"])
                    rows.append(dict(
                        eps=eps, s=s, stats_every=every, n_releases=n_stats, accounting=mode,
                        feasible=p is not None,
                        alpha_star=p["alpha"] if p else None,
                        sigma0_twpa=round(p["sigma0"], 3) if p else None,
                        sigma_dpfedavg=round(sig_static, 3) if sig_static else None,
                        stats_share_of_budget=round(p["stats_cost"] / p["B"], 3) if p else None,
                        T=T, q=q, steps_per_round=spr))
    df = pd.DataFrame(rows)
    path = os.path.join(args.out, "exp0_privacy_budget.csv")
    df.to_csv(path, index=False)
    print(f"[exp0] wrote {path}")
    feas = df[(df.accounting == "parallel") & (df.stats_every == DEFAULTS["stats_every"]) & (df.s == DEFAULTS["s"])]
    print(feas[["eps", "feasible", "alpha_star", "sigma0_twpa", "sigma_dpfedavg", "stats_share_of_budget"]].to_string(index=False))
    paper = df[(df.s == 2) & (df.stats_every == 1) & (df.accounting == "sequential")]
    print("\nPaper's current setting (s=2, every round, sequential):")
    print(paper[["eps", "feasible"]].to_string(index=False))


# =============================================================================
# 3. DATA LOADING (cached to <out>/cache/<name>.npz)
# =============================================================================
CAN_FILES = [("dos", "DoS"), ("fuzzy", "Fuzzy"), ("gear", "Gear"), ("rpm", "RPM")]
WIN = 50


def _parse_can_csv(path):
    import pandas as pd
    df = pd.read_csv(path, header=None, names=list(range(12)), dtype=str, on_bad_lines="skip")
    df = df.dropna(subset=[0, 1, 2])
    ts = pd.to_numeric(df[0], errors="coerce").values
    dlc = pd.to_numeric(df[2], errors="coerce").fillna(0).astype(int).clip(0, 8).values
    n = len(df)
    data = np.zeros((n, 8), dtype=np.float32)
    flag = np.zeros(n, dtype=bool)
    vals = df.values
    for d in range(0, 9):
        m = dlc == d
        if not m.any():
            continue
        sub = vals[m]
        for j in range(d):
            col = sub[:, 3 + j]
            data[m, j] = np.array([int(x, 16) if isinstance(x, str) else 0 for x in col], dtype=np.float32)
        if 3 + d < 12:
            flag[m] = np.array([str(x).strip().upper() == "T" for x in sub[:, 3 + d]])
    ok = ~np.isnan(ts)
    return ts[ok], dlc[ok], data[ok], flag[ok]


def _parse_can_txt(path):
    pat = re.compile(r"Timestamp:\s*([\d.]+)\s+ID:\s*(\w+)\s+\w+\s+DLC:\s*(\d)\s*(.*)")
    ts, dlc, data = [], [], []
    with open(path, "r", errors="ignore") as f:
        for line in f:
            m = pat.search(line)
            if not m:
                continue
            d = int(m.group(3))
            b = [int(x, 16) for x in m.group(4).split()[:d]]
            b += [0] * (8 - len(b))
            ts.append(float(m.group(1)))
            dlc.append(d)
            data.append(b)
    n = len(ts)
    return np.array(ts), np.array(dlc), np.array(data, dtype=np.float32), np.zeros(n, dtype=bool)


def _can_windows(ts, dlc, data, flag, attack_label):
    """Non-overlapping windows of 50 frames; features: 8 bytes/255, DLC/8, log inter-arrival (ms)."""
    dt = np.diff(ts, prepend=ts[0]) * 1000.0
    dt = np.log1p(np.clip(dt, 0, None))
    feats = np.concatenate([data / 255.0, (dlc[:, None] / 8.0), dt[:, None]], axis=1).astype(np.float32)  # [n,10]
    nw = len(feats) // WIN
    feats = feats[: nw * WIN].reshape(nw, WIN, 10).transpose(0, 2, 1)  # [nw,10,50]
    lab = flag[: nw * WIN].reshape(nw, WIN).any(1)
    y = np.where(lab, attack_label, 0).astype(np.int64)
    return feats, y


def load_can_combined(path):
    """Single CSV: Timestamp,CAN_ID,DLC,Data0..Data7,Label (decimal bytes), e.g. CAN_Intrusion_Dataset.csv.
    Each contiguous block of one label (or a timestamp reset) is treated as one recording session."""
    import pandas as pd
    print(f"[can] reading combined CSV {path}")
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    lab_col = next(c for c in df.columns if c.lower() in ("label", "class", "flag", "attack"))
    labels = df[lab_col].astype(str).str.strip()
    counts = labels.value_counts()
    benign = next((c for c in counts.index if re.search(r"normal|benign|^r$", c, re.I)), counts.index[0])
    order = [benign] + [c for c in counts.index if c != benign]
    mapping = {c: i for i, c in enumerate(order)}
    y_frame = labels.map(mapping).values.astype(np.int64)
    ts = pd.to_numeric(df["Timestamp"], errors="coerce").fillna(0).values
    dlc = pd.to_numeric(df["DLC"], errors="coerce").fillna(0).clip(0, 8).astype(int).values
    dcols = [c for c in df.columns if re.match(r"data\s*\d", c, re.I)][:8]
    data = df[dcols].apply(pd.to_numeric, errors="coerce").fillna(0).values.astype(np.float32)
    if data.max() > 255:      # hex strings parsed badly -> try hex
        data = df[dcols].astype(str).map(lambda x: int(x, 16) if x not in ("nan", "") else 0).values.astype(np.float32)
    data = np.pad(data, ((0, 0), (0, 8 - data.shape[1])))
    brk = np.where((np.diff(y_frame) != 0) | (np.diff(ts) < 0))[0] + 1
    bounds = np.r_[0, brk, len(y_frame)]
    sessions = []
    for a, b in zip(bounds[:-1], bounds[1:]):
        if b - a < WIN * 20:
            continue
        yseg = y_frame[a:b]
        X, _ = _can_windows(ts[a:b], dlc[a:b], data[a:b], yseg != 0, 1)
        nw = len(X)
        ywin = yseg[: nw * WIN].reshape(nw, WIN)
        y = np.where((ywin != 0).any(1), ywin.max(1), 0)   # attack label if any attack frame
        sessions.append((X, y))
        print(f"[can]   session rows {a}-{b} label={order[int(np.bincount(yseg).argmax())]} windows={nw}")
    return sessions, order


def load_can(can_dir):
    single = [f for f in glob.glob(os.path.join(can_dir, "*.csv")) if "intrusion" in os.path.basename(f).lower()] \
        if os.path.isdir(can_dir) else [can_dir]
    if single:
        sessions, class_names = load_can_combined(single[0])
        return _split_sessions(sessions), class_names, "seq"
    files = glob.glob(os.path.join(can_dir, "**", "*"), recursive=True)
    files = [f for f in files if os.path.isfile(f) and f.lower().endswith((".csv", ".txt"))]
    sessions = []
    class_names = ["Benign"]
    for key, name in CAN_FILES:
        match = [f for f in files if key in os.path.basename(f).lower()]
        if not match:
            print(f"[can] WARNING: no file containing '{key}' in {can_dir}")
            continue
        class_names.append(name)
        lab = len(class_names) - 1
        print(f"[can] parsing {match[0]} -> class {lab} ({name})")
        ts, dlc, data, flag = _parse_can_csv(match[0])
        sessions.append(_can_windows(ts, dlc, data, flag, lab))
    normal = [f for f in files if "normal" in os.path.basename(f).lower()]
    if normal:
        print(f"[can] parsing {normal[0]} (benign)")
        f0 = normal[0]
        parsed = _parse_can_txt(f0) if f0.lower().endswith(".txt") else _parse_can_csv(f0)
        sessions.append(_can_windows(*parsed, attack_label=0))
    if not sessions:
        raise FileNotFoundError(f"No Car-Hacking files found in {can_dir}")
    return _split_sessions(sessions), class_names, "seq"


def _split_sessions(sessions):
    parts = {"train": [], "val": [], "test": []}
    for X, y in sessions:  # temporal split inside every session
        n = len(y)
        a, b = int(0.7 * n), int(0.85 * n)
        parts["train"].append((X[:a], y[:a]))
        parts["val"].append((X[a:b], y[a:b]))
        parts["test"].append((X[b:], y[b:]))
    out = {}
    for k, v in parts.items():
        out[k] = (np.concatenate([x for x, _ in v]), np.concatenate([y for _, y in v]))
    mu = out["train"][0].mean(axis=(0, 2), keepdims=True)
    sd = out["train"][0].std(axis=(0, 2), keepdims=True) + 1e-6
    for k in out:
        out[k] = (((out[k][0] - mu) / sd).astype(np.float32), out[k][1])
    return out


def load_tabular(paths, label_col=None, drop_cols=(), split="random"):
    import pandas as pd
    from sklearn.model_selection import train_test_split
    dfs = [pd.read_csv(p, low_memory=False) for p in paths]
    df = pd.concat(dfs, ignore_index=True)
    df.columns = [str(c).strip() for c in df.columns]
    if label_col is None:
        for c in ["label", "Label", "class", "Class", "attack", "Attack", "category", "Category", "type"]:
            if c in df.columns:
                label_col = c
                break
        if label_col is None:
            label_col = df.columns[-1]
    print(f"[tab] label column: {label_col}")
    yraw = df[label_col].astype(str).str.strip()
    # identifiers leak the label (e.g. FlowID ranges, attacker IPs) -> always drop them
    auto = [c for c in df.columns if c != label_col and
            re.search(r"flow.?id|addr|(^|_)ip($|_)|port|timestamp|^id$|^unnamed", c, re.I)]
    print(f"[tab] dropping identifier columns: {auto + list(drop_cols)}")
    X = df.drop(columns=[label_col] + auto + [c for c in drop_cols if c in df.columns])
    for c in list(X.columns):            # one-hot small categorical columns, drop constant ones
        if X[c].dtype == object or str(X[c].dtype).startswith("str"):
            if 1 < X[c].nunique() <= 20:
                X = pd.concat([X.drop(columns=[c]), pd.get_dummies(X[c], prefix=c, dtype=float)], axis=1)
            else:
                X = X.drop(columns=[c])
    X = X.apply(pd.to_numeric, errors="coerce")
    X = X.loc[:, X.nunique() > 1]
    X = X.loc[:, X.notna().mean() > 0.5].fillna(0).replace([np.inf, -np.inf], 0).values.astype(np.float32)
    counts = yraw.value_counts()
    benign = [c for c in counts.index if re.search(r"benign|normal", c, re.I)]
    benign = benign[0] if benign else counts.index[0]
    order = [benign] + [c for c in counts.index if c != benign]
    mapping = {c: i for i, c in enumerate(order)}
    y = yraw.map(mapping).values.astype(np.int64)
    print(f"[tab] classes: {mapping}  counts: {counts.to_dict()}")
    if split == "order":
        # revision 2: record-order split. UAVIDS-2025 has no timestamp; FlowID follows the export order of
        # the captures, so within every class the first 70 % of flows train, the next 15 % validate and
        # the last 15 % test (as the CAN split does per session). No flow order is shuffled across splits.
        idx = {"train": [], "val": [], "test": []}
        for c in range(len(order)):
            ic = np.where(y == c)[0]               # already in file (FlowID) order
            a, b = int(0.7 * len(ic)), int(0.85 * len(ic))
            idx["train"].append(ic[:a]); idx["val"].append(ic[a:b]); idx["test"].append(ic[b:])
        it, iv, ie = (np.concatenate(idx[k_]) for k_ in ("train", "val", "test"))
        Xtr, ytr, Xva, yva, Xte, yte = X[it], y[it], X[iv], y[iv], X[ie], y[ie]
    else:
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.30, stratify=y, random_state=0)
        Xva, Xte, yva, yte = train_test_split(Xte, yte, test_size=0.5, stratify=yte, random_state=0)
    mu, sd = Xtr.mean(0), Xtr.std(0) + 1e-6
    f = lambda a: ((a - mu) / sd).astype(np.float32)
    return {"train": (f(Xtr), ytr), "val": (f(Xva), yva), "test": (f(Xte), yte)}, order, "tab"


def load_synthetic(kind, seed=0):
    from sklearn.datasets import make_classification
    from sklearn.model_selection import train_test_split
    w = [0.70, 0.15, 0.09, 0.04, 0.02]
    X, y = make_classification(n_samples=20000, n_features=40 if kind == "seq" else 20, n_informative=12,
                               n_classes=5, weights=w, class_sep=1.2, random_state=seed)
    X = X.astype(np.float32)
    if kind == "seq":
        X = X.reshape(-1, 4, 10)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
    Xva, Xte, yva, yte = train_test_split(Xte, yte, test_size=0.5, stratify=yte, random_state=0)
    return {"train": (Xtr, ytr), "val": (Xva, yva), "test": (Xte, yte)}, ["Benign", "A1", "A2", "A3", "A4"], kind


def get_dataset(name, args):
    os.makedirs(os.path.join(args.out, "cache"), exist_ok=True)
    cache = os.path.join(args.out, "cache", f"{name}.npz")
    if os.path.exists(cache):
        z = np.load(cache, allow_pickle=True)
        d = {k: (z[f"{k}_X"], z[f"{k}_y"]) for k in ["train", "val", "test"]}
        return d, list(z["classes"]), str(z["kind"])
    if name == "can":
        d, cls, kind = load_can(args.can_dir)
    elif name == "uav":
        paths = [args.uav_dir] if os.path.isfile(args.uav_dir) else \
            glob.glob(os.path.join(args.uav_dir, "**", "*.csv"), recursive=True)
        if not paths:
            raise FileNotFoundError(f"No CSV in {args.uav_dir}")
        d, cls, kind = load_tabular(paths, args.label_col, args.drop_cols)
    elif name == "uav_order":
        paths = [args.uav_dir] if os.path.isfile(args.uav_dir) else             glob.glob(os.path.join(args.uav_dir, "**", "*.csv"), recursive=True)
        d, cls, kind = load_tabular(paths, args.label_col, args.drop_cols, split="order")
    elif name == "extra":
        d, cls, kind = load_tabular([args.extra_csv], args.extra_label_col, args.drop_cols)
    elif name == "synth_seq":
        d, cls, kind = load_synthetic("seq")
    elif name == "synth_tab":
        d, cls, kind = load_synthetic("tab")
    else:
        raise ValueError(name)
    np.savez(cache, **{f"{k}_X": d[k][0] for k in d}, **{f"{k}_y": d[k][1] for k in d},
             classes=np.array(cls), kind=kind)
    for k in d:
        print(f"[{name}] {k}: X{d[k][0].shape}  class counts {np.bincount(d[k][1], minlength=len(cls)).tolist()}")
    return d, cls, kind


# =============================================================================
# 4. FEDERATED PARTITIONING
# =============================================================================
def partition(data, M, K, mode, alpha, seed):
    rng = np.random.default_rng(seed)
    ytr, yva = data["train"][1], data["val"][1]
    tr = [[] for _ in range(K)]
    va = [[] for _ in range(K)]
    if mode == "dirichlet":
        for attempt in range(100):
            tr = [[] for _ in range(K)]
            va = [[] for _ in range(K)]
            for c in range(M):
                p = rng.dirichlet(alpha * np.ones(K))
                for y, buckets in ((ytr, tr), (yva, va)):
                    idx = rng.permutation(np.where(y == c)[0])
                    cuts = (np.cumsum(p) * len(idx)).astype(int)[:-1]
                    for k, part_ in enumerate(np.split(idx, cuts)):
                        buckets[k].extend(part_.tolist())
            if min(len(t) for t in tr) >= 10:
                break
    elif mode == "pathological":
        counts = np.bincount(ytr, minlength=M)
        attack = [c for c in np.argsort(-counts) if c != 0]
        rare, common = attack[-2:], attack[:-2] or attack
        owners = {c: set() for c in range(M)}
        for k in range(K):
            owners[0].add(k)                                  # everyone sees benign
            owners[int(rng.choice(common))].add(k)            # plus one common attack
        n_rare = max(1, int(math.floor(0.2 * K)) - (1 if K >= 10 else 0))  # strictly < 20 % of clients
        for c in rare:
            for k in rng.choice(K, n_rare, replace=False):
                owners[int(c)].add(int(k))
        for c in range(M):
            ks = sorted(owners[c]) or [int(rng.integers(K))]
            for y, buckets in ((ytr, tr), (yva, va)):
                idx = rng.permutation(np.where(y == c)[0])
                for k, part_ in zip(ks, np.array_split(idx, len(ks))):
                    buckets[k].extend(part_.tolist())
    elif mode == "feature":
        from sklearn.cluster import MiniBatchKMeans
        Xtr = data["train"][0].reshape(len(ytr), -1)
        km = MiniBatchKMeans(n_clusters=K, random_state=seed, n_init=3).fit(Xtr)
        for k, lab in enumerate(km.labels_):
            tr[lab].append(k)
        for k, lab in enumerate(km.predict(data["val"][0].reshape(len(yva), -1))):
            va[lab].append(k)
    else:
        raise ValueError(mode)
    return [(np.array(sorted(t), dtype=np.int64), np.array(sorted(v), dtype=np.int64)) for t, v in zip(tr, va)]


# =============================================================================
# 5. MODELS
# =============================================================================
def build_model(kind, in_shape, M):
    import torch.nn as nn
    if kind == "seq":
        ch = in_shape[0]
        return nn.Sequential(
            nn.Conv1d(ch, 16, 3, padding=1), nn.GroupNorm(4, 16), nn.ReLU(),
            nn.Conv1d(16, 32, 3, padding=1), nn.GroupNorm(8, 32), nn.ReLU(),
            nn.AdaptiveMaxPool1d(1), nn.Flatten(), nn.Linear(32, M))
    d = int(np.prod(in_shape))
    return nn.Sequential(nn.Flatten(), nn.Linear(d, 64), nn.ReLU(), nn.Dropout(0.1),
                         nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, M))


# =============================================================================
# 6. METRICS
# =============================================================================
def compute_metrics(y, pred, prob, M, target_class=None):
    from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score, average_precision_score
    present = [c for c in range(M) if (y == c).any()]
    rec = recall_score(y, pred, labels=list(range(M)), average=None, zero_division=0)
    out = dict(
        acc=float((y == pred).mean()),
        macro_f1=float(f1_score(y, pred, labels=present, average="macro", zero_division=0)),
        macro_prec=float(precision_score(y, pred, labels=present, average="macro", zero_division=0)),
        macro_rec=float(recall_score(y, pred, labels=present, average="macro", zero_division=0)),
        worst_recall=float(min(rec[c] for c in present)),
        per_class_recall=[float(r) for r in rec],
        far=float((pred[y == 0] != 0).mean()) if (y == 0).any() else float("nan"),
    )
    onehot = np.eye(M)[y][:, present]
    try:
        out["roc_auc"] = float(roc_auc_score(onehot, prob[:, present], average="macro"))
        out["pr_auc"] = float(average_precision_score(onehot, prob[:, present], average="macro"))
    except Exception:
        out["roc_auc"] = out["pr_auc"] = float("nan")
    if target_class is not None and (y == target_class).any():
        out["attack_success"] = float((pred[y == target_class] == 0).mean())
    return out


# =============================================================================
# 7. ONE FEDERATED TRAINING RUN
# =============================================================================
_DATA_CACHE = {}


def run_single(spec, args_dict):
    """Executes one run; returns a JSON-serialisable result dict."""
    import torch
    import torch.nn.functional as F
    from torch.func import functional_call, vmap, grad

    args = argparse.Namespace(**args_dict)
    t0 = time.time()
    cfg = spec["cfg"]
    method, seed, dsname = spec["method"], spec["seed"], spec["dataset"]
    eps = float("inf") if spec["eps"] == "inf" else float(spec["eps"])
    dp = method != "fedavg"
    device = torch.device(args.device if (args.device != "cuda" or torch.cuda.is_available()) else "cpu")
    torch.manual_seed(seed)
    np.random.seed(seed)
    rng = np.random.default_rng(seed + 12345)
    gen = torch.Generator(device=device)
    gen.manual_seed(seed)

    if dsname not in _DATA_CACHE:
        _DATA_CACHE[dsname] = get_dataset(dsname, args)
    data, classes, kind = _DATA_CACHE[dsname]
    M = len(classes)
    K = cfg["K"]
    part = cfg["part"] if cfg["part"] is not None else (1.0 if K <= 10 else 0.2)
    m = max(1, int(round(part * K)))
    splits = partition(data, M, K, cfg["partition"], cfg["dirichlet"], seed)
    dev = lambda a, dt=torch.float32: torch.as_tensor(a, dtype=dt, device=device)
    Xtr_all, ytr_all = dev(data["train"][0]), dev(data["train"][1], torch.long)
    Xva_all, yva_all = dev(data["val"][0]), dev(data["val"][1], torch.long)
    Xte, yte = dev(data["test"][0]), data["test"][1]
    clients = []
    for k, (it, iv) in enumerate(splits):
        clients.append(dict(Xtr=Xtr_all[it], ytr=ytr_all[it], Xva=Xva_all[iv], yva=yva_all[iv],
                            n=len(it), C=cfg["clip"], Z=cfg["clip"], c=None, S=None, N=None))
    counts_tr = np.bincount(data["train"][1], minlength=M)
    target_class = int(np.argmin(np.where(np.arange(M) == 0, 10 ** 12, counts_tr)))
    n_mal = int(round(cfg["malicious_frac"] * K))
    malicious = set(rng.choice(K, n_mal, replace=False).tolist()) if n_mal else set()

    model = build_model(kind, data["train"][0].shape[1:], M).to(device)
    params = {k: v.detach().clone() for k, v in model.named_parameters()}
    n_params = sum(v.numel() for v in params.values())

    # ---------------- privacy plan ----------------
    q, T, E = cfg["q"], cfg["rounds"], cfg["local_epochs"]
    spr = max(1, int(round(E / q)))
    uses_stats = method in STATS_METHODS
    s = cfg["s"]
    n_stats = math.ceil(T / cfg["stats_every"]) if uses_stats else 0
    plan = dict(alpha=None, sigma0=0.0, B=float("inf"))
    if dp and math.isfinite(eps):
        if uses_stats:
            slack = cfg["slack"] if (method == "twpa" and cfg["adaptive_noise"]) else 0.0
            p = plan_fixed_alpha(eps, cfg["delta"], q, spr, T, n_stats, s, cfg["accounting"], slack)
            if p is None:
                return dict(key=spec["key"], status="infeasible", spec=spec,
                            reason=f"stats release (s={s}, {n_stats} releases, {cfg['accounting']}) does not fit eps={eps}")
            plan = p
        elif cfg.get("sigma_plan", "static") == "twpa_slack":
            # noise-matched baseline: same fixed-alpha Renyi filter and the same 15 % slack as TWPA,
            # so sigma_0 equals TWPA's sigma_0 (more noise than needed: still within eps)
            p = plan_fixed_alpha(eps, cfg["delta"], q, spr, T, 0, s, cfg["accounting"], cfg["slack"])
            if p is None:
                return dict(key=spec["key"], status="infeasible", spec=spec, reason="no sigma fits")
            plan = p
        else:
            sig = calibrate_static(eps, cfg["delta"], q, spr * T)
            if sig is None:
                return dict(key=spec["key"], status="infeasible", spec=spec, reason="no sigma fits")
            plan = dict(alpha=None, sigma0=sig, B=eps)
    stats_noise = s if (dp and math.isfinite(eps)) else 0.0
    sigma = plan["sigma0"]
    sigma_min = cfg["sigma_min_frac"] * sigma

    # ---------------- per-example gradient machinery ----------------
    focal = method == "dpfedavg_focal"
    fg = cfg["focal_gamma"]

    def loss_fn(logits, y):
        if focal:
            logp = F.log_softmax(logits, -1).gather(-1, y[:, None]).squeeze(-1)
            return -((1 - logp.exp()) ** fg * logp)
        return F.cross_entropy(logits, y, reduction="none")

    def single_loss(p, x, y):
        return loss_fn(functional_call(model, p, (x.unsqueeze(0),)), y.unsqueeze(0)).sum()

    pe_grad = vmap(grad(single_loss), in_dims=(None, 0, 0), randomness="different")

    def batch_loss(p, x, y):
        return loss_fn(functional_call(model, p, (x,)), y).mean()

    batch_grad = grad(batch_loss)

    def clipped_sum(p, xb, yb, C, mode, Z):
        tot = {k: torch.zeros_like(v) for k, v in p.items()}
        cnt = 0.0
        for i in range(0, len(yb), args.chunk):
            g = pe_grad(p, xb[i:i + args.chunk], yb[i:i + args.chunk])
            norms = torch.sqrt(sum(v.flatten(1).pow(2).sum(1) for v in g.values()) + 1e-12)
            if mode == "globaladapt":
                f = torch.where(norms <= Z, torch.full_like(norms, C / Z), C / norms)
                cnt += float((norms > Z).sum())
            else:
                f = torch.clamp(C / norms, max=1.0)
                cnt += float((norms <= C).sum())
            for k in tot:
                tot[k] += torch.einsum("b,b...->...", f, g[k])
        return tot, cnt

    @torch.no_grad()
    def predict(p, X, bs=8192):
        model.eval()
        outs = [torch.softmax(functional_call(model, p, (X[i:i + bs],)), -1) for i in range(0, len(X), bs)]
        model.train()
        return torch.cat(outs).cpu().numpy() if outs else np.zeros((0, M))

    @torch.no_grad()
    def per_example_loss(p, X, y, bs=8192):
        model.eval()
        out = [F.cross_entropy(functional_call(model, p, (X[i:i + bs],)), y[i:i + bs], reduction="none")
               for i in range(0, len(X), bs)]
        model.train()
        return torch.cat(out) if out else torch.zeros(0, device=device)

    def noisy_stats(p, cl):
        if len(cl["yva"]) == 0:
            S, N = torch.zeros(M, device=device), torch.zeros(M, device=device)
        else:
            l = per_example_loss(p, cl["Xva"], cl["yva"]).clamp(0, cfg["Lmax"])
            S = torch.bincount(cl["yva"], weights=l, minlength=M).float()
            N = torch.bincount(cl["yva"], minlength=M).float()
        if stats_noise > 0:
            S = S + torch.randn(M, generator=gen, device=device) * stats_noise * cfg["Lmax"]
            N = N + torch.randn(M, generator=gen, device=device) * stats_noise
        return S.cpu().numpy(), N.cpu().numpy()

    # ---------------- local update ----------------
    def local_update(k, theta, sigma_t, c_glob):
        cl = clients[k]
        p = {kk: v.clone() for kk, v in theta.items()}
        n = cl["n"]
        is_mal = k in malicious
        ytr = cl["ytr"]
        if is_mal:  # label-flip target rare class -> benign
            ytr = torch.where(ytr == target_class, torch.zeros_like(ytr), ytr)
        lr = cfg["lr"]
        for _ in range(spr):
            mask = torch.rand(n, generator=gen, device=device) < q
            idx = mask.nonzero().squeeze(1)
            xb, yb = cl["Xtr"][idx], ytr[idx]
            if not dp or is_mal:
                if len(idx) == 0:
                    continue
                g = batch_grad(p, xb, yb)
            else:
                mode = "globaladapt" if method == "dpglobaladapt" else "clip"
                C = cl["C"] if method == "dpfedavg_adaclip" else cfg["clip"]
                if len(idx) > 0:
                    tot, cnt = clipped_sum(p, xb, yb, C, mode, cl["Z"])
                else:
                    tot, cnt = {kk: torch.zeros_like(v) for kk, v in p.items()}, 0.0
                sig_g = sigma_t
                if method in ("dpfedavg_adaclip", "dpglobaladapt") and sigma_t > 0:
                    sb = 2.0 * sigma_t                      # Andrew et al. split
                    sig_g = (sigma_t ** -2 - (2 * sb) ** -2) ** -0.5
                    noisy = (cnt + float(torch.randn(1, generator=gen, device=device)) * sb) / max(q * n, 1.0)
                    if method == "dpfedavg_adaclip":
                        cl["C"] = float(cl["C"] * math.exp(-cfg["adaclip_lr"] * (noisy - cfg["adaclip_quantile"])))
                    else:
                        cl["Z"] = float(cl["Z"] * math.exp(cfg["ga_lr"] * (noisy - cfg["ga_target"])))
                g = {}
                for kk, v in tot.items():
                    noise = torch.randn(v.shape, generator=gen, device=device) * sig_g * C if sig_g > 0 else 0.0
                    g[kk] = (v + noise) / max(q * n, 1.0)
            if method == "dpfedprox":
                for kk in g:
                    g[kk] = g[kk] + cfg["mu"] * (p[kk] - theta[kk])
            if method == "dpscaffold":
                for kk in g:
                    g[kk] = g[kk] + c_glob[kk] - cl["c"][kk]
            for kk in p:
                p[kk] = p[kk] - lr * g[kk]
        delta = {kk: p[kk] - theta[kk] for kk in p}
        if is_mal:
            delta = {kk: v * cfg["attack_boost"] for kk, v in delta.items()}
        return p, delta

    # ---------------- server state ----------------
    c_glob = {k: torch.zeros_like(v) for k, v in params.items()}
    for cl in clients:
        cl["c"] = {k: torch.zeros_like(v) for k, v in params.items()}
    R_tr = R_st = 0.0
    alpha = plan["alpha"]
    Lmax_hist, curve, wlogs = [], [], []
    rounds_done, halted = 0, False
    overhead = dict(client_time=[], peak_mem=[], stats_bytes=0)
    beta = cfg["ema_beta"]

    for t in range(1, T + 1):
        release = uses_stats and ((t - 1) % cfg["stats_every"] == 0)
        # ---- Renyi filter ----
        if dp and math.isfinite(eps) and alpha is not None:
            c_tr = rdp_sgm(q, sigma, spr, alpha)
            c_st = alpha / s ** 2 if release else 0.0
            ok = (R_tr + c_tr <= plan["B"] + 1e-9 and R_st + c_st <= plan["B"] + 1e-9) \
                if cfg["accounting"] == "parallel" else (R_tr + R_st + c_tr + c_st <= plan["B"] + 1e-9)
            if not ok:
                halted = True
                break
            R_tr += c_tr
            R_st += c_st
        sel = rng.choice(K, m, replace=False)
        active = [int(k) for k in sel if rng.random() >= cfg["dropout"]]
        if not active:
            rounds_done = t
            continue
        deltas, thetas, pre_stats = {}, {}, {}
        for k in active:
            if method == "dpqffl" and release:
                pre_stats[k] = noisy_stats(params, clients[k])    # F_k(theta_t)
            if cfg["overhead"]:
                if device.type == "cuda":
                    torch.cuda.reset_peak_memory_stats(device)
                tc = time.time()
            thetas[k], deltas[k] = local_update(k, params, sigma if dp else 0.0, c_glob)
            if method == "twpa" and release:
                if k in malicious and cfg.get("attack_mode", "static") == "adaptive":
                    # adaptive attacker (revision 2): knows EMA beta, the noise, Lmax, the robust count cap
                    # (3 x median) and sees the other clients' current statistics (worst case). It reports no
                    # noise, puts all its count on the target class with loss just below the Lmax clip, sizes
                    # the count just below the robust cap (or 10x its true total without the defence), and
                    # pre-compensates the EMA so the server's smoothed value hits that goal at once.
                    S_true, N_true = noisy_stats(thetas[k], clients[k])
                    tc_ = target_class
                    hon = [clients[j]["N"][tc_] for j in range(K) if j not in malicious and clients[j]["N"] is not None]
                    if cfg["robust_stats"]:
                        cap = 3 * max(float(np.median(np.maximum(hon, 0))) if hon else 1.0, 1.0)
                        goal = 0.95 * cap
                    else:
                        goal = cfg["inflate"] * max(float(N_true.sum()), 1.0)
                    Ng = np.zeros(M)
                    Ng[tc_] = goal
                    Sg = 0.999 * cfg["Lmax"] * Ng
                    prevN, prevS = clients[k]["N"], clients[k]["S"]
                    if prevN is not None and beta > 0:
                        Nf = np.maximum((Ng - beta * prevN) / (1 - beta), 0)
                        Sf = np.maximum((Sg - beta * prevS) / (1 - beta), 0)
                    else:
                        Nf, Sf = Ng, Sg
                    clients[k]["S_new"], clients[k]["N_new"] = Sf, Nf
                elif k in malicious:
                    S_true, N_true = noisy_stats(thetas[k], clients[k])
                    Nf = np.full(M, cfg["inflate"] * max(N_true.mean(), 1.0))
                    clients[k]["S_new"], clients[k]["N_new"] = cfg["Lmax"] * Nf, Nf
                else:
                    clients[k]["S_new"], clients[k]["N_new"] = noisy_stats(thetas[k], clients[k])
                overhead["stats_bytes"] += 8 * M
            if cfg["overhead"]:
                if device.type == "cuda":
                    torch.cuda.synchronize(device)
                    overhead["peak_mem"].append(torch.cuda.max_memory_allocated(device) / 2 ** 20)
                else:
                    import resource
                    overhead["peak_mem"].append(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
                overhead["client_time"].append(time.time() - tc)

        # ---- aggregation ----
        if method == "fedavg" or (dp and cfg["volume_weight"] == "nk"):
            vol = np.array([clients[k]["n"] for k in active], float)
        else:
            vol = np.ones(len(active))
        vol = vol / vol.sum()
        w = vol
        if method == "twpa":
            for k in active:
                cl = clients[k]
                if "S_new" in cl:
                    if cl["S"] is None or beta <= 0:
                        cl["S"], cl["N"] = cl["S_new"], cl["N_new"]
                    else:
                        cl["S"] = beta * cl["S"] + (1 - beta) * cl["S_new"]
                        cl["N"] = beta * cl["N"] + (1 - beta) * cl["N_new"]
                    del cl["S_new"], cl["N_new"]
            have = [cl for cl in clients if cl["S"] is not None]
            if have:
                Ss = np.stack([cl["S"] for cl in have])
                Ns = np.stack([cl["N"] for cl in have])
                if cfg["robust_stats"]:
                    ratio = Ss / np.maximum(Ns, 1.0)
                    Lhat = np.median(ratio, 0)
                    ncap = 3 * np.maximum(np.median(np.maximum(Ns, 0), 0), 1.0)
                else:
                    Lhat = Ss.sum(0) / np.maximum(Ns.sum(0), 1.0)
                    ncap = None
                Lhat = np.clip(Lhat, 0, cfg["Lmax"])
                z = Lhat / cfg["tau"]
                pi = np.exp(z - z.max())
                pi /= pi.sum()
                if cfg["floor"] > 0:
                    pi[0] = max(pi[0], cfg["floor"])
                    pi /= pi.sum()
                r = []
                for k in active:
                    Nk = clients[k]["N"]
                    if Nk is None:
                        r.append(np.nan)
                        continue
                    Nk = np.maximum(Nk, 0)
                    if ncap is not None:
                        Nk = np.minimum(Nk, ncap)
                    r.append(float((pi * Nk).sum() / max(Nk.sum(), 1.0)))
                r = np.array(r)
                r = np.where(np.isnan(r), np.nanmean(r) if np.isfinite(r).any() else 1.0, r)
                lam = 0.0 if t <= cfg["warmup"] else cfg["lam"]
                w_pre = (1 - lam) * vol + lam * (r / r.sum() if r.sum() > 0 else vol)
                wmax = cfg["wmax_factor"] / len(active) if cfg["wmax_factor"] is not None else 1.0
                wmin = cfg["wmin_factor"] / len(active)
                w = w_pre.copy()
                for _ in range(20):           # iterative clip + renormalise
                    w = np.clip(w, wmin, wmax)
                    w = w / w.sum()
                    if w.max() <= wmax + 1e-9:
                        break
                Lmax_hist.append(float(Lhat.max()))
                if cfg["log_weights"]:
                    wlogs.append(dict(round=t, sigma=sigma, lam=lam, w_pre=w_pre.round(5).tolist(),
                                      w_post=w.round(5).tolist(), wmax=wmax,
                                      frac_at_wmax=float((w_pre >= wmax - 1e-9).mean()),
                                      l1_change=float(np.abs(w - vol).sum()),
                                      pi=pi.round(5).tolist(), Lhat=Lhat.round(5).tolist(),
                                      R_train=R_tr, R_stats=R_st,
                                      malicious_weight=float(sum(w[i] for i, k in enumerate(active) if k in malicious))))
                if cfg["malicious_frac"] > 0:
                    overhead.setdefault("mal_weight", []).append(
                        float(sum(w[i] for i, k in enumerate(active) if k in malicious)))

        if method == "dpqffl" and release:
            for k in active:
                S, N = pre_stats[k]
                clients[k]["F"] = float(np.clip(S.sum() / max(N.sum(), 1.0), 1e-3, cfg["Lmax"]))
        if method == "dpqffl" and all("F" in clients[k] for k in active):
            Lc, qq = 1.0 / cfg["lr"], cfg["qffl_q"]
            num = {kk: torch.zeros_like(v) for kk, v in params.items()}
            hsum = 0.0
            for k in active:
                Fk = clients[k]["F"]
                dF = {kk: -Lc * deltas[k][kk] for kk in params}          # L (theta_t - theta_k)
                sq = float(sum((v ** 2).sum() for v in dF.values()))
                for kk in num:
                    num[kk] += (Fk ** qq) * dF[kk]
                hsum += qq * Fk ** (qq - 1) * sq + Lc * Fk ** qq
            params = {kk: params[kk] - num[kk] / max(hsum, 1e-12) for kk in params}
        else:
            agg = {kk: sum(float(w[i]) * deltas[k][kk] for i, k in enumerate(active)) for kk in params}
            params = {kk: params[kk] + cfg["server_lr"] * agg[kk] for kk in params}

        if method == "dpscaffold":
            dcs = []
            for k in active:
                cl = clients[k]
                new_c = {kk: cl["c"][kk] - c_glob[kk] - deltas[k][kk] / (spr * cfg["lr"]) for kk in params}
                dcs.append({kk: new_c[kk] - cl["c"][kk] for kk in params})
                cl["c"] = new_c
            for kk in c_glob:
                c_glob[kk] = c_glob[kk] + (len(active) / K) * sum(d[kk] for d in dcs) / len(dcs)

        # ---- adaptive noise (TWPA) ----
        if method == "twpa" and cfg["adaptive_noise"] and dp and math.isfinite(eps) and t > cfg["warmup"]:
            if len(Lmax_hist) > cfg["W"]:
                old, new = Lmax_hist[-1 - cfg["W"]], Lmax_hist[-1]
                G = (old - new) / max(old, 1e-12)
                if G < cfg["gamma"] and alpha is not None:
                    new_sig = max(cfg["rho"] * sigma, sigma_min)
                    # lower the noise only if ALL remaining rounds still fit the budget at the new sigma
                    rem = T - t
                    rem_stats = sum(1 for tt in range(t + 1, T + 1) if (tt - 1) % cfg["stats_every"] == 0) * alpha / s ** 2
                    proj_tr = R_tr + rem * rdp_sgm(q, new_sig, spr, alpha)
                    fits = (proj_tr <= plan["B"]) if cfg["accounting"] == "parallel" \
                        else (proj_tr + R_st + rem_stats <= plan["B"])
                    if fits:
                        sigma = new_sig
        rounds_done = t
        if cfg["eval_every"] and (t % cfg["eval_every"] == 0 or t == T):
            pr = predict(params, Xte)
            mt = compute_metrics(yte, pr.argmax(1), pr, M)
            curve.append(dict(round=t, worst_recall=mt["worst_recall"], macro_f1=mt["macro_f1"], sigma=sigma))

    # ---------------- final evaluation ----------------
    pr = predict(params, Xte)
    test = compute_metrics(yte, pr.argmax(1), pr, M, target_class if malicious else None)
    pv = predict(params, Xva_all)
    val = compute_metrics(data["val"][1], pv.argmax(1), pv, M)
    eps_spent = None
    if alpha is not None:
        R = max(R_tr, R_st) if cfg["accounting"] == "parallel" else R_tr + R_st
        eps_spent = R + math.log(1 / cfg["delta"]) / (alpha - 1)
    elif dp and math.isfinite(eps):
        steps_tot = spr * rounds_done
        eps_spent = min(rdp_sgm(q, sigma, steps_tot, a) + math.log(1 / cfg["delta"]) / (a - 1) for a in ORDERS)
    res = dict(key=spec["key"], status="ok", spec=spec, test=test, val=val, rounds_run=rounds_done,
               halted=halted, sigma0=plan["sigma0"], sigma_final=sigma, alpha_star=alpha,
               eps_target=spec["eps"], eps_spent=eps_spent, curve=curve, n_params=n_params,
               seconds=time.time() - t0, device=str(device), target_class=target_class)
    if cfg["log_weights"]:
        res["weight_log"] = wlogs
    if malicious:
        res["mal_weight_mean"] = float(np.mean(overhead.get("mal_weight", [0.0])))
    if cfg["overhead"]:
        res["overhead"] = dict(
            model_update_kb=n_params * 4 / 1024,
            stats_bytes_per_round=overhead["stats_bytes"] / max(rounds_done, 1) / max(m, 1),
            stats_bytes_per_release=8 * M if uses_stats else 0,
            client_time_s=float(np.mean(overhead["client_time"])) if overhead["client_time"] else None,
            peak_mem_mb=float(np.max(overhead["peak_mem"])) if overhead["peak_mem"] else None)
    if cfg["mia"]:
        from sklearn.metrics import roc_auc_score, roc_curve
        gi = rng.permutation(np.concatenate([s_[0] for s_ in splits]))[:2000]
        mem_l = per_example_loss(params, Xtr_all[gi], ytr_all[gi]).cpu().numpy()
        ni = rng.permutation(len(yte))[:2000]
        non_l = per_example_loss(params, Xte[ni], torch.as_tensor(yte[ni], device=device)).cpu().numpy()
        lab = np.r_[np.ones(len(mem_l)), np.zeros(len(non_l))]
        score = -np.r_[mem_l, non_l]
        fpr, tpr, _ = roc_curve(lab, score)
        res["mia"] = dict(auc=float(roc_auc_score(lab, score)),
                          tpr_at_1fpr=float(np.interp(0.01, fpr, tpr)))
    return res


def _worker(spec, args_dict):
    try:
        if args_dict.get("workers", 1) > 1:
            import torch
            torch.set_num_threads(max(1, args_dict.get("threads", 1)))
        return run_single(spec, args_dict)
    except Exception as e:
        return dict(key=spec["key"], status="error", spec=spec, error=repr(e), trace=traceback.format_exc())


# =============================================================================
# 8. EXPERIMENT DEFINITIONS
# =============================================================================
def make_cfg(overrides, args, tuned, dataset, method):
    cfg = dict(DEFAULTS)
    if args.rounds:
        cfg["rounds"] = args.rounds
    cfg["accounting"] = args.accounting
    if tuned.get(dataset, {}).get(method):
        cfg.update(tuned[dataset][method])
    cfg.update(overrides)
    if cfg["part"] is None:
        cfg["part"] = 1.0 if cfg["K"] <= 10 else 0.2
    return cfg


def make_spec(exp, dataset, method, seed, eps, setting, variant, overrides, args, tuned):
    cfg = make_cfg(overrides, args, tuned, dataset, method)
    if method == "fedavg":
        eps = "inf"
    body = dict(dataset=dataset, method=method, seed=seed, eps=eps, cfg=cfg)
    key = hashlib.sha1(json.dumps(body, sort_keys=True, default=str).encode()).hexdigest()[:16]
    return dict(key=key, exp=exp, setting=setting, variant=variant, **body)


def seeds(n, args):
    return list(range(min(n, args.max_seeds)))


def datasets_main(args):
    if args.quick:
        return ["synth_seq", "synth_tab"]
    ds = []
    if args.can_dir:
        ds.append("can")
    if args.uav_dir:
        ds.append("uav")
    return ds


def G(full, quick, args):
    return quick if args.quick else full


def build_specs(exp, args, tuned):
    S = []
    D = datasets_main(args)
    add = lambda *a: S.append(make_spec(exp, *a, args=args, tuned=tuned))
    if exp == "tune":
        for d in D:
            for meth in ALL_METHODS:
                for lr in G([0.02, 0.05, 0.1, 0.2], [0.05, 0.1], args):
                    for sd in [100, 101]:
                        add(d, meth, sd, 4, f"lr={lr}", meth, dict(lr=lr, eval_every=0))
    elif exp == "1":
        for d in D:
            for sd in seeds(3, args):
                add(d, "twpa", sd, 4, "default", "twpa", dict(log_weights=True))
                add(d, "twpa", sd, 4, "paper_setting", "twpa_paper",
                    dict(log_weights=True, s=2.0, stats_every=1, accounting="sequential"))
    elif exp == "2":
        for d in D:
            for sd in seeds(10, args):   # revision 2: 10 seeds (was 5) to match Exp 3/4
                for lam in G([0.0, 0.25, 0.5, 0.75, 1.0], [0.0, 1.0], args):
                    for wf in G([2.0, 3.0, 5.0, 10.0, None], [3.0, None], args):
                        add(d, "twpa", sd, 4, f"wmax={wf}", f"lam={lam}", dict(lam=lam, wmax_factor=wf))
                for tau in G([0.1, 0.5, 1.0], [0.1], args):
                    add(d, "twpa", sd, 4, "tau_sweep", f"tau={tau}", dict(tau=tau, wmax_factor=5.0))
    elif exp == "3":
        for d in D:
            for sd in seeds(10, args):
                add(d, "fedavg", sd, "inf", "eps=inf", "fedavg", {})
                for e in G([1, 2, 4, 8, "inf"], [4, "inf"], args):
                    for meth in DP_METHODS:
                        add(d, meth, sd, e, f"eps={e}", meth, {})
    elif exp == "4":
        variants = {"full": {}, "no_tail_weighting": dict(lam=0.0), "no_adaptive_noise": dict(adaptive_noise=False),
                    "no_weight_bounds": dict(wmax_factor=None), "no_ema": dict(ema_beta=0.0),
                    "no_priority_floor": dict(floor=0.0), "no_warmup": dict(warmup=0),
                    "only_adaptive_noise": dict(lam=0.0, ema_beta=0.0, floor=0.0)}
        for d in D:
            for sd in seeds(10, args):
                add(d, "dpfedavg", sd, 4, "ablation", "dpfedavg", {})
                for v, ov in variants.items():
                    add(d, "twpa", sd, 4, "ablation", v, ov)
                for b in G([0.5, 0.7, 0.9, 0.95], [0.9], args):
                    add(d, "twpa", sd, 4, "ema_beta", f"beta={b}", dict(ema_beta=b))
    elif exp == "5":
        meths = ["dpfedavg", "dpfedprox", "dpscaffold", "dpglobaladapt", "twpa"]
        parts = G([("dirichlet", 0.05), ("dirichlet", 0.1), ("dirichlet", 0.5), ("dirichlet", 1.0), ("pathological", 0)],
                  [("dirichlet", 0.1), ("pathological", 0)], args)
        for d in D:
            for sd in seeds(10, args):
                for K in G([10, 50, 100], [10, 20], args):
                    for (pm, a) in parts:
                        for meth in meths:
                            add(d, meth, sd, 4, f"K={K}|{pm}{a if pm == 'dirichlet' else ''}", meth,
                                dict(K=K, partition=pm, dirichlet=a or 0.1))
                for dr in G([0.1, 0.3, 0.5], [0.3], args):
                    for meth in meths:
                        add(d, meth, sd, 4, f"K=50|dropout={dr}", meth, dict(K=G(50, 20, args), dropout=dr))
                if d in ("uav", "synth_tab"):
                    for meth in meths:
                        add(d, meth, sd, 4, "K=10|feature_skew", meth, dict(partition="feature"))
    elif exp == "6":
        dx = ["extra"] if args.extra_csv else []
        if not dx:
            print("[exp6] skipped: pass --extra-csv (e.g. a preprocessed ROAD CSV) to run it")
        for d in dx:
            for sd in seeds(10, args):
                add(d, "fedavg", sd, "inf", "eps=inf", "fedavg", {})
                for e in [4, 8]:
                    for meth in DP_METHODS:
                        add(d, meth, sd, e, f"eps={e}", meth, {})
    elif exp == "7":
        for d in D:
            for sd in seeds(5, args):
                for mf in G([0.1, 0.2], [0.2], args):
                    add(d, "dpfedavg", sd, 4, f"mal={mf}", "dpfedavg", dict(malicious_frac=mf))
                    for wf in G([2.0, 3.0, 5.0], [3.0], args):
                        for rob in [False, True]:
                            add(d, "twpa", sd, 4, f"mal={mf}", f"twpa|wmax={wf}|robust={rob}",
                                dict(malicious_frac=mf, wmax_factor=wf, robust_stats=rob, log_weights=False))
    elif exp == "8":
        for d in D:
            for sd in seeds(3, args):
                for meth in ["dpfedavg", "twpa"]:
                    add(d, meth, sd, 4, f"overhead|{args.device}", meth,
                        dict(overhead=True, rounds=G(20, 4, args), eval_every=0))
    elif exp == "9":
        for d in D:
            for sd in seeds(5, args):
                add(d, "fedavg", sd, "inf", "eps=inf", "fedavg", dict(mia=True))
                for e in [4, 8]:
                    for meth in ["dpfedavg", "twpa"]:
                        add(d, meth, sd, e, f"eps={e}", meth, dict(mia=True))
    elif exp == "10":
        # revision 2: TWPA vs DP-FedAvg at the SAME learning rate and the SAME noise.
        #   dpfedavg            static sigma (optimal-order RDP), sigma = s_static
        #   twpa_fixed_noise    TWPA without adaptive noise -> no slack -> sigma = s_static every round
        #   dpfedavg_sigma_twpa DP-FedAvg with TWPA's plan (fixed alpha, 15 % slack) -> sigma = TWPA's sigma_0
        #   twpa                full TWPA (sigma_0 with slack, then adaptive decay)
        for d in D:
            lrs = sorted({tuned.get(d, {}).get(m_, {}).get("lr", DEFAULTS["lr"]) for m_ in ("dpfedavg", "twpa")})
            for sd in seeds(10, args):
                for e in G([2, 4, 8], [4], args):
                    for lr in lrs:
                        st = f"eps={e}|lr={lr}"
                        add(d, "dpfedavg", sd, e, st, "dpfedavg", dict(lr=lr))
                        add(d, "twpa", sd, e, st, "twpa_fixed_noise", dict(lr=lr, adaptive_noise=False))
                        add(d, "dpfedavg", sd, e, st, "dpfedavg_sigma_twpa", dict(lr=lr, sigma_plan="twpa_slack"))
                        add(d, "twpa", sd, e, st, "twpa", dict(lr=lr))
    elif exp == "13":
        # revision 2: adaptive statistics poisoning vs the static attack of Exp 7 (10 seeds, w_max = 3/K)
        for d in D:
            for sd in seeds(10, args):
                for mf in [0.1, 0.2]:
                    add(d, "dpfedavg", sd, 4, f"mal={mf}", "dpfedavg", dict(malicious_frac=mf))
                    for rob in [False, True]:
                        add(d, "twpa", sd, 4, f"mal={mf}", f"twpa|wmax=3.0|robust={rob}",
                            dict(malicious_frac=mf, wmax_factor=3.0, robust_stats=rob, log_weights=False))
                        add(d, "twpa", sd, 4, f"mal={mf}", f"twpa_adaptive|robust={rob}",
                            dict(malicious_frac=mf, wmax_factor=3.0, robust_stats=rob, log_weights=False,
                                 attack_mode="adaptive"))
    elif exp in ("12tune", "14tune"):
        ds, ov = (D, dict(rounds=200)) if exp == "12tune" else (["uav_order"] if args.uav_dir else [], {})
        for d in ds:
            for meth in ALL_METHODS:
                for lr in G([0.02, 0.05, 0.1, 0.2], [0.05, 0.1], args):
                    for sd in [100, 101]:
                        add(d, meth, sd, 4, f"lr={lr}", meth, dict(ov, lr=lr, eval_every=0))
    elif exp in ("12", "14"):
        # 12: main setting with T = 200 rounds; 14: UAV record-order split. lr re-tuned for every method
        # with the same budget as the original tuning (4 lr x 2 validation seeds).
        ds, ov = (D, dict(rounds=200)) if exp == "12" else (["uav_order"] if args.uav_dir else [], {})
        sel = tuned.get(f"_exp{exp}", {})
        for d in ds:
            for sd in seeds(10, args):
                for meth in ALL_METHODS:
                    lr = sel.get(d, {}).get(meth, DEFAULTS["lr"])
                    e = "inf" if meth == "fedavg" else 4
                    add(d, meth, sd, e, f"eps={e}", meth, dict(ov, lr=lr, eval_every=20 if exp == "12" else 10))
    elif exp == "11tune":
        for d in D:
            for qq in [0.1, 0.5]:
                for lr in G([0.02, 0.05, 0.1, 0.2], [0.05, 0.1], args):
                    for sd in [100, 101]:
                        add(d, "dpqffl", sd, 4, f"q={qq}|lr={lr}", f"dpqffl_q={qq}", dict(lr=lr, qffl_q=qq, eval_every=0))
    elif exp == "11":
        # revision 2: DP-qFFL with q in {0.1, 0.5}; lr tuned per (dataset, q) like every other method
        sel = tuned.get("_qffl", {})
        for d in D:
            for sd in seeds(10, args):
                for e in G([2, 4, 8], [4], args):
                    for qq in [0.1, 0.5]:
                        lr = sel.get(d, {}).get(str(qq), DEFAULTS["lr"])
                        add(d, "dpqffl", sd, e, f"eps={e}", f"dpqffl_q={qq}", dict(lr=lr, qffl_q=qq))
    return S


def run_tuned(exp, args, tuned):
    """Exp 12 / 14: tune lr per (dataset, method) on validation (same rule as run_tune), then run."""
    specs = build_specs(f"{exp}tune", args, tuned)
    run_specs(f"{exp}tune", specs, args)
    done = load_done(args.out)
    acc = {}
    for s in specs:
        r = done.get(s["key"])
        if r and r["status"] == "ok":
            acc.setdefault((s["dataset"], s["method"], s["cfg"]["lr"]), []).append(
                (r["val"]["worst_recall"], r["val"]["macro_f1"]))
    best = {}
    for (d, meth, lr), v in acc.items():
        score = tuple(np.mean(v, 0))
        cur = best.get(d, {}).get(meth)
        if cur is None or score > cur[1]:
            best.setdefault(d, {})[meth] = (lr, score)
    sel = {d: {m_: v[0] for m_, v in dd.items()} for d, dd in best.items()}
    with open(os.path.join(args.out, f"tuned_exp{exp}.json"), "w") as f:
        json.dump(dict(selected_lr=sel, scores={d: {m_: list(v[1]) for m_, v in dd.items()} for d, dd in best.items()}),
                  f, indent=2)
    print(f"[exp{exp}] selected lr:", sel)
    t2 = dict(tuned)
    t2[f"_exp{exp}"] = sel
    run_specs(exp, build_specs(exp, args, t2), args)


def run_exp11(args, tuned):
    """Tune DP-qFFL lr for q in {0.1, 0.5} (validation, same rule as run_tune), then run the main grid."""
    specs = build_specs("11tune", args, tuned)
    run_specs("11tune", specs, args)
    done = load_done(args.out)
    acc = {}
    for s in specs:
        r = done.get(s["key"])
        if r and r["status"] == "ok":
            acc.setdefault((s["dataset"], s["cfg"]["qffl_q"], s["cfg"]["lr"]), []).append(
                (r["val"]["worst_recall"], r["val"]["macro_f1"]))
    best = {}
    for (d, qq, lr), v in acc.items():
        score = tuple(np.mean(v, 0))
        cur = best.get(d, {}).get(str(qq))
        if cur is None or score > cur[1]:
            best.setdefault(d, {})[str(qq)] = (lr, score)
    sel = {d: {qq: v[0] for qq, v in dd.items()} for d, dd in best.items()}
    with open(os.path.join(args.out, "tuned_qffl.json"), "w") as f:
        json.dump(dict(selected_lr=sel, scores={d: {qq: list(v[1]) for qq, v in dd.items()} for d, dd in best.items()}), f, indent=2)
    print("[exp11] DP-qFFL selected lr:", sel)
    t2 = dict(tuned)
    t2["_qffl"] = sel
    run_specs("11", build_specs("11", args, t2), args)


# =============================================================================
# 9. RUNNER (resumable, multi-process)
# =============================================================================
def load_done(out):
    done = {}
    path = os.path.join(out, "runs.jsonl")
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                try:
                    r = json.loads(line)
                    if r.get("status") in ("ok", "infeasible"):
                        done[r["key"]] = r
                except Exception:
                    pass
    return done


def run_specs(exp, specs, args):
    with open(os.path.join(args.out, f"specs_{exp}.json"), "w") as f:
        json.dump(specs, f)
    done = load_done(args.out)
    todo, seen = [], set()
    for s in specs:
        if s["key"] not in done and s["key"] not in seen:
            todo.append(s)
            seen.add(s["key"])
    print(f"[exp {exp}] {len(specs)} runs, {len(specs) - len(todo)} cached, {len(todo)} to run")
    if not todo or args.dry_run:
        return
    for d in {s["dataset"] for s in todo}:      # preprocess datasets once in the main process
        get_dataset(d, args)
    args_dict = vars(args)
    out_path = os.path.join(args.out, "runs.jsonl")
    t0, n_done = time.time(), 0

    def handle(r):
        nonlocal n_done
        n_done += 1
        with open(out_path, "a") as f:
            f.write(json.dumps(r, default=float) + "\n")
        el = time.time() - t0
        eta = el / n_done * (len(todo) - n_done)
        s = r["spec"]
        msg = f"{r['status']}"
        if r["status"] == "ok":
            msg += f" worst={r['test']['worst_recall']:.4f} f1={r['test']['macro_f1']:.4f} ({r['seconds']:.0f}s)"
        elif r["status"] == "error":
            msg += " " + r["error"][:200]
            print(r.get("trace", ""))
        print(f"  [{n_done}/{len(todo)} ETA {eta / 3600:.1f}h] {s['dataset']} {s['variant']} {s['setting']} "
              f"eps={s['eps']} seed={s['seed']}: {msg}", flush=True)

    if args.workers <= 1:
        for s in todo:
            handle(_worker(s, args_dict))
    else:
        import multiprocessing as mp
        with ProcessPoolExecutor(args.workers, mp_context=mp.get_context("spawn")) as ex:
            futs = [ex.submit(_worker, s, args_dict) for s in todo]
            for fu in as_completed(futs):
                handle(fu.result())


def run_tune(args):
    specs = build_specs("tune", args, {})
    run_specs("tune", specs, args)
    done = load_done(args.out)
    tuned = {}
    for s in specs:
        r = done.get(s["key"])
        if not r or r["status"] != "ok":
            continue
        key = (s["dataset"], s["method"], s["cfg"]["lr"])
        tuned.setdefault(key, []).append((r["val"]["worst_recall"], r["val"]["macro_f1"]))
    best = {}
    for (d, meth, lr), v in tuned.items():
        score = tuple(np.mean(v, 0))
        if d not in best or meth not in best[d] or score > best[d][meth][1]:
            best.setdefault(d, {})[meth] = (lr, score)
    out = {d: {meth: dict(lr=v[0]) for meth, v in dd.items()} for d, dd in best.items()}
    with open(os.path.join(args.out, "tuned.json"), "w") as f:
        json.dump(out, f, indent=2)
    print("[tune] selected learning rates (validation worst-class recall, then macro-F1):")
    print(json.dumps(out, indent=2))


# =============================================================================
# 10. REPORT: tables + significance
# =============================================================================
def run_report(args):
    import pandas as pd
    from scipy.stats import wilcoxon
    rep = os.path.join(args.out, "report")
    os.makedirs(rep, exist_ok=True)
    done = load_done(args.out)
    md = ["# TWPA experiment report\n"]
    curves = []
    for path in sorted(glob.glob(os.path.join(args.out, "specs_*.json"))):
        exp = os.path.basename(path)[6:-5]
        if exp == "tune":
            continue
        specs = json.load(open(path))
        rows = []
        for s in specs:
            r = done.get(s["key"])
            if r is None:
                continue
            row = dict(dataset=s["dataset"], setting=s["setting"], variant=s["variant"], seed=s["seed"],
                       eps=s["eps"], status=r["status"])
            if r["status"] == "ok":
                t = r["test"]
                row.update({k: t.get(k) for k in ["macro_f1", "worst_recall", "far", "acc", "pr_auc", "roc_auc", "attack_success"]})
                row.update(rounds_run=r["rounds_run"], eps_spent=r["eps_spent"], sigma0=r["sigma0"])
                for c, v in enumerate(t["per_class_recall"]):
                    row[f"rec_c{c}"] = v
                if "mia" in r:
                    row.update(mia_auc=r["mia"]["auc"], mia_tpr1=r["mia"]["tpr_at_1fpr"])
                if "overhead" in r:
                    row.update({f"oh_{k}": v for k, v in r["overhead"].items()})
                if "mal_weight_mean" in r:
                    row["mal_weight"] = r["mal_weight_mean"]
                for c in r.get("curve", []):
                    curves.append(dict(exp=exp, dataset=s["dataset"], setting=s["setting"], variant=s["variant"],
                                       seed=s["seed"], **c))
                if exp == "1" and "weight_log" in r:
                    with open(os.path.join(rep, "exp1_weight_logs.jsonl"), "a") as f:
                        f.write(json.dumps(dict(dataset=s["dataset"], variant=s["variant"], seed=s["seed"],
                                                log=r["weight_log"])) + "\n")
            rows.append(row)
        if not rows:
            continue
        df = pd.DataFrame(rows)
        df.to_csv(os.path.join(rep, f"exp{exp}_raw.csv"), index=False)
        ok = df[df.status == "ok"]
        metrics = [c for c in ["macro_f1", "worst_recall", "far", "pr_auc", "attack_success", "mal_weight",
                               "mia_auc", "mia_tpr1", "oh_client_time_s", "oh_peak_mem_mb",
                               "oh_stats_bytes_per_round", "rounds_run", "eps_spent"] if c in ok.columns]
        if ok.empty:
            continue
        agg = ok.groupby(["dataset", "setting", "variant"])[metrics].agg(["mean", "std", "count"])
        agg.columns = [f"{a}_{b}" for a, b in agg.columns]
        agg = agg.reset_index()
        agg.to_csv(os.path.join(rep, f"exp{exp}_summary.csv"), index=False)
        inf = df[df.status == "infeasible"].groupby(["dataset", "setting", "variant"]).size()
        # ---- significance: reference vs every other variant in the same (dataset, setting) ----
        sig_rows = []
        for (d, st), g in ok.groupby(["dataset", "setting"]):
            ref_name = next((v for v in ["twpa", "full", "lam=0.5", "TWPA"] if v in set(g.variant)), None)
            if ref_name is None:
                continue
            ref = g[g.variant == ref_name].set_index("seed")
            pvals = []
            for v in sorted(set(g.variant) - {ref_name}):
                other = g[g.variant == v].set_index("seed")
                common = ref.index.intersection(other.index)
                if len(common) < 3:
                    continue
                for met in ["worst_recall", "macro_f1", "far"]:
                    if met not in g:
                        continue
                    diff = (ref.loc[common, met] - other.loc[common, met]).values.astype(float)
                    if np.allclose(diff, 0):
                        p = 1.0
                    else:
                        try:
                            p = float(wilcoxon(diff).pvalue)
                        except Exception:
                            p = float("nan")
                    dz = float(diff.mean() / diff.std(ddof=1)) if diff.std(ddof=1) > 0 else 0.0
                    sig_rows.append(dict(dataset=d, setting=st, reference=ref_name, other=v, metric=met,
                                         n=len(common), mean_diff=float(diff.mean()), p=p, cohen_dz=dz))
                    pvals.append(len(sig_rows) - 1)
            # Holm correction within (dataset, setting, metric)
        if sig_rows:
            sdf = pd.DataFrame(sig_rows)
            sdf["p_holm"] = np.nan
            for _, idx in sdf.groupby(["dataset", "setting", "metric"]).groups.items():
                sub = sdf.loc[idx].sort_values("p")
                mcount = len(sub)
                running = 0.0
                for rank, (i, row) in enumerate(sub.iterrows()):
                    adj = min(1.0, (mcount - rank) * row.p) if np.isfinite(row.p) else np.nan
                    running = max(running, adj) if np.isfinite(adj) else running
                    sdf.loc[i, "p_holm"] = running
            sdf.to_csv(os.path.join(rep, f"exp{exp}_significance.csv"), index=False)
        # ---- markdown ----
        md.append(f"\n## Experiment {exp}\n")
        if len(inf):
            md.append("Infeasible privacy plans (not trained):\n\n" + inf.to_string() + "\n")
        show = agg[["dataset", "setting", "variant"]].copy()
        for met in [m_ for m_ in ["worst_recall", "macro_f1", "far", "attack_success", "mal_weight", "mia_auc",
                                  "oh_client_time_s", "rounds_run"] if f"{m_}_mean" in agg]:
            show[met] = [f"{100 * a:.2f} ± {100 * (b if b == b else 0):.2f}" if met in ("worst_recall", "macro_f1", "far",
                         "attack_success", "mal_weight") else f"{a:.4g} ± {(b if b == b else 0):.2g}"
                         for a, b in zip(agg[f"{met}_mean"], agg[f"{met}_std"])]
        show["n"] = agg[[c for c in agg.columns if c.endswith("_count")][0]]
        md.append(show.to_markdown(index=False) if hasattr(show, "to_markdown") else show.to_string(index=False))
        md.append("\n")
        if sig_rows:
            s2 = sdf[sdf.metric == "worst_recall"][["dataset", "setting", "reference", "other", "n", "mean_diff", "p", "p_holm", "cohen_dz"]]
            md.append("\nWorst-class recall significance (reference minus other; Wilcoxon, Holm):\n\n")
            md.append(s2.round(4).to_string(index=False) + "\n")
    if curves:
        pd.DataFrame(curves).to_csv(os.path.join(rep, "learning_curves.csv"), index=False)
    with open(os.path.join(rep, "REPORT.md"), "w") as f:
        f.write("\n".join(md))
    print(f"[report] written to {rep}/REPORT.md")


# =============================================================================
# 11. MAIN
# =============================================================================
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exp", default="all", help="all | 0 | tune | 1..9 | report  (comma list allowed)")
    ap.add_argument("--out", default="runs")
    ap.add_argument("--can-dir", default=None, help="folder with HCRL Car-Hacking files")
    ap.add_argument("--uav-dir", default=None, help="folder with UAV-IDS-2020 CSV files")
    ap.add_argument("--label-col", default=None, help="label column of UAV CSVs (auto-detected)")
    ap.add_argument("--extra-csv", default=None, help="extra tabular dataset for Exp 6 (e.g. preprocessed ROAD)")
    ap.add_argument("--extra-label-col", default=None)
    ap.add_argument("--drop-cols", nargs="*", default=[], help="columns to drop (IDs, timestamps, IPs)")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--workers", type=int, default=1, help="parallel processes (6-8 fits a 16 GB GPU)")
    ap.add_argument("--chunk", type=int, default=2048, help="per-example-gradient chunk size")
    ap.add_argument("--rounds", type=int, default=None, help="override T")
    ap.add_argument("--max-seeds", type=int, default=10)
    ap.add_argument("--accounting", default="parallel", choices=["parallel", "sequential"])
    ap.add_argument("--quick", action="store_true", help="synthetic data, tiny grids: pipeline test")
    ap.add_argument("--dry-run", action="store_true", help="only count runs per experiment, train nothing")
    ap.add_argument("--threads", type=int, default=2, help="CPU threads per worker when --workers > 1")
    args = ap.parse_args()
    if args.quick:
        args.rounds = args.rounds or 8
        args.max_seeds = min(args.max_seeds, 3)
    os.makedirs(args.out, exist_ok=True)
    if not args.quick and not (args.can_dir or args.uav_dir) and args.exp not in ("0", "report"):
        sys.exit("Give --can-dir and/or --uav-dir (or use --quick).")
    order = ["0", "tune", "1", "2", "3", "4", "5", "6", "7", "8", "9", "report"]
    exps = order if args.exp == "all" else args.exp.split(",")
    for e in exps:
        print(f"\n================ EXPERIMENT {e} ================")
        if e == "0":
            run_exp0(args)
        elif e == "tune":
            run_tune(args)
        elif e == "report":
            run_report(args)
        else:
            tpath = os.path.join(args.out, "tuned.json")
            tuned = json.load(open(tpath)) if os.path.exists(tpath) else {}
            if not tuned:
                print("  (no tuned.json yet -> default lr; run '--exp tune' first for the paper)")
            if e == "11":
                run_exp11(args, tuned)
            elif e in ("12", "14"):
                run_tuned(e, args, tuned)
            else:
                run_specs(e, build_specs(e, args, tuned), args)


if __name__ == "__main__":
    main()
