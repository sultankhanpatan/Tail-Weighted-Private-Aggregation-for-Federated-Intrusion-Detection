# TWPA revision experiments (clean rerun, started 2026-12-05)

Everything for the reviewer-response experiments lives in this folder. Nothing here reads or
writes `F:\TWPA\runs_full` (the original paper results).

## Folder layout

| Path | What it is |
|---|---|
| `code\twpa_experiments.py` | The experiment engine: the original paper script plus the revision additions (Exp 10 to 14, record-order UAV split, adaptive attacker, noise-matched DP-FedAvg). |
| `configs\0X_<name>.json` | One config per experiment: engine experiment id, seeds 0 to 9, workers, dataset paths, and a plain-language description. |
| `configs\tuned_original_paper.json` | Learning rates from the original paper tuning (validation set, 4 lr x 2 validation seeds per method). Copied unchanged from `runs_full\tuned.json`. |
| `run_experiment.py` | Runs one config, logs to `logs\<name>.log`, writes the CSVs. |
| `run_all.ps1` | Runs all configs in order and keeps the PC awake. Overall log: `logs\run_all.log`. |
| `timing_test.py` | 6 CAN + 6 UAV runs used only to measure speed on this GPU (`results\_timing`). |
| `results\<name>\runs.jsonl` | Raw record of every finished training run (one JSON line each). |
| `results\<name>\per_seed.csv` | One row per run: dataset, method, variant, setting, eps, seed, lr, test and validation worst-class recall, macro-F1, per-class recall, sigma, eps spent, run time. Tuning runs are marked `phase = tuning`. |
| `results\<name>\summary.csv` | Mean, std, min and max over the 10 seeds for every setting (main runs only). |
| `cache\` | Preprocessed datasets (built from the two CSVs; rebuilt automatically if deleted). |

## The experiments (run in this order)

| Config | Engine exp | Runs | What it answers |
|---|---|---|---|
| `01_dpqffl` | 11 | 32 tuning + 120 | DP-qFFL with q = 0.1 and 0.5, eps 2/4/8 |
| `02_table9_lambda_wmax_10seeds` | 2 | 560 | Table 9 (lambda x w_max, tau sweep) with 10 seeds instead of 5 |
| `03_matched_lr_noise` | 10 | 360 | TWPA vs DP-FedAvg at the same lr and the same noise |
| `04_adaptive_poisoning` | 13 | 200 | Adaptive statistics-poisoning attacker vs the static one |
| `05_uav_file_order_split` | 14 | 72 tuning + 90 | UAV with a record-order (file order) train/val/test split |
| `06_T200_rounds` | 12 | 144 tuning + 180 | Main comparison with T = 200 rounds |

Each config's `description` field explains the grid in detail.

## Fairness rules used

* Seeds 0 to 9 for every main run; all seeds are reported in `per_seed.csv` (no seed dropped).
* Hyper-parameters are chosen on the validation split only, never on test. Selection score:
  validation worst-class recall, ties broken by validation macro-F1.
* Every method gets the same tuning budget: 4 learning rates {0.02, 0.05, 0.1, 0.2} x 2 validation
  seeds {100, 101}. Experiments 01, 05 and 06 re-tune with that budget because their setting
  changes (new q, new split, new T). Experiments 02, 03 and 04 use the original paper tuning.
* DP noise is calibrated so that eps is never exceeded; `eps_spent` is in every row.

## Results report

`analyze.py` builds `report\REPORT.md` (all tables, mean ± std over 10 seeds, paired Wilcoxon tests with
Holm correction and Cohen's d_z) and one `report\*_tests.csv` per experiment:

```powershell
& "C:\Program Files\Python311\python.exe" F:\TWPA\revision_runs\analyze.py
```

## How to run

Run everything (from PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -File F:\TWPA\revision_runs\run_all.ps1
```

Run one experiment:

```powershell
& "C:\Program Files\Python311\python.exe" F:\TWPA\revision_runs\run_experiment.py F:\TWPA\revision_runs\configs\03_matched_lr_noise.json
```

Rebuild only the CSVs from finished runs:

```powershell
& "C:\Program Files\Python311\python.exe" F:\TWPA\revision_runs\run_experiment.py F:\TWPA\revision_runs\configs\03_matched_lr_noise.json --export
```

If a run is stopped (power cut, reboot), start the same command again: finished runs are skipped.
To redo an experiment from zero, delete its `results\<name>` folder first.

## Watching progress

Open `logs\run_all.log` and `logs\<name>.log` in VS Code. Every finished training run adds a line like

```
[58/120 ETA 0.7h] can dpqffl_q=0.5 eps=4 eps=4 seed=9: ok worst=0.6599 f1=0.8537 (212s)
```

meaning run 58 of 120 in the current phase, estimated 0.7 hours left in that phase.
