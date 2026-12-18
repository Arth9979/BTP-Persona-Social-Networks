# Calibrated Cascade Benchmark

**Generated:** 2026-12-18T09:21:44.988608  
**Graph (shared by all models):** 3428 users, 18002 edges  
**Cascades:** 78 calibration (25-27 May), 77 evaluation (28-31 May), out of 155 usable  
**Actual size in graph (evaluation):** mean 32.04, median 17; 77 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 31.04 [23.60, 39.39] | 0.133 [0.108, 0.162] | 0.500 [0.500, 0.500] | 0.0114 [0.0088, 0.0141] | 0.031 [0.020, 0.043] | 1.00 | n/a |
| Constant size (calibration median) | 21.68 [15.28, 28.80] | n/a | n/a | n/a | n/a | 18.50 | n/a |
| Constant size (calibration mean) | 24.07 [18.87, 30.02] | n/a | n/a | n/a | n/a | 30.23 | nan |
| IC (p=0.05, calibrated) | 27.90 [20.86, 36.01] | 0.133 [0.108, 0.162] | 0.495 [0.484, 0.505] | 0.0108 [0.0084, 0.0133] | 0.016 [0.010, 0.024] | 11.40 | 0.056 |
| S-NEM v3, original settings, fixed topic vector | 31.03 [23.59, 39.38] | 0.133 [0.108, 0.162] | 0.499 [0.498, 0.500] | 0.0111 [0.0085, 0.0141] | 0.035 [0.017, 0.064] | 1.01 | 0.115 |
| S-NEM v3, original settings, root-comment vector | 31.04 [23.60, 39.39] | 0.133 [0.108, 0.162] | 0.499 [0.499, 0.500] | 0.0106 [0.0082, 0.0131] | 0.025 [0.017, 0.035] | 1.00 | 0.112 |
| S-NEM v3, calibrated (network only) | 29.20 [21.79, 37.70] | 0.132 [0.107, 0.161] | 0.511 [0.499, 0.524] | 0.0124 [0.0100, 0.0148] | 0.032 [0.023, 0.040] | 16.41 | 0.138 |
| S-NEM v3 + feed exposure, calibrated | 21.93 [16.39, 27.66] | 0.133 [0.109, 0.163] | 0.765 [0.731, 0.796] | 0.1727 [0.1291, 0.2215] | 0.321 [0.264, 0.382] | 25.24 | 0.154 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 137.49 [118.55, 157.71] | 0.166 [0.136, 0.200] | 0.711 [0.675, 0.746] | 0.1608 [0.1208, 0.2019] | 0.267 [0.212, 0.329] | 165.96 | 0.031 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 23.41 [17.57, 29.55] | 0.140 [0.114, 0.170] | 0.764 [0.730, 0.796] | 0.1715 [0.1291, 0.2189] | 0.322 [0.264, 0.382] | 23.83 | 0.106 |
| Content similarity only (ranking) | n/a | n/a | 0.723 [0.692, 0.753] | 0.0903 [0.0553, 0.1333] | 0.197 [0.150, 0.250] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.725 [0.693, 0.758] | 0.1749 [0.1328, 0.2183] | 0.292 [0.237, 0.351] | n/a | n/a |
| Constant size (calibration median comment count) | 23.36 [18.05, 29.54] | n/a | n/a | n/a | n/a | 27.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.14 [0.43, 5.60] | 0.005 [-0.005, 0.016] | 0.0006 [-0.0008, 0.0020] | 0.014 [0.001, 0.028] |
| Constant size (calibration median) | -6.21 [-9.18, -3.48] | n/a | n/a | n/a |
| Constant size (calibration mean) | -3.82 [-8.11, 0.34] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 3.14 [0.42, 5.59] | 0.004 [-0.006, 0.015] | 0.0003 [-0.0011, 0.0018] | 0.019 [-0.001, 0.049] |
| S-NEM v3, original settings, root-comment vector | 3.14 [0.42, 5.60] | 0.004 [-0.006, 0.016] | -0.0002 [-0.0013, 0.0009] | 0.009 [-0.003, 0.020] |
| S-NEM v3, calibrated (network only) | 1.31 [-3.12, 5.74] | 0.016 [0.006, 0.027] | 0.0016 [0.0001, 0.0034] | 0.015 [0.006, 0.025] |
| S-NEM v3 + feed exposure, calibrated | -5.97 [-10.44, -1.59] | 0.270 [0.235, 0.301] | 0.1619 [0.1198, 0.2096] | 0.305 [0.249, 0.364] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 109.59 [88.08, 132.11] | 0.216 [0.184, 0.248] | 0.1500 [0.1103, 0.1910] | 0.251 [0.196, 0.311] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -4.48 [-7.92, -0.98] | 0.269 [0.235, 0.300] | 0.1607 [0.1193, 0.2072] | 0.305 [0.249, 0.364] |
| Content similarity only (ranking) | n/a | 0.228 [0.196, 0.259] | 0.0796 [0.0452, 0.1234] | 0.181 [0.135, 0.232] |
| Subreddit activity only (ranking) | n/a | 0.230 [0.198, 0.262] | 0.1641 [0.1230, 0.2066] | 0.275 [0.222, 0.334] |
| Constant size (calibration median comment count) | -4.54 [-8.49, -0.81] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.36 [-11.47, -7.11] | n/a | n/a | n/a |
| Constant size (calibration mean) | -6.97 [-11.26, -2.76] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | -3.14 [-5.60, -0.43] | -0.005 [-0.016, 0.005] | -0.0006 [-0.0020, 0.0008] | -0.014 [-0.028, -0.001] |
| S-NEM v3, original settings, fixed topic vector | -0.01 [-0.01, -0.00] | -0.001 [-0.002, -0.000] | -0.0003 [-0.0020, 0.0014] | 0.005 [-0.019, 0.036] |
| S-NEM v3, original settings, root-comment vector | -0.00 [-0.01, -0.00] | -0.001 [-0.001, -0.000] | -0.0008 [-0.0021, 0.0003] | -0.006 [-0.022, 0.009] |
| S-NEM v3, calibrated (network only) | -1.83 [-6.43, 3.25] | 0.011 [-0.001, 0.024] | 0.0010 [-0.0007, 0.0029] | 0.001 [-0.014, 0.014] |
| S-NEM v3 + feed exposure, calibrated | -9.11 [-13.40, -4.68] | 0.265 [0.231, 0.296] | 0.1614 [0.1191, 0.2090] | 0.291 [0.232, 0.353] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 106.45 [84.88, 129.90] | 0.211 [0.175, 0.246] | 0.1495 [0.1098, 0.1905] | 0.237 [0.180, 0.300] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -7.63 [-11.03, -3.93] | 0.264 [0.230, 0.296] | 0.1602 [0.1187, 0.2066] | 0.291 [0.232, 0.353] |
| Content similarity only (ranking) | n/a | 0.223 [0.192, 0.253] | 0.0790 [0.0444, 0.1222] | 0.167 [0.117, 0.219] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.193, 0.258] | 0.1635 [0.1222, 0.2060] | 0.261 [0.205, 0.320] |
| Constant size (calibration median comment count) | -7.68 [-11.44, -3.99] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 9.11 [4.68, 13.40] | -0.265 [-0.296, -0.231] | -0.1614 [-0.2090, -0.1191] | -0.291 [-0.353, -0.232] |
| Constant size (calibration median) | -0.24 [-3.09, 2.82] | n/a | n/a | n/a |
| Constant size (calibration mean) | 2.15 [-0.49, 4.91] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 5.97 [1.59, 10.44] | -0.270 [-0.301, -0.235] | -0.1619 [-0.2096, -0.1198] | -0.305 [-0.364, -0.249] |
| S-NEM v3, original settings, fixed topic vector | 9.11 [4.67, 13.39] | -0.266 [-0.297, -0.232] | -0.1616 [-0.2093, -0.1191] | -0.286 [-0.353, -0.218] |
| S-NEM v3, original settings, root-comment vector | 9.11 [4.67, 13.40] | -0.265 [-0.297, -0.231] | -0.1621 [-0.2096, -0.1198] | -0.296 [-0.356, -0.239] |
| S-NEM v3, calibrated (network only) | 7.28 [2.27, 12.64] | -0.254 [-0.286, -0.219] | -0.1603 [-0.2076, -0.1179] | -0.290 [-0.349, -0.234] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 115.56 [94.86, 137.50] | -0.054 [-0.087, -0.023] | -0.0119 [-0.0612, 0.0311] | -0.054 [-0.107, -0.011] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 1.49 [-0.85, 3.86] | -0.001 [-0.002, 0.001] | -0.0012 [-0.0039, 0.0007] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.041 [-0.052, -0.031] | -0.0824 [-0.1079, -0.0584] | -0.124 [-0.175, -0.078] |
| Subreddit activity only (ranking) | n/a | -0.040 [-0.072, -0.009] | 0.0021 [-0.0468, 0.0446] | -0.030 [-0.082, 0.014] |
| Constant size (calibration median comment count) | 1.43 [-1.16, 4.09] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.057 [0.044, 0.071] | 76.47 [60.28, 93.59] |
| Constant size (calibration median) | n/a | 60.88 [45.17, 78.02] |
| Constant size (calibration mean) | n/a | 54.03 [38.98, 70.57] |
| IC (p=0.05, calibrated) | 0.057 [0.044, 0.071] | 68.08 [51.96, 85.37] |
| S-NEM v3, original settings, fixed topic vector | 0.057 [0.044, 0.071] | 76.46 [60.28, 93.58] |
| S-NEM v3, original settings, root-comment vector | 0.057 [0.044, 0.071] | 76.46 [60.28, 93.58] |
| S-NEM v3, calibrated (network only) | 0.056 [0.044, 0.071] | 67.91 [53.46, 83.16] |
| S-NEM v3 + feed exposure, calibrated | 0.057 [0.045, 0.072] | 58.65 [44.35, 73.95] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.076 [0.060, 0.094] | 115.04 [96.06, 135.17] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.061 [0.048, 0.076] | 59.09 [44.42, 75.40] |
| Constant size (calibration median comment count) | n/a | 55.34 [40.12, 71.99] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.03, 'beta_feed': 0.0, 'alpha': 5.0, 'theta': 0.6, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.01, 'beta_feed': 0.1, 'alpha': 10.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 117.324 | 21.9 | 0.810 |
| 0.001 | 117.275 | 22.1 | 0.809 |
| 0.003 | 116.497 | 22.6 | 0.809 |
| 0.01 | 115.028 | 24.0 | 0.808 |
| 0.03 | 118.616 | 30.6 | 0.807 |
| 0.1 | 152.376 | 50.3 | 0.802 |
| 0.3 | 230.830 | 87.9 | 0.791 |
| 1.0 | 766.802 | 245.2 | 0.784 |
