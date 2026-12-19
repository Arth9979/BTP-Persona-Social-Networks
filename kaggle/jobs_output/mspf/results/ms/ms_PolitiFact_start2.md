# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T09:08:25.630225  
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
| S-NEM v3, calibrated (network only) | 32.98 [24.31, 43.06] | 0.131 [0.107, 0.161] | 0.500 [0.492, 0.509] | 0.0111 [0.0089, 0.0136] | 0.032 [0.021, 0.044] | 15.18 | 0.071 |
| S-NEM v3 + feed exposure, calibrated | 22.62 [16.27, 29.96] | 0.133 [0.108, 0.163] | 0.740 [0.702, 0.776] | 0.1665 [0.1298, 0.2067] | 0.281 [0.231, 0.336] | 16.36 | 0.245 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 24.60 [18.19, 32.03] | 0.133 [0.108, 0.163] | 0.704 [0.672, 0.736] | 0.1355 [0.1033, 0.1692] | 0.243 [0.191, 0.295] | 24.13 | 0.064 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 26.12 [18.82, 34.42] | 0.133 [0.108, 0.163] | 0.742 [0.703, 0.780] | 0.1808 [0.1400, 0.2226] | 0.293 [0.238, 0.351] | 6.18 | 0.128 |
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
| S-NEM v3, calibrated (network only) | 5.19 [0.61, 10.48] | 0.007 [-0.002, 0.017] | 0.0012 [0.0004, 0.0021] | 0.009 [-0.004, 0.024] |
| S-NEM v3 + feed exposure, calibrated | -5.17 [-8.62, -1.93] | 0.246 [0.208, 0.284] | 0.1566 [0.1200, 0.1960] | 0.258 [0.208, 0.312] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -3.19 [-6.50, -0.05] | 0.211 [0.179, 0.241] | 0.1256 [0.0935, 0.1591] | 0.220 [0.169, 0.273] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -1.66 [-4.57, 1.27] | 0.249 [0.209, 0.289] | 0.1709 [0.1310, 0.2135] | 0.271 [0.217, 0.328] |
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
| S-NEM v3, calibrated (network only) | 1.94 [-2.70, 8.29] | 0.000 [-0.008, 0.009] | 0.0000 [-0.0011, 0.0012] | 0.002 [-0.013, 0.017] |
| S-NEM v3 + feed exposure, calibrated | -8.42 [-12.08, -4.85] | 0.240 [0.202, 0.276] | 0.1554 [0.1191, 0.1946] | 0.251 [0.201, 0.305] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -6.44 [-10.61, -2.30] | 0.204 [0.172, 0.236] | 0.1244 [0.0924, 0.1577] | 0.213 [0.162, 0.266] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -4.92 [-5.40, -4.41] | 0.242 [0.203, 0.280] | 0.1698 [0.1301, 0.2122] | 0.264 [0.209, 0.322] |
| Content similarity only (ranking) | n/a | 0.203 [0.163, 0.243] | 0.0963 [0.0611, 0.1386] | 0.241 [0.192, 0.296] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.193, 0.256] | 0.1610 [0.1213, 0.2034] | 0.260 [0.205, 0.319] |
| Constant size (calibration median comment count) | -7.68 [-11.47, -3.94] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 8.42 [4.85, 12.08] | -0.240 [-0.276, -0.202] | -0.1554 [-0.1946, -0.1191] | -0.251 [-0.305, -0.201] |
| Constant size (calibration median) | -0.94 [-4.30, 2.12] | n/a | n/a | n/a |
| Constant size (calibration mean) | 1.46 [-2.69, 5.38] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 5.17 [1.93, 8.62] | -0.246 [-0.284, -0.208] | -0.1566 [-0.1960, -0.1200] | -0.258 [-0.312, -0.208] |
| S-NEM v3, original settings, fixed topic vector | 8.41 [4.84, 12.07] | -0.240 [-0.276, -0.203] | -0.1553 [-0.1947, -0.1187] | -0.252 [-0.308, -0.200] |
| S-NEM v3, original settings, root-comment vector | 8.42 [4.85, 12.07] | -0.240 [-0.276, -0.203] | -0.1544 [-0.1940, -0.1173] | -0.249 [-0.304, -0.194] |
| S-NEM v3, calibrated (network only) | 10.36 [5.80, 15.97] | -0.239 [-0.276, -0.202] | -0.1554 [-0.1947, -0.1189] | -0.249 [-0.303, -0.199] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 1.98 [-1.73, 5.76] | -0.035 [-0.069, -0.000] | -0.0310 [-0.0434, -0.0200] | -0.038 [-0.053, -0.024] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 3.50 [-0.10, 6.98] | 0.003 [-0.010, 0.012] | 0.0144 [0.0084, 0.0219] | 0.013 [0.000, 0.026] |
| Content similarity only (ranking) | n/a | -0.036 [-0.054, -0.021] | -0.0591 [-0.1064, -0.0077] | -0.010 [-0.058, 0.046] |
| Subreddit activity only (ranking) | n/a | -0.015 [-0.046, 0.016] | 0.0056 [-0.0038, 0.0146] | 0.009 [-0.004, 0.022] |
| Constant size (calibration median comment count) | 0.74 [-3.11, 4.37] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.056 [0.044, 0.071] | 71.93 [56.42, 89.10] |
| S-NEM v3 + feed exposure, calibrated | 0.057 [0.044, 0.071] | 63.97 [49.45, 80.80] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.057 [0.044, 0.071] | 59.62 [43.92, 77.10] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.057 [0.044, 0.071] | 71.28 [54.96, 89.82] |
| Constant size (calibration median comment count) | n/a | 55.34 [39.89, 73.33] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.03, 'beta_feed': 0.0, 'alpha': 10.0, 'theta': 0.3, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.03, 'beta_feed': 0.08, 'alpha': 10.0, 'theta': 0.5, 'community_weight': 0.3, 'audience_power': 1.0, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 170.819 | 5.9 | 0.791 |
| 0.001 | 172.417 | 6.1 | 0.791 |
| 0.003 | 170.083 | 6.2 | 0.789 |
| 0.01 | 164.553 | 7.3 | 0.788 |
| 0.03 | 150.103 | 13.9 | 0.779 |
| 0.1 | 250.783 | 122.1 | 0.757 |
| 0.3 | 1455.879 | 551.9 | 0.742 |
| 1.0 | 5412.683 | 1160.7 | 0.730 |
