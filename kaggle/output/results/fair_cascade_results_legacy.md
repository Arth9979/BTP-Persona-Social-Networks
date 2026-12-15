# Fair Cascade Benchmark

**Generated:** 2026-11-13T15:53:35.795133  
**Direction:** legacy  
**Graph (shared by all models):** 19996 users, 430460 edges  
**Cascades:** 150 evaluation, 100 calibration (disjoint), out of 18546 usable  
**Actual size (participants in graph):** mean 3.49, median 3.0; on average 56.3% of a cascade's participants are in the graph  
**Simulations per cascade:** 30; seed 42; intervals are bootstrap 95% over cascades (2000 resamples)

| Method | MAE | F1 | Precision | Recall | Mean pred. size | Size corr. |
|---|---|---|---|---|---|---|
| Seed only | 2.49 [2.05, 2.98] | 0.579 [0.540, 0.621] | 1.000 [1.000, 1.000] | 0.462 [0.418, 0.512] | 1.00 | n/a |
| Seed + 1 hop | 35.91 [29.69, 42.87] | 0.099 [0.086, 0.113] | 0.072 [0.058, 0.088] | 0.497 [0.453, 0.548] | 39.05 | -0.037 |
| IC (p=0.1, untuned) | 11641.85 [11060.23, 12204.99] | 0.078 [0.045, 0.115] | 0.130 [0.080, 0.187] | 0.874 [0.833, 0.912] | 11645.26 | -0.078 |
| IC (p=0.002, tuned) | 2.42 [1.98, 2.91] | 0.579 [0.540, 0.621] | 1.000 [1.000, 1.000] | 0.462 [0.418, 0.512] | 1.13 | -0.054 |
| LT (threshold=0.15) | 10.99 [4.30, 20.81] | 0.403 [0.363, 0.444] | 0.618 [0.554, 0.680] | 0.467 [0.421, 0.518] | 10.93 | -0.019 |
| S-NEM v3 (fixed topic vector) | 2.49 [2.05, 2.98] | 0.579 [0.540, 0.621] | 1.000 [1.000, 1.000] | 0.462 [0.418, 0.512] | 1.02 | -0.036 |
| S-NEM v3 (root-comment vector) | 2.47 [2.03, 2.94] | 0.579 [0.540, 0.621] | 1.000 [1.000, 1.000] | 0.462 [0.418, 0.512] | 1.04 | 0.006 |

## Difference to "Seed only" (paired bootstrap)

A method beats the trivial baseline only if the F1 interval is entirely above 0 (or the MAE interval entirely below 0).

| Method | F1 difference | MAE difference |
|---|---|---|
| Seed + 1 hop | -0.480 [-0.525, -0.439] | 33.42 [27.21, 40.49] |
| IC (p=0.1, untuned) | -0.501 [-0.552, -0.451] | 11639.36 [11057.44, 12202.53] |
| IC (p=0.002, tuned) | 0.000 [0.000, 0.000] | -0.07 [-0.11, -0.03] |
| LT (threshold=0.15) | -0.176 [-0.218, -0.140] | 8.50 [1.80, 18.27] |
| S-NEM v3 (fixed topic vector) | 0.000 [0.000, 0.000] | -0.00 [-0.01, 0.01] |
| S-NEM v3 (root-comment vector) | 0.000 [0.000, 0.000] | -0.03 [-0.06, -0.01] |

## IC calibration (calibration cascades only)

| p | MAE |
|---|---|
| 0.0005 | 2.91 |
| 0.001 | 2.90 |
| 0.002 | 2.88 |
| 0.005 | 2.94 |
| 0.01 | 7.19 |
| 0.02 | 101.68 |
| 0.05 | 3772.58 |
| 0.1 | 12734.32 |
| 0.2 | 17845.10 |

Tuned p = 0.002
