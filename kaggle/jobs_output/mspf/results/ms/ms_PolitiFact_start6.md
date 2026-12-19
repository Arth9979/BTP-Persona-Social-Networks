# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T09:38:43.484107  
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
| S-NEM v3, calibrated (network only) | 39.48 [29.66, 50.58] | 0.131 [0.107, 0.161] | 0.500 [0.492, 0.507] | 0.0105 [0.0083, 0.0130] | 0.025 [0.016, 0.036] | 21.57 | 0.024 |
| S-NEM v3 + feed exposure, calibrated | 22.49 [16.20, 29.67] | 0.133 [0.108, 0.163] | 0.684 [0.636, 0.727] | 0.1739 [0.1328, 0.2178] | 0.291 [0.236, 0.348] | 19.51 | 0.062 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 22.56 [15.55, 30.68] | 0.133 [0.108, 0.163] | 0.723 [0.689, 0.755] | 0.1756 [0.1346, 0.2193] | 0.292 [0.236, 0.351] | 15.06 | -0.023 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 22.95 [16.77, 29.99] | 0.133 [0.108, 0.163] | 0.684 [0.635, 0.727] | 0.1725 [0.1315, 0.2165] | 0.288 [0.233, 0.347] | 18.87 | 0.014 |
| Content similarity only (ranking) | n/a | n/a | 0.596 [0.543, 0.646] | 0.0677 [0.0466, 0.0916] | 0.242 [0.196, 0.291] | n/a | n/a |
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
| S-NEM v3, calibrated (network only) | 11.70 [5.44, 19.04] | 0.006 [-0.003, 0.016] | 0.0006 [-0.0002, 0.0014] | 0.003 [-0.009, 0.015] |
| S-NEM v3 + feed exposure, calibrated | -5.29 [-8.58, -2.12] | 0.190 [0.142, 0.234] | 0.1640 [0.1243, 0.2075] | 0.268 [0.215, 0.325] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -5.22 [-8.31, -2.09] | 0.229 [0.196, 0.260] | 0.1657 [0.1250, 0.2091] | 0.269 [0.215, 0.327] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -4.84 [-8.03, -1.74] | 0.190 [0.141, 0.235] | 0.1626 [0.1227, 0.2058] | 0.266 [0.212, 0.323] |
| Content similarity only (ranking) | n/a | 0.102 [0.050, 0.152] | 0.0578 [0.0380, 0.0802] | 0.220 [0.174, 0.269] |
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
| S-NEM v3, calibrated (network only) | 8.44 [1.48, 17.11] | -0.000 [-0.008, 0.007] | -0.0006 [-0.0016, 0.0004] | -0.004 [-0.018, 0.010] |
| S-NEM v3 + feed exposure, calibrated | -8.55 [-10.93, -6.07] | 0.184 [0.136, 0.227] | 0.1628 [0.1227, 0.2063] | 0.261 [0.207, 0.319] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -8.47 [-10.04, -6.76] | 0.223 [0.189, 0.255] | 0.1645 [0.1241, 0.2076] | 0.263 [0.206, 0.322] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -8.09 [-10.43, -5.72] | 0.184 [0.135, 0.227] | 0.1614 [0.1217, 0.2046] | 0.259 [0.204, 0.319] |
| Content similarity only (ranking) | n/a | 0.096 [0.043, 0.146] | 0.0566 [0.0370, 0.0789] | 0.213 [0.165, 0.261] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.193, 0.256] | 0.1610 [0.1213, 0.2034] | 0.260 [0.205, 0.319] |
| Constant size (calibration median comment count) | -7.68 [-11.47, -3.94] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 8.55 [6.07, 10.93] | -0.184 [-0.227, -0.136] | -0.1628 [-0.2063, -0.1227] | -0.261 [-0.319, -0.207] |
| Constant size (calibration median) | -0.81 [-2.00, 0.38] | n/a | n/a | n/a |
| Constant size (calibration mean) | 1.58 [-0.94, 4.19] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 5.29 [2.12, 8.58] | -0.190 [-0.234, -0.142] | -0.1640 [-0.2075, -0.1243] | -0.268 [-0.325, -0.215] |
| S-NEM v3, original settings, fixed topic vector | 8.54 [6.07, 10.92] | -0.184 [-0.227, -0.137] | -0.1627 [-0.2058, -0.1224] | -0.262 [-0.320, -0.207] |
| S-NEM v3, original settings, root-comment vector | 8.54 [6.07, 10.93] | -0.184 [-0.227, -0.137] | -0.1618 [-0.2059, -0.1213] | -0.259 [-0.318, -0.200] |
| S-NEM v3, calibrated (network only) | 16.99 [9.85, 25.61] | -0.184 [-0.226, -0.135] | -0.1634 [-0.2071, -0.1234] | -0.265 [-0.325, -0.209] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.07 [-1.52, 1.69] | 0.039 [0.016, 0.064] | 0.0017 [-0.0005, 0.0041] | 0.001 [-0.004, 0.006] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.45 [-1.26, 2.10] | 0.000 [-0.004, 0.007] | -0.0014 [-0.0030, 0.0002] | -0.002 [-0.006, 0.000] |
| Content similarity only (ranking) | n/a | -0.088 [-0.117, -0.062] | -0.1062 [-0.1387, -0.0775] | -0.048 [-0.067, -0.031] |
| Subreddit activity only (ranking) | n/a | 0.041 [0.020, 0.064] | -0.0018 [-0.0040, 0.0006] | -0.001 [-0.005, 0.003] |
| Constant size (calibration median comment count) | 0.86 [-1.18, 2.96] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.056 [0.044, 0.071] | 73.85 [57.51, 91.92] |
| S-NEM v3 + feed exposure, calibrated | 0.057 [0.044, 0.071] | 60.39 [44.41, 78.70] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.057 [0.044, 0.071] | 63.94 [47.53, 82.35] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.057 [0.044, 0.071] | 61.21 [45.39, 79.41] |
| Constant size (calibration median comment count) | n/a | 55.34 [39.89, 73.33] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.03, 'beta_feed': 0.0, 'alpha': 5.0, 'theta': 0.1, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.001, 'beta_feed': 0.1, 'alpha': 10.0, 'theta': 0.3, 'community_weight': 1.0, 'audience_power': 1.0, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 160.408 | 19.0 | 0.789 |
| 0.001 | 154.472 | 22.3 | 0.789 |
| 0.003 | 157.273 | 26.8 | 0.788 |
| 0.01 | 179.144 | 70.9 | 0.770 |
| 0.03 | 948.012 | 564.2 | 0.745 |
| 0.1 | 6064.138 | 1577.0 | 0.740 |
| 0.3 | 14543.928 | 2165.0 | 0.703 |
| 1.0 | 24050.335 | 2590.8 | 0.661 |
