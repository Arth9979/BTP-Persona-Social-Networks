# Calibrated Cascade Benchmark

**Generated:** 2026-12-18T08:55:09.675077  
**Graph (shared by all models):** 3428 users, 18002 edges  
**Cascades:** 78 calibration (25-27 May), 77 evaluation (28-31 May), out of 155 usable  
**Actual size in graph (evaluation):** mean 32.04, median 17; 77 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 31.04 [23.65, 39.38] | 0.133 [0.108, 0.161] | 0.500 [0.500, 0.500] | 0.0110 [0.0085, 0.0138] | 0.035 [0.020, 0.054] | 1.00 | n/a |
| Constant size (calibration median) | 21.68 [15.31, 29.12] | n/a | n/a | n/a | n/a | 18.50 | n/a |
| Constant size (calibration mean) | 24.07 [18.90, 30.21] | n/a | n/a | n/a | n/a | 30.23 | nan |
| IC (p=0.05, calibrated) | 28.29 [20.84, 36.47] | 0.133 [0.108, 0.161] | 0.497 [0.487, 0.507] | 0.0111 [0.0087, 0.0136] | 0.022 [0.014, 0.031] | 10.90 | 0.103 |
| S-NEM v3, original settings, fixed topic vector | 31.03 [23.64, 39.37] | 0.133 [0.108, 0.161] | 0.499 [0.498, 0.500] | 0.0107 [0.0084, 0.0135] | 0.025 [0.015, 0.037] | 1.01 | 0.121 |
| S-NEM v3, original settings, root-comment vector | 31.04 [23.64, 39.37] | 0.133 [0.108, 0.161] | 0.500 [0.499, 0.500] | 0.0104 [0.0081, 0.0130] | 0.026 [0.017, 0.036] | 1.00 | 0.096 |
| S-NEM v3, calibrated (network only) | 28.00 [21.13, 36.04] | 0.131 [0.107, 0.160] | 0.503 [0.494, 0.512] | 0.0116 [0.0092, 0.0143] | 0.028 [0.018, 0.040] | 15.03 | 0.127 |
| S-NEM v3 + feed exposure, calibrated | 23.39 [16.71, 30.76] | 0.132 [0.107, 0.161] | 0.762 [0.729, 0.793] | 0.1691 [0.1298, 0.2154] | 0.314 [0.260, 0.372] | 12.03 | 0.237 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 671.95 [595.88, 750.38] | 0.118 [0.093, 0.144] | 0.700 [0.665, 0.734] | 0.1277 [0.0944, 0.1614] | 0.259 [0.206, 0.316] | 703.99 | 0.052 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 24.46 [17.33, 32.65] | 0.133 [0.108, 0.161] | 0.764 [0.731, 0.794] | 0.1718 [0.1323, 0.2178] | 0.322 [0.267, 0.379] | 9.04 | 0.134 |
| Content similarity only (ranking) | n/a | n/a | 0.723 [0.692, 0.753] | 0.0893 [0.0562, 0.1298] | 0.200 [0.154, 0.252] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.725 [0.692, 0.758] | 0.1743 [0.1319, 0.2158] | 0.292 [0.235, 0.352] | n/a | n/a |
| Constant size (calibration median comment count) | 23.36 [17.99, 29.81] | n/a | n/a | n/a | n/a | 27.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 2.75 [-0.31, 5.25] | 0.003 [-0.007, 0.013] | -0.0001 [-0.0012, 0.0010] | 0.013 [-0.004, 0.034] |
| Constant size (calibration median) | -6.61 [-9.79, -3.86] | n/a | n/a | n/a |
| Constant size (calibration mean) | -4.22 [-8.57, -0.02] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 2.74 [-0.32, 5.24] | 0.002 [-0.008, 0.012] | -0.0003 [-0.0016, 0.0008] | 0.004 [-0.008, 0.016] |
| S-NEM v3, original settings, root-comment vector | 2.74 [-0.32, 5.24] | 0.002 [-0.007, 0.012] | -0.0006 [-0.0016, 0.0003] | 0.005 [-0.009, 0.018] |
| S-NEM v3, calibrated (network only) | -0.29 [-4.42, 3.42] | 0.005 [-0.002, 0.014] | 0.0005 [-0.0009, 0.0021] | 0.007 [-0.007, 0.021] |
| S-NEM v3 + feed exposure, calibrated | -4.90 [-7.25, -2.70] | 0.265 [0.234, 0.295] | 0.1580 [0.1197, 0.2031] | 0.293 [0.239, 0.350] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 643.65 [568.42, 722.05] | 0.203 [0.171, 0.232] | 0.1166 [0.0836, 0.1499] | 0.237 [0.183, 0.294] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -3.83 [-6.80, -1.32] | 0.267 [0.236, 0.296] | 0.1608 [0.1221, 0.2058] | 0.300 [0.247, 0.357] |
| Content similarity only (ranking) | n/a | 0.226 [0.196, 0.255] | 0.0783 [0.0460, 0.1182] | 0.179 [0.130, 0.232] |
| Subreddit activity only (ranking) | n/a | 0.227 [0.196, 0.258] | 0.1632 [0.1214, 0.2039] | 0.271 [0.213, 0.332] |
| Constant size (calibration median comment count) | -4.94 [-8.91, -1.15] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.36 [-11.46, -7.10] | n/a | n/a | n/a |
| Constant size (calibration mean) | -6.97 [-11.03, -2.76] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | -2.75 [-5.25, 0.31] | -0.003 [-0.013, 0.007] | 0.0001 [-0.0010, 0.0012] | -0.013 [-0.034, 0.004] |
| S-NEM v3, original settings, fixed topic vector | -0.01 [-0.01, -0.00] | -0.001 [-0.002, -0.000] | -0.0003 [-0.0013, 0.0009] | -0.009 [-0.031, 0.009] |
| S-NEM v3, original settings, root-comment vector | -0.00 [-0.01, -0.00] | -0.000 [-0.001, -0.000] | -0.0006 [-0.0014, 0.0003] | -0.008 [-0.030, 0.009] |
| S-NEM v3, calibrated (network only) | -3.04 [-8.04, 2.31] | 0.003 [-0.006, 0.012] | 0.0006 [-0.0007, 0.0020] | -0.007 [-0.027, 0.013] |
| S-NEM v3 + feed exposure, calibrated | -7.65 [-9.52, -5.70] | 0.262 [0.229, 0.293] | 0.1581 [0.1198, 0.2031] | 0.279 [0.219, 0.341] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 640.91 [565.60, 720.10] | 0.200 [0.165, 0.234] | 0.1167 [0.0835, 0.1502] | 0.224 [0.168, 0.286] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -6.58 [-7.40, -5.66] | 0.264 [0.231, 0.294] | 0.1608 [0.1221, 0.2061] | 0.287 [0.226, 0.349] |
| Content similarity only (ranking) | n/a | 0.223 [0.192, 0.253] | 0.0783 [0.0459, 0.1187] | 0.166 [0.115, 0.221] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.192, 0.258] | 0.1633 [0.1217, 0.2041] | 0.258 [0.195, 0.322] |
| Constant size (calibration median comment count) | -7.68 [-11.25, -3.98] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 7.65 [5.70, 9.52] | -0.262 [-0.293, -0.229] | -0.1581 [-0.2031, -0.1198] | -0.279 [-0.341, -0.219] |
| Constant size (calibration median) | -1.71 [-3.71, 0.17] | n/a | n/a | n/a |
| Constant size (calibration mean) | 0.68 [-2.92, 4.13] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 4.90 [2.70, 7.25] | -0.265 [-0.295, -0.234] | -0.1580 [-0.2031, -0.1197] | -0.293 [-0.350, -0.239] |
| S-NEM v3, original settings, fixed topic vector | 7.64 [5.69, 9.51] | -0.263 [-0.294, -0.230] | -0.1584 [-0.2036, -0.1200] | -0.289 [-0.350, -0.233] |
| S-NEM v3, original settings, root-comment vector | 7.65 [5.69, 9.52] | -0.262 [-0.293, -0.229] | -0.1587 [-0.2037, -0.1202] | -0.288 [-0.345, -0.233] |
| S-NEM v3, calibrated (network only) | 4.61 [0.14, 9.04] | -0.259 [-0.290, -0.226] | -0.1575 [-0.2030, -0.1185] | -0.286 [-0.342, -0.231] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 648.56 [572.53, 727.73] | -0.062 [-0.093, -0.033] | -0.0414 [-0.0881, -0.0030] | -0.056 [-0.106, -0.013] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 1.07 [-0.67, 2.69] | 0.002 [-0.000, 0.004] | 0.0027 [-0.0001, 0.0062] | 0.007 [0.002, 0.014] |
| Content similarity only (ranking) | n/a | -0.039 [-0.048, -0.029] | -0.0798 [-0.1032, -0.0569] | -0.114 [-0.161, -0.066] |
| Subreddit activity only (ranking) | n/a | -0.037 [-0.069, -0.008] | 0.0052 [-0.0442, 0.0478] | -0.022 [-0.075, 0.023] |
| Constant size (calibration median comment count) | -0.03 [-3.20, 2.99] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.057 [0.044, 0.072] | 76.47 [59.95, 94.68] |
| Constant size (calibration median) | n/a | 60.88 [44.76, 78.54] |
| Constant size (calibration mean) | n/a | 54.03 [38.93, 71.09] |
| IC (p=0.05, calibrated) | 0.057 [0.044, 0.072] | 70.09 [54.14, 88.21] |
| S-NEM v3, original settings, fixed topic vector | 0.057 [0.044, 0.072] | 76.46 [59.94, 94.67] |
| S-NEM v3, original settings, root-comment vector | 0.057 [0.044, 0.072] | 76.46 [59.94, 94.67] |
| S-NEM v3, calibrated (network only) | 0.056 [0.044, 0.071] | 68.14 [53.82, 83.73] |
| S-NEM v3 + feed exposure, calibrated | 0.057 [0.044, 0.071] | 66.81 [51.08, 84.21] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.083 [0.065, 0.102] | 626.52 [551.37, 705.90] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.057 [0.044, 0.072] | 68.68 [52.24, 86.92] |
| Constant size (calibration median comment count) | n/a | 55.34 [40.03, 72.57] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.03, 'beta_feed': 0.0, 'alpha': 5.0, 'theta': 0.6, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.03, 'beta_feed': 0.08, 'alpha': 10.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 141.607 | 8.3 | 0.810 |
| 0.001 | 140.201 | 8.4 | 0.810 |
| 0.003 | 138.668 | 8.5 | 0.810 |
| 0.01 | 131.350 | 10.0 | 0.809 |
| 0.03 | 126.269 | 14.5 | 0.807 |
| 0.1 | 147.588 | 30.8 | 0.802 |
| 0.3 | 194.317 | 58.4 | 0.792 |
| 1.0 | 574.472 | 181.9 | 0.776 |
