#!/usr/bin/env python3
"""Quick timing check on this GPU: 6 CAN + 6 UAV runs (T=60, 6 workers in parallel, same as the real runs).
Writes logs/timing_test.log and results/_timing/. These runs are not used in any table."""
import json
import os
import sys
import time
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "code"))
os.environ["PYTHONPATH"] = os.path.join(HERE, "code")   # spawned workers must find the engine too
import twpa_experiments as tw  # noqa: E402


def main():
    out = os.path.join(HERE, "results", "_timing")
    os.makedirs(os.path.join(out, "cache"), exist_ok=True)
    for f in os.listdir(os.path.join(HERE, "cache")):
        dst = os.path.join(out, "cache", f)
        if not os.path.exists(dst):
            import shutil
            shutil.copy(os.path.join(HERE, "cache", f), dst)
    args = SimpleNamespace(out=out, can_dir="F:/TWPA/CAN_Intrusion_Dataset.csv", uav_dir="F:/TWPA/UAVIDS-2025_0.csv",
                           label_col=None, extra_csv=None, extra_label_col=None, drop_cols=[], device="cuda",
                           workers=6, chunk=2048, rounds=None, max_seeds=10, accounting="parallel", quick=False,
                           dry_run=False, threads=2)
    tuned = json.load(open(os.path.join(HERE, "configs", "tuned_original_paper.json")))
    specs = tw.build_specs("2", args, tuned)
    res = {}
    for d in ("can", "uav"):
        sel = [s for s in specs if s["dataset"] == d][:6]
        t0 = time.time()
        tw.run_specs(f"timing_{d}", sel, args)
        res[d] = time.time() - t0
        print(f"[timing] {d}: 6 runs in parallel took {res[d]:.0f}s wall -> {res[d] / 6:.1f}s per run", flush=True)
    json.dump(res, open(os.path.join(out, "timing.json"), "w"))


if __name__ == "__main__":
    main()
