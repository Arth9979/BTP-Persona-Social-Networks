# Fair Cascade Benchmark

**Generated:** 2026-11-13T15:45:11.896857  
**Direction:** reply  
**Graph (shared by all models):** 19996 users, 430460 edges  
**Cascades:** 150 evaluation, 100 calibration (disjoint), out of 18546 usable  
**Actual size (participants in graph):** mean 3.49, median 3.0; on average 56.3% of a cascade's participants are in the graph  
**Simulations per cascade:** 30; seed 42; intervals are bootstrap 95% over cascades (2000 resamples)

| Method | MAE | F1 | Precision | Recall | Mean pred. size | Size corr. |
|---|---|---|---|---|---|---|
| Seed only | 2.49 [2.05, 2.98] | 0.579 [0.540, 0.621] | 1.000 [1.000, 1.000] | 0.462 [0.418, 0.512] | 1.00 | n/a |
| Seed + 1 hop | 45.87 [36.89, 57.36] | 0.088 [0.077, 0.099] | 0.059 [0.047, 0.075] | 0.523 [0.475, 0.575] | 49.23 | 0.004 |
| IC (p=0.1, untuned) | 12340.72 [11783.51, 12882.69] | 0.053 [0.026, 0.087] | 0.087 [0.047, 0.134] | 0.912 [0.878, 0.943] | 12344.19 | 0.012 |
| IC (p=0.005, tuned) | 2.33 [1.88, 2.80] | 0.579 [0.540, 0.621] | 1.000 [1.000, 1.000] | 0.462 [0.418, 0.512] | 1.68 | -0.014 |
| LT (threshold=0.15) | 14.21 [5.01, 29.90] | 0.382 [0.344, 0.423] | 0.549 [0.488, 0.611] | 0.471 [0.424, 0.522] | 14.57 | -0.039 |
| S-NEM v3 (fixed topic vector) | 2.46 [2.02, 2.95] | 0.579 [0.540, 0.621] | 1.000 [1.000, 1.000] | 0.462 [0.418, 0.512] | 1.05 | -0.024 |
| S-NEM v3 (root-comment vector) | 2.45 [2.01, 2.94] | 0.579 [0.540, 0.621] | 1.000 [1.000, 1.000] | 0.462 [0.418, 0.512] | 1.10 | 0.003 |

## Difference to "Seed only" (paired bootstrap)

A method beats the trivial baseline only if the F1 interval is entirely above 0 (or the MAE interval entirely below 0).

| Method | F1 difference | MAE difference |
|---|---|---|
| Seed + 1 hop | -0.492 [-0.535, -0.452] | 43.38 [34.47, 54.82] |
| IC (p=0.1, untuned) | -0.526 [-0.575, -0.478] | 12338.23 [11780.68, 12880.10] |
| IC (p=0.005, tuned) | 0.000 [0.000, 0.000] | -0.16 [-0.33, 0.04] |
| LT (threshold=0.15) | -0.197 [-0.239, -0.160] | 11.72 [2.55, 27.58] |
| S-NEM v3 (fixed topic vector) | 0.000 [0.000, 0.000] | -0.03 [-0.06, 0.00] |
| S-NEM v3 (root-comment vector) | 0.000 [0.000, 0.000] | -0.04 [-0.09, 0.01] |

## IC calibration (calibration cascades only)

| p | MAE |
|---|---|
| 0.0005 | 2.91 |
| 0.001 | 2.88 |
| 0.002 | 2.85 |
| 0.005 | 2.81 |
| 0.01 | 7.39 |
| 0.02 | 120.59 |
| 0.05 | 4236.49 |
| 0.1 | 13533.54 |
| 0.2 | 18037.96 |

Tuned p = 0.005
