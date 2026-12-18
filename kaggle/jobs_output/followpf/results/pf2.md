# Calibrated Cascade Benchmark

**Generated:** 2026-12-18T08:54:30.385958  
**Graph (shared by all models):** 3428 users, 18002 edges  
**Cascades:** 78 calibration (25-27 May), 77 evaluation (28-31 May), out of 155 usable  
**Actual size in graph (evaluation):** mean 32.04, median 17; 77 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 31.04 [23.80, 39.53] | 0.133 [0.107, 0.162] | 0.500 [0.500, 0.500] | 0.0111 [0.0087, 0.0137] | 0.030 [0.020, 0.040] | 1.00 | n/a |
| Constant size (calibration median) | 21.68 [15.39, 29.34] | n/a | n/a | n/a | n/a | 18.50 | n/a |
| Constant size (calibration mean) | 24.07 [18.65, 30.47] | n/a | n/a | n/a | n/a | 30.23 | nan |
| IC (p=0.05, calibrated) | 28.82 [21.89, 37.01] | 0.133 [0.107, 0.162] | 0.497 [0.486, 0.506] | 0.0106 [0.0085, 0.0132] | 0.014 [0.009, 0.021] | 10.50 | 0.069 |
| S-NEM v3, original settings, fixed topic vector | 31.03 [23.80, 39.53] | 0.133 [0.107, 0.162] | 0.499 [0.499, 0.500] | 0.0110 [0.0086, 0.0139] | 0.026 [0.019, 0.036] | 1.01 | 0.117 |
| S-NEM v3, original settings, root-comment vector | 31.04 [23.80, 39.53] | 0.133 [0.107, 0.162] | 0.500 [0.499, 0.502] | 0.0116 [0.0093, 0.0144] | 0.040 [0.027, 0.055] | 1.00 | 0.103 |
| S-NEM v3, calibrated (network only) | 55.78 [37.40, 74.62] | 0.130 [0.105, 0.159] | 0.512 [0.502, 0.522] | 0.0112 [0.0088, 0.0137] | 0.028 [0.020, 0.037] | 49.95 | 0.115 |
| S-NEM v3 + feed exposure, calibrated | 21.98 [16.55, 27.89] | 0.138 [0.113, 0.165] | 0.764 [0.731, 0.796] | 0.1726 [0.1289, 0.2200] | 0.321 [0.264, 0.379] | 26.32 | 0.152 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 141.99 [124.01, 159.89] | 0.151 [0.122, 0.181] | 0.711 [0.675, 0.746] | 0.1582 [0.1198, 0.1975] | 0.278 [0.220, 0.338] | 173.36 | 0.129 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 22.49 [16.85, 28.85] | 0.139 [0.113, 0.169] | 0.764 [0.732, 0.796] | 0.1704 [0.1281, 0.2163] | 0.322 [0.264, 0.379] | 23.44 | 0.093 |
| Content similarity only (ranking) | n/a | n/a | 0.723 [0.692, 0.755] | 0.0905 [0.0554, 0.1344] | 0.203 [0.153, 0.258] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.725 [0.691, 0.757] | 0.1749 [0.1334, 0.2187] | 0.289 [0.233, 0.348] | n/a | n/a |
| Constant size (calibration median comment count) | 23.36 [17.88, 30.01] | n/a | n/a | n/a | n/a | 27.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 2.22 [-0.28, 4.58] | 0.003 [-0.006, 0.014] | 0.0005 [-0.0008, 0.0017] | 0.016 [0.005, 0.027] |
| Constant size (calibration median) | -7.14 [-9.88, -4.52] | n/a | n/a | n/a |
| Constant size (calibration mean) | -4.74 [-8.99, -0.57] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 2.21 [-0.29, 4.58] | 0.003 [-0.007, 0.013] | 0.0003 [-0.0010, 0.0016] | 0.012 [0.001, 0.023] |
| S-NEM v3, original settings, root-comment vector | 2.22 [-0.28, 4.58] | 0.003 [-0.006, 0.014] | 0.0010 [-0.0006, 0.0025] | 0.026 [0.011, 0.042] |
| S-NEM v3, calibrated (network only) | 26.96 [11.41, 44.11] | 0.015 [0.004, 0.027] | 0.0005 [-0.0008, 0.0017] | 0.014 [0.003, 0.025] |
| S-NEM v3 + feed exposure, calibrated | -6.84 [-11.31, -2.22] | 0.267 [0.237, 0.298] | 0.1619 [0.1199, 0.2085] | 0.307 [0.250, 0.366] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 113.17 [92.79, 133.55] | 0.214 [0.182, 0.245] | 0.1475 [0.1103, 0.1869] | 0.263 [0.206, 0.324] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -6.32 [-10.02, -2.59] | 0.267 [0.237, 0.298] | 0.1598 [0.1189, 0.2047] | 0.307 [0.250, 0.366] |
| Content similarity only (ranking) | n/a | 0.226 [0.196, 0.257] | 0.0799 [0.0449, 0.1237] | 0.189 [0.139, 0.243] |
| Subreddit activity only (ranking) | n/a | 0.228 [0.196, 0.260] | 0.1642 [0.1228, 0.2071] | 0.274 [0.219, 0.334] |
| Constant size (calibration median comment count) | -5.46 [-9.34, -1.71] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.36 [-11.46, -7.18] | n/a | n/a | n/a |
| Constant size (calibration mean) | -6.97 [-11.29, -2.88] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | -2.22 [-4.58, 0.28] | -0.003 [-0.014, 0.006] | -0.0005 [-0.0017, 0.0008] | -0.016 [-0.027, -0.005] |
| S-NEM v3, original settings, fixed topic vector | -0.01 [-0.01, -0.00] | -0.001 [-0.001, -0.000] | -0.0002 [-0.0012, 0.0009] | -0.003 [-0.016, 0.009] |
| S-NEM v3, original settings, root-comment vector | -0.00 [-0.01, -0.00] | 0.000 [-0.001, 0.002] | 0.0005 [-0.0006, 0.0016] | 0.010 [-0.006, 0.028] |
| S-NEM v3, calibrated (network only) | 24.74 [9.54, 41.57] | 0.012 [0.002, 0.022] | 0.0001 [-0.0008, 0.0008] | -0.002 [-0.015, 0.011] |
| S-NEM v3 + feed exposure, calibrated | -9.06 [-13.51, -4.59] | 0.264 [0.231, 0.296] | 0.1615 [0.1192, 0.2081] | 0.292 [0.234, 0.351] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 110.95 [90.09, 131.97] | 0.211 [0.175, 0.246] | 0.1471 [0.1094, 0.1860] | 0.248 [0.190, 0.310] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -8.54 [-12.18, -4.96] | 0.264 [0.232, 0.296] | 0.1593 [0.1185, 0.2044] | 0.292 [0.234, 0.351] |
| Content similarity only (ranking) | n/a | 0.223 [0.192, 0.255] | 0.0794 [0.0447, 0.1228] | 0.173 [0.125, 0.228] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.191, 0.257] | 0.1638 [0.1225, 0.2070] | 0.259 [0.204, 0.318] |
| Constant size (calibration median comment count) | -7.68 [-11.42, -3.98] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 9.06 [4.59, 13.51] | -0.264 [-0.296, -0.231] | -0.1615 [-0.2081, -0.1192] | -0.292 [-0.351, -0.234] |
| Constant size (calibration median) | -0.30 [-3.47, 2.97] | n/a | n/a | n/a |
| Constant size (calibration mean) | 2.10 [-0.82, 4.93] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 6.84 [2.22, 11.31] | -0.267 [-0.298, -0.237] | -0.1619 [-0.2085, -0.1199] | -0.307 [-0.366, -0.250] |
| S-NEM v3, original settings, fixed topic vector | 9.05 [4.58, 13.50] | -0.265 [-0.296, -0.232] | -0.1616 [-0.2085, -0.1195] | -0.295 [-0.354, -0.236] |
| S-NEM v3, original settings, root-comment vector | 9.06 [4.58, 13.51] | -0.264 [-0.296, -0.231] | -0.1610 [-0.2078, -0.1183] | -0.281 [-0.342, -0.219] |
| S-NEM v3, calibrated (network only) | 33.80 [18.06, 51.21] | -0.252 [-0.284, -0.220] | -0.1614 [-0.2083, -0.1189] | -0.293 [-0.351, -0.239] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 120.01 [100.21, 139.07] | -0.053 [-0.087, -0.023] | -0.0144 [-0.0632, 0.0293] | -0.044 [-0.096, 0.000] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.52 [-1.70, 2.70] | -0.000 [-0.002, 0.002] | -0.0021 [-0.0059, 0.0006] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.041 [-0.051, -0.032] | -0.0821 [-0.1076, -0.0562] | -0.119 [-0.167, -0.071] |
| Subreddit activity only (ranking) | n/a | -0.039 [-0.075, -0.009] | 0.0023 [-0.0475, 0.0470] | -0.033 [-0.087, 0.012] |
| Constant size (calibration median comment count) | 1.38 [-1.45, 4.11] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.057 [0.044, 0.071] | 76.47 [60.60, 94.79] |
| Constant size (calibration median) | n/a | 60.88 [44.99, 79.00] |
| Constant size (calibration mean) | n/a | 54.03 [39.15, 71.44] |
| IC (p=0.05, calibrated) | 0.057 [0.044, 0.071] | 70.17 [54.40, 88.70] |
| S-NEM v3, original settings, fixed topic vector | 0.057 [0.044, 0.071] | 76.46 [60.59, 94.78] |
| S-NEM v3, original settings, root-comment vector | 0.057 [0.044, 0.071] | 76.46 [60.60, 94.79] |
| S-NEM v3, calibrated (network only) | 0.056 [0.044, 0.070] | 79.01 [62.30, 97.31] |
| S-NEM v3 + feed exposure, calibrated | 0.060 [0.048, 0.073] | 57.26 [43.06, 74.02] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.068 [0.054, 0.083] | 114.97 [98.26, 132.62] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.060 [0.047, 0.074] | 58.97 [44.35, 76.45] |
| Constant size (calibration median comment count) | n/a | 55.34 [40.25, 73.12] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.03, 'beta_feed': 0.0, 'alpha': 10.0, 'theta': 0.5, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.01, 'beta_feed': 0.1, 'alpha': 10.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 123.350 | 20.1 | 0.810 |
| 0.001 | 116.734 | 24.0 | 0.810 |
| 0.003 | 115.483 | 24.6 | 0.810 |
| 0.01 | 113.250 | 26.0 | 0.809 |
| 0.03 | 117.338 | 30.9 | 0.807 |
| 0.1 | 147.907 | 48.8 | 0.803 |
| 0.3 | 238.417 | 91.3 | 0.795 |
| 1.0 | 847.944 | 259.5 | 0.782 |
