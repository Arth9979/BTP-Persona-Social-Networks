# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T09:02:09.975160  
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
| S-NEM v3, calibrated (network only) | 49.18 [32.08, 70.60] | 0.130 [0.105, 0.160] | 0.502 [0.497, 0.508] | 0.0105 [0.0085, 0.0128] | 0.024 [0.016, 0.034] | 30.94 | 0.097 |
| S-NEM v3 + feed exposure, calibrated | 23.63 [18.57, 29.55] | 0.152 [0.125, 0.183] | 0.778 [0.747, 0.808] | 0.1798 [0.1414, 0.2210] | 0.305 [0.252, 0.362] | 29.23 | 0.106 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 55.32 [45.97, 63.93] | 0.160 [0.132, 0.190] | 0.717 [0.683, 0.751] | 0.1724 [0.1319, 0.2162] | 0.294 [0.239, 0.352] | 78.22 | -0.097 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 22.70 [17.09, 28.80] | 0.151 [0.125, 0.181] | 0.779 [0.747, 0.808] | 0.1799 [0.1415, 0.2209] | 0.303 [0.249, 0.360] | 26.46 | 0.150 |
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
| S-NEM v3, calibrated (network only) | 21.39 [7.04, 40.07] | 0.009 [-0.001, 0.021] | 0.0006 [-0.0001, 0.0014] | 0.002 [-0.009, 0.014] |
| S-NEM v3 + feed exposure, calibrated | -4.16 [-8.68, 0.17] | 0.285 [0.255, 0.314] | 0.1699 [0.1313, 0.2107] | 0.283 [0.231, 0.338] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 27.53 [14.63, 39.38] | 0.224 [0.191, 0.255] | 0.1625 [0.1225, 0.2048] | 0.271 [0.218, 0.328] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -5.08 [-9.40, -1.15] | 0.285 [0.256, 0.313] | 0.1700 [0.1313, 0.2109] | 0.281 [0.229, 0.337] |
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
| S-NEM v3, calibrated (network only) | 18.14 [3.15, 37.31] | 0.002 [-0.003, 0.008] | -0.0006 [-0.0016, 0.0005] | -0.005 [-0.019, 0.009] |
| S-NEM v3 + feed exposure, calibrated | -7.41 [-12.30, -2.73] | 0.278 [0.247, 0.308] | 0.1687 [0.1302, 0.2090] | 0.276 [0.221, 0.333] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 24.28 [11.22, 36.78] | 0.217 [0.183, 0.251] | 0.1613 [0.1217, 0.2038] | 0.264 [0.210, 0.324] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -8.34 [-12.16, -4.65] | 0.279 [0.247, 0.308] | 0.1688 [0.1304, 0.2091] | 0.274 [0.220, 0.331] |
| Content similarity only (ranking) | n/a | 0.223 [0.193, 0.254] | 0.0783 [0.0444, 0.1207] | 0.171 [0.123, 0.224] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.193, 0.256] | 0.1610 [0.1213, 0.2034] | 0.260 [0.205, 0.319] |
| Constant size (calibration median comment count) | -7.68 [-11.47, -3.94] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 7.41 [2.73, 12.30] | -0.278 [-0.308, -0.247] | -0.1687 [-0.2090, -0.1302] | -0.276 [-0.333, -0.221] |
| Constant size (calibration median) | -1.95 [-5.39, 1.59] | n/a | n/a | n/a |
| Constant size (calibration mean) | 0.44 [-2.42, 3.40] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 4.16 [-0.17, 8.68] | -0.285 [-0.314, -0.255] | -0.1699 [-0.2107, -0.1313] | -0.283 [-0.338, -0.231] |
| S-NEM v3, original settings, fixed topic vector | 7.40 [2.72, 12.29] | -0.279 [-0.308, -0.247] | -0.1687 [-0.2096, -0.1300] | -0.276 [-0.333, -0.223] |
| S-NEM v3, original settings, root-comment vector | 7.41 [2.73, 12.29] | -0.279 [-0.309, -0.247] | -0.1677 [-0.2093, -0.1293] | -0.273 [-0.332, -0.218] |
| S-NEM v3, calibrated (network only) | 25.55 [9.91, 46.07] | -0.276 [-0.306, -0.245] | -0.1693 [-0.2103, -0.1307] | -0.281 [-0.339, -0.226] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 31.69 [20.43, 42.35] | -0.061 [-0.089, -0.036] | -0.0074 [-0.0195, 0.0027] | -0.011 [-0.021, -0.002] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.93 [-3.59, 1.86] | 0.000 [-0.002, 0.003] | 0.0001 [-0.0001, 0.0002] | -0.002 [-0.005, 0.000] |
| Content similarity only (ranking) | n/a | -0.055 [-0.068, -0.042] | -0.0904 [-0.1393, -0.0388] | -0.105 [-0.174, -0.033] |
| Subreddit activity only (ranking) | n/a | -0.053 [-0.082, -0.028] | -0.0077 [-0.0193, 0.0015] | -0.015 [-0.024, -0.007] |
| Constant size (calibration median comment count) | -0.27 [-3.10, 2.70] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.055 [0.043, 0.071] | 82.53 [62.16, 104.79] |
| S-NEM v3 + feed exposure, calibrated | 0.069 [0.054, 0.085] | 55.32 [41.05, 71.85] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.079 [0.061, 0.098] | 53.55 [41.50, 65.94] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.067 [0.054, 0.083] | 56.98 [41.78, 74.26] |
| Constant size (calibration median comment count) | n/a | 55.34 [39.89, 73.33] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.3, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.3, 'community_weight': 0.0, 'audience_power': 0.0, 'influence_power': 1.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.1, 'beta_feed': 0.13, 'alpha': 5.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 1.5, 'influence_power': 1.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 129.253 | 25.8 | 0.833 |
| 0.001 | 128.967 | 25.6 | 0.833 |
| 0.003 | 128.586 | 25.7 | 0.833 |
| 0.01 | 128.276 | 25.7 | 0.833 |
| 0.03 | 128.522 | 26.2 | 0.833 |
| 0.1 | 129.128 | 27.1 | 0.831 |
| 0.3 | 128.466 | 34.2 | 0.828 |
| 1.0 | 207.164 | 86.7 | 0.818 |
