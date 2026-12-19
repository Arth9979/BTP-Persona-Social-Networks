# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T09:45:58.786239  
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
| S-NEM v3, calibrated (network only) | 42.25 [29.25, 57.01] | 0.130 [0.106, 0.160] | 0.500 [0.495, 0.505] | 0.0106 [0.0084, 0.0131] | 0.024 [0.016, 0.033] | 23.63 | 0.139 |
| S-NEM v3 + feed exposure, calibrated | 22.39 [15.89, 29.58] | 0.137 [0.113, 0.166] | 0.749 [0.713, 0.784] | 0.1782 [0.1380, 0.2195] | 0.297 [0.243, 0.354] | 16.90 | -0.028 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 30.76 [23.84, 38.17] | 0.135 [0.111, 0.164] | 0.717 [0.684, 0.751] | 0.1712 [0.1311, 0.2144] | 0.293 [0.237, 0.352] | 35.11 | -0.099 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 22.91 [15.77, 30.98] | 0.133 [0.108, 0.163] | 0.749 [0.711, 0.786] | 0.1797 [0.1397, 0.2209] | 0.295 [0.241, 0.352] | 11.13 | 0.095 |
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
| S-NEM v3, calibrated (network only) | 14.47 [5.10, 26.08] | 0.006 [-0.005, 0.018] | 0.0007 [-0.0001, 0.0015] | 0.002 [-0.011, 0.013] |
| S-NEM v3 + feed exposure, calibrated | -5.40 [-8.35, -2.39] | 0.255 [0.219, 0.291] | 0.1682 [0.1293, 0.2100] | 0.275 [0.223, 0.331] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.97 [-2.30, 8.12] | 0.223 [0.190, 0.254] | 0.1613 [0.1214, 0.2038] | 0.270 [0.216, 0.329] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -4.88 [-7.83, -1.90] | 0.255 [0.216, 0.294] | 0.1698 [0.1304, 0.2114] | 0.272 [0.219, 0.329] |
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
| S-NEM v3, calibrated (network only) | 11.21 [0.93, 24.19] | -0.000 [-0.005, 0.005] | -0.0005 [-0.0016, 0.0006] | -0.005 [-0.019, 0.008] |
| S-NEM v3 + feed exposure, calibrated | -8.65 [-11.33, -6.15] | 0.249 [0.213, 0.284] | 0.1671 [0.1284, 0.2087] | 0.268 [0.214, 0.325] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.28 [-5.64, 5.23] | 0.217 [0.184, 0.251] | 0.1601 [0.1205, 0.2025] | 0.263 [0.207, 0.321] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -8.13 [-9.26, -6.92] | 0.249 [0.211, 0.286] | 0.1687 [0.1292, 0.2103] | 0.265 [0.211, 0.323] |
| Content similarity only (ranking) | n/a | 0.203 [0.163, 0.243] | 0.0963 [0.0611, 0.1386] | 0.241 [0.192, 0.296] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.193, 0.256] | 0.1610 [0.1213, 0.2034] | 0.260 [0.205, 0.319] |
| Constant size (calibration median comment count) | -7.68 [-11.47, -3.94] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 8.65 [6.15, 11.33] | -0.249 [-0.284, -0.213] | -0.1671 [-0.2087, -0.1284] | -0.268 [-0.325, -0.214] |
| Constant size (calibration median) | -0.70 [-2.73, 1.37] | n/a | n/a | n/a |
| Constant size (calibration mean) | 1.69 [-1.68, 4.95] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 5.40 [2.39, 8.35] | -0.255 [-0.291, -0.219] | -0.1682 [-0.2100, -0.1293] | -0.275 [-0.331, -0.223] |
| S-NEM v3, original settings, fixed topic vector | 8.65 [6.15, 11.32] | -0.249 [-0.284, -0.214] | -0.1670 [-0.2085, -0.1284] | -0.269 [-0.326, -0.214] |
| S-NEM v3, original settings, root-comment vector | 8.65 [6.15, 11.32] | -0.249 [-0.284, -0.214] | -0.1661 [-0.2081, -0.1269] | -0.266 [-0.324, -0.209] |
| S-NEM v3, calibrated (network only) | 19.87 [8.98, 33.00] | -0.249 [-0.284, -0.213] | -0.1676 [-0.2092, -0.1286] | -0.273 [-0.331, -0.218] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 8.37 [3.54, 12.90] | -0.032 [-0.064, -0.001] | -0.0070 [-0.0161, 0.0006] | -0.004 [-0.015, 0.007] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.52 [-1.56, 2.71] | 0.000 [-0.009, 0.008] | 0.0016 [0.0006, 0.0028] | -0.003 [-0.008, 0.003] |
| Content similarity only (ranking) | n/a | -0.045 [-0.062, -0.030] | -0.0708 [-0.1179, -0.0194] | -0.026 [-0.081, 0.035] |
| Subreddit activity only (ranking) | n/a | -0.024 [-0.055, 0.005] | -0.0060 [-0.0144, 0.0009] | -0.008 [-0.017, 0.000] |
| Constant size (calibration median comment count) | 0.97 [-1.99, 3.74] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.056 [0.043, 0.071] | 77.53 [60.45, 96.56] |
| S-NEM v3 + feed exposure, calibrated | 0.059 [0.047, 0.074] | 62.65 [47.64, 80.19] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.058 [0.046, 0.073] | 56.12 [41.88, 73.40] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.057 [0.044, 0.071] | 66.73 [50.55, 85.36] |
| Constant size (calibration median comment count) | n/a | 55.34 [39.89, 73.33] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.1, 'beta_feed': 0.0, 'alpha': 40.0, 'theta': 0.4, 'community_weight': 1.0, 'audience_power': 0.0, 'influence_power': 1.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.1, 'beta_feed': 0.1, 'alpha': 10.0, 'theta': 0.6, 'community_weight': 0.3, 'audience_power': 1.5, 'influence_power': 1.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 150.046 | 10.9 | 0.808 |
| 0.001 | 150.154 | 10.5 | 0.808 |
| 0.003 | 150.107 | 10.5 | 0.807 |
| 0.01 | 148.361 | 10.8 | 0.807 |
| 0.03 | 146.256 | 11.1 | 0.806 |
| 0.1 | 140.136 | 13.4 | 0.800 |
| 0.3 | 135.474 | 22.6 | 0.789 |
| 1.0 | 410.457 | 156.0 | 0.770 |
