# Tail-Weighted Private Aggregation (TWPA) for Federated Intrusion Detection

Code, configurations, per-seed results, and run logs for the paper *"Tail-Weighted Private Aggregation for Federated Intrusion Detection: Privacy Accounting, Noise Analysis, and Limits in Rare-Attack Detection on CAN and UAV Networks"* (submitted to IEEE Access).

Federated learning lets vehicles and UAVs train intrusion detection systems without sharing raw traffic, and DP-SGD bounds what the shared updates reveal. Differential privacy, however, costs recall mostly on rare attack classes. TWPA is a loss-aware aggregation rule that reweights client updates toward the classes the global model detects worst, using per-class validation statistics that are themselves released with Gaussian noise.

**What is included**

- TWPA and eight baselines: FedAvg, DP-FedAvg, DP-FedAvg with adaptive clipping, DP-FedAvg with focal loss, DP-FedProx, DP-SCAFFOLD, DPSGD-Global-Adapt, and DP-qFFL.
- Record-level privacy accounting with a Renyi filter; training and validation records are charged separately, and adaptive noise decay never exceeds the budget.
- Two benchmarks: the CAN Intrusion Dataset (IEEE Dataport, doi:10.21227/sy7h-9057) and UAVIDS-2025, with Dirichlet, pathological, and feature-skew partitions, 10 to 100 clients, and client dropout.
- 3,322 main-study runs and 1,738 confirmatory-rerun runs; every run logs its spent budget, noise schedule, per-class recall, and wall time. `analyze.py` computes paired Wilcoxon tests with Holm correction and effect sizes.

**Key findings.** Under Dirichlet label skew, loss-aware reweighting did not improve worst-class recall over DP-FedAvg, and its strength parameter had no significant effect. It helped only under pathological skew on CAN, where rare classes sit on few clients (+10 to +16 points). Drift-correcting DP-SCAFFOLD gave the highest mean worst-class recall.

Datasets are not redistributed here; download them from their original sources. Dataset caches (`cache/*.npz`) are rebuilt by the code from the two CSV files.

## Layout

| Folder | Contents |
|---|---|
| (top level) | `run_experiment.py` (runs one config), `analyze.py` (tables + Wilcoxon/Holm tests), `run_all.ps1` (all rerun configs), `timing_test.py` |
| `code/` | `twpa_experiments.py`: experiment engine, final version used by the rerun; it contains every experiment of the paper |
| `code/history/` | Earlier engine versions: the main-study script and the two revision-2 drafts |
| `configs/` | One JSON config per rerun experiment, plus `tuned_original_paper.json` (main-study learning rates) |
| `results/01_main_study/` | `runs.jsonl` (every main-study run), `specs_*.json` (run grids), `tuned.json`, `exp0_privacy_budget.csv`, `report/` (REPORT.md and per-experiment raw/summary/significance CSVs, learning curves, weight logs) |
| `results/02_confirmatory_rerun/` | One folder per rerun experiment (`runs.jsonl`, `per_seed.csv`, `summary.csv`, tuned learning rates, config used), `_timing/`, and `report/` (REPORT.md + `*_tests.csv`) |
| `logs/` | Run logs of the rerun and the main study |
| `paper/` | Figure/table assets from 2026-11-25 (`TWPA_paper_revision_2026-11-25.zip`). |
| `docs/` | Original README of the rerun folder |
| `requirements.txt` | Package versions on the experiment workstation |

## Exact run counts

| Study | Completed training runs | Of which tuning | Not trained |
|---|---|---|---|
| Main study (`results/01_main_study/runs.jsonl`) | 3,322 | 144 | 46 configurations with no feasible privacy plan |
| Confirmatory rerun (`results/02_confirmatory_rerun/*/runs.jsonl`) | 1,738 | 248 | 0 (no failed run, no budget overrun) |
| **Total** | **5,060** | 392 | |

The rerun's `per_seed.csv` files have 1,758 rows because experiment 02 lists 20 configurations twice
(the log says "560 runs, 20 cached, 540 to run"); only 1,738 distinct runs were trained.

Main-study runs per engine experiment: tune 144, exp 1 (weight logging and naive s=2 plan) 12,
exp 2 (lambda x w_max, 5 seeds) 270, exp 3 (privacy budgets, all methods) 810, exp 4 (ablation) 180,
exp 5 (heterogeneity, scale, dropout) 1,750, exp 7 (static poisoning) 140, exp 8 (overhead) 12,
exp 9 (membership inference) 50.

Rerun experiments: 01 DP-qFFL q=0.1/0.5 (32 tuning + 120), 02 lambda x w_max with 10 seeds (540),
03 matched learning rate and noise (360), 04 adaptive poisoning (200), 05 UAV record-order split
(72 tuning + 90), 06 T = 200 rounds (144 tuning + 180).

## Hardware and software

NVIDIA RTX 2000 Ada Generation (16 GB), Intel Core i9-14900 (24 cores / 32 threads), 128 GB RAM,
Windows 11 Pro, Python 3.11.9, PyTorch 2.11.0 + CUDA 12.8, Opacus 1.6.0, NumPy 2.4.4,
scikit-learn 1.9.0, SciPy 1.17.1, pandas 3.0.3 (recorded 2026-12-06).

## Data

* CAN: `F:\TWPA\CAN_Intrusion_Dataset.csv` (HCRL CAN intrusion dataset, IEEE Dataport, doi:10.21227/sy7h-9057)
* UAV: `F:\TWPA\UAVIDS-2025_0.csv` (UAVIDS-2025, doi:10.1109/CNS66487.2025.11194990)

## Reproduce

```powershell
cd F:\TWPA\TWPA_paper_package
# one rerun experiment (edit the dataset paths in the config if the CSVs move)
& "C:\Program Files\Python311\python.exe" run_experiment.py configs\03_matched_lr_noise.json
# rebuild the rerun report (tables + paired Wilcoxon, Holm, Cohen's d_z)
& "C:\Program Files\Python311\python.exe" analyze.py
```

The runner scripts were adapted to this layout: new runs go to `results/02_confirmatory_rerun/<name>`,
and `analyze.py` reads the main-study table from `results/01_main_study/report/exp3_raw.csv`.
Configs still point to the CSVs in `F:\TWPA\`.
