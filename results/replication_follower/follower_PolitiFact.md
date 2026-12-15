# Calibrated Cascade Benchmark

**Generated:** 2026-11-26T12:52:47.402605  
**Graph (shared by all models):** 3428 users, 18002 edges  
**Cascades:** 78 calibration (25-27 May), 77 evaluation (28-31 May), out of 155 usable  
**Actual size in graph (evaluation):** mean 32.04, median 17; 77 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 31.04 [23.65, 39.21] | 0.133 [0.107, 0.161] | 0.500 [0.500, 0.500] | 0.0129 [0.0101, 0.0159] | 0.045 [0.032, 0.059] | 1.00 | n/a |
| Constant size (calibration median) | 21.68 [15.33, 28.99] | n/a | n/a | n/a | n/a | 18.50 | n/a |
| Constant size (calibration mean) | 24.07 [19.09, 30.12] | n/a | n/a | n/a | n/a | 30.23 | nan |
| IC (p=0.05, calibrated) | 28.73 [21.69, 36.54] | 0.133 [0.107, 0.161] | 0.492 [0.482, 0.501] | 0.0103 [0.0082, 0.0127] | 0.023 [0.016, 0.030] | 11.12 | 0.074 |
| S-NEM v3, original settings, fixed topic vector | 31.03 [23.65, 39.19] | 0.133 [0.107, 0.161] | 0.499 [0.498, 0.500] | 0.0108 [0.0084, 0.0136] | 0.034 [0.015, 0.064] | 1.01 | 0.118 |
| S-NEM v3, original settings, root-comment vector | 31.03 [23.65, 39.20] | 0.133 [0.107, 0.161] | 0.500 [0.499, 0.500] | 0.0108 [0.0086, 0.0133] | 0.030 [0.020, 0.042] | 1.00 | 0.108 |
| S-NEM v3, calibrated (network only) | 49.06 [33.98, 65.65] | 0.131 [0.105, 0.159] | 0.513 [0.503, 0.525] | 0.0115 [0.0092, 0.0140] | 0.030 [0.020, 0.041] | 43.08 | 0.096 |
| S-NEM v3 + feed exposure, calibrated | 21.75 [17.08, 27.50] | 0.133 [0.107, 0.161] | 0.701 [0.657, 0.742] | 0.1694 [0.1309, 0.2104] | 0.290 [0.234, 0.350] | 29.42 | 0.285 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 93.79 [81.70, 107.13] | 0.138 [0.111, 0.167] | 0.703 [0.668, 0.737] | 0.1363 [0.1023, 0.1731] | 0.258 [0.202, 0.315] | 120.58 | 0.078 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 21.92 [15.24, 29.26] | 0.133 [0.107, 0.161] | 0.706 [0.661, 0.748] | 0.1748 [0.1357, 0.2171] | 0.289 [0.234, 0.349] | 15.20 | 0.259 |
| Content similarity only (ranking) | n/a | n/a | 0.680 [0.634, 0.728] | 0.0992 [0.0749, 0.1272] | 0.302 [0.247, 0.357] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.725 [0.692, 0.757] | 0.1734 [0.1320, 0.2167] | 0.292 [0.236, 0.349] | n/a | n/a |
| Constant size (calibration median comment count) | 23.36 [18.12, 29.60] | n/a | n/a | n/a | n/a | 27.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 2.31 [-0.18, 4.99] | 0.008 [-0.001, 0.018] | 0.0026 [0.0006, 0.0049] | 0.022 [0.007, 0.039] |
| Constant size (calibration median) | -7.05 [-9.96, -4.32] | n/a | n/a | n/a |
| Constant size (calibration mean) | -4.66 [-8.92, -0.54] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 2.30 [-0.18, 4.98] | 0.007 [-0.002, 0.017] | 0.0005 [-0.0006, 0.0019] | 0.010 [-0.011, 0.042] |
| S-NEM v3, original settings, root-comment vector | 2.30 [-0.18, 4.98] | 0.008 [-0.001, 0.018] | 0.0005 [-0.0004, 0.0015] | 0.007 [-0.004, 0.019] |
| S-NEM v3, calibrated (network only) | 20.33 [7.53, 35.17] | 0.022 [0.011, 0.034] | 0.0012 [0.0000, 0.0024] | 0.007 [-0.006, 0.021] |
| S-NEM v3 + feed exposure, calibrated | -6.99 [-11.47, -2.48] | 0.209 [0.164, 0.252] | 0.1591 [0.1212, 0.1988] | 0.267 [0.211, 0.324] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 65.06 [49.36, 81.01] | 0.211 [0.180, 0.243] | 0.1260 [0.0922, 0.1623] | 0.234 [0.180, 0.291] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -6.81 [-9.51, -4.19] | 0.214 [0.168, 0.259] | 0.1645 [0.1258, 0.2061] | 0.266 [0.211, 0.323] |
| Content similarity only (ranking) | n/a | 0.189 [0.141, 0.237] | 0.0889 [0.0659, 0.1155] | 0.278 [0.225, 0.333] |
| Subreddit activity only (ranking) | n/a | 0.233 [0.201, 0.265] | 0.1630 [0.1224, 0.2059] | 0.268 [0.213, 0.325] |
| Constant size (calibration median comment count) | -5.38 [-9.16, -1.58] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.36 [-11.57, -7.16] | n/a | n/a | n/a |
| Constant size (calibration mean) | -6.97 [-11.32, -2.78] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | -2.31 [-4.99, 0.18] | -0.008 [-0.018, 0.001] | -0.0026 [-0.0049, -0.0006] | -0.022 [-0.039, -0.007] |
| S-NEM v3, original settings, fixed topic vector | -0.01 [-0.02, -0.00] | -0.001 [-0.002, -0.000] | -0.0021 [-0.0045, 0.0001] | -0.011 [-0.036, 0.023] |
| S-NEM v3, original settings, root-comment vector | -0.00 [-0.01, -0.00] | -0.000 [-0.001, -0.000] | -0.0021 [-0.0044, 0.0000] | -0.014 [-0.030, 0.001] |
| S-NEM v3, calibrated (network only) | 18.02 [5.32, 32.86] | 0.013 [0.003, 0.025] | -0.0014 [-0.0037, 0.0007] | -0.015 [-0.033, 0.004] |
| S-NEM v3 + feed exposure, calibrated | -9.29 [-14.78, -4.20] | 0.201 [0.157, 0.242] | 0.1565 [0.1185, 0.1971] | 0.245 [0.188, 0.306] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 62.75 [47.00, 78.99] | 0.203 [0.168, 0.237] | 0.1234 [0.0886, 0.1606] | 0.213 [0.156, 0.273] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -9.12 [-10.79, -7.34] | 0.206 [0.161, 0.248] | 0.1619 [0.1227, 0.2036] | 0.244 [0.186, 0.306] |
| Content similarity only (ranking) | n/a | 0.180 [0.134, 0.228] | 0.0863 [0.0631, 0.1131] | 0.257 [0.200, 0.315] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.192, 0.257] | 0.1604 [0.1189, 0.2042] | 0.247 [0.190, 0.307] |
| Constant size (calibration median comment count) | -7.68 [-11.57, -4.03] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 9.29 [4.20, 14.78] | -0.201 [-0.242, -0.157] | -0.1565 [-0.1971, -0.1185] | -0.245 [-0.306, -0.188] |
| Constant size (calibration median) | -0.07 [-4.01, 4.18] | n/a | n/a | n/a |
| Constant size (calibration mean) | 2.33 [-0.84, 5.64] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 6.99 [2.48, 11.47] | -0.209 [-0.252, -0.164] | -0.1591 [-0.1988, -0.1212] | -0.267 [-0.324, -0.211] |
| S-NEM v3, original settings, fixed topic vector | 9.29 [4.19, 14.77] | -0.202 [-0.243, -0.158] | -0.1586 [-0.1986, -0.1204] | -0.256 [-0.322, -0.189] |
| S-NEM v3, original settings, root-comment vector | 9.29 [4.19, 14.78] | -0.201 [-0.243, -0.157] | -0.1586 [-0.1983, -0.1208] | -0.260 [-0.321, -0.202] |
| S-NEM v3, calibrated (network only) | 27.32 [13.54, 43.71] | -0.187 [-0.228, -0.144] | -0.1579 [-0.1984, -0.1200] | -0.260 [-0.322, -0.202] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 72.05 [57.22, 87.06] | 0.002 [-0.039, 0.045] | -0.0331 [-0.0454, -0.0224] | -0.032 [-0.046, -0.019] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.17 [-3.94, 4.62] | 0.005 [-0.001, 0.010] | 0.0054 [0.0037, 0.0074] | -0.001 [-0.005, 0.002] |
| Content similarity only (ranking) | n/a | -0.020 [-0.032, -0.009] | -0.0702 [-0.1051, -0.0362] | 0.011 [-0.031, 0.064] |
| Subreddit activity only (ranking) | n/a | 0.024 [-0.014, 0.064] | 0.0039 [-0.0031, 0.0102] | 0.001 [-0.007, 0.011] |
| Constant size (calibration median comment count) | 1.61 [-1.60, 5.08] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.057 [0.044, 0.071] | 76.47 [60.62, 93.66] |
| Constant size (calibration median) | n/a | 60.88 [45.15, 77.65] |
| Constant size (calibration mean) | n/a | 54.03 [39.02, 70.24] |
| IC (p=0.05, calibrated) | 0.057 [0.044, 0.071] | 69.71 [53.69, 86.52] |
| S-NEM v3, original settings, fixed topic vector | 0.057 [0.044, 0.071] | 76.46 [60.62, 93.66] |
| S-NEM v3, original settings, root-comment vector | 0.057 [0.044, 0.071] | 76.46 [60.62, 93.66] |
| S-NEM v3, calibrated (network only) | 0.056 [0.044, 0.070] | 74.88 [59.33, 91.00] |
| S-NEM v3 + feed exposure, calibrated | 0.057 [0.044, 0.071] | 53.80 [39.26, 68.80] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.060 [0.047, 0.074] | 80.21 [66.87, 94.52] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.057 [0.044, 0.071] | 63.24 [47.61, 79.70] |
| Constant size (calibration median comment count) | n/a | 55.34 [40.12, 71.72] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.03, 'beta_feed': 0.0, 'alpha': 10.0, 'theta': 0.5, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.01, 'beta_feed': 0.08, 'alpha': 10.0, 'theta': 0.7, 'community_weight': 0.6, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 144.851 | 16.6 | 0.746 |
| 0.001 | 141.922 | 15.8 | 0.747 |
| 0.003 | 139.975 | 17.8 | 0.746 |
| 0.01 | 134.753 | 30.5 | 0.741 |
| 0.03 | 208.811 | 112.2 | 0.732 |
| 0.1 | 1905.775 | 621.8 | 0.719 |
| 0.3 | 6375.977 | 1255.3 | 0.703 |
| 1.0 | 11966.990 | 1752.6 | 0.682 |
