# TWPA experiment report


## Experiment 1

Infeasible privacy plans (not trained):

dataset  setting        variant   
can      paper_setting  twpa_paper    3
uav      paper_setting  twpa_paper    3

| dataset   | setting   | variant   | worst_recall   | macro_f1      | far           | attack_success   | rounds_run   |   n |
|:----------|:----------|:----------|:---------------|:--------------|:--------------|:-----------------|:-------------|----:|
| can       | default   | twpa      | 10.84 ± 4.23   | 44.97 ± 18.68 | 78.22 ± 16.71 | nan ± 0.00       | 60 ± 0       |   3 |
| uav       | default   | twpa      | 22.40 ± 29.83  | 58.24 ± 12.60 | 24.29 ± 21.73 | nan ± 0.00       | 60 ± 0       |   3 |



## Experiment 2

| dataset   | setting   | variant   | worst_recall   | macro_f1      | far           | attack_success   | rounds_run   |   n |
|:----------|:----------|:----------|:---------------|:--------------|:--------------|:-----------------|:-------------|----:|
| can       | tau_sweep | tau=0.1   | 7.95 ± 12.14   | 50.85 ± 23.81 | 68.02 ± 38.66 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | tau_sweep | tau=0.5   | 8.77 ± 4.59    | 54.26 ± 18.43 | 65.31 ± 38.57 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | tau_sweep | tau=1.0   | 10.63 ± 4.73   | 55.23 ± 17.79 | 62.72 ± 38.00 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=10.0 | lam=0.0   | 11.72 ± 4.63   | 55.69 ± 17.75 | 59.29 ± 36.75 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=10.0 | lam=0.25  | 10.58 ± 4.69   | 55.07 ± 17.98 | 62.67 ± 38.03 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=10.0 | lam=0.5   | 8.77 ± 4.59    | 54.26 ± 18.43 | 65.31 ± 38.57 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=10.0 | lam=0.75  | 7.30 ± 5.03    | 53.03 ± 19.84 | 68.08 ± 39.06 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=10.0 | lam=1.0   | 6.04 ± 5.28    | 52.58 ± 20.61 | 70.57 ± 39.78 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=2.0  | lam=0.0   | 11.73 ± 4.63   | 55.70 ± 17.75 | 59.29 ± 36.75 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=2.0  | lam=0.25  | 10.58 ± 4.69   | 55.07 ± 17.98 | 62.67 ± 38.03 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=2.0  | lam=0.5   | 8.77 ± 4.59    | 54.26 ± 18.43 | 65.30 ± 38.57 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=2.0  | lam=0.75  | 7.40 ± 5.10    | 53.13 ± 19.80 | 67.98 ± 38.99 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=2.0  | lam=1.0   | 6.37 ± 5.51    | 53.09 ± 20.34 | 70.25 ± 39.57 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=3.0  | lam=0.0   | 11.72 ± 4.62   | 55.69 ± 17.75 | 59.29 ± 36.76 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=3.0  | lam=0.25  | 10.59 ± 4.70   | 55.08 ± 17.98 | 62.66 ± 38.03 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=3.0  | lam=0.5   | 8.77 ± 4.59    | 54.26 ± 18.43 | 65.31 ± 38.57 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=3.0  | lam=0.75  | 7.30 ± 5.04    | 53.03 ± 19.84 | 68.08 ± 39.06 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=3.0  | lam=1.0   | 6.04 ± 5.27    | 52.57 ± 20.61 | 70.58 ± 39.78 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=5.0  | lam=0.0   | 11.72 ± 4.63   | 55.69 ± 17.75 | 59.29 ± 36.75 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=5.0  | lam=0.25  | 10.58 ± 4.69   | 55.07 ± 17.98 | 62.67 ± 38.03 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=5.0  | lam=0.5   | 8.77 ± 4.59    | 54.26 ± 18.43 | 65.31 ± 38.57 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=5.0  | lam=0.75  | 7.30 ± 5.03    | 53.03 ± 19.84 | 68.09 ± 39.06 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=5.0  | lam=1.0   | 6.04 ± 5.27    | 52.57 ± 20.61 | 70.58 ± 39.78 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=None | lam=0.0   | 11.72 ± 4.63   | 55.69 ± 17.76 | 59.29 ± 36.75 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=None | lam=0.25  | 10.59 ± 4.70   | 55.07 ± 17.98 | 62.66 ± 38.03 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=None | lam=0.5   | 8.77 ± 4.59    | 54.26 ± 18.43 | 65.31 ± 38.57 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=None | lam=0.75  | 7.30 ± 5.04    | 53.03 ± 19.84 | 68.08 ± 39.06 | nan ± 0.00       | 60 ± 0       |   5 |
| can       | wmax=None | lam=1.0   | 6.04 ± 5.28    | 52.58 ± 20.61 | 70.57 ± 39.78 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | tau_sweep | tau=0.1   | 25.87 ± 20.52  | 59.99 ± 10.79 | 18.32 ± 17.36 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | tau_sweep | tau=0.5   | 30.74 ± 24.32  | 62.63 ± 10.75 | 18.35 ± 17.38 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | tau_sweep | tau=1.0   | 30.61 ± 24.91  | 62.91 ± 10.45 | 18.16 ± 17.07 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=10.0 | lam=0.0   | 34.92 ± 20.42  | 64.64 ± 8.80  | 17.81 ± 16.60 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=10.0 | lam=0.25  | 30.57 ± 24.94  | 62.85 ± 10.54 | 18.17 ± 17.09 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=10.0 | lam=0.5   | 30.74 ± 24.32  | 62.63 ± 10.75 | 18.35 ± 17.38 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=10.0 | lam=0.75  | 31.16 ± 23.76  | 62.34 ± 11.03 | 18.46 ± 17.49 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=10.0 | lam=1.0   | 31.46 ± 22.67  | 62.11 ± 11.05 | 18.48 ± 17.38 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=2.0  | lam=0.0   | 34.92 ± 20.42  | 64.64 ± 8.80  | 17.81 ± 16.60 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=2.0  | lam=0.25  | 30.57 ± 24.94  | 62.85 ± 10.54 | 18.17 ± 17.09 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=2.0  | lam=0.5   | 30.74 ± 24.32  | 62.63 ± 10.75 | 18.35 ± 17.38 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=2.0  | lam=0.75  | 31.16 ± 23.76  | 62.33 ± 11.05 | 18.45 ± 17.50 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=2.0  | lam=1.0   | 31.44 ± 22.70  | 62.08 ± 11.09 | 18.44 ± 17.43 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=3.0  | lam=0.0   | 34.92 ± 20.42  | 64.64 ± 8.80  | 17.81 ± 16.60 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=3.0  | lam=0.25  | 30.57 ± 24.94  | 62.85 ± 10.54 | 18.17 ± 17.09 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=3.0  | lam=0.5   | 30.74 ± 24.32  | 62.63 ± 10.75 | 18.35 ± 17.38 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=3.0  | lam=0.75  | 31.16 ± 23.76  | 62.34 ± 11.03 | 18.46 ± 17.49 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=3.0  | lam=1.0   | 31.47 ± 22.67  | 62.11 ± 11.05 | 18.48 ± 17.40 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=5.0  | lam=0.0   | 34.92 ± 20.42  | 64.64 ± 8.80  | 17.81 ± 16.60 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=5.0  | lam=0.25  | 30.57 ± 24.94  | 62.85 ± 10.54 | 18.17 ± 17.09 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=5.0  | lam=0.5   | 30.74 ± 24.32  | 62.63 ± 10.75 | 18.35 ± 17.38 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=5.0  | lam=0.75  | 31.16 ± 23.76  | 62.34 ± 11.03 | 18.46 ± 17.49 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=5.0  | lam=1.0   | 31.47 ± 22.67  | 62.11 ± 11.05 | 18.48 ± 17.40 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=None | lam=0.0   | 34.92 ± 20.42  | 64.64 ± 8.80  | 17.81 ± 16.60 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=None | lam=0.25  | 30.57 ± 24.94  | 62.85 ± 10.54 | 18.17 ± 17.09 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=None | lam=0.5   | 30.74 ± 24.32  | 62.63 ± 10.75 | 18.35 ± 17.38 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=None | lam=0.75  | 31.16 ± 23.76  | 62.34 ± 11.03 | 18.46 ± 17.49 | nan ± 0.00       | 60 ± 0       |   5 |
| uav       | wmax=None | lam=1.0   | 31.47 ± 22.67  | 62.11 ± 11.05 | 18.48 ± 17.40 | nan ± 0.00       | 60 ± 0       |   5 |



Worst-class recall significance (reference minus other; Wilcoxon, Holm):


dataset   setting reference    other  n  mean_diff      p  p_holm  cohen_dz
    can wmax=10.0   lam=0.5  lam=0.0  5    -0.0295 0.1250   0.250   -1.2050
    can wmax=10.0   lam=0.5 lam=0.25  5    -0.0181 0.0625   0.250   -1.4338
    can wmax=10.0   lam=0.5 lam=0.75  5     0.0147 0.1250   0.250    1.2531
    can wmax=10.0   lam=0.5  lam=1.0  5     0.0273 0.0625   0.250    1.3707
    can  wmax=2.0   lam=0.5  lam=0.0  5    -0.0295 0.1250   0.375   -1.2085
    can  wmax=2.0   lam=0.5 lam=0.25  5    -0.0181 0.0625   0.250   -1.4326
    can  wmax=2.0   lam=0.5 lam=0.75  5     0.0137 0.1250   0.375    1.1651
    can  wmax=2.0   lam=0.5  lam=1.0  5     0.0241 0.1250   0.375    1.2036
    can  wmax=3.0   lam=0.5  lam=0.0  5    -0.0295 0.1250   0.250   -1.2052
    can  wmax=3.0   lam=0.5 lam=0.25  5    -0.0182 0.0625   0.250   -1.4507
    can  wmax=3.0   lam=0.5 lam=0.75  5     0.0146 0.1250   0.250    1.2314
    can  wmax=3.0   lam=0.5  lam=1.0  5     0.0273 0.0625   0.250    1.3749
    can  wmax=5.0   lam=0.5  lam=0.0  5    -0.0295 0.1250   0.250   -1.2085
    can  wmax=5.0   lam=0.5 lam=0.25  5    -0.0181 0.0625   0.250   -1.4356
    can  wmax=5.0   lam=0.5 lam=0.75  5     0.0147 0.1250   0.250    1.2544
    can  wmax=5.0   lam=0.5  lam=1.0  5     0.0273 0.0625   0.250    1.3713
    can wmax=None   lam=0.5  lam=0.0  5    -0.0295 0.1250   0.250   -1.2052
    can wmax=None   lam=0.5 lam=0.25  5    -0.0182 0.0625   0.250   -1.4369
    can wmax=None   lam=0.5 lam=0.75  5     0.0147 0.1250   0.250    1.2471
    can wmax=None   lam=0.5  lam=1.0  5     0.0273 0.0625   0.250    1.3713
    uav wmax=10.0   lam=0.5  lam=0.0  5    -0.0418 0.4375   1.000   -0.4050
    uav wmax=10.0   lam=0.5 lam=0.25  5     0.0018 0.8750   1.000    0.1768
    uav wmax=10.0   lam=0.5 lam=0.75  5    -0.0042 0.8750   1.000   -0.3714
    uav wmax=10.0   lam=0.5  lam=1.0  5    -0.0072 0.8750   1.000   -0.2153
    uav  wmax=2.0   lam=0.5  lam=0.0  5    -0.0418 0.4375   1.000   -0.4050
    uav  wmax=2.0   lam=0.5 lam=0.25  5     0.0018 0.8750   1.000    0.1768
    uav  wmax=2.0   lam=0.5 lam=0.75  5    -0.0042 0.8750   1.000   -0.3714
    uav  wmax=2.0   lam=0.5  lam=1.0  5    -0.0069 0.8750   1.000   -0.2116
    uav  wmax=3.0   lam=0.5  lam=0.0  5    -0.0418 0.4375   1.000   -0.4050
    uav  wmax=3.0   lam=0.5 lam=0.25  5     0.0018 0.8750   1.000    0.1768
    uav  wmax=3.0   lam=0.5 lam=0.75  5    -0.0042 0.8750   1.000   -0.3714
    uav  wmax=3.0   lam=0.5  lam=1.0  5    -0.0072 0.8750   1.000   -0.2162
    uav  wmax=5.0   lam=0.5  lam=0.0  5    -0.0418 0.4375   1.000   -0.4050
    uav  wmax=5.0   lam=0.5 lam=0.25  5     0.0018 0.8750   1.000    0.1768
    uav  wmax=5.0   lam=0.5 lam=0.75  5    -0.0042 0.8750   1.000   -0.3714
    uav  wmax=5.0   lam=0.5  lam=1.0  5    -0.0072 0.8750   1.000   -0.2162
    uav wmax=None   lam=0.5  lam=0.0  5    -0.0418 0.4375   1.000   -0.4050
    uav wmax=None   lam=0.5 lam=0.25  5     0.0018 0.8750   1.000    0.1768
    uav wmax=None   lam=0.5 lam=0.75  5    -0.0042 0.8750   1.000   -0.3714
    uav wmax=None   lam=0.5  lam=1.0  5    -0.0072 0.8750   1.000   -0.2162


## Experiment 3

Infeasible privacy plans (not trained):

dataset  setting  variant
can      eps=1    dpqffl     10
                  twpa       10
uav      eps=1    dpqffl     10
                  twpa       10

| dataset   | setting   | variant          | worst_recall   | macro_f1      | far           | attack_success   | rounds_run   |   n |
|:----------|:----------|:-----------------|:---------------|:--------------|:--------------|:-----------------|:-------------|----:|
| can       | eps=1     | dpfedavg         | 15.15 ± 29.04  | 39.26 ± 28.57 | 65.58 ± 36.28 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=1     | dpfedavg_adaclip | 14.94 ± 29.34  | 32.65 ± 27.82 | 20.94 ± 34.12 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=1     | dpfedavg_focal   | 14.99 ± 27.74  | 36.96 ± 29.05 | 67.76 ± 35.14 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=1     | dpfedprox        | 15.15 ± 29.05  | 39.25 ± 28.56 | 65.73 ± 36.13 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=1     | dpglobaladapt    | 8.47 ± 14.96   | 30.55 ± 22.79 | 55.94 ± 31.06 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=1     | dpscaffold       | 20.59 ± 32.46  | 43.12 ± 32.45 | 38.67 ± 40.23 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=2     | dpfedavg         | 18.26 ± 29.87  | 49.83 ± 26.58 | 56.71 ± 33.57 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=2     | dpfedavg_adaclip | 20.07 ± 32.56  | 38.75 ± 31.67 | 14.17 ± 23.05 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=2     | dpfedavg_focal   | 17.76 ± 29.18  | 46.03 ± 27.61 | 63.89 ± 33.96 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=2     | dpfedprox        | 18.26 ± 29.83  | 49.84 ± 26.60 | 56.68 ± 33.58 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=2     | dpglobaladapt    | 12.31 ± 25.75  | 39.02 ± 26.15 | 59.53 ± 34.32 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=2     | dpqffl           | 0.83 ± 2.62    | 13.73 ± 6.54  | 86.52 ± 18.37 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=2     | dpscaffold       | 24.41 ± 34.13  | 54.04 ± 29.72 | 41.66 ± 42.69 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=2     | twpa             | 11.94 ± 30.54  | 44.88 ± 27.57 | 60.45 ± 36.90 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=4     | dpfedavg         | 29.35 ± 32.86  | 67.69 ± 18.70 | 31.78 ± 35.66 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=4     | dpfedavg_adaclip | 26.89 ± 33.73  | 46.68 ± 35.15 | 22.70 ± 32.71 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=4     | dpfedavg_focal   | 23.41 ± 31.28  | 59.96 ± 21.08 | 42.56 ± 34.49 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=4     | dpfedprox        | 29.25 ± 32.88  | 67.65 ± 18.72 | 31.76 ± 35.60 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=4     | dpglobaladapt    | 15.16 ± 27.96  | 47.65 ± 24.52 | 59.86 ± 37.35 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=4     | dpqffl           | 6.25 ± 17.72   | 20.17 ± 19.83 | 80.20 ± 30.30 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=4     | dpscaffold       | 51.27 ± 45.40  | 79.57 ± 20.48 | 17.35 ± 30.56 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=4     | twpa             | 16.25 ± 29.53  | 52.51 ± 25.47 | 54.78 ± 38.64 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=8     | dpfedavg         | 49.24 ± 34.59  | 80.75 ± 14.08 | 16.75 ± 25.50 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=8     | dpfedavg_adaclip | 31.09 ± 32.81  | 53.40 ± 32.14 | 29.71 ± 30.30 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=8     | dpfedavg_focal   | 36.93 ± 31.13  | 74.64 ± 14.04 | 29.00 ± 32.53 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=8     | dpfedprox        | 49.17 ± 34.55  | 80.76 ± 14.09 | 16.69 ± 25.47 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=8     | dpglobaladapt    | 20.10 ± 28.64  | 59.04 ± 19.96 | 47.56 ± 37.08 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=8     | dpqffl           | 0.52 ± 1.10    | 20.27 ± 14.23 | 86.39 ± 28.00 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=8     | dpscaffold       | 75.72 ± 35.59  | 92.41 ± 10.93 | 1.75 ± 2.11   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=8     | twpa             | 28.79 ± 28.89  | 65.38 ± 20.96 | 42.76 ± 36.78 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=inf   | dpfedavg         | 83.39 ± 24.12  | 94.60 ± 8.63  | 8.87 ± 24.01  | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=inf   | dpfedavg_adaclip | 65.52 ± 27.56  | 87.71 ± 10.28 | 11.20 ± 21.80 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=inf   | dpfedavg_focal   | 80.18 ± 25.44  | 93.64 ± 8.71  | 9.26 ± 23.80  | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=inf   | dpfedprox        | 83.31 ± 24.20  | 94.56 ± 8.65  | 8.90 ± 24.04  | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=inf   | dpglobaladapt    | 89.12 ± 23.55  | 96.23 ± 8.79  | 8.16 ± 24.34  | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=inf   | dpqffl           | 48.10 ± 40.75  | 81.27 ± 16.32 | 14.44 ± 29.67 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=inf   | dpscaffold       | 99.15 ± 0.30   | 99.80 ± 0.06  | 0.07 ± 0.04   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=inf   | fedavg           | 99.64 ± 0.47   | 99.93 ± 0.09  | 0.01 ± 0.01   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | eps=inf   | twpa             | 87.52 ± 25.79  | 95.65 ± 9.65  | 9.23 ± 26.55  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=1     | dpfedavg         | 28.97 ± 24.39  | 55.25 ± 18.78 | 24.30 ± 15.33 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=1     | dpfedavg_adaclip | 21.61 ± 25.46  | 35.81 ± 30.64 | 10.50 ± 12.42 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=1     | dpfedavg_focal   | 28.80 ± 26.07  | 54.61 ± 19.17 | 25.74 ± 16.61 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=1     | dpfedprox        | 28.76 ± 24.14  | 55.10 ± 18.80 | 24.26 ± 15.17 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=1     | dpglobaladapt    | 24.04 ± 23.02  | 55.78 ± 14.25 | 21.94 ± 20.16 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=1     | dpscaffold       | 36.54 ± 27.48  | 60.53 ± 18.98 | 19.17 ± 8.87  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=2     | dpfedavg         | 26.86 ± 23.69  | 56.98 ± 16.54 | 19.12 ± 9.38  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=2     | dpfedavg_adaclip | 30.04 ± 27.20  | 43.36 ± 31.40 | 11.58 ± 11.76 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=2     | dpfedavg_focal   | 28.98 ± 24.02  | 58.71 ± 15.16 | 17.73 ± 8.55  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=2     | dpfedprox        | 26.52 ± 23.37  | 56.92 ± 16.28 | 19.09 ± 9.32  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=2     | dpglobaladapt    | 26.12 ± 21.44  | 58.79 ± 11.75 | 23.04 ± 20.74 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=2     | dpqffl           | 0.01 ± 0.02    | 22.28 ± 15.02 | 61.17 ± 38.43 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=2     | dpscaffold       | 39.97 ± 22.94  | 65.32 ± 15.16 | 15.90 ± 6.88  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=2     | twpa             | 17.34 ± 22.21  | 53.03 ± 16.37 | 25.49 ± 20.25 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=4     | dpfedavg         | 32.02 ± 21.57  | 61.46 ± 12.70 | 15.50 ± 5.83  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=4     | dpfedavg_adaclip | 42.29 ± 23.23  | 60.97 ± 19.45 | 20.77 ± 13.77 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=4     | dpfedavg_focal   | 35.05 ± 21.81  | 63.19 ± 13.47 | 14.35 ± 4.10  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=4     | dpfedprox        | 31.67 ± 21.54  | 61.39 ± 12.72 | 15.47 ± 5.72  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=4     | dpglobaladapt    | 27.66 ± 21.11  | 61.07 ± 8.61  | 17.77 ± 9.33  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=4     | dpqffl           | 0.01 ± 0.02    | 28.40 ± 19.78 | 52.06 ± 41.44 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=4     | dpscaffold       | 45.12 ± 21.86  | 68.44 ± 12.01 | 14.97 ± 5.57  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=4     | twpa             | 20.07 ± 20.81  | 59.46 ± 11.76 | 21.00 ± 17.63 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=8     | dpfedavg         | 32.37 ± 20.56  | 63.85 ± 11.13 | 13.41 ± 3.46  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=8     | dpfedavg_adaclip | 41.13 ± 24.27  | 62.56 ± 20.06 | 15.20 ± 8.73  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=8     | dpfedavg_focal   | 36.07 ± 22.06  | 65.52 ± 9.71  | 12.73 ± 3.30  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=8     | dpfedprox        | 32.20 ± 20.45  | 63.87 ± 10.89 | 13.38 ± 3.36  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=8     | dpglobaladapt    | 27.31 ± 21.86  | 62.31 ± 6.05  | 14.40 ± 3.56  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=8     | dpqffl           | 12.50 ± 17.52  | 37.50 ± 23.98 | 42.14 ± 40.21 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=8     | dpscaffold       | 45.27 ± 21.64  | 70.15 ± 9.72  | 13.58 ± 3.70  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=8     | twpa             | 24.81 ± 20.82  | 62.78 ± 10.17 | 17.88 ± 14.29 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=inf   | dpfedavg         | 33.22 ± 17.55  | 67.53 ± 3.50  | 12.21 ± 2.43  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=inf   | dpfedavg_adaclip | 33.22 ± 17.55  | 67.53 ± 3.50  | 12.21 ± 2.43  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=inf   | dpfedavg_focal   | 38.42 ± 18.41  | 68.52 ± 3.56  | 12.76 ± 2.21  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=inf   | dpfedprox        | 32.73 ± 17.48  | 67.30 ± 3.49  | 12.26 ± 2.43  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=inf   | dpglobaladapt    | 35.58 ± 18.60  | 65.75 ± 3.43  | 13.34 ± 2.06  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=inf   | dpqffl           | 38.85 ± 17.23  | 65.31 ± 3.28  | 15.06 ± 3.71  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=inf   | dpscaffold       | 50.72 ± 17.31  | 74.14 ± 3.77  | 11.92 ± 1.75  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=inf   | fedavg           | 66.52 ± 5.79   | 81.96 ± 2.00  | 6.44 ± 2.65   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | eps=inf   | twpa             | 28.45 ± 22.06  | 65.42 ± 7.67  | 12.58 ± 2.56  | nan ± 0.00       | 60 ± 0       |  10 |



Worst-class recall significance (reference minus other; Wilcoxon, Holm):


dataset setting reference            other  n  mean_diff      p  p_holm  cohen_dz
    can   eps=2      twpa         dpfedavg 10    -0.0632 0.0645  0.3223   -0.6095
    can   eps=2      twpa dpfedavg_adaclip 10    -0.0813 0.5781  1.0000   -0.4154
    can   eps=2      twpa   dpfedavg_focal 10    -0.0582 0.1934  0.5801   -0.5071
    can   eps=2      twpa        dpfedprox 10    -0.0632 0.0645  0.3223   -0.6102
    can   eps=2      twpa    dpglobaladapt 10    -0.0037 0.6523  1.0000   -0.0500
    can   eps=2      twpa           dpqffl 10     0.1111 0.0156  0.1094    0.3977
    can   eps=2      twpa       dpscaffold 10    -0.1247 0.0273  0.1641   -0.5701
    can   eps=4      twpa         dpfedavg 10    -0.1311 0.0195  0.1172   -0.6574
    can   eps=4      twpa dpfedavg_adaclip 10    -0.1064 0.4258  0.8516   -0.4687
    can   eps=4      twpa   dpfedavg_focal 10    -0.0717 0.2754  0.8262   -0.4318
    can   eps=4      twpa        dpfedprox 10    -0.1301 0.0195  0.1172   -0.6527
    can   eps=4      twpa    dpglobaladapt 10     0.0108 0.6523  0.8516    0.2492
    can   eps=4      twpa           dpqffl 10     0.1000 0.0039  0.0273    0.7970
    can   eps=4      twpa       dpscaffold 10    -0.3503 0.1934  0.7734   -0.8095
    can   eps=8      twpa         dpfedavg 10    -0.2045 0.0195  0.0977   -1.0200
    can   eps=8      twpa dpfedavg_adaclip 10    -0.0230 0.9102  0.9102   -0.0960
    can   eps=8      twpa   dpfedavg_focal 10    -0.0814 0.2754  0.5508   -0.4617
    can   eps=8      twpa        dpfedprox 10    -0.2038 0.0195  0.0977   -1.0187
    can   eps=8      twpa    dpglobaladapt 10     0.0869 0.0371  0.1113    0.7068
    can   eps=8      twpa           dpqffl 10     0.2827 0.0039  0.0273    0.9728
    can   eps=8      twpa       dpscaffold 10    -0.4693 0.0098  0.0586   -1.3391
    can eps=inf      twpa         dpfedavg 10     0.0412 0.0488  0.1953    0.4877
    can eps=inf      twpa dpfedavg_adaclip 10     0.2200 0.0137  0.0684    0.8570
    can eps=inf      twpa   dpfedavg_focal 10     0.0733 0.0488  0.1953    0.5704
    can eps=inf      twpa        dpfedprox 10     0.0421 0.0488  0.1953    0.4913
    can eps=inf      twpa    dpglobaladapt 10    -0.0160 0.1309  0.1953   -0.5913
    can eps=inf      twpa           dpqffl 10     0.3942 0.0059  0.0352    1.0576
    can eps=inf      twpa       dpscaffold 10    -0.1163 0.0020  0.0156   -0.4528
    can eps=inf      twpa           fedavg 10    -0.1213 0.0020  0.0156   -0.4754
    uav   eps=2      twpa         dpfedavg 10    -0.0952 0.0488  0.2441   -0.6133
    uav   eps=2      twpa dpfedavg_adaclip 10    -0.1270 0.1934  0.3867   -0.5382
    uav   eps=2      twpa   dpfedavg_focal 10    -0.1164 0.0840  0.2520   -0.5933
    uav   eps=2      twpa        dpfedprox 10    -0.0919 0.0488  0.2441   -0.6016
    uav   eps=2      twpa    dpglobaladapt 10    -0.0878 0.2754  0.3867   -0.5426
    uav   eps=2      twpa           dpqffl 10     0.1733 0.0039  0.0234    0.7803
    uav   eps=2      twpa       dpscaffold 10    -0.2263 0.0020  0.0137   -1.0535
    uav   eps=4      twpa         dpfedavg 10    -0.1195 0.0391  0.1172   -0.6900
    uav   eps=4      twpa dpfedavg_adaclip 10    -0.2222 0.0078  0.0391   -1.1403
    uav   eps=4      twpa   dpfedavg_focal 10    -0.1499 0.0078  0.0391   -0.8237
    uav   eps=4      twpa        dpfedprox 10    -0.1160 0.0391  0.1172   -0.6728
    uav   eps=4      twpa    dpglobaladapt 10    -0.0760 0.1289  0.1289   -0.5296
    uav   eps=4      twpa           dpqffl 10     0.2006 0.0039  0.0234    0.9635
    uav   eps=4      twpa       dpscaffold 10    -0.2505 0.0020  0.0137   -1.1833
    uav   eps=8      twpa         dpfedavg 10    -0.0756 0.0977  0.2930   -0.5590
    uav   eps=8      twpa dpfedavg_adaclip 10    -0.1632 0.0078  0.0469   -0.9099
    uav   eps=8      twpa   dpfedavg_focal 10    -0.1127 0.0078  0.0469   -0.7905
    uav   eps=8      twpa        dpfedprox 10    -0.0739 0.0977  0.2930   -0.5451
    uav   eps=8      twpa    dpglobaladapt 10    -0.0250 0.7344  0.7344   -0.2104
    uav   eps=8      twpa           dpqffl 10     0.1231 0.0391  0.1562    0.7907
    uav   eps=8      twpa       dpscaffold 10    -0.2046 0.0020  0.0137   -1.1740
    uav eps=inf      twpa         dpfedavg 10    -0.0477 0.3008  1.0000   -0.3522
    uav eps=inf      twpa dpfedavg_adaclip 10    -0.0477 0.3008  1.0000   -0.3522
    uav eps=inf      twpa   dpfedavg_focal 10    -0.0998 0.0547  0.3281   -0.6374
    uav eps=inf      twpa        dpfedprox 10    -0.0428 0.4258  1.0000   -0.3169
    uav eps=inf      twpa    dpglobaladapt 10    -0.0714 0.4961  1.0000   -0.4155
    uav eps=inf      twpa           dpqffl 10    -0.1041 0.0547  0.3281   -0.6771
    uav eps=inf      twpa       dpscaffold 10    -0.2228 0.0020  0.0156   -1.0716
    uav eps=inf      twpa           fedavg 10    -0.3808 0.0020  0.0156   -1.7933


## Experiment 4

| dataset   | setting   | variant             | worst_recall   | macro_f1      | far           | attack_success   | rounds_run   |   n |
|:----------|:----------|:--------------------|:---------------|:--------------|:--------------|:-----------------|:-------------|----:|
| can       | ablation  | dpfedavg            | 29.35 ± 32.86  | 67.69 ± 18.70 | 31.78 ± 35.66 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ablation  | full                | 16.25 ± 29.53  | 52.51 ± 25.47 | 54.78 ± 38.64 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ablation  | no_adaptive_noise   | 15.82 ± 29.57  | 51.45 ± 26.10 | 55.79 ± 39.21 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ablation  | no_ema              | 20.12 ± 30.42  | 55.33 ± 23.91 | 51.52 ± 35.97 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ablation  | no_priority_floor   | 16.28 ± 29.52  | 52.42 ± 25.55 | 54.99 ± 38.71 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ablation  | no_tail_weighting   | 20.57 ± 29.30  | 57.17 ± 22.72 | 47.20 ± 33.33 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ablation  | no_warmup           | 16.18 ± 29.73  | 54.59 ± 24.21 | 53.93 ± 38.44 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ablation  | no_weight_bounds    | 16.25 ± 29.53  | 52.51 ± 25.47 | 54.78 ± 38.64 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ablation  | only_adaptive_noise | 20.60 ± 29.29  | 57.31 ± 22.67 | 47.21 ± 33.40 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ema_beta  | beta=0.5            | 18.46 ± 29.78  | 54.85 ± 23.86 | 51.98 ± 36.83 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ema_beta  | beta=0.7            | 16.25 ± 29.53  | 52.51 ± 25.47 | 54.78 ± 38.64 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ema_beta  | beta=0.9            | 16.32 ± 30.30  | 52.16 ± 25.71 | 54.61 ± 39.06 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | ema_beta  | beta=0.95           | 16.99 ± 30.82  | 52.39 ± 25.74 | 53.72 ± 38.77 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ablation  | dpfedavg            | 32.02 ± 21.57  | 61.46 ± 12.70 | 15.50 ± 5.83  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ablation  | full                | 20.07 ± 20.81  | 59.46 ± 11.76 | 21.00 ± 17.63 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ablation  | no_adaptive_noise   | 17.84 ± 21.45  | 57.78 ± 13.43 | 21.58 ± 17.92 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ablation  | no_ema              | 19.51 ± 21.21  | 58.86 ± 12.60 | 20.78 ± 17.47 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ablation  | no_priority_floor   | 20.07 ± 20.81  | 59.46 ± 11.76 | 21.00 ± 17.63 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ablation  | no_tail_weighting   | 22.60 ± 21.31  | 60.13 ± 11.27 | 20.26 ± 16.12 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ablation  | no_warmup           | 20.48 ± 21.27  | 59.87 ± 11.12 | 20.78 ± 17.26 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ablation  | no_weight_bounds    | 20.07 ± 20.81  | 59.46 ± 11.76 | 21.00 ± 17.63 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ablation  | only_adaptive_noise | 22.64 ± 21.27  | 60.03 ± 11.53 | 20.24 ± 16.10 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ema_beta  | beta=0.5            | 19.66 ± 20.93  | 59.30 ± 11.64 | 21.26 ± 18.35 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ema_beta  | beta=0.7            | 20.07 ± 20.81  | 59.46 ± 11.76 | 21.00 ± 17.63 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ema_beta  | beta=0.9            | 21.05 ± 19.47  | 59.77 ± 11.03 | 21.08 ± 17.63 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | ema_beta  | beta=0.95           | 21.57 ± 19.65  | 59.54 ± 10.96 | 21.63 ± 17.75 | nan ± 0.00       | 60 ± 0       |  10 |



Worst-class recall significance (reference minus other; Wilcoxon, Holm):


dataset  setting reference               other  n  mean_diff      p  p_holm  cohen_dz
    can ablation      full            dpfedavg 10    -0.1311 0.0195  0.1562   -0.6574
    can ablation      full   no_adaptive_noise 10     0.0043 0.9102  1.0000    0.2535
    can ablation      full              no_ema 10    -0.0388 0.3223  1.0000   -0.3682
    can ablation      full   no_priority_floor 10    -0.0003 1.0000  1.0000   -0.2095
    can ablation      full   no_tail_weighting 10    -0.0433 0.0273  0.1641   -0.5655
    can ablation      full           no_warmup 10     0.0007 0.7422  1.0000    0.0379
    can ablation      full    no_weight_bounds 10     0.0000 1.0000  1.0000    0.0412
    can ablation      full only_adaptive_noise 10    -0.0435 0.0195  0.1562   -0.5691
    uav ablation      full            dpfedavg 10    -0.1195 0.0391  0.3125   -0.6900
    uav ablation      full   no_adaptive_noise 10     0.0222 0.6406  1.0000    0.4213
    uav ablation      full              no_ema 10     0.0056 0.9453  1.0000    0.1473
    uav ablation      full   no_priority_floor 10     0.0000 1.0000  1.0000    0.0000
    uav ablation      full   no_tail_weighting 10    -0.0253 0.3008  1.0000   -0.2982
    uav ablation      full           no_warmup 10    -0.0041 1.0000  1.0000   -0.2330
    uav ablation      full    no_weight_bounds 10     0.0000 1.0000  1.0000    0.0000
    uav ablation      full only_adaptive_noise 10    -0.0257 0.3008  1.0000   -0.3037


## Experiment 5

| dataset   | setting             | variant       | worst_recall   | macro_f1      | far           | attack_success   | rounds_run   |   n |
|:----------|:--------------------|:--------------|:---------------|:--------------|:--------------|:-----------------|:-------------|----:|
| can       | K=100|dirichlet0.05 | dpfedavg      | 4.35 ± 8.03    | 24.62 ± 8.07  | 51.92 ± 41.94 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.05 | dpfedprox     | 4.38 ± 8.06    | 24.70 ± 8.08  | 51.91 ± 41.93 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.05 | dpglobaladapt | 1.13 ± 1.46    | 21.05 ± 3.43  | 55.83 ± 30.89 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.05 | dpscaffold    | 0.86 ± 1.41    | 20.55 ± 6.78  | 56.14 ± 35.21 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.05 | twpa          | 7.37 ± 10.02   | 27.97 ± 9.85  | 61.34 ± 27.22 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.1  | dpfedavg      | 11.16 ± 12.50  | 39.53 ± 12.35 | 54.09 ± 24.22 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.1  | dpfedprox     | 11.05 ± 12.42  | 39.59 ± 12.36 | 53.88 ± 24.29 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.1  | dpglobaladapt | 8.16 ± 7.99    | 27.43 ± 4.44  | 51.29 ± 23.36 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.1  | dpscaffold    | 5.96 ± 10.51   | 28.51 ± 10.64 | 48.62 ± 34.24 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.1  | twpa          | 5.20 ± 6.35    | 30.65 ± 8.12  | 56.42 ± 31.47 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.5  | dpfedavg      | 83.86 ± 23.42  | 95.31 ± 7.81  | 2.03 ± 5.52   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.5  | dpfedprox     | 83.85 ± 23.40  | 95.31 ± 7.81  | 2.03 ± 5.54   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.5  | dpglobaladapt | 71.70 ± 20.44  | 91.38 ± 5.89  | 2.00 ± 3.20   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.5  | dpscaffold    | 84.83 ± 13.00  | 95.21 ± 5.15  | 3.66 ± 10.96  | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet0.5  | twpa          | 86.29 ± 20.49  | 95.15 ± 8.08  | 8.37 ± 22.36  | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet1.0  | dpfedavg      | 94.29 ± 4.27   | 98.56 ± 1.42  | 0.48 ± 1.32   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet1.0  | dpfedprox     | 94.25 ± 4.31   | 98.55 ± 1.43  | 0.48 ± 1.32   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet1.0  | dpglobaladapt | 90.98 ± 4.36   | 97.92 ± 1.16  | 0.11 ± 0.12   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet1.0  | dpscaffold    | 87.54 ± 20.62  | 96.75 ± 5.40  | 0.31 ± 0.70   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|dirichlet1.0  | twpa          | 95.40 ± 1.99   | 99.01 ± 0.43  | 0.08 ± 0.04   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|pathological  | dpfedavg      | 81.07 ± 11.14  | 93.93 ± 3.61  | 0.01 ± 0.02   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|pathological  | dpfedprox     | 80.86 ± 11.29  | 93.84 ± 3.69  | 0.01 ± 0.02   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|pathological  | dpglobaladapt | 45.93 ± 13.75  | 78.82 ± 7.21  | 0.00 ± 0.00   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|pathological  | dpscaffold    | 95.96 ± 1.36   | 98.94 ± 0.33  | 0.03 ± 0.03   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=100|pathological  | twpa          | 91.28 ± 7.79   | 97.56 ± 1.63  | 0.01 ± 0.02   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.05  | dpfedavg      | 14.64 ± 26.24  | 49.37 ± 22.61 | 40.46 ± 36.54 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.05  | dpfedprox     | 14.69 ± 26.22  | 49.40 ± 22.58 | 40.42 ± 36.49 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.05  | dpglobaladapt | 4.99 ± 6.95    | 25.28 ± 10.52 | 78.09 ± 25.07 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.05  | dpscaffold    | 23.52 ± 36.28  | 59.88 ± 23.57 | 24.74 ± 31.92 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.05  | twpa          | 12.03 ± 24.32  | 40.48 ± 22.25 | 62.02 ± 33.74 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.1   | dpfedavg      | 29.35 ± 32.86  | 67.69 ± 18.70 | 31.78 ± 35.66 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.1   | dpfedprox     | 29.25 ± 32.88  | 67.65 ± 18.72 | 31.76 ± 35.60 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.1   | dpglobaladapt | 15.16 ± 27.96  | 47.65 ± 24.52 | 59.86 ± 37.35 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.1   | dpscaffold    | 51.27 ± 45.40  | 79.57 ± 20.48 | 17.35 ± 30.56 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.1   | twpa          | 16.25 ± 29.53  | 52.51 ± 25.47 | 54.78 ± 38.64 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.5   | dpfedavg      | 96.02 ± 3.62   | 99.03 ± 0.73  | 0.15 ± 0.15   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.5   | dpfedprox     | 96.00 ± 3.66   | 99.02 ± 0.74  | 0.15 ± 0.15   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.5   | dpglobaladapt | 97.46 ± 1.73   | 99.43 ± 0.33  | 0.08 ± 0.06   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.5   | dpscaffold    | 99.04 ± 0.77   | 99.77 ± 0.16  | 0.04 ± 0.03   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet0.5   | twpa          | 98.91 ± 0.58   | 99.73 ± 0.11  | 0.08 ± 0.07   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet1.0   | dpfedavg      | 96.51 ± 3.10   | 99.24 ± 0.57  | 0.09 ± 0.06   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet1.0   | dpfedprox     | 96.47 ± 3.15   | 99.23 ± 0.58  | 0.09 ± 0.06   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet1.0   | dpglobaladapt | 97.65 ± 1.06   | 99.53 ± 0.18  | 0.05 ± 0.04   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet1.0   | dpscaffold    | 99.26 ± 0.27   | 99.83 ± 0.04  | 0.04 ± 0.03   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|dirichlet1.0   | twpa          | 98.99 ± 0.49   | 99.78 ± 0.08  | 0.04 ± 0.04   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|pathological   | dpfedavg      | 41.87 ± 8.44   | 77.85 ± 4.99  | 0.01 ± 0.02   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|pathological   | dpfedprox     | 41.51 ± 8.35   | 77.65 ± 4.97  | 0.01 ± 0.02   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|pathological   | dpglobaladapt | 1.85 ± 2.16    | 46.57 ± 3.08  | 0.01 ± 0.01   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|pathological   | dpscaffold    | 99.04 ± 0.44   | 99.73 ± 0.13  | 0.02 ± 0.02   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=10|pathological   | twpa          | 58.29 ± 10.11  | 87.52 ± 3.62  | 0.01 ± 0.01   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.05  | dpfedavg      | 2.73 ± 8.17    | 19.64 ± 9.57  | 65.25 ± 34.71 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.05  | dpfedprox     | 2.73 ± 8.17    | 19.62 ± 9.57  | 65.30 ± 34.67 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.05  | dpglobaladapt | 0.93 ± 1.43    | 18.21 ± 7.46  | 67.46 ± 34.35 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.05  | dpscaffold    | 0.11 ± 0.13    | 14.01 ± 3.84  | 81.53 ± 29.59 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.05  | twpa          | 1.95 ± 4.75    | 18.22 ± 8.50  | 68.69 ± 34.66 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.1   | dpfedavg      | 2.86 ± 6.11    | 24.88 ± 12.63 | 72.44 ± 36.98 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.1   | dpfedprox     | 2.85 ± 6.08    | 24.92 ± 12.62 | 72.41 ± 36.96 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.1   | dpglobaladapt | 1.83 ± 3.66    | 18.81 ± 10.02 | 73.59 ± 34.65 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.1   | dpscaffold    | 5.14 ± 8.41    | 27.19 ± 10.68 | 63.12 ± 33.37 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.1   | twpa          | 5.44 ± 9.77    | 29.24 ± 8.89  | 57.63 ± 34.85 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.5   | dpfedavg      | 94.17 ± 5.78   | 98.63 ± 1.27  | 0.17 ± 0.15   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.5   | dpfedprox     | 94.15 ± 5.82   | 98.62 ± 1.29  | 0.17 ± 0.15   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.5   | dpglobaladapt | 89.58 ± 18.80  | 97.04 ± 5.58  | 0.28 ± 0.28   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.5   | dpscaffold    | 94.67 ± 6.17   | 98.57 ± 1.74  | 0.24 ± 0.42   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet0.5   | twpa          | 94.27 ± 7.48   | 98.60 ± 1.79  | 0.29 ± 0.38   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet1.0   | dpfedavg      | 95.29 ± 4.95   | 98.99 ± 0.94  | 0.09 ± 0.10   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet1.0   | dpfedprox     | 95.25 ± 5.01   | 98.98 ± 0.95  | 0.09 ± 0.10   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet1.0   | dpglobaladapt | 96.53 ± 1.79   | 99.21 ± 0.35  | 0.08 ± 0.08   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet1.0   | dpscaffold    | 97.56 ± 1.65   | 99.48 ± 0.31  | 0.05 ± 0.05   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dirichlet1.0   | twpa          | 97.98 ± 1.17   | 99.56 ± 0.22  | 0.06 ± 0.06   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.1    | dpfedavg      | 3.97 ± 4.81    | 27.97 ± 8.76  | 44.42 ± 30.58 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.1    | dpfedprox     | 4.01 ± 4.87    | 27.95 ± 8.82  | 44.56 ± 30.72 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.1    | dpglobaladapt | 1.51 ± 2.01    | 17.60 ± 7.56  | 74.12 ± 20.71 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.1    | dpscaffold    | 2.35 ± 4.19    | 23.44 ± 8.74  | 61.58 ± 37.70 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.1    | twpa          | 5.39 ± 7.84    | 31.80 ± 14.99 | 44.28 ± 31.00 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.3    | dpfedavg      | 9.35 ± 12.80   | 28.88 ± 12.76 | 79.22 ± 18.42 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.3    | dpfedprox     | 9.35 ± 12.80   | 28.90 ± 12.74 | 79.12 ± 18.42 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.3    | dpglobaladapt | 2.04 ± 3.24    | 18.61 ± 4.99  | 55.65 ± 38.22 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.3    | dpscaffold    | 5.81 ± 11.60   | 23.05 ± 14.16 | 65.78 ± 23.66 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.3    | twpa          | 2.98 ± 3.24    | 24.97 ± 11.67 | 66.69 ± 35.59 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.5    | dpfedavg      | 5.83 ± 7.45    | 27.29 ± 7.37  | 44.82 ± 35.80 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.5    | dpfedprox     | 5.85 ± 7.42    | 27.34 ± 7.44  | 44.62 ± 35.84 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.5    | dpglobaladapt | 1.21 ± 1.56    | 21.26 ± 8.13  | 70.59 ± 31.20 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.5    | dpscaffold    | 3.77 ± 5.46    | 25.43 ± 8.33  | 67.44 ± 22.54 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|dropout=0.5    | twpa          | 4.14 ± 5.03    | 21.43 ± 8.34  | 66.65 ± 30.89 | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|pathological   | dpfedavg      | 77.50 ± 15.08  | 93.75 ± 4.32  | 0.01 ± 0.02   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|pathological   | dpfedprox     | 77.20 ± 15.21  | 93.65 ± 4.38  | 0.01 ± 0.02   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|pathological   | dpglobaladapt | 47.66 ± 14.23  | 81.30 ± 6.83  | 0.01 ± 0.02   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|pathological   | dpscaffold    | 98.02 ± 1.38   | 99.54 ± 0.27  | 0.03 ± 0.03   | nan ± 0.00       | 60 ± 0       |  10 |
| can       | K=50|pathological   | twpa          | 91.13 ± 5.37   | 97.92 ± 1.07  | 0.01 ± 0.02   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.05 | dpfedavg      | 13.37 ± 12.78  | 40.26 ± 11.08 | 49.80 ± 24.18 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.05 | dpfedprox     | 12.55 ± 11.92  | 39.96 ± 10.95 | 50.32 ± 24.05 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.05 | dpglobaladapt | 8.41 ± 14.16   | 39.26 ± 10.04 | 46.21 ± 31.83 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.05 | dpscaffold    | 16.31 ± 10.34  | 40.36 ± 7.77  | 45.75 ± 16.61 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.05 | twpa          | 6.97 ± 6.18    | 38.70 ± 8.60  | 37.13 ± 23.54 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.1  | dpfedavg      | 27.81 ± 13.91  | 49.15 ± 9.53  | 47.01 ± 25.27 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.1  | dpfedprox     | 27.82 ± 13.92  | 49.08 ± 9.71  | 46.95 ± 25.29 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.1  | dpglobaladapt | 19.94 ± 16.56  | 55.39 ± 6.52  | 27.33 ± 12.51 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.1  | dpscaffold    | 21.63 ± 9.82   | 45.44 ± 7.91  | 44.89 ± 22.06 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.1  | twpa          | 13.32 ± 13.44  | 45.78 ± 6.03  | 36.20 ± 21.55 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.5  | dpfedavg      | 59.64 ± 13.35  | 74.01 ± 2.45  | 12.03 ± 1.44  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.5  | dpfedprox     | 59.49 ± 13.37  | 73.97 ± 2.42  | 12.01 ± 1.41  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.5  | dpglobaladapt | 46.77 ± 15.88  | 70.81 ± 2.27  | 13.40 ± 0.64  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.5  | dpscaffold    | 60.33 ± 4.14   | 74.64 ± 1.20  | 13.38 ± 1.18  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet0.5  | twpa          | 59.99 ± 10.10  | 74.57 ± 1.34  | 12.48 ± 1.83  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet1.0  | dpfedavg      | 58.55 ± 10.30  | 75.24 ± 1.86  | 11.58 ± 0.81  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet1.0  | dpfedprox     | 58.29 ± 10.50  | 75.16 ± 1.89  | 11.61 ± 0.82  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet1.0  | dpglobaladapt | 36.00 ± 12.81  | 69.28 ± 2.50  | 13.60 ± 0.56  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet1.0  | dpscaffold    | 61.30 ± 2.75   | 75.23 ± 0.61  | 12.28 ± 1.02  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|dirichlet1.0  | twpa          | 62.48 ± 5.59   | 75.97 ± 0.98  | 11.55 ± 0.99  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|pathological  | dpfedavg      | 24.54 ± 24.40  | 65.50 ± 5.46  | 7.18 ± 1.45   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|pathological  | dpfedprox     | 24.30 ± 24.40  | 65.42 ± 5.47  | 7.19 ± 1.47   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|pathological  | dpglobaladapt | 13.41 ± 14.07  | 63.73 ± 4.33  | 11.68 ± 1.13  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|pathological  | dpscaffold    | 42.67 ± 14.95  | 72.90 ± 3.06  | 10.36 ± 1.12  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=100|pathological  | twpa          | 24.57 ± 24.24  | 65.49 ± 5.66  | 6.56 ± 0.63   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.05  | dpfedavg      | 11.07 ± 12.03  | 51.51 ± 11.86 | 33.62 ± 25.84 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.05  | dpfedprox     | 10.93 ± 11.82  | 51.45 ± 11.81 | 33.68 ± 25.73 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.05  | dpglobaladapt | 16.65 ± 18.06  | 52.71 ± 10.60 | 22.31 ± 10.91 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.05  | dpscaffold    | 25.39 ± 23.94  | 61.09 ± 11.24 | 26.19 ± 24.50 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.05  | twpa          | 20.79 ± 17.95  | 55.11 ± 11.56 | 32.08 ± 23.83 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.1   | dpfedavg      | 32.02 ± 21.57  | 61.46 ± 12.70 | 15.50 ± 5.83  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.1   | dpfedprox     | 31.67 ± 21.54  | 61.39 ± 12.72 | 15.47 ± 5.72  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.1   | dpglobaladapt | 27.66 ± 21.11  | 61.07 ± 8.61  | 17.77 ± 9.33  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.1   | dpscaffold    | 45.12 ± 21.86  | 68.44 ± 12.01 | 14.97 ± 5.57  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.1   | twpa          | 20.07 ± 20.81  | 59.46 ± 11.76 | 21.00 ± 17.63 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.5   | dpfedavg      | 53.38 ± 18.10  | 74.27 ± 2.37  | 11.30 ± 1.56  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.5   | dpfedprox     | 52.95 ± 18.42  | 74.12 ± 2.46  | 11.36 ± 1.56  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.5   | dpglobaladapt | 36.16 ± 20.28  | 68.04 ± 3.29  | 13.93 ± 1.51  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.5   | dpscaffold    | 63.54 ± 5.10   | 75.83 ± 0.64  | 12.25 ± 1.35  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet0.5   | twpa          | 54.52 ± 17.63  | 74.42 ± 2.49  | 11.67 ± 1.49  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet1.0   | dpfedavg      | 62.81 ± 4.72   | 76.18 ± 0.80  | 11.32 ± 0.61  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet1.0   | dpfedprox     | 62.68 ± 4.73   | 76.12 ± 0.78  | 11.35 ± 0.63  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet1.0   | dpglobaladapt | 44.47 ± 19.55  | 70.41 ± 3.91  | 13.62 ± 0.55  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet1.0   | dpscaffold    | 61.40 ± 4.90   | 75.85 ± 0.86  | 11.77 ± 0.47  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|dirichlet1.0   | twpa          | 63.83 ± 4.55   | 76.29 ± 0.73  | 11.42 ± 0.66  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|feature_skew   | dpfedavg      | 27.86 ± 16.40  | 69.11 ± 3.47  | 12.87 ± 1.84  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|feature_skew   | dpfedprox     | 27.23 ± 15.95  | 68.90 ± 3.35  | 12.90 ± 1.85  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|feature_skew   | dpglobaladapt | 28.80 ± 10.34  | 63.94 ± 2.95  | 14.23 ± 1.32  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|feature_skew   | dpscaffold    | 47.07 ± 11.95  | 73.26 ± 2.07  | 12.37 ± 0.88  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|feature_skew   | twpa          | 25.23 ± 13.35  | 68.32 ± 2.68  | 13.61 ± 2.13  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|pathological   | dpfedavg      | 3.53 ± 4.11    | 56.91 ± 3.64  | 6.00 ± 0.51   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|pathological   | dpfedprox     | 3.45 ± 4.08    | 56.81 ± 3.63  | 6.00 ± 0.55   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|pathological   | dpglobaladapt | 2.64 ± 4.42    | 55.11 ± 5.81  | 7.55 ± 1.09   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|pathological   | dpscaffold    | 22.57 ± 11.91  | 68.58 ± 3.87  | 8.36 ± 0.66   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=10|pathological   | twpa          | 3.74 ± 4.15    | 56.71 ± 4.19  | 5.81 ± 0.90   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.05  | dpfedavg      | 10.73 ± 5.62   | 35.77 ± 8.27  | 54.29 ± 25.24 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.05  | dpfedprox     | 10.61 ± 6.17   | 35.61 ± 8.17  | 54.74 ± 25.14 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.05  | dpglobaladapt | 9.42 ± 12.80   | 37.48 ± 13.36 | 49.12 ± 27.22 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.05  | dpscaffold    | 6.59 ± 6.62    | 33.76 ± 7.56  | 55.97 ± 30.19 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.05  | twpa          | 10.93 ± 6.82   | 37.14 ± 6.49  | 45.37 ± 21.69 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.1   | dpfedavg      | 13.57 ± 12.11  | 48.82 ± 6.75  | 28.67 ± 18.07 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.1   | dpfedprox     | 13.72 ± 12.39  | 48.81 ± 6.79  | 28.69 ± 17.85 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.1   | dpglobaladapt | 10.77 ± 16.51  | 53.04 ± 5.86  | 23.48 ± 11.16 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.1   | dpscaffold    | 23.73 ± 20.47  | 52.80 ± 6.80  | 24.47 ± 17.14 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.1   | twpa          | 31.26 ± 11.50  | 52.46 ± 9.68  | 35.69 ± 22.99 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.5   | dpfedavg      | 49.01 ± 16.07  | 72.50 ± 2.64  | 13.02 ± 3.11  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.5   | dpfedprox     | 48.92 ± 16.17  | 72.44 ± 2.66  | 13.01 ± 3.04  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.5   | dpglobaladapt | 36.91 ± 21.44  | 68.28 ± 4.38  | 14.03 ± 1.17  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.5   | dpscaffold    | 60.58 ± 4.20   | 75.49 ± 1.22  | 12.63 ± 2.23  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet0.5   | twpa          | 54.49 ± 8.08   | 73.69 ± 1.30  | 13.52 ± 2.35  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet1.0   | dpfedavg      | 61.05 ± 7.69   | 75.57 ± 1.35  | 11.73 ± 1.33  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet1.0   | dpfedprox     | 60.89 ± 7.80   | 75.47 ± 1.36  | 11.75 ± 1.32  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet1.0   | dpglobaladapt | 43.59 ± 14.72  | 70.42 ± 2.63  | 13.84 ± 0.93  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet1.0   | dpscaffold    | 62.30 ± 1.62   | 75.62 ± 0.76  | 12.08 ± 0.59  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dirichlet1.0   | twpa          | 63.01 ± 6.09   | 75.82 ± 1.08  | 11.98 ± 1.06  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.1    | dpfedavg      | 20.22 ± 14.49  | 50.13 ± 6.66  | 29.01 ± 20.77 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.1    | dpfedprox     | 20.39 ± 14.62  | 50.28 ± 6.62  | 28.99 ± 20.80 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.1    | dpglobaladapt | 15.28 ± 12.49  | 55.14 ± 4.29  | 26.04 ± 12.15 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.1    | dpscaffold    | 17.14 ± 11.63  | 47.80 ± 8.85  | 42.96 ± 28.31 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.1    | twpa          | 14.87 ± 13.91  | 48.91 ± 8.51  | 26.82 ± 18.79 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.3    | dpfedavg      | 12.65 ± 17.28  | 46.52 ± 11.59 | 29.74 ± 17.24 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.3    | dpfedprox     | 12.54 ± 17.20  | 46.50 ± 11.60 | 29.31 ± 17.11 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.3    | dpglobaladapt | 16.19 ± 15.53  | 51.38 ± 9.13  | 20.29 ± 11.47 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.3    | dpscaffold    | 14.33 ± 11.92  | 44.44 ± 8.63  | 35.36 ± 26.10 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.3    | twpa          | 18.37 ± 14.69  | 47.79 ± 5.68  | 38.62 ± 20.53 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.5    | dpfedavg      | 17.12 ± 14.41  | 47.95 ± 10.32 | 30.11 ± 16.66 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.5    | dpfedprox     | 16.47 ± 14.59  | 47.79 ± 10.10 | 30.09 ± 16.51 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.5    | dpglobaladapt | 4.18 ± 8.07    | 43.65 ± 11.46 | 27.31 ± 25.46 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.5    | dpscaffold    | 21.13 ± 12.28  | 45.66 ± 5.63  | 38.72 ± 16.26 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|dropout=0.5    | twpa          | 12.63 ± 14.48  | 47.86 ± 8.54  | 35.13 ± 22.88 | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|pathological   | dpfedavg      | 25.98 ± 22.02  | 63.39 ± 8.37  | 6.92 ± 1.14   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|pathological   | dpfedprox     | 25.76 ± 21.91  | 63.35 ± 8.26  | 6.92 ± 1.14   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|pathological   | dpglobaladapt | 20.95 ± 16.92  | 65.26 ± 4.60  | 11.10 ± 1.46  | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|pathological   | dpscaffold    | 33.82 ± 13.00  | 71.48 ± 3.09  | 9.58 ± 0.94   | nan ± 0.00       | 60 ± 0       |  10 |
| uav       | K=50|pathological   | twpa          | 22.34 ± 20.75  | 62.51 ± 7.32  | 7.15 ± 1.75   | nan ± 0.00       | 60 ± 0       |  10 |



Worst-class recall significance (reference minus other; Wilcoxon, Holm):


dataset             setting reference         other  n  mean_diff      p  p_holm  cohen_dz
    can K=100|dirichlet0.05      twpa      dpfedavg 10     0.0302 0.2754  0.5508    0.2858
    can K=100|dirichlet0.05      twpa     dpfedprox 10     0.0298 0.3223  0.5508    0.2813
    can K=100|dirichlet0.05      twpa dpglobaladapt 10     0.0624 0.0137  0.0547    0.6978
    can K=100|dirichlet0.05      twpa    dpscaffold 10     0.0651 0.0195  0.0586    0.7073
    can  K=100|dirichlet0.1      twpa      dpfedavg 10    -0.0596 0.0840  0.3359   -0.4710
    can  K=100|dirichlet0.1      twpa     dpfedprox 10    -0.0585 0.0840  0.3359   -0.4657
    can  K=100|dirichlet0.1      twpa dpglobaladapt 10    -0.0296 0.4316  0.8633   -0.2526
    can  K=100|dirichlet0.1      twpa    dpscaffold 10    -0.0076 0.7695  0.8633   -0.0618
    can  K=100|dirichlet0.5      twpa      dpfedavg 10     0.0243 0.6250  1.0000    0.0741
    can  K=100|dirichlet0.5      twpa     dpfedprox 10     0.0244 0.6250  1.0000    0.0745
    can  K=100|dirichlet0.5      twpa dpglobaladapt 10     0.1459 0.0488  0.1953    0.5242
    can  K=100|dirichlet0.5      twpa    dpscaffold 10     0.0146 0.6094  1.0000    0.0848
    can  K=100|dirichlet1.0      twpa      dpfedavg 10     0.0111 1.0000  1.0000    0.2442
    can  K=100|dirichlet1.0      twpa     dpfedprox 10     0.0115 1.0000  1.0000    0.2502
    can  K=100|dirichlet1.0      twpa dpglobaladapt 10     0.0442 0.0020  0.0078    1.6449
    can  K=100|dirichlet1.0      twpa    dpscaffold 10     0.0786 0.1934  0.5801    0.3750
    can  K=100|pathological      twpa      dpfedavg 10     0.1021 0.0020  0.0078    1.2209
    can  K=100|pathological      twpa     dpfedprox 10     0.1041 0.0020  0.0078    1.2165
    can  K=100|pathological      twpa dpglobaladapt 10     0.4534 0.0020  0.0078    4.1449
    can  K=100|pathological      twpa    dpscaffold 10    -0.0469 0.1309  0.1309   -0.6214
    can  K=10|dirichlet0.05      twpa      dpfedavg 10    -0.0261 0.8203  1.0000   -0.3441
    can  K=10|dirichlet0.05      twpa     dpfedprox 10    -0.0265 0.8203  1.0000   -0.3474
    can  K=10|dirichlet0.05      twpa dpglobaladapt 10     0.0704 0.4961  1.0000    0.3291
    can  K=10|dirichlet0.05      twpa    dpscaffold 10    -0.1149 0.1641  0.6562   -0.4273
    can   K=10|dirichlet0.1      twpa      dpfedavg 10    -0.1311 0.0195  0.0781   -0.6574
    can   K=10|dirichlet0.1      twpa     dpfedprox 10    -0.1301 0.0195  0.0781   -0.6527
    can   K=10|dirichlet0.1      twpa dpglobaladapt 10     0.0108 0.6523  0.6523    0.2492
    can   K=10|dirichlet0.1      twpa    dpscaffold 10    -0.3503 0.1934  0.3867   -0.8095
    can   K=10|dirichlet0.5      twpa      dpfedavg 10     0.0289 0.0020  0.0078    0.8969
    can   K=10|dirichlet0.5      twpa     dpfedprox 10     0.0291 0.0020  0.0078    0.8943
    can   K=10|dirichlet0.5      twpa dpglobaladapt 10     0.0145 0.0020  0.0078    1.1806
    can   K=10|dirichlet0.5      twpa    dpscaffold 10    -0.0013 0.2324  0.2324   -0.3695
    can   K=10|dirichlet1.0      twpa      dpfedavg 10     0.0248 0.0020  0.0078    0.9154
    can   K=10|dirichlet1.0      twpa     dpfedprox 10     0.0251 0.0020  0.0078    0.9138
    can   K=10|dirichlet1.0      twpa dpglobaladapt 10     0.0134 0.0020  0.0078    2.0788
    can   K=10|dirichlet1.0      twpa    dpscaffold 10    -0.0027 0.0039  0.0078   -0.9814
    can   K=10|pathological      twpa      dpfedavg 10     0.1642 0.0020  0.0078    1.6252
    can   K=10|pathological      twpa     dpfedprox 10     0.1678 0.0020  0.0078    1.6508
    can   K=10|pathological      twpa dpglobaladapt 10     0.5644 0.0020  0.0078    5.5337
    can   K=10|pathological      twpa    dpscaffold 10    -0.4075 0.0020  0.0078   -4.1356
    can  K=50|dirichlet0.05      twpa      dpfedavg 10    -0.0079 1.0000  1.0000   -0.0784
    can  K=50|dirichlet0.05      twpa     dpfedprox 10    -0.0079 1.0000  1.0000   -0.0784
    can  K=50|dirichlet0.05      twpa dpglobaladapt 10     0.0101 0.8438  1.0000    0.1911
    can  K=50|dirichlet0.05      twpa    dpscaffold 10     0.0183 0.5469  1.0000    0.3825
    can   K=50|dirichlet0.1      twpa      dpfedavg 10     0.0259 0.3750  1.0000    0.4463
    can   K=50|dirichlet0.1      twpa     dpfedprox 10     0.0260 0.3750  1.0000    0.4475
    can   K=50|dirichlet0.1      twpa dpglobaladapt 10     0.0361 0.4258  1.0000    0.4678
    can   K=50|dirichlet0.1      twpa    dpscaffold 10     0.0030 0.9219  1.0000    0.0204
    can   K=50|dirichlet0.5      twpa      dpfedavg 10     0.0009 0.6523  1.0000    0.0304
    can   K=50|dirichlet0.5      twpa     dpfedprox 10     0.0011 0.6523  1.0000    0.0371
    can   K=50|dirichlet0.5      twpa dpglobaladapt 10     0.0468 0.2324  0.9297    0.3954
    can   K=50|dirichlet0.5      twpa    dpscaffold 10    -0.0040 0.5703  1.0000   -0.1840
    can   K=50|dirichlet1.0      twpa      dpfedavg 10     0.0269 0.0039  0.0156    0.6383
    can   K=50|dirichlet1.0      twpa     dpfedprox 10     0.0273 0.0039  0.0156    0.6401
    can   K=50|dirichlet1.0      twpa dpglobaladapt 10     0.0144 0.0137  0.0273    1.0583
    can   K=50|dirichlet1.0      twpa    dpscaffold 10     0.0042 0.3223  0.3223    0.2349
    can    K=50|dropout=0.1      twpa      dpfedavg 10     0.0142 0.7148  1.0000    0.1733
    can    K=50|dropout=0.1      twpa     dpfedprox 10     0.0139 0.7695  1.0000    0.1693
    can    K=50|dropout=0.1      twpa dpglobaladapt 10     0.0388 0.1484  0.5938    0.4599
    can    K=50|dropout=0.1      twpa    dpscaffold 10     0.0304 0.5566  1.0000    0.3163
    can    K=50|dropout=0.3      twpa      dpfedavg 10    -0.0637 0.1094  0.3281   -0.4892
    can    K=50|dropout=0.3      twpa     dpfedprox 10    -0.0637 0.0781  0.3125   -0.4886
    can    K=50|dropout=0.3      twpa dpglobaladapt 10     0.0094 0.4258  0.8516    0.2412
    can    K=50|dropout=0.3      twpa    dpscaffold 10    -0.0284 0.7422  0.8516   -0.2225
    can    K=50|dropout=0.5      twpa      dpfedavg 10    -0.0168 0.4258  1.0000   -0.2156
    can    K=50|dropout=0.5      twpa     dpfedprox 10    -0.0170 0.4258  1.0000   -0.2178
    can    K=50|dropout=0.5      twpa dpglobaladapt 10     0.0293 0.1602  0.6406    0.5194
    can    K=50|dropout=0.5      twpa    dpscaffold 10     0.0037 0.9219  1.0000    0.0651
    can   K=50|pathological      twpa      dpfedavg 10     0.1363 0.0039  0.0078    0.9699
    can   K=50|pathological      twpa     dpfedprox 10     0.1393 0.0020  0.0078    0.9818
    can   K=50|pathological      twpa dpglobaladapt 10     0.4347 0.0020  0.0078    3.6339
    can   K=50|pathological      twpa    dpscaffold 10    -0.0689 0.0020  0.0078   -1.3697
    uav K=100|dirichlet0.05      twpa      dpfedavg 10    -0.0639 0.3750  1.0000   -0.4526
    uav K=100|dirichlet0.05      twpa     dpfedprox 10    -0.0558 0.3750  1.0000   -0.4176
    uav K=100|dirichlet0.05      twpa dpglobaladapt 10    -0.0144 0.5566  1.0000   -0.1020
    uav K=100|dirichlet0.05      twpa    dpscaffold 10    -0.0933 0.0371  0.1484   -0.8418
    uav  K=100|dirichlet0.1      twpa      dpfedavg 10    -0.1449 0.0039  0.0117   -0.9385
    uav  K=100|dirichlet0.1      twpa     dpfedprox 10    -0.1450 0.0020  0.0078   -0.9390
    uav  K=100|dirichlet0.1      twpa dpglobaladapt 10    -0.0662 0.4316  0.4316   -0.3353
    uav  K=100|dirichlet0.1      twpa    dpscaffold 10    -0.0831 0.1934  0.3867   -0.4604
    uav  K=100|dirichlet0.5      twpa      dpfedavg 10     0.0035 0.8457  1.0000    0.0423
    uav  K=100|dirichlet0.5      twpa     dpfedprox 10     0.0050 1.0000  1.0000    0.0606
    uav  K=100|dirichlet0.5      twpa dpglobaladapt 10     0.1322 0.0273  0.1094    0.8383
    uav  K=100|dirichlet0.5      twpa    dpscaffold 10    -0.0034 0.4922  1.0000   -0.0317
    uav  K=100|dirichlet1.0      twpa      dpfedavg 10     0.0393 0.1055  0.3164    0.5908
    uav  K=100|dirichlet1.0      twpa     dpfedprox 10     0.0419 0.1055  0.3164    0.6115
    uav  K=100|dirichlet1.0      twpa dpglobaladapt 10     0.2648 0.0020  0.0078    2.3070
    uav  K=100|dirichlet1.0      twpa    dpscaffold 10     0.0118 0.4316  0.4316    0.2214
    uav  K=100|pathological      twpa      dpfedavg 10     0.0003 0.7344  1.0000    0.0035
    uav  K=100|pathological      twpa     dpfedprox 10     0.0028 0.8203  1.0000    0.0296
    uav  K=100|pathological      twpa dpglobaladapt 10     0.1116 0.0645  0.2578    0.7305
    uav  K=100|pathological      twpa    dpscaffold 10    -0.1810 0.1602  0.4805   -0.5142
    uav  K=10|dirichlet0.05      twpa      dpfedavg 10     0.0972 0.0645  0.2578    0.7311
    uav  K=10|dirichlet0.05      twpa     dpfedprox 10     0.0986 0.0645  0.2578    0.7464
    uav  K=10|dirichlet0.05      twpa dpglobaladapt 10     0.0414 0.3750  0.7500    0.1834
    uav  K=10|dirichlet0.05      twpa    dpscaffold 10    -0.0460 1.0000  1.0000   -0.1979
    uav   K=10|dirichlet0.1      twpa      dpfedavg 10    -0.1195 0.0391  0.1172   -0.6900
    uav   K=10|dirichlet0.1      twpa     dpfedprox 10    -0.1160 0.0391  0.1172   -0.6728
    uav   K=10|dirichlet0.1      twpa dpglobaladapt 10    -0.0760 0.1289  0.1289   -0.5296
    uav   K=10|dirichlet0.1      twpa    dpscaffold 10    -0.2505 0.0020  0.0078   -1.1833
    uav   K=10|dirichlet0.5      twpa      dpfedavg 10     0.0114 0.5566  0.8633    0.2924
    uav   K=10|dirichlet0.5      twpa     dpfedprox 10     0.0157 0.4316  0.8633    0.3797
    uav   K=10|dirichlet0.5      twpa dpglobaladapt 10     0.1836 0.0137  0.0547    1.0734
    uav   K=10|dirichlet0.5      twpa    dpscaffold 10    -0.0901 0.1934  0.5801   -0.5454
    uav   K=10|dirichlet1.0      twpa      dpfedavg 10     0.0102 0.2324  0.3867    0.5958
    uav   K=10|dirichlet1.0      twpa     dpfedprox 10     0.0115 0.1934  0.3867    0.6602
    uav   K=10|dirichlet1.0      twpa dpglobaladapt 10     0.1935 0.0020  0.0078    1.0203
    uav   K=10|dirichlet1.0      twpa    dpscaffold 10     0.0243 0.0039  0.0117    1.1086
    uav   K=10|feature_skew      twpa      dpfedavg 10    -0.0263 0.6250  1.0000   -0.2050
    uav   K=10|feature_skew      twpa     dpfedprox 10    -0.0199 0.6250  1.0000   -0.1649
    uav   K=10|feature_skew      twpa dpglobaladapt 10    -0.0357 0.3750  1.0000   -0.3570
    uav   K=10|feature_skew      twpa    dpscaffold 10    -0.2183 0.0020  0.0078   -1.6797
    uav   K=10|pathological      twpa      dpfedavg 10     0.0021 0.9453  1.0000    0.0336
    uav   K=10|pathological      twpa     dpfedprox 10     0.0029 0.9453  1.0000    0.0476
    uav   K=10|pathological      twpa dpglobaladapt 10     0.0110 0.7344  1.0000    0.1955
    uav   K=10|pathological      twpa    dpscaffold 10    -0.1883 0.0059  0.0234   -1.3699
    uav  K=50|dirichlet0.05      twpa      dpfedavg 10     0.0019 1.0000  1.0000    0.0199
    uav  K=50|dirichlet0.05      twpa     dpfedprox 10     0.0032 0.9219  1.0000    0.0312
    uav  K=50|dirichlet0.05      twpa dpglobaladapt 10     0.0150 0.6250  1.0000    0.1112
    uav  K=50|dirichlet0.05      twpa    dpscaffold 10     0.0434 0.2754  1.0000    0.4064
    uav   K=50|dirichlet0.1      twpa      dpfedavg 10     0.1769 0.0371  0.1113    0.8614
    uav   K=50|dirichlet0.1      twpa     dpfedprox 10     0.1754 0.0371  0.1113    0.8481
    uav   K=50|dirichlet0.1      twpa dpglobaladapt 10     0.2049 0.0273  0.1094    0.9915
    uav   K=50|dirichlet0.1      twpa    dpscaffold 10     0.0753 0.3750  0.3750    0.3215
    uav   K=50|dirichlet0.5      twpa      dpfedavg 10     0.0548 0.1309  0.2617    0.5910
    uav   K=50|dirichlet0.5      twpa     dpfedprox 10     0.0557 0.1309  0.2617    0.5955
    uav   K=50|dirichlet0.5      twpa dpglobaladapt 10     0.1757 0.0137  0.0547    1.0739
    uav   K=50|dirichlet0.5      twpa    dpscaffold 10    -0.0610 0.0137  0.0547   -0.9340
    uav   K=50|dirichlet1.0      twpa      dpfedavg 10     0.0196 0.1309  0.3164    0.5892
    uav   K=50|dirichlet1.0      twpa     dpfedprox 10     0.0212 0.1055  0.3164    0.6141
    uav   K=50|dirichlet1.0      twpa dpglobaladapt 10     0.1942 0.0137  0.0547    1.2299
    uav   K=50|dirichlet1.0      twpa    dpscaffold 10     0.0071 0.4316  0.4316    0.1105
    uav    K=50|dropout=0.1      twpa      dpfedavg 10    -0.0535 0.3223  1.0000   -0.3502
    uav    K=50|dropout=0.1      twpa     dpfedprox 10    -0.0552 0.2754  1.0000   -0.3570
    uav    K=50|dropout=0.1      twpa dpglobaladapt 10    -0.0041 0.9219  1.0000   -0.0222
    uav    K=50|dropout=0.1      twpa    dpscaffold 10    -0.0227 0.6953  1.0000   -0.1220
    uav    K=50|dropout=0.3      twpa      dpfedavg 10     0.0572 0.1934  0.7734    0.2243
    uav    K=50|dropout=0.3      twpa     dpfedprox 10     0.0583 0.1934  0.7734    0.2302
    uav    K=50|dropout=0.3      twpa dpglobaladapt 10     0.0218 0.6250  0.8633    0.1366
    uav    K=50|dropout=0.3      twpa    dpscaffold 10     0.0404 0.4316  0.8633    0.2308
    uav    K=50|dropout=0.5      twpa      dpfedavg 10    -0.0448 0.6250  1.0000   -0.2043
    uav    K=50|dropout=0.5      twpa     dpfedprox 10    -0.0384 0.6250  1.0000   -0.1735
    uav    K=50|dropout=0.5      twpa dpglobaladapt 10     0.0845 0.0020  0.0078    0.9270
    uav    K=50|dropout=0.5      twpa    dpscaffold 10    -0.0849 0.2754  0.8262   -0.4207
    uav   K=50|pathological      twpa      dpfedavg 10    -0.0364 0.5469  1.0000   -0.2889
    uav   K=50|pathological      twpa     dpfedprox 10    -0.0342 0.5469  1.0000   -0.2716
    uav   K=50|pathological      twpa dpglobaladapt 10     0.0139 0.8457  1.0000    0.0475
    uav   K=50|pathological      twpa    dpscaffold 10    -0.1148 0.0840  0.3359   -0.5847


## Experiment 7

| dataset   | setting   | variant                    | worst_recall   | macro_f1      | far           | attack_success   | mal_weight   | rounds_run   |   n |
|:----------|:----------|:---------------------------|:---------------|:--------------|:--------------|:-----------------|:-------------|:-------------|----:|
| can       | mal=0.1   | dpfedavg                   | 26.34 ± 33.34  | 67.78 ± 16.67 | 15.76 ± 25.28 | 43.92 ± 32.60    | 0.00 ± 0.00  | 60 ± 0       |   5 |
| can       | mal=0.1   | twpa|wmax=2.0|robust=False | 20.83 ± 14.15  | 66.58 ± 16.92 | 23.24 ± 35.26 | 30.35 ± 29.04    | 10.39 ± 0.44 | 60 ± 0       |   5 |
| can       | mal=0.1   | twpa|wmax=2.0|robust=True  | 34.64 ± 34.87  | 71.96 ± 21.57 | 22.41 ± 37.93 | 30.11 ± 32.71    | 9.47 ± 1.07  | 60 ± 0       |   5 |
| can       | mal=0.1   | twpa|wmax=3.0|robust=False | 20.82 ± 14.14  | 66.58 ± 16.90 | 23.25 ± 35.26 | 30.37 ± 29.03    | 10.39 ± 0.44 | 60 ± 0       |   5 |
| can       | mal=0.1   | twpa|wmax=3.0|robust=True  | 34.76 ± 34.91  | 72.08 ± 21.45 | 22.71 ± 37.80 | 29.84 ± 32.64    | 9.45 ± 1.09  | 60 ± 0       |   5 |
| can       | mal=0.1   | twpa|wmax=5.0|robust=False | 20.73 ± 14.10  | 66.56 ± 16.88 | 23.23 ± 35.27 | 30.42 ± 29.15    | 10.39 ± 0.44 | 60 ± 0       |   5 |
| can       | mal=0.1   | twpa|wmax=5.0|robust=True  | 34.79 ± 34.92  | 72.09 ± 21.46 | 22.70 ± 37.81 | 29.81 ± 32.66    | 9.45 ± 1.09  | 60 ± 0       |   5 |
| can       | mal=0.2   | dpfedavg                   | 3.40 ± 7.39    | 65.85 ± 9.95  | 17.96 ± 25.87 | 87.04 ± 26.37    | 0.00 ± 0.00  | 60 ± 0       |   5 |
| can       | mal=0.2   | twpa|wmax=2.0|robust=False | 1.09 ± 2.11    | 64.02 ± 7.46  | 11.51 ± 13.00 | 81.07 ± 25.72    | 20.62 ± 0.96 | 60 ± 0       |   5 |
| can       | mal=0.2   | twpa|wmax=2.0|robust=True  | 2.43 ± 3.44    | 65.71 ± 8.53  | 8.00 ± 11.40  | 81.64 ± 24.30    | 19.29 ± 1.31 | 60 ± 0       |   5 |
| can       | mal=0.2   | twpa|wmax=3.0|robust=False | 1.10 ± 2.14    | 64.02 ± 7.49  | 11.50 ± 12.93 | 81.05 ± 25.75    | 20.62 ± 0.96 | 60 ± 0       |   5 |
| can       | mal=0.2   | twpa|wmax=3.0|robust=True  | 2.95 ± 3.33    | 65.86 ± 8.28  | 8.44 ± 11.17  | 80.36 ± 25.66    | 19.21 ± 1.30 | 60 ± 0       |   5 |
| can       | mal=0.2   | twpa|wmax=5.0|robust=False | 1.08 ± 2.09    | 64.04 ± 7.43  | 11.24 ± 13.20 | 81.64 ± 25.04    | 20.62 ± 0.96 | 60 ± 0       |   5 |
| can       | mal=0.2   | twpa|wmax=5.0|robust=True  | 2.83 ± 3.34    | 65.60 ± 8.76  | 8.15 ± 10.92  | 80.73 ± 25.24    | 19.20 ± 1.29 | 60 ± 0       |   5 |
| uav       | mal=0.1   | dpfedavg                   | 33.66 ± 24.90  | 64.02 ± 10.02 | 4.19 ± 1.42   | 28.45 ± 32.18    | 0.00 ± 0.00  | 60 ± 0       |   5 |
| uav       | mal=0.1   | twpa|wmax=2.0|robust=False | 29.43 ± 24.32  | 64.94 ± 8.59  | 5.43 ± 2.69   | 29.00 ± 34.78    | 10.14 ± 0.42 | 60 ± 0       |   5 |
| uav       | mal=0.1   | twpa|wmax=2.0|robust=True  | 23.76 ± 25.42  | 54.60 ± 21.21 | 4.13 ± 2.58   | 37.47 ± 41.65    | 10.85 ± 1.36 | 60 ± 0       |   5 |
| uav       | mal=0.1   | twpa|wmax=3.0|robust=False | 29.43 ± 24.32  | 64.94 ± 8.59  | 5.43 ± 2.69   | 29.00 ± 34.78    | 10.14 ± 0.42 | 60 ± 0       |   5 |
| uav       | mal=0.1   | twpa|wmax=3.0|robust=True  | 23.68 ± 25.45  | 54.60 ± 21.21 | 4.08 ± 2.51   | 37.57 ± 41.71    | 10.85 ± 1.36 | 60 ± 0       |   5 |
| uav       | mal=0.1   | twpa|wmax=5.0|robust=False | 29.44 ± 24.31  | 64.95 ± 8.58  | 5.43 ± 2.69   | 28.98 ± 34.76    | 10.14 ± 0.42 | 60 ± 0       |   5 |
| uav       | mal=0.1   | twpa|wmax=5.0|robust=True  | 23.76 ± 25.42  | 54.60 ± 21.20 | 4.13 ± 2.58   | 37.47 ± 41.65    | 10.85 ± 1.36 | 60 ± 0       |   5 |
| uav       | mal=0.2   | dpfedavg                   | 16.26 ± 22.58  | 58.51 ± 13.22 | 7.68 ± 7.17   | 51.69 ± 31.85    | 0.00 ± 0.00  | 60 ± 0       |   5 |
| uav       | mal=0.2   | twpa|wmax=2.0|robust=False | 17.15 ± 23.38  | 58.30 ± 13.31 | 8.90 ± 12.42  | 53.34 ± 29.52    | 20.18 ± 0.39 | 60 ± 0       |   5 |
| uav       | mal=0.2   | twpa|wmax=2.0|robust=True  | 22.40 ± 27.27  | 59.80 ± 12.86 | 5.09 ± 4.07   | 51.32 ± 30.69    | 19.16 ± 1.16 | 60 ± 0       |   5 |
| uav       | mal=0.2   | twpa|wmax=3.0|robust=False | 17.13 ± 23.37  | 58.29 ± 13.31 | 8.90 ± 12.42  | 53.34 ± 29.51    | 20.18 ± 0.39 | 60 ± 0       |   5 |
| uav       | mal=0.2   | twpa|wmax=3.0|robust=True  | 22.41 ± 27.26  | 59.79 ± 12.87 | 4.88 ± 3.64   | 51.40 ± 30.82    | 19.10 ± 1.24 | 60 ± 0       |   5 |
| uav       | mal=0.2   | twpa|wmax=5.0|robust=False | 17.13 ± 23.37  | 58.29 ± 13.31 | 8.90 ± 12.42  | 53.34 ± 29.51    | 20.18 ± 0.39 | 60 ± 0       |   5 |
| uav       | mal=0.2   | twpa|wmax=5.0|robust=True  | 22.41 ± 27.26  | 59.79 ± 12.87 | 4.88 ± 3.64   | 51.42 ± 30.85    | 19.10 ± 1.24 | 60 ± 0       |   5 |



## Experiment 8

| dataset   | setting       | variant   | worst_recall   | macro_f1      | far           | attack_success   | oh_client_time_s   | rounds_run   |   n |
|:----------|:--------------|:----------|:---------------|:--------------|:--------------|:-----------------|:-------------------|:-------------|----:|
| can       | overhead|cuda | dpfedavg  | 9.79 ± 10.31   | 45.03 ± 14.63 | 62.15 ± 40.57 | nan ± 0.00       | 0.3746 ± 0.0096    | 20 ± 0       |   3 |
| can       | overhead|cuda | twpa      | 20.08 ± 31.63  | 48.16 ± 26.79 | 68.18 ± 27.62 | nan ± 0.00       | 0.3758 ± 0.0094    | 20 ± 0       |   3 |
| uav       | overhead|cuda | dpfedavg  | 17.75 ± 19.36  | 56.04 ± 8.23  | 17.16 ± 7.43  | nan ± 0.00       | 0.17 ± 0.0023      | 20 ± 0       |   3 |
| uav       | overhead|cuda | twpa      | 18.57 ± 22.65  | 55.22 ± 11.77 | 16.71 ± 6.41  | nan ± 0.00       | 0.1701 ± 0.0019    | 20 ± 0       |   3 |



Worst-class recall significance (reference minus other; Wilcoxon, Holm):


dataset       setting reference    other  n  mean_diff    p  p_holm  cohen_dz
    can overhead|cuda      twpa dpfedavg  3     0.1029 0.75    0.75    0.4573
    uav overhead|cuda      twpa dpfedavg  3     0.0082 1.00    1.00    0.0296


## Experiment 9

| dataset   | setting   | variant   | worst_recall   | macro_f1      | far           | attack_success   | mia_auc         | rounds_run   |   n |
|:----------|:----------|:----------|:---------------|:--------------|:--------------|:-----------------|:----------------|:-------------|----:|
| can       | eps=4     | dpfedavg  | 26.96 ± 29.62  | 67.06 ± 18.12 | 39.29 ± 42.03 | nan ± 0.00       | 0.5149 ± 0.014  | 60 ± 0       |   5 |
| can       | eps=4     | twpa      | 8.77 ± 4.59    | 54.25 ± 18.43 | 65.31 ± 38.57 | nan ± 0.00       | 0.5008 ± 0.022  | 60 ± 0       |   5 |
| can       | eps=8     | dpfedavg  | 42.97 ± 33.17  | 77.03 ± 16.03 | 26.38 ± 33.69 | nan ± 0.00       | 0.5164 ± 0.0066 | 60 ± 0       |   5 |
| can       | eps=8     | twpa      | 21.71 ± 11.71  | 66.78 ± 10.84 | 48.36 ± 36.40 | nan ± 0.00       | 0.4993 ± 0.037  | 60 ± 0       |   5 |
| can       | eps=inf   | fedavg    | 99.62 ± 0.50   | 99.92 ± 0.10  | 0.01 ± 0.01   | nan ± 0.00       | 0.4923 ± 0.013  | 60 ± 0       |   5 |
| uav       | eps=4     | dpfedavg  | 46.20 ± 8.39   | 68.23 ± 4.51  | 13.26 ± 6.39  | nan ± 0.00       | 0.4945 ± 0.008  | 60 ± 0       |   5 |
| uav       | eps=4     | twpa      | 30.74 ± 24.32  | 62.63 ± 10.75 | 18.35 ± 17.38 | nan ± 0.00       | 0.4965 ± 0.0059 | 60 ± 0       |   5 |
| uav       | eps=8     | dpfedavg  | 45.08 ± 9.15   | 68.79 ± 3.06  | 12.30 ± 4.24  | nan ± 0.00       | 0.4947 ± 0.0075 | 60 ± 0       |   5 |
| uav       | eps=8     | twpa      | 31.79 ± 23.04  | 64.26 ± 9.73  | 14.07 ± 7.74  | nan ± 0.00       | 0.4958 ± 0.0064 | 60 ± 0       |   5 |
| uav       | eps=inf   | fedavg    | 66.43 ± 5.70   | 82.16 ± 2.80  | 5.47 ± 3.10   | nan ± 0.00       | 0.4922 ± 0.0064 | 60 ± 0       |   5 |



Worst-class recall significance (reference minus other; Wilcoxon, Holm):


dataset setting reference    other  n  mean_diff      p  p_holm  cohen_dz
    can   eps=4      twpa dpfedavg  5    -0.1819 0.1250  0.1250   -0.6927
    can   eps=8      twpa dpfedavg  5    -0.2127 0.1875  0.1875   -0.8810
    uav   eps=4      twpa dpfedavg  5    -0.1545 0.0625  0.0625   -0.7988
    uav   eps=8      twpa dpfedavg  5    -0.1329 0.1250  0.1250   -0.7574
