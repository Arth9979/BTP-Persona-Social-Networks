# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T09:06:52.614323  
**Graph (shared by all models):** 3428 users, 18002 edges  
**Cascades:** 78 calibration (25-27 May), 77 evaluation (28-31 May), out of 155 usable  
**Actual size in graph (evaluation):** mean 32.04, median 17; 77 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 31.04 [23.61, 39.44] | 0.133 [0.108, 0.163] | 0.500 [0.500, 0.500] | 0.0111 [0.0086, 0.0138] | 0.029 [0.021, 0.039] | 1.00 | n/a |
| Constant size (calibration median) | 21.68 [15.16, 29.20] | n/a | n/a | n/a | n/a | 18.50 | n/a |
| Constant size (calibration mean) | 24.07 [18.84, 30.29] | n/a | n/a | n/a | n/a | 30.23 | nan |
| IC (p=0.05, calibrated) | 27.79 [20.86, 35.98] | 0.133 [0.108, 0.163] | 0.494 [0.481, 0.505] | 0.0099 [0.0077, 0.0124] | 0.022 [0.014, 0.031] | 11.39 | 0.083 |
| S-NEM v3, original settings, fixed topic vector | 31.03 [23.60, 39.42] | 0.133 [0.108, 0.163] | 0.500 [0.499, 0.500] | 0.0111 [0.0086, 0.0140] | 0.029 [0.019, 0.039] | 1.01 | 0.105 |
| S-NEM v3, original settings, root-comment vector | 31.04 [23.61, 39.43] | 0.133 [0.108, 0.163] | 0.500 [0.499, 0.500] | 0.0121 [0.0095, 0.0152] | 0.032 [0.022, 0.042] | 1.00 | 0.098 |
| S-NEM v3, calibrated (network only) | 36.24 [26.12, 47.58] | 0.131 [0.106, 0.160] | 0.497 [0.488, 0.504] | 0.0105 [0.0081, 0.0130] | 0.021 [0.013, 0.031] | 17.63 | 0.049 |
| S-NEM v3 + feed exposure, calibrated | 26.20 [21.08, 32.26] | 0.144 [0.113, 0.181] | 0.747 [0.715, 0.778] | 0.1285 [0.0907, 0.1723] | 0.295 [0.241, 0.354] | 38.66 | 0.148 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 766.70 [678.83, 864.18] | 0.141 [0.113, 0.175] | 0.676 [0.642, 0.709] | 0.0933 [0.0705, 0.1186] | 0.201 [0.156, 0.250] | 798.74 | 0.172 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 25.59 [20.82, 30.99] | 0.133 [0.108, 0.163] | 0.748 [0.716, 0.778] | 0.1295 [0.0924, 0.1726] | 0.306 [0.252, 0.364] | 34.46 | 0.235 |
| Content similarity only (ranking) | n/a | n/a | 0.723 [0.693, 0.754] | 0.0894 [0.0547, 0.1325] | 0.200 [0.154, 0.253] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.725 [0.693, 0.756] | 0.1721 [0.1315, 0.2151] | 0.290 [0.234, 0.348] | n/a | n/a |
| Constant size (calibration median comment count) | 23.36 [18.01, 29.76] | n/a | n/a | n/a | n/a | 27.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.25 [0.30, 6.33] | 0.006 [-0.005, 0.019] | 0.0012 [0.0003, 0.0021] | 0.007 [-0.006, 0.019] |
| Constant size (calibration median) | -6.10 [-9.32, -3.04] | n/a | n/a | n/a |
| Constant size (calibration mean) | -3.71 [-8.15, 0.57] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 3.25 [0.30, 6.32] | 0.006 [-0.006, 0.018] | 0.0012 [0.0003, 0.0023] | 0.006 [-0.004, 0.017] |
| S-NEM v3, original settings, root-comment vector | 3.25 [0.30, 6.32] | 0.006 [-0.006, 0.018] | 0.0022 [0.0007, 0.0042] | 0.009 [-0.004, 0.023] |
| S-NEM v3, calibrated (network only) | 8.46 [2.61, 16.24] | 0.003 [-0.006, 0.012] | 0.0005 [-0.0002, 0.0013] | -0.001 [-0.013, 0.011] |
| S-NEM v3 + feed exposure, calibrated | -1.58 [-8.13, 4.77] | 0.253 [0.223, 0.284] | 0.1186 [0.0817, 0.1619] | 0.273 [0.217, 0.333] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 738.91 [650.76, 835.66] | 0.182 [0.151, 0.213] | 0.0834 [0.0606, 0.1084] | 0.179 [0.134, 0.226] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -2.20 [-7.77, 2.82] | 0.254 [0.224, 0.285] | 0.1196 [0.0828, 0.1620] | 0.283 [0.229, 0.344] |
| Content similarity only (ranking) | n/a | 0.230 [0.199, 0.261] | 0.0795 [0.0452, 0.1222] | 0.178 [0.130, 0.232] |
| Subreddit activity only (ranking) | n/a | 0.231 [0.199, 0.261] | 0.1622 [0.1223, 0.2048] | 0.267 [0.213, 0.324] |
| Constant size (calibration median comment count) | -4.43 [-8.55, -0.56] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.36 [-11.40, -7.11] | n/a | n/a | n/a |
| Constant size (calibration mean) | -6.97 [-11.25, -2.68] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | -3.25 [-6.33, -0.30] | -0.006 [-0.019, 0.005] | -0.0012 [-0.0021, -0.0003] | -0.007 [-0.019, 0.006] |
| S-NEM v3, original settings, fixed topic vector | -0.01 [-0.02, -0.00] | -0.000 [-0.001, 0.000] | 0.0001 [-0.0012, 0.0013] | -0.001 [-0.014, 0.014] |
| S-NEM v3, original settings, root-comment vector | -0.00 [-0.01, -0.00] | -0.000 [-0.001, -0.000] | 0.0010 [-0.0008, 0.0031] | 0.002 [-0.011, 0.016] |
| S-NEM v3, calibrated (network only) | 5.20 [-1.29, 14.45] | -0.003 [-0.012, 0.004] | -0.0006 [-0.0017, 0.0004] | -0.008 [-0.022, 0.005] |
| S-NEM v3 + feed exposure, calibrated | -4.84 [-12.03, 2.53] | 0.247 [0.215, 0.278] | 0.1174 [0.0805, 0.1607] | 0.266 [0.211, 0.324] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 735.66 [647.46, 831.73] | 0.176 [0.142, 0.209] | 0.0822 [0.0593, 0.1075] | 0.172 [0.128, 0.218] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -5.45 [-10.56, -0.42] | 0.248 [0.216, 0.278] | 0.1184 [0.0818, 0.1610] | 0.276 [0.222, 0.335] |
| Content similarity only (ranking) | n/a | 0.223 [0.193, 0.254] | 0.0783 [0.0444, 0.1207] | 0.171 [0.123, 0.224] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.193, 0.256] | 0.1610 [0.1213, 0.2034] | 0.260 [0.205, 0.319] |
| Constant size (calibration median comment count) | -7.68 [-11.47, -3.94] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 4.84 [-2.53, 12.03] | -0.247 [-0.278, -0.215] | -0.1174 [-0.1607, -0.0805] | -0.266 [-0.324, -0.211] |
| Constant size (calibration median) | -4.52 [-10.56, 1.36] | n/a | n/a | n/a |
| Constant size (calibration mean) | -2.13 [-6.98, 2.24] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 1.58 [-4.77, 8.13] | -0.253 [-0.284, -0.223] | -0.1186 [-0.1619, -0.0817] | -0.273 [-0.333, -0.217] |
| S-NEM v3, original settings, fixed topic vector | 4.83 [-2.54, 12.01] | -0.247 [-0.278, -0.216] | -0.1173 [-0.1605, -0.0800] | -0.266 [-0.326, -0.211] |
| S-NEM v3, original settings, root-comment vector | 4.83 [-2.53, 12.02] | -0.247 [-0.278, -0.216] | -0.1164 [-0.1596, -0.0795] | -0.263 [-0.323, -0.208] |
| S-NEM v3, calibrated (network only) | 10.04 [1.94, 19.61] | -0.250 [-0.281, -0.219] | -0.1180 [-0.1612, -0.0814] | -0.274 [-0.334, -0.220] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 740.50 [652.45, 836.32] | -0.071 [-0.104, -0.038] | -0.0352 [-0.0826, 0.0046] | -0.094 [-0.142, -0.053] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.61 [-4.87, 3.09] | 0.001 [-0.001, 0.002] | 0.0010 [-0.0011, 0.0031] | 0.010 [0.004, 0.019] |
| Content similarity only (ranking) | n/a | -0.023 [-0.030, -0.018] | -0.0391 [-0.0520, -0.0271] | -0.095 [-0.138, -0.055] |
| Subreddit activity only (ranking) | n/a | -0.022 [-0.056, 0.009] | 0.0436 [-0.0103, 0.0899] | -0.005 [-0.062, 0.041] |
| Constant size (calibration median comment count) | -2.84 [-7.91, 1.88] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.057 [0.044, 0.071] | 76.47 [60.22, 94.81] |
| Constant size (calibration median) | n/a | 60.88 [44.80, 79.11] |
| Constant size (calibration mean) | n/a | 54.03 [38.70, 71.74] |
| IC (p=0.05, calibrated) | 0.057 [0.044, 0.071] | 69.08 [52.87, 87.23] |
| S-NEM v3, original settings, fixed topic vector | 0.057 [0.044, 0.071] | 76.46 [60.21, 94.80] |
| S-NEM v3, original settings, root-comment vector | 0.057 [0.044, 0.071] | 76.46 [60.22, 94.81] |
| S-NEM v3, calibrated (network only) | 0.056 [0.044, 0.071] | 73.11 [56.32, 91.68] |
| S-NEM v3 + feed exposure, calibrated | 0.065 [0.047, 0.088] | 52.32 [38.58, 68.52] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.078 [0.062, 0.097] | 721.34 [633.04, 817.92] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.057 [0.044, 0.071] | 52.62 [38.32, 69.21] |
| Constant size (calibration median comment count) | n/a | 55.34 [39.89, 73.33] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 1.0, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 0.0, 'influence_power': 1.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.02}
- S-NEM + feed exposure: {'beta_0': 0.1, 'beta_feed': 0.13, 'alpha': 10.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 0.5, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 126.338 | 28.8 | 0.785 |
| 0.001 | 123.641 | 30.7 | 0.785 |
| 0.003 | 123.853 | 31.1 | 0.785 |
| 0.01 | 120.580 | 31.9 | 0.785 |
| 0.03 | 121.450 | 33.6 | 0.785 |
| 0.1 | 118.290 | 43.9 | 0.784 |
| 0.3 | 123.877 | 50.7 | 0.782 |
| 1.0 | 194.864 | 89.0 | 0.773 |
