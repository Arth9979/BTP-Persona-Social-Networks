# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T09:39:57.795240  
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
| S-NEM v3, calibrated (network only) | 43.17 [29.02, 60.63] | 0.132 [0.107, 0.161] | 0.506 [0.499, 0.513] | 0.0118 [0.0091, 0.0150] | 0.023 [0.015, 0.033] | 28.70 | 0.131 |
| S-NEM v3 + feed exposure, calibrated | 22.38 [16.73, 28.92] | 0.133 [0.109, 0.163] | 0.729 [0.692, 0.765] | 0.1742 [0.1340, 0.2171] | 0.290 [0.235, 0.349] | 23.70 | 0.103 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 23.55 [16.93, 31.07] | 0.133 [0.108, 0.163] | 0.731 [0.700, 0.763] | 0.1750 [0.1339, 0.2190] | 0.291 [0.235, 0.350] | 18.49 | -0.201 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 22.63 [16.01, 30.49] | 0.133 [0.108, 0.163] | 0.738 [0.700, 0.775] | 0.1762 [0.1360, 0.2185] | 0.292 [0.237, 0.350] | 16.52 | -0.020 |
| Content similarity only (ranking) | n/a | n/a | 0.680 [0.637, 0.726] | 0.0992 [0.0755, 0.1258] | 0.302 [0.251, 0.359] | n/a | n/a |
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
| S-NEM v3, calibrated (network only) | 15.39 [3.32, 30.81] | 0.012 [0.001, 0.024] | 0.0019 [0.0003, 0.0043] | 0.001 [-0.011, 0.013] |
| S-NEM v3 + feed exposure, calibrated | -5.41 [-9.11, -1.87] | 0.235 [0.198, 0.271] | 0.1643 [0.1248, 0.2071] | 0.268 [0.214, 0.324] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -4.23 [-7.61, -1.10] | 0.237 [0.208, 0.267] | 0.1651 [0.1245, 0.2086] | 0.269 [0.214, 0.326] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -5.16 [-8.27, -2.18] | 0.245 [0.205, 0.282] | 0.1663 [0.1267, 0.2091] | 0.270 [0.216, 0.327] |
| Content similarity only (ranking) | n/a | 0.187 [0.141, 0.234] | 0.0893 [0.0668, 0.1148] | 0.279 [0.227, 0.336] |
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
| S-NEM v3, calibrated (network only) | 12.13 [0.29, 27.02] | 0.006 [-0.001, 0.013] | 0.0007 [-0.0011, 0.0032] | -0.006 [-0.019, 0.007] |
| S-NEM v3 + feed exposure, calibrated | -8.66 [-12.20, -5.21] | 0.229 [0.192, 0.265] | 0.1631 [0.1233, 0.2060] | 0.261 [0.206, 0.319] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -7.49 [-9.84, -5.01] | 0.231 [0.200, 0.263] | 0.1639 [0.1237, 0.2074] | 0.262 [0.206, 0.321] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -8.41 [-10.23, -6.43] | 0.238 [0.200, 0.275] | 0.1652 [0.1257, 0.2078] | 0.263 [0.208, 0.321] |
| Content similarity only (ranking) | n/a | 0.180 [0.137, 0.226] | 0.0882 [0.0659, 0.1137] | 0.272 [0.220, 0.329] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.193, 0.256] | 0.1610 [0.1213, 0.2034] | 0.260 [0.205, 0.319] |
| Constant size (calibration median comment count) | -7.68 [-11.47, -3.94] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 8.66 [5.21, 12.20] | -0.229 [-0.265, -0.192] | -0.1631 [-0.2060, -0.1233] | -0.261 [-0.319, -0.206] |
| Constant size (calibration median) | -0.69 [-2.78, 1.47] | n/a | n/a | n/a |
| Constant size (calibration mean) | 1.70 [-0.61, 3.88] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 5.41 [1.87, 9.11] | -0.235 [-0.271, -0.198] | -0.1643 [-0.2071, -0.1248] | -0.268 [-0.324, -0.214] |
| S-NEM v3, original settings, fixed topic vector | 8.66 [5.21, 12.19] | -0.230 [-0.266, -0.192] | -0.1630 [-0.2059, -0.1234] | -0.261 [-0.319, -0.207] |
| S-NEM v3, original settings, root-comment vector | 8.66 [5.21, 12.20] | -0.230 [-0.266, -0.192] | -0.1621 [-0.2056, -0.1223] | -0.258 [-0.318, -0.200] |
| S-NEM v3, calibrated (network only) | 20.79 [8.44, 36.74] | -0.224 [-0.259, -0.187] | -0.1624 [-0.2045, -0.1225] | -0.267 [-0.327, -0.210] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 1.18 [-1.00, 3.39] | 0.002 [-0.028, 0.032] | 0.0008 [-0.0027, 0.0043] | 0.001 [-0.004, 0.006] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.25 [-2.08, 2.70] | 0.009 [0.001, 0.017] | 0.0021 [0.0009, 0.0033] | 0.002 [-0.003, 0.006] |
| Content similarity only (ranking) | n/a | -0.049 [-0.077, -0.022] | -0.0749 [-0.1110, -0.0400] | 0.011 [-0.032, 0.065] |
| Subreddit activity only (ranking) | n/a | -0.004 [-0.029, 0.018] | -0.0021 [-0.0052, 0.0008] | -0.001 [-0.005, 0.003] |
| Constant size (calibration median comment count) | 0.98 [-1.01, 2.86] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.057 [0.044, 0.071] | 76.67 [59.44, 95.29] |
| S-NEM v3 + feed exposure, calibrated | 0.058 [0.045, 0.072] | 57.57 [41.91, 74.99] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.057 [0.044, 0.071] | 62.05 [45.92, 80.14] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.057 [0.044, 0.071] | 62.55 [46.33, 80.61] |
| Constant size (calibration median comment count) | n/a | 55.34 [39.89, 73.33] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 1.0, 'beta_feed': 0.0, 'alpha': 10.0, 'theta': 0.7, 'community_weight': 0.6, 'audience_power': 0.0, 'influence_power': 1.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.01, 'beta_feed': 0.1, 'alpha': 5.0, 'theta': 0.5, 'community_weight': 0.6, 'audience_power': 1.5, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 151.879 | 14.6 | 0.805 |
| 0.001 | 152.372 | 16.1 | 0.807 |
| 0.003 | 153.269 | 16.6 | 0.806 |
| 0.01 | 151.510 | 20.9 | 0.795 |
| 0.03 | 177.646 | 72.0 | 0.769 |
| 0.1 | 1513.366 | 580.0 | 0.752 |
| 0.3 | 5308.112 | 1306.7 | 0.745 |
| 1.0 | 12810.572 | 1937.2 | 0.720 |
