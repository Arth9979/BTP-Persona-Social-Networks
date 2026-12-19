# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T09:46:10.316326  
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
| S-NEM v3, calibrated (network only) | 40.72 [29.48, 54.17] | 0.130 [0.105, 0.160] | 0.498 [0.487, 0.508] | 0.0104 [0.0083, 0.0128] | 0.022 [0.014, 0.031] | 28.64 | 0.051 |
| S-NEM v3 + feed exposure, calibrated | 24.55 [18.01, 31.89] | 0.134 [0.110, 0.164] | 0.732 [0.698, 0.766] | 0.1577 [0.1217, 0.1963] | 0.270 [0.217, 0.326] | 12.40 | 0.248 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 175.65 [134.79, 221.14] | 0.168 [0.138, 0.202] | 0.678 [0.643, 0.713] | 0.1487 [0.1127, 0.1872] | 0.260 [0.206, 0.317] | 205.36 | 0.238 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 28.89 [21.46, 37.32] | 0.133 [0.108, 0.163] | 0.755 [0.719, 0.791] | 0.1769 [0.1369, 0.2183] | 0.293 [0.238, 0.351] | 3.18 | 0.069 |
| Content similarity only (ranking) | n/a | n/a | 0.703 [0.663, 0.743] | 0.1073 [0.0716, 0.1500] | 0.271 [0.221, 0.326] | n/a | n/a |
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
| S-NEM v3, calibrated (network only) | 12.94 [4.33, 23.64] | 0.005 [-0.002, 0.011] | 0.0005 [-0.0002, 0.0012] | -0.000 [-0.011, 0.010] |
| S-NEM v3 + feed exposure, calibrated | -3.24 [-6.07, -0.59] | 0.238 [0.205, 0.272] | 0.1478 [0.1123, 0.1861] | 0.247 [0.195, 0.304] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 147.86 [106.87, 193.83] | 0.184 [0.153, 0.216] | 0.1388 [0.1034, 0.1774] | 0.237 [0.184, 0.293] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 1.10 [-1.84, 4.15] | 0.262 [0.225, 0.298] | 0.1670 [0.1276, 0.2083] | 0.270 [0.217, 0.327] |
| Content similarity only (ranking) | n/a | 0.210 [0.169, 0.251] | 0.0974 [0.0622, 0.1399] | 0.248 [0.198, 0.304] |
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
| S-NEM v3, calibrated (network only) | 9.68 [0.46, 21.81] | -0.002 [-0.013, 0.008] | -0.0007 [-0.0017, 0.0003] | -0.007 [-0.021, 0.006] |
| S-NEM v3 + feed exposure, calibrated | -6.49 [-9.34, -3.72] | 0.232 [0.198, 0.266] | 0.1466 [0.1114, 0.1848] | 0.240 [0.188, 0.297] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 144.61 [103.19, 191.65] | 0.178 [0.143, 0.213] | 0.1376 [0.1022, 0.1762] | 0.230 [0.176, 0.287] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -2.15 [-2.31, -2.00] | 0.255 [0.219, 0.291] | 0.1658 [0.1268, 0.2076] | 0.264 [0.209, 0.322] |
| Content similarity only (ranking) | n/a | 0.203 [0.163, 0.243] | 0.0963 [0.0611, 0.1386] | 0.241 [0.192, 0.296] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.193, 0.256] | 0.1610 [0.1213, 0.2034] | 0.260 [0.205, 0.319] |
| Constant size (calibration median comment count) | -7.68 [-11.47, -3.94] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 6.49 [3.72, 9.34] | -0.232 [-0.266, -0.198] | -0.1466 [-0.1848, -0.1114] | -0.240 [-0.297, -0.188] |
| Constant size (calibration median) | -2.87 [-5.64, -0.21] | n/a | n/a | n/a |
| Constant size (calibration mean) | -0.48 [-4.49, 3.49] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 3.24 [0.59, 6.07] | -0.238 [-0.272, -0.205] | -0.1478 [-0.1861, -0.1123] | -0.247 [-0.304, -0.195] |
| S-NEM v3, original settings, fixed topic vector | 6.48 [3.72, 9.34] | -0.233 [-0.266, -0.199] | -0.1465 [-0.1847, -0.1114] | -0.241 [-0.298, -0.189] |
| S-NEM v3, original settings, root-comment vector | 6.49 [3.72, 9.34] | -0.233 [-0.266, -0.198] | -0.1456 [-0.1846, -0.1102] | -0.238 [-0.296, -0.182] |
| S-NEM v3, calibrated (network only) | 16.17 [7.10, 27.32] | -0.234 [-0.268, -0.200] | -0.1473 [-0.1858, -0.1119] | -0.247 [-0.304, -0.193] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 151.10 [109.72, 197.93] | -0.054 [-0.086, -0.022] | -0.0090 [-0.0203, 0.0013] | -0.010 [-0.028, 0.009] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 4.34 [1.58, 7.17] | 0.023 [0.011, 0.035] | 0.0192 [0.0112, 0.0284] | 0.023 [0.010, 0.038] |
| Content similarity only (ranking) | n/a | -0.029 [-0.050, -0.007] | -0.0503 [-0.0972, 0.0008] | 0.001 [-0.049, 0.060] |
| Subreddit activity only (ranking) | n/a | -0.007 [-0.035, 0.015] | 0.0144 [0.0053, 0.0243] | 0.020 [0.007, 0.035] |
| Constant size (calibration median comment count) | -1.19 [-4.85, 2.39] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.055 [0.043, 0.071] | 72.96 [56.82, 90.55] |
| S-NEM v3 + feed exposure, calibrated | 0.057 [0.045, 0.072] | 67.03 [52.49, 83.97] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.085 [0.068, 0.105] | 156.64 [117.34, 201.00] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.057 [0.044, 0.071] | 74.29 [58.10, 92.73] |
| Constant size (calibration median comment count) | n/a | 55.34 [39.89, 73.33] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.1, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.6, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.1, 'beta_feed': 0.06, 'alpha': 5.0, 'theta': 0.7, 'community_weight': 0.3, 'audience_power': 1.5, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 189.759 | 3.1 | 0.822 |
| 0.001 | 188.140 | 3.0 | 0.821 |
| 0.003 | 188.620 | 3.0 | 0.821 |
| 0.01 | 190.004 | 3.1 | 0.819 |
| 0.03 | 180.597 | 3.7 | 0.813 |
| 0.1 | 164.175 | 9.6 | 0.803 |
| 0.3 | 238.501 | 106.2 | 0.755 |
| 1.0 | 1409.635 | 545.9 | 0.739 |
