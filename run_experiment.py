#!/usr/bin/env python3
"""Run one revision experiment from its config file, log everything, and export per-seed CSVs.

    python run_experiment.py configs/01_dpqffl.json          # run (resumes if stopped)
    python run_experiment.py configs/01_dpqffl.json --export # only rebuild the CSVs

What it does
  1. results/<name>/ gets its own fresh runs.jsonl (no results are shared with older runs).
  2. tuned.json (original paper learning rates) and the dataset cache are copied in.
  3. code/twpa_experiments.py --exp <engine_exp> runs; stdout+stderr go to logs/<name>.log
     (open that file in VS Code to watch progress: every finished run prints a line with an ETA).
  4. results/<name>/per_seed.csv   one row per training run (every seed, every setting)
     results/<name>/summary.csv    mean, std, min, max over seeds per setting
"""
import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(HERE, "code", "twpa_experiments.py")


def export(cfg, out):
    import pandas as pd
    runs = {}
    with open(os.path.join(out, "runs.jsonl")) as f:
        for line in f:
            r = json.loads(line)
            runs[r["key"]] = r
    rows = []
    for sp in sorted(f for f in os.listdir(out) if f.startswith("specs_")):
        phase = "tuning (validation seeds)" if "tune" in sp else "main"
        for s in json.load(open(os.path.join(out, sp))):
            r = runs.get(s["key"], {})
            row = dict(phase=phase, dataset=s["dataset"], method=s["method"], variant=s["variant"],
                       setting=s["setting"], eps=s["eps"], seed=s["seed"], lr=s["cfg"]["lr"],
                       rounds=s["cfg"]["rounds"], status=r.get("status", "not run"))
            if r.get("status") == "ok":
                for split in ("test", "val"):
                    for m in ("worst_recall", "macro_f1", "acc", "macro_rec", "far", "roc_auc", "pr_auc"):
                        row[f"{split}_{m}"] = r[split][m]
                    for i, v in enumerate(r[split]["per_class_recall"]):
                        row[f"{split}_recall_class{i}"] = v
                row.update(sigma0=r.get("sigma0"), sigma_final=r.get("sigma_final"), eps_spent=r.get("eps_spent"),
                           target_class=r.get("target_class"), seconds=r.get("seconds"))
            elif r:
                row["note"] = r.get("reason") or r.get("error", "")[:200]
            row["key"] = s["key"]
            rows.append(row)
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(out, "per_seed.csv"), index=False)
    ok = df[(df.status == "ok") & (df.phase == "main")]
    if len(ok):
        g = ok.groupby(["dataset", "method", "variant", "setting", "eps", "lr"], dropna=False)
        summ = g.agg(n_seeds=("seed", "nunique"),
                     worst_recall_mean=("test_worst_recall", "mean"), worst_recall_std=("test_worst_recall", "std"),
                     worst_recall_min=("test_worst_recall", "min"), worst_recall_max=("test_worst_recall", "max"),
                     macro_f1_mean=("test_macro_f1", "mean"), macro_f1_std=("test_macro_f1", "std"),
                     macro_f1_min=("test_macro_f1", "min"), macro_f1_max=("test_macro_f1", "max"),
                     eps_spent_max=("eps_spent", "max")).reset_index()
        summ.to_csv(os.path.join(out, "summary.csv"), index=False)
    n_ok = (df.status == "ok").sum()
    print(f"[export] {out}: {len(df)} runs listed, {n_ok} ok, "
          f"{(df.status == 'error').sum()} errors, {(df.status == 'not run').sum()} not run")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--export", action="store_true", help="only rebuild per_seed.csv / summary.csv")
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    assert cfg["seeds"] == list(range(len(cfg["seeds"]))), "engine uses seeds 0..n-1"
    out = os.path.join(HERE, "results", "02_confirmatory_rerun", cfg["name"])
    if a.export:
        return export(cfg, out)
    os.makedirs(os.path.join(out, "cache"), exist_ok=True)
    shutil.copy(os.path.join(HERE, "configs", cfg["tuned_lr_file"]), os.path.join(out, "tuned.json"))
    shutil.copy(a.config, os.path.join(out, "config_used.json"))
    for f in os.listdir(os.path.join(HERE, "cache")):
        dst = os.path.join(out, "cache", f)
        if not os.path.exists(dst):
            shutil.copy(os.path.join(HERE, "cache", f), dst)
    cmd = [sys.executable, "-u", ENGINE, "--exp", cfg["engine_exp"], "--out", out,
           "--can-dir", cfg["can_csv"], "--uav-dir", cfg["uav_csv"], "--workers", str(cfg["workers"]),
           "--device", cfg["device"], "--threads", str(cfg["threads"]), "--max-seeds", str(len(cfg["seeds"]))]
    log = os.path.join(HERE, "logs", cfg["name"] + ".log")
    with open(log, "a", encoding="utf-8") as lf:
        lf.write(f"\n##### {datetime.datetime.now():%Y-%m-%d %H:%M:%S} start {cfg['name']}\n")
        lf.write(f"##### {cfg['description']}\n##### expected runs: {cfg['expected_runs']}\n")
        lf.write("##### command: " + " ".join(cmd) + "\n")
        lf.flush()
        rc = subprocess.call(cmd, stdout=lf, stderr=subprocess.STDOUT, cwd=HERE)
        lf.write(f"##### {datetime.datetime.now():%Y-%m-%d %H:%M:%S} engine exit code {rc}\n")
    for f in os.listdir(os.path.join(out, "cache")):     # share newly built dataset caches (e.g. uav_order)
        dst = os.path.join(HERE, "cache", f)
        if not os.path.exists(dst):
            shutil.copy(os.path.join(out, "cache", f), dst)
    export(cfg, out)
    sys.exit(rc)


if __name__ == "__main__":
    main()
