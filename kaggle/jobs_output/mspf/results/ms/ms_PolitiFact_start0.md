# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T09:10:55.853894  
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
| S-NEM v3, calibrated (network only) | 52.68 [36.32, 71.21] | 0.130 [0.106, 0.160] | 0.513 [0.503, 0.524] | 0.0115 [0.0093, 0.0140] | 0.028 [0.020, 0.037] | 48.93 | 0.085 |
| S-NEM v3 + feed exposure, calibrated | 24.46 [19.29, 30.50] | 0.157 [0.122, 0.200] | 0.746 [0.714, 0.777] | 0.1276 [0.0899, 0.1719] | 0.293 [0.239, 0.353] | 31.87 | 0.144 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 1078.82 [980.87, 1178.85] | 0.068 [0.054, 0.082] | 0.684 [0.652, 0.717] | 0.0770 [0.0573, 0.0974] | 0.193 [0.151, 0.240] | 1110.86 | 0.108 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 24.17 [18.38, 30.70] | 0.133 [0.108, 0.163] | 0.748 [0.716, 0.778] | 0.1295 [0.0924, 0.1726] | 0.306 [0.252, 0.364] | 25.44 | 0.045 |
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
| S-NEM v3, calibrated (network only) | 24.90 [9.59, 41.65] | 0.019 [0.009, 0.031] | 0.0016 [0.0008, 0.0024] | 0.005 [-0.005, 0.016] |
| S-NEM v3 + feed exposure, calibrated | -3.32 [-8.75, 1.99] | 0.252 [0.222, 0.283] | 0.1176 [0.0805, 0.1615] | 0.270 [0.215, 0.331] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 1051.04 [953.76, 1149.84] | 0.191 [0.162, 0.219] | 0.0670 [0.0480, 0.0871] | 0.171 [0.129, 0.218] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -3.61 [-8.33, 0.57] | 0.254 [0.224, 0.285] | 0.1196 [0.0828, 0.1620] | 0.283 [0.229, 0.344] |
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
| S-NEM v3, calibrated (network only) | 21.64 [6.47, 38.90] | 0.013 [0.003, 0.024] | 0.0004 [-0.0006, 0.0014] | -0.001 [-0.015, 0.012] |
| S-NEM v3 + feed exposure, calibrated | -6.57 [-12.46, -0.69] | 0.246 [0.214, 0.277] | 0.1165 [0.0792, 0.1600] | 0.264 [0.209, 0.324] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 1047.79 [951.65, 1144.88] | 0.184 [0.152, 0.217] | 0.0659 [0.0470, 0.0859] | 0.164 [0.122, 0.209] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -6.86 [-10.82, -3.24] | 0.248 [0.216, 0.278] | 0.1184 [0.0818, 0.1610] | 0.276 [0.222, 0.335] |
| Content similarity only (ranking) | n/a | 0.223 [0.193, 0.254] | 0.0783 [0.0444, 0.1207] | 0.171 [0.123, 0.224] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.193, 0.256] | 0.1610 [0.1213, 0.2034] | 0.260 [0.205, 0.319] |
| Constant size (calibration median comment count) | -7.68 [-11.47, -3.94] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 6.57 [0.69, 12.46] | -0.246 [-0.277, -0.214] | -0.1165 [-0.1600, -0.0792] | -0.264 [-0.324, -0.209] |
| Constant size (calibration median) | -2.78 [-7.35, 1.90] | n/a | n/a | n/a |
| Constant size (calibration mean) | -0.39 [-4.35, 3.51] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 3.32 [-1.99, 8.75] | -0.252 [-0.283, -0.222] | -0.1176 [-0.1615, -0.0805] | -0.270 [-0.331, -0.215] |
| S-NEM v3, original settings, fixed topic vector | 6.57 [0.68, 12.45] | -0.246 [-0.278, -0.214] | -0.1164 [-0.1602, -0.0796] | -0.264 [-0.325, -0.209] |
| S-NEM v3, original settings, root-comment vector | 6.57 [0.68, 12.46] | -0.246 [-0.278, -0.214] | -0.1155 [-0.1590, -0.0785] | -0.261 [-0.321, -0.204] |
| S-NEM v3, calibrated (network only) | 28.22 [13.29, 45.91] | -0.233 [-0.264, -0.201] | -0.1161 [-0.1600, -0.0790] | -0.265 [-0.327, -0.210] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 1054.36 [956.93, 1154.38] | -0.061 [-0.093, -0.031] | -0.0506 [-0.0960, -0.0130] | -0.100 [-0.150, -0.057] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.29 [-4.17, 3.49] | 0.002 [-0.000, 0.004] | 0.0019 [-0.0006, 0.0048] | 0.013 [0.005, 0.022] |
| Content similarity only (ranking) | n/a | -0.022 [-0.029, -0.016] | -0.0381 [-0.0507, -0.0263] | -0.093 [-0.135, -0.053] |
| Subreddit activity only (ranking) | n/a | -0.021 [-0.055, 0.010] | 0.0446 [-0.0098, 0.0909] | -0.003 [-0.060, 0.045] |
| Constant size (calibration median comment count) | -1.11 [-5.23, 2.90] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.056 [0.043, 0.071] | 76.37 [60.15, 95.28] |
| S-NEM v3 + feed exposure, calibrated | 0.074 [0.051, 0.102] | 55.50 [41.85, 71.31] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.050 [0.041, 0.060] | 1033.40 [935.03, 1130.40] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.057 [0.044, 0.071] | 58.59 [43.03, 76.25] |
| Constant size (calibration median comment count) | n/a | 55.34 [39.89, 73.33] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.03, 'beta_feed': 0.0, 'alpha': 10.0, 'theta': 0.5, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.03, 'beta_feed': 0.1, 'alpha': 10.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 0.5, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 124.466 | 25.1 | 0.785 |
| 0.001 | 122.236 | 24.3 | 0.786 |
| 0.003 | 122.501 | 24.2 | 0.785 |
| 0.01 | 119.755 | 26.0 | 0.785 |
| 0.03 | 116.680 | 35.6 | 0.783 |
| 0.1 | 144.032 | 51.9 | 0.778 |
| 0.3 | 239.017 | 97.2 | 0.771 |
| 1.0 | 880.595 | 298.1 | 0.758 |
