#!/usr/bin/env python3
"""Revision-2 analysis for the IEEE Access submission (reads runs_full/runs.jsonl + specs_*.json).

Writes runs_full/report_rev2/*.csv and REV2.md:
  robust_<exp>.csv     mean, std, median, IQR (Q1, Q3), #seeds with worst-class recall == 0 and < 1 %,
                       per (dataset, setting, variant)
  matched.csv          Exp 10: TWPA vs DP-FedAvg at matched lr / noise, paired Wilcoxon + Holm
  k50_uav.csv          Exp 5: UAV K=50 (alpha 0.1, dropout 0.3) TWPA vs every baseline, paired tests
  lambda10.csv         Exp 2 with 10 seeds (Table 9) + seeds 0-4 vs 0-9 check against Exp 4
"""
import glob
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon, binomtest, ttest_rel

OUT = sys.argv[1] if len(sys.argv) > 1 else "runs_full"
REP = os.path.join(OUT, "report_rev2")
os.makedirs(REP, exist_ok=True)


def load():
    done = {}
    for line in open(os.path.join(OUT, "runs.jsonl")):
        try:
            r = json.loads(line)
        except Exception:
            continue
        if r.get("status") in ("ok", "infeasible"):
            done[r["key"]] = r
    frames = {}
    for p in glob.glob(os.path.join(OUT, "specs_*.json")):
        exp = os.path.basename(p)[6:-5]
        rows = []
        for s in json.load(open(p)):
            r = done.get(s["key"])
            if r is None or r["status"] != "ok":
                continue
            t = r["test"]
            row = dict(dataset=s["dataset"], setting=s["setting"], variant=s["variant"], seed=s["seed"],
                       eps=s["eps"], lr=s["cfg"]["lr"], worst_recall=t["worst_recall"], macro_f1=t["macro_f1"],
                       far=t["far"], sigma0=r["sigma0"], sigma_final=r["sigma_final"], eps_spent=r["eps_spent"])
            for c, v in enumerate(t["per_class_recall"]):
                row[f"rec_c{c}"] = v
            rows.append(row)
        if rows:
            frames[exp] = pd.DataFrame(rows)
    return frames


def robust(df, keys):
    def f(g):
        w = g.worst_recall.values * 100
        return pd.Series(dict(n=len(w), mean=w.mean(), std=w.std(ddof=1) if len(w) > 1 else 0.0,
                              median=np.median(w), q1=np.percentile(w, 25), q3=np.percentile(w, 75),
                              iqr=np.percentile(w, 75) - np.percentile(w, 25),
                              zero_wcr=int((w == 0).sum()), below1_wcr=int((w < 1).sum()),
                              f1_mean=g.macro_f1.mean() * 100, f1_median=g.macro_f1.median() * 100,
                              far_mean=g.far.mean() * 100,
                              sigma0=g.sigma0.mean(), sigma_final=g.sigma_final.mean(),
                              seeds=" ".join(str(s) for s in sorted(g.seed))))
    return df.groupby(keys).apply(f).reset_index()


def holm(p):
    p = np.asarray(p, float)
    order = np.argsort(p)
    adj = np.empty_like(p)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(p) - rank) * p[i]))
        adj[i] = run
    return adj


def paired(a, b):
    """a, b: Series indexed by seed (worst recall in [0,1]). Returns dict of paired statistics (pp)."""
    common = a.index.intersection(b.index)
    d = (a.loc[common] - b.loc[common]).values.astype(float) * 100
    res = dict(n=len(d), mean_diff=d.mean(), median_diff=np.median(d), wins=int((d > 0).sum()),
               losses=int((d < 0).sum()), ties=int((d == 0).sum()))
    if np.allclose(d, 0):
        res.update(p_wilcoxon=1.0, p_sign=1.0, p_ttest=1.0, dz=0.0)
        return res
    try:
        res["p_wilcoxon"] = float(wilcoxon(d).pvalue)          # exact for n<=50 without ties/zeros
    except ValueError:
        res["p_wilcoxon"] = float("nan")
    nz = res["wins"] + res["losses"]
    res["p_sign"] = float(binomtest(res["wins"], nz, 0.5).pvalue) if nz else 1.0
    res["p_ttest"] = float(ttest_rel(a.loc[common], b.loc[common]).pvalue)
    res["dz"] = float(d.mean() / d.std(ddof=1)) if d.std(ddof=1) > 0 else 0.0
    rng = np.random.default_rng(0)
    boots = [rng.choice(d, len(d)).mean() for _ in range(10000)]
    res["ci95_lo"], res["ci95_hi"] = np.percentile(boots, [2.5, 97.5])
    return res


def main():
    F = load()
    md = ["# Revision-2 analysis\n"]
    for exp, df in sorted(F.items()):
        if exp in ("tune", "11tune", "1", "8"):
            continue
        r = robust(df, ["dataset", "setting", "variant"])
        r.to_csv(os.path.join(REP, f"robust_exp{exp}.csv"), index=False)
        if exp in ("10", "11", "2"):
            df.pivot_table(index=["dataset", "setting", "variant"], columns="seed", values="worst_recall") \
                .mul(100).round(2).to_csv(os.path.join(REP, f"per_seed_wcr_exp{exp}.csv"))

    # ---- Exp 10: matched lr / noise ----
    if "10" in F:
        df = F["10"]
        r = robust(df, ["dataset", "setting", "variant"])
        md.append("\n## Exp 10: TWPA vs DP-FedAvg at matched learning rate and noise (10 seeds)\n")
        md.append(r[["dataset", "setting", "variant", "n", "mean", "std", "median", "q1", "q3", "zero_wcr",
                     "below1_wcr", "f1_mean", "far_mean", "sigma0", "sigma_final"]].round(2).to_markdown(index=False))
        rows = []
        pairs = [("twpa_fixed_noise", "dpfedavg", "same lr, same sigma every round"),
                 ("twpa", "dpfedavg_sigma_twpa", "same lr, same sigma_0 (TWPA then decays)"),
                 ("twpa", "dpfedavg", "same lr, each its own noise plan")]
        for (d, st), g in df.groupby(["dataset", "setting"]):
            for a, b, what in pairs:
                A = g[g.variant == a].set_index("seed").worst_recall
                B = g[g.variant == b].set_index("seed").worst_recall
                if len(A) and len(B):
                    rows.append(dict(dataset=d, setting=st, twpa_variant=a, baseline=b, comparison=what, **paired(A, B)))
        m = pd.DataFrame(rows)
        if len(m):
            m["p_holm"] = np.nan
            for _, idx in m.groupby(["dataset", "setting"]).groups.items():
                m.loc[idx, "p_holm"] = holm(m.loc[idx, "p_wilcoxon"].fillna(1.0))
            m.to_csv(os.path.join(REP, "matched.csv"), index=False)
            md.append("\n\nPaired tests on worst-class recall (TWPA minus baseline, pp; Holm within dataset x setting):\n\n")
            md.append(m[["dataset", "setting", "twpa_variant", "baseline", "n", "mean_diff", "median_diff", "wins",
                         "losses", "p_wilcoxon", "p_holm", "dz"]].round(4).to_markdown(index=False))

    # ---- Exp 11: DP-qFFL q sweep ----
    if "11" in F:
        r = robust(F["11"], ["dataset", "setting", "variant"])
        md.append("\n\n## Exp 11: DP-qFFL with q in {0.1, 0.5} (10 seeds)\n")
        md.append(r[["dataset", "setting", "variant", "n", "mean", "std", "median", "q1", "q3", "zero_wcr",
                     "f1_mean", "far_mean"]].round(2).to_markdown(index=False))
        lrs = F["11"].groupby(["dataset", "variant"]).lr.first()
        md.append("\n\nSelected lr: " + "; ".join(f"{d} {v}: {lr}" for (d, v), lr in lrs.items()))

    # ---- Table 2 robust statistics (Exp 3, eps=4) ----
    if "3" in F:
        r = robust(F["3"][F["3"].eps.astype(str) == "4"], ["dataset", "variant"])
        md.append("\n\n## Table 2 (Exp 3, eps=4, K=10, alpha 0.1): robust statistics of worst-class recall\n")
        md.append(r[["dataset", "variant", "n", "mean", "std", "median", "q1", "q3", "iqr", "zero_wcr",
                     "below1_wcr"]].round(2).to_markdown(index=False))

    # ---- Exp 2 with 10 seeds (Table 9) ----
    if "2" in F:
        df = F["2"]
        lam = df[df.setting.str.startswith("wmax")]
        piv = lam.groupby(["dataset", "variant", "setting"]).worst_recall.agg(["mean", "count"]).reset_index()
        piv.to_csv(os.path.join(REP, "lambda10.csv"), index=False)
        tab = lam.groupby(["dataset", "variant", "setting"]).worst_recall.mean().mul(100).unstack("setting").round(1)
        cnt = lam.groupby(["dataset", "variant"]).seed.nunique()
        md.append("\n\n## Table 9 (Exp 2) worst-class recall, % (seeds per row in last column)\n")
        tab["seeds"] = cnt
        md.append(tab.to_markdown())
        rr = robust(lam[lam.setting == "wmax=3.0"], ["dataset", "variant"])
        md.append("\n\nw_max = 3/K column, robust statistics:\n\n")
        md.append(rr[["dataset", "variant", "n", "mean", "median", "q1", "q3", "zero_wcr"]].round(2).to_markdown(index=False))
        if "4" in F:
            a4 = F["4"][F["4"].setting == "ablation"]
            chk = []
            for d in ["can", "uav"]:
                for v4, v2 in [("no_tail_weighting", "lam=0.0"), ("full", "lam=0.5")]:
                    x = a4[(a4.dataset == d) & (a4.variant == v4)].set_index("seed").worst_recall
                    y = lam[(lam.dataset == d) & (lam.variant == v2) & (lam.setting == "wmax=3.0")].set_index("seed").worst_recall
                    c = x.index.intersection(y.index)
                    chk.append(dict(dataset=d, exp4=v4, exp2=v2, seeds=len(c),
                                    identical=bool(np.allclose(x.loc[c], y.loc[c])),
                                    exp4_mean_0_9=x.mean() * 100, exp4_mean_0_4=x.loc[x.index < 5].mean() * 100,
                                    exp2_mean=y.mean() * 100))
            md.append("\n\nExp 4 (Table 8) vs Exp 2 (Table 9), same configuration:\n\n")
            md.append(pd.DataFrame(chk).round(2).to_markdown(index=False))

    # ---- Exp 5: UAV K=50 significance ----
    if "5" in F:
        df = F["5"]
        rows = []
        for st in ["K=50|dirichlet0.1", "K=50|dropout=0.3"]:
            g = df[(df.dataset == "uav") & (df.setting == st)]
            T = g[g.variant == "twpa"].set_index("seed").worst_recall
            for b in ["dpfedavg", "dpfedprox", "dpscaffold", "dpglobaladapt"]:
                B = g[g.variant == b].set_index("seed").worst_recall
                rows.append(dict(setting=st, baseline=b, twpa_mean=T.mean() * 100, base_mean=B.mean() * 100,
                                 twpa_median=T.median() * 100, base_median=B.median() * 100, **paired(T, B)))
        k = pd.DataFrame(rows)
        k["p_holm"] = np.nan
        for _, idx in k.groupby("setting").groups.items():
            k.loc[idx, "p_holm"] = holm(k.loc[idx, "p_wilcoxon"])
        k.to_csv(os.path.join(REP, "k50_uav.csv"), index=False)
        md.append("\n\n## UAV K=50 settings where TWPA has the best mean (Exp 5, 10 seeds, paired by seed)\n")
        md.append(k[["setting", "baseline", "twpa_mean", "base_mean", "twpa_median", "base_median", "mean_diff",
                     "ci95_lo", "ci95_hi", "wins", "losses", "p_wilcoxon", "p_holm", "p_sign", "p_ttest", "dz"]]
                  .round(4).to_markdown(index=False))
        r5 = robust(df, ["dataset", "setting", "variant"])
        md.append("\n\nExp 5 robust statistics, UAV K=50:\n\n")
        md.append(r5[(r5.dataset == "uav") & r5.setting.str.startswith("K=50")][
            ["setting", "variant", "n", "mean", "median", "q1", "q3", "zero_wcr", "seeds"]].round(2).to_markdown(index=False))
        per = df[(df.dataset == "uav") & df.setting.isin(["K=50|dirichlet0.1", "K=50|dropout=0.3"])]
        per.pivot_table(index=["setting", "seed"], columns="variant", values="worst_recall").mul(100).round(2) \
            .to_csv(os.path.join(REP, "k50_uav_per_seed.csv"))

    with open(os.path.join(REP, "REV2.md"), "w") as f:
        f.write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
