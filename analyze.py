#!/usr/bin/env python3
"""Tables + significance for the revision experiments.  Writes report/REPORT.md and report/*.csv.

Test: paired two-sided Wilcoxon signed-rank over seeds 0-9 (same seed = same data partition), Holm
correction inside each experiment, effect size Cohen's d_z = mean(diff)/sd(diff).  Primary metric:
test worst-class recall; secondary: test macro-F1.  Every seed is used (no seed dropped).
Experiment 01 is compared with TWPA / DP-FedAvg from the paper's main table (runs_full/report/exp3_raw.csv,
same seeds, same T=60 setting).
"""
import json
import os

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results", "02_confirmatory_rerun")
OUT = os.path.join(HERE, "results", "02_confirmatory_rerun", "report")
os.makedirs(OUT, exist_ok=True)
METRICS = [("test_worst_recall", "worst-class recall"), ("test_macro_f1", "macro-F1")]


def load(name):
    d = pd.read_csv(os.path.join(RES, name, "per_seed.csv"))
    return d[(d.phase == "main") & (d.status == "ok")].copy()


def ms(x):
    return f"{np.mean(x):.3f} ± {np.std(x, ddof=1):.3f}"


def holm(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    adj = np.empty_like(p)
    run = 0.0
    for i, j in enumerate(o):
        run = max(run, (len(p) - i) * p[j])
        adj[j] = min(1.0, run)
    return adj


def compare(a, b, metric):
    """a, b: DataFrames with seed + metric. Returns (n, mean diff a-b, p, dz)."""
    m = a[["seed", metric]].merge(b[["seed", metric]], on="seed", suffixes=("_a", "_b"))
    d = (m[f"{metric}_a"] - m[f"{metric}_b"]).values
    if len(d) == 0:
        return 0, np.nan, np.nan, np.nan
    if np.allclose(d, 0):
        p = 1.0
    else:
        p = wilcoxon(d, zero_method="wilcox", alternative="two-sided").pvalue
    sd = d.std(ddof=1)
    return len(d), d.mean(), p, (d.mean() / sd if sd > 0 else np.nan)


def run_tests(rows):
    """rows: list of dict(family..., a=df, b=df, label_a, label_b). Holm over all rows x metrics."""
    out = []
    for r in rows:
        for met, mname in METRICS:
            n, md, p, dz = compare(r["a"], r["b"], met)
            out.append({**{k: v for k, v in r.items() if k not in ("a", "b")}, "metric": mname, "n_seeds": n,
                        "mean_A": r["a"][met].mean(), "mean_B": r["b"][met].mean(),
                        "diff_A_minus_B": md, "p": p, "d_z": dz})
    df = pd.DataFrame(out)
    df["p_holm"] = holm(df.p.fillna(1).values)
    df["significant_0.05"] = df.p_holm < 0.05
    return df


def fmt_tests(df):
    t = df.copy()
    for c in ("mean_A", "mean_B", "diff_A_minus_B", "d_z"):
        t[c] = t[c].map(lambda v: f"{v:+.3f}" if c in ("diff_A_minus_B", "d_z") else f"{v:.3f}")
    t["p"] = t.p.map(lambda v: f"{v:.4f}")
    t["p_holm"] = t.p_holm.map(lambda v: f"{v:.4f}")
    t["significant_0.05"] = t["significant_0.05"].map(lambda v: "yes" if v else "no")
    return t.to_markdown(index=False)


def table(d, idx, cols):
    g = d.groupby(idx + cols)
    s = g.test_worst_recall.apply(lambda x: ms(x)).unstack(cols) if cols else g.test_worst_recall.apply(ms)
    return s


md = ["# TWPA revision experiments: results\n",
      "All numbers: mean ± std over seeds 0-9 on the **test** split. Hyper-parameters chosen on validation only. ",
      "Tests: paired two-sided Wilcoxon signed-rank over the 10 seeds, Holm-corrected within each experiment, ",
      "Cohen's d_z. With 10 seeds the smallest possible Wilcoxon p is 0.002, so after Holm over many comparisons ",
      "only very consistent differences can be significant.\n"]

# ---------------------------------------------------------------- 01 DP-qFFL
d1 = load("01_dpqffl")
p3 = pd.read_csv(os.path.join(HERE, "results", "01_main_study", "report", "exp3_raw.csv"))
p3 = p3[p3.status == "ok"].rename(columns={"worst_recall": "test_worst_recall", "macro_f1": "test_macro_f1"})
norm = lambda e: str(e) if str(e) == "inf" else str(int(float(e)))
p3["eps"] = p3.eps.map(norm)
d1["eps"] = d1.eps.map(norm)
tq = json.load(open(os.path.join(RES, "01_dpqffl", "tuned_qffl.json")))
md.append("\n## 01 DP-qFFL with q = 0.1 and 0.5\n")
md.append(f"Learning rate tuned per (dataset, q) on validation, 4 lr x 2 validation seeds: `{tq['selected_lr']}`.\n")
ref = p3[p3.variant.isin(["twpa", "dpfedavg", "dpqffl"]) & p3.eps.isin(["2", "4", "8"])].copy()
ref["variant"] = ref.variant.map({"twpa": "TWPA (paper Exp 3)", "dpfedavg": "DP-FedAvg (paper Exp 3)",
                                  "dpqffl": "DP-qFFL q=1 (paper Exp 3)"})
allv = pd.concat([d1[["dataset", "variant", "eps", "seed", "test_worst_recall", "test_macro_f1"]],
                  ref[["dataset", "variant", "eps", "seed", "test_worst_recall", "test_macro_f1"]]])
for met, mname in METRICS:
    t = allv.groupby(["dataset", "variant", "eps"])[met].apply(ms).unstack("eps")
    md.append(f"\n**{mname}**\n\n" + t.to_markdown() + "\n")
rows = []
for ds in ("can", "uav"):
    for e in ("2", "4", "8"):
        tw = p3[(p3.dataset == ds) & (p3.variant == "twpa") & (p3.eps == e)]
        for q in ("0.1", "0.5"):
            qq = d1[(d1.dataset == ds) & (d1.variant == f"dpqffl_q={q}") & (d1.eps == e)]
            rows.append(dict(dataset=ds, eps=e, A="TWPA", B=f"DP-qFFL q={q}", a=tw, b=qq))
t1 = run_tests(rows)
t1.to_csv(os.path.join(OUT, "01_dpqffl_tests.csv"), index=False)
md.append("\n**TWPA vs DP-qFFL (paired by seed)**\n\n" + fmt_tests(t1) + "\n")

# ---------------------------------------------------------------- 02 Table 9
d2 = load("02_table9_lambda_wmax_10seeds")
md.append("\n## 02 Table 9: lambda x w_max (10 seeds), eps = 4\n")
lam = d2[d2.variant.str.startswith("lam")]
for met, mname in METRICS:
    for ds in ("can", "uav"):
        t = lam[lam.dataset == ds].groupby(["variant", "setting"])[met].apply(ms).unstack("setting")
        md.append(f"\n**{ds.upper()}, {mname}** (rows lambda, columns w_max factor; w_max = factor/K)\n\n"
                  + t.to_markdown() + "\n")
tau = d2[d2.setting == "tau_sweep"]
md.append("\n**tau sweep (w_max = 5/K), worst-class recall**\n\n"
          + tau.groupby(["dataset", "variant"]).test_worst_recall.apply(ms).unstack("variant").to_markdown() + "\n")
rows = []
for ds in ("can", "uav"):
    for wf in sorted(lam.setting.unique()):
        base = lam[(lam.dataset == ds) & (lam.setting == wf) & (lam.variant == "lam=0.0")]
        for l in ("lam=0.25", "lam=0.5", "lam=0.75", "lam=1.0"):
            rows.append(dict(dataset=ds, w_max=wf, A=l, B="lam=0.0",
                             a=lam[(lam.dataset == ds) & (lam.setting == wf) & (lam.variant == l)], b=base))
t2 = run_tests(rows)
t2.to_csv(os.path.join(OUT, "02_table9_tests.csv"), index=False)
sig2 = t2[t2["significant_0.05"]]
md.append(f"\n**Does lambda > 0 change anything vs lambda = 0?** {len(t2)} tests, "
          f"{len(sig2)} significant after Holm.\n\n" + (fmt_tests(sig2) if len(sig2) else "") + "\n")

# ---------------------------------------------------------------- 03 matched lr / noise
d3 = load("03_matched_lr_noise")
md.append("\n## 03 TWPA vs DP-FedAvg at the same learning rate and the same noise\n")
md.append("Variants: `dpfedavg` static sigma; `dpfedavg_sigma_twpa` DP-FedAvg with TWPA's noise plan "
          "(same sigma_0); `twpa_fixed_noise` TWPA without adaptive noise (same sigma as DP-FedAvg); `twpa` full.\n")
for met, mname in METRICS:
    t = d3.groupby(["dataset", "setting", "variant"])[met].apply(ms).unstack("variant")
    md.append(f"\n**{mname}**\n\n" + t.to_markdown() + "\n")
rows = []
for (ds, st), g in d3.groupby(["dataset", "setting"]):
    v = {k: g[g.variant == k] for k in g.variant.unique()}
    rows.append(dict(dataset=ds, setting=st, A="twpa", B="dpfedavg", a=v["twpa"], b=v["dpfedavg"]))
    rows.append(dict(dataset=ds, setting=st, A="twpa", B="dpfedavg_sigma_twpa", a=v["twpa"], b=v["dpfedavg_sigma_twpa"]))
    rows.append(dict(dataset=ds, setting=st, A="twpa_fixed_noise", B="dpfedavg", a=v["twpa_fixed_noise"], b=v["dpfedavg"]))
t3 = run_tests(rows)
t3.to_csv(os.path.join(OUT, "03_matched_tests.csv"), index=False)
md.append("\n**Paired tests**\n\n" + fmt_tests(t3) + "\n")

# ---------------------------------------------------------------- 04 adaptive poisoning
d4 = load("04_adaptive_poisoning")
md.append("\n## 04 Statistics poisoning: adaptive vs static attacker (eps = 4, w_max = 3/K)\n")
for met, mname in METRICS:
    t = d4.groupby(["dataset", "setting", "variant"])[met].apply(ms).unstack("variant")
    md.append(f"\n**{mname}**\n\n" + t.to_markdown() + "\n")
rows = []
for (ds, st), g in d4.groupby(["dataset", "setting"]):
    v = {k: g[g.variant == k] for k in g.variant.unique()}
    for rob in ("False", "True"):
        rows.append(dict(dataset=ds, mal=st, A=f"adaptive robust={rob}", B=f"static robust={rob}",
                         a=v[f"twpa_adaptive|robust={rob}"], b=v[f"twpa|wmax=3.0|robust={rob}"]))
        rows.append(dict(dataset=ds, mal=st, A=f"adaptive robust={rob}", B="dpfedavg",
                         a=v[f"twpa_adaptive|robust={rob}"], b=v["dpfedavg"]))
    rows.append(dict(dataset=ds, mal=st, A="adaptive robust=True", B="adaptive robust=False",
                     a=v["twpa_adaptive|robust=True"], b=v["twpa_adaptive|robust=False"]))
t4 = run_tests(rows)
t4.to_csv(os.path.join(OUT, "04_poisoning_tests.csv"), index=False)
md.append("\n**Paired tests**\n\n" + fmt_tests(t4) + "\n")


# ---------------------------------------------------------------- 05 / 06 full method comparison
def method_block(name, title, tuned_file):
    d = load(name)
    tl = json.load(open(os.path.join(RES, name, tuned_file)))
    md.append(f"\n## {title}\n")
    md.append(f"Learning rate re-tuned per method on validation (4 lr x 2 validation seeds): `{tl['selected_lr']}`.\n")
    t = d.groupby(["dataset", "method"]).agg(
        worst_recall=("test_worst_recall", ms), macro_f1=("test_macro_f1", ms), eps_spent_max=("eps_spent", "max"))
    md.append("\n" + t.to_markdown() + "\n")
    rows = []
    for ds in d.dataset.unique():
        tw = d[(d.dataset == ds) & (d.method == "twpa")]
        for m in sorted(d.method.unique()):
            if m in ("twpa", "fedavg"):
                continue
            rows.append(dict(dataset=ds, A="twpa", B=m, a=tw, b=d[(d.dataset == ds) & (d.method == m)]))
    t = run_tests(rows)
    t.to_csv(os.path.join(OUT, f"{name}_tests.csv"), index=False)
    md.append("\n**TWPA vs each DP baseline (paired by seed)**\n\n" + fmt_tests(t) + "\n")
    return t


# ---------------------------------------------------------------- reproducibility check
d3e = d3[d3.setting.str.startswith("eps=4")]
md.append("\n## Reproducibility check\n")
md.append("The paper's main-table runs (Exp 3, eps = 4, tuned lr) are re-created inside experiment 03 with the same "
          "seeds. Mean test worst-class recall, paper vs this rerun:\n")
rr = []
for ds in ("can", "uav"):
    for m in ("twpa", "dpfedavg"):
        lr = json.load(open(os.path.join(RES, "03_matched_lr_noise", "tuned.json")))[ds][m]["lr"]
        a = p3[(p3.dataset == ds) & (p3.variant == m) & (p3.eps == "4")].test_worst_recall.mean()
        b = d3e[(d3e.dataset == ds) & (d3e.variant == m) & (d3e.lr == lr)].test_worst_recall.mean()
        rr.append(dict(dataset=ds, method=m, lr=lr, paper=round(a, 4), rerun=round(b, 4)))
md.append(pd.DataFrame(rr).to_markdown(index=False) + "\n")

t5 = method_block("05_uav_file_order_split", "05 UAV with record-order (file order) split, eps = 4", "tuned_exp14.json")
t6 = method_block("06_T200_rounds", "06 T = 200 rounds, eps = 4", "tuned_exp12.json")

open(os.path.join(OUT, "REPORT.md"), "w", encoding="utf-8").write("\n".join(md))
print("wrote", os.path.join(OUT, "REPORT.md"))
