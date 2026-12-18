# Calibrated Cascade Benchmark

**Generated:** 2026-12-17T21:51:53.413728  
**Graph (shared by all models):** 7290 users, 211348 edges  
**Cascades:** 132 calibration (25-27 May), 136 evaluation (28-31 May), out of 268 usable  
**Actual size in graph (evaluation):** mean 50.40, median 22; 136 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 49.40 [40.29, 59.99] | 0.128 [0.107, 0.151] | 0.500 [0.500, 0.500] | 0.0082 [0.0068, 0.0098] | 0.014 [0.009, 0.021] | 1.00 | n/a |
| Constant size (calibration median) | 40.08 [31.82, 49.18] | n/a | n/a | n/a | n/a | 24.50 | n/a |
| Constant size (calibration mean) | 44.24 [37.52, 51.85] | n/a | n/a | n/a | n/a | 44.73 | nan |
| IC (p=0.01, calibrated) | 45.99 [37.08, 56.07] | 0.128 [0.107, 0.151] | 0.504 [0.491, 0.517] | 0.0079 [0.0066, 0.0095] | 0.013 [0.008, 0.019] | 8.56 | -0.031 |
| S-NEM v3, original settings, fixed topic vector | 49.51 [40.40, 59.98] | 0.128 [0.107, 0.151] | 0.499 [0.496, 0.501] | 0.0079 [0.0065, 0.0096] | 0.011 [0.007, 0.015] | 1.53 | 0.004 |
| S-NEM v3, original settings, root-comment vector | 49.34 [40.19, 59.91] | 0.128 [0.107, 0.151] | 0.498 [0.495, 0.500] | 0.0079 [0.0066, 0.0094] | 0.016 [0.010, 0.022] | 1.06 | -0.054 |
| S-NEM v3, calibrated (network only) | 75.38 [61.05, 90.98] | 0.127 [0.105, 0.149] | 0.516 [0.502, 0.530] | 0.0086 [0.0072, 0.0102] | 0.020 [0.013, 0.030] | 63.98 | -0.081 |
| S-NEM v3 + feed exposure, calibrated | 54.77 [47.34, 62.75] | 0.126 [0.106, 0.148] | 0.744 [0.720, 0.769] | 0.0686 [0.0532, 0.0872] | 0.223 [0.180, 0.269] | 58.54 | -0.088 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 46.88 [39.19, 55.09] | 0.127 [0.106, 0.149] | 0.757 [0.732, 0.782] | 0.0718 [0.0557, 0.0910] | 0.234 [0.190, 0.280] | 39.41 | -0.108 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 40.80 [31.94, 50.82] | 0.128 [0.107, 0.151] | 0.725 [0.698, 0.751] | 0.0696 [0.0539, 0.0885] | 0.222 [0.179, 0.267] | 17.58 | -0.036 |
| Content similarity only (ranking) | n/a | n/a | 0.649 [0.620, 0.678] | 0.0458 [0.0332, 0.0605] | 0.122 [0.092, 0.155] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.760 [0.738, 0.783] | 0.0722 [0.0563, 0.0913] | 0.239 [0.194, 0.285] | n/a | n/a |
| Constant size (calibration median comment count) | 44.18 [37.44, 51.80] | n/a | n/a | n/a | n/a | 44.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.41 [1.49, 5.30] | -0.004 [-0.017, 0.009] | 0.0003 [-0.0006, 0.0012] | 0.001 [-0.007, 0.010] |
| Constant size (calibration median) | -5.91 [-8.77, -3.16] | n/a | n/a | n/a |
| Constant size (calibration mean) | -1.75 [-7.27, 3.29] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 3.52 [1.68, 5.34] | -0.006 [-0.018, 0.007] | -0.0000 [-0.0006, 0.0006] | -0.002 [-0.008, 0.004] |
| S-NEM v3, original settings, root-comment vector | 3.34 [1.39, 5.28] | -0.006 [-0.018, 0.005] | -0.0000 [-0.0006, 0.0005] | 0.003 [-0.004, 0.010] |
| S-NEM v3, calibrated (network only) | 29.39 [15.72, 43.92] | 0.011 [0.002, 0.021] | 0.0007 [-0.0000, 0.0013] | 0.007 [-0.001, 0.016] |
| S-NEM v3 + feed exposure, calibrated | 8.77 [0.86, 16.41] | 0.239 [0.214, 0.265] | 0.0606 [0.0451, 0.0794] | 0.210 [0.165, 0.256] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.89 [-3.99, 5.64] | 0.253 [0.230, 0.277] | 0.0638 [0.0480, 0.0832] | 0.221 [0.174, 0.268] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -5.19 [-7.56, -2.93] | 0.220 [0.189, 0.250] | 0.0616 [0.0459, 0.0805] | 0.208 [0.164, 0.255] |
| Content similarity only (ranking) | n/a | 0.144 [0.111, 0.178] | 0.0379 [0.0253, 0.0521] | 0.109 [0.079, 0.142] |
| Subreddit activity only (ranking) | n/a | 0.256 [0.231, 0.280] | 0.0642 [0.0484, 0.0835] | 0.226 [0.179, 0.272] |
| Constant size (calibration median comment count) | -1.82 [-7.30, 3.21] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.32 [-11.83, -6.88] | n/a | n/a | n/a |
| Constant size (calibration mean) | -5.15 [-10.64, 0.10] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -3.41 [-5.30, -1.49] | 0.004 [-0.009, 0.017] | -0.0003 [-0.0012, 0.0006] | -0.001 [-0.010, 0.007] |
| S-NEM v3, original settings, fixed topic vector | 0.11 [-0.19, 0.61] | -0.001 [-0.004, 0.001] | -0.0003 [-0.0013, 0.0007] | -0.003 [-0.011, 0.003] |
| S-NEM v3, original settings, root-comment vector | -0.06 [-0.14, -0.01] | -0.002 [-0.005, 0.000] | -0.0003 [-0.0012, 0.0004] | 0.002 [-0.006, 0.010] |
| S-NEM v3, calibrated (network only) | 25.98 [11.79, 40.75] | 0.016 [0.002, 0.030] | 0.0004 [-0.0006, 0.0013] | 0.006 [-0.004, 0.017] |
| S-NEM v3 + feed exposure, calibrated | 5.37 [-2.96, 13.88] | 0.244 [0.220, 0.269] | 0.0604 [0.0448, 0.0791] | 0.208 [0.166, 0.255] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -2.52 [-7.91, 2.90] | 0.257 [0.232, 0.282] | 0.0636 [0.0476, 0.0829] | 0.220 [0.175, 0.266] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -8.60 [-10.33, -6.79] | 0.225 [0.198, 0.251] | 0.0614 [0.0457, 0.0802] | 0.207 [0.165, 0.253] |
| Content similarity only (ranking) | n/a | 0.149 [0.120, 0.178] | 0.0376 [0.0250, 0.0518] | 0.108 [0.077, 0.141] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.238, 0.283] | 0.0639 [0.0480, 0.0835] | 0.225 [0.180, 0.271] |
| Constant size (calibration median comment count) | -5.22 [-10.69, 0.02] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -5.37 [-13.88, 2.96] | -0.244 [-0.269, -0.220] | -0.0604 [-0.0791, -0.0448] | -0.208 [-0.255, -0.166] |
| Constant size (calibration median) | -14.69 [-21.84, -7.96] | n/a | n/a | n/a |
| Constant size (calibration mean) | -10.52 [-16.37, -5.37] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -8.77 [-16.41, -0.86] | -0.239 [-0.265, -0.214] | -0.0606 [-0.0794, -0.0451] | -0.210 [-0.256, -0.165] |
| S-NEM v3, original settings, fixed topic vector | -5.26 [-13.45, 2.88] | -0.245 [-0.270, -0.221] | -0.0607 [-0.0793, -0.0451] | -0.212 [-0.258, -0.169] |
| S-NEM v3, original settings, root-comment vector | -5.43 [-13.99, 2.92] | -0.246 [-0.270, -0.222] | -0.0607 [-0.0793, -0.0451] | -0.207 [-0.254, -0.163] |
| S-NEM v3, calibrated (network only) | 20.61 [7.37, 33.60] | -0.228 [-0.252, -0.203] | -0.0600 [-0.0785, -0.0445] | -0.202 [-0.250, -0.158] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -7.89 [-12.07, -3.44] | 0.014 [0.007, 0.020] | 0.0032 [0.0020, 0.0045] | 0.011 [0.002, 0.028] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -13.97 [-21.85, -6.50] | -0.019 [-0.032, -0.006] | 0.0010 [0.0006, 0.0014] | -0.001 [-0.003, 0.000] |
| Content similarity only (ranking) | n/a | -0.095 [-0.113, -0.077] | -0.0228 [-0.0310, -0.0158] | -0.100 [-0.142, -0.064] |
| Subreddit activity only (ranking) | n/a | 0.017 [0.009, 0.024] | 0.0036 [0.0024, 0.0048] | 0.016 [0.005, 0.033] |
| Constant size (calibration median comment count) | -10.59 [-16.48, -5.42] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.090 [0.070, 0.112] | 167.88 [125.25, 216.00] |
| Constant size (calibration median) | n/a | 153.18 [111.21, 201.09] |
| Constant size (calibration mean) | n/a | 148.65 [107.08, 196.09] |
| IC (p=0.01, calibrated) | 0.090 [0.070, 0.112] | 163.11 [120.46, 211.17] |
| S-NEM v3, original settings, fixed topic vector | 0.090 [0.070, 0.112] | 167.34 [124.68, 215.59] |
| S-NEM v3, original settings, root-comment vector | 0.090 [0.070, 0.112] | 167.81 [125.23, 215.95] |
| S-NEM v3, calibrated (network only) | 0.089 [0.069, 0.111] | 173.52 [132.74, 220.85] |
| S-NEM v3 + feed exposure, calibrated | 0.089 [0.070, 0.111] | 154.76 [114.66, 201.74] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.089 [0.070, 0.111] | 153.55 [112.74, 200.40] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.090 [0.070, 0.112] | 156.54 [114.55, 204.83] |
| Constant size (calibration median comment count) | n/a | 148.69 [107.13, 196.16] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.003, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.3, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.001, 'beta_feed': 0.08, 'alpha': 2.0, 'theta': 0.5, 'community_weight': 1.0, 'audience_power': 1.5, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 257.952 | 17.9 | 0.784 |
| 0.001 | 246.937 | 57.8 | 0.799 |
| 0.003 | 1395.125 | 707.1 | 0.791 |
| 0.01 | rejected | | |
| 0.03 | rejected | | |
| 0.1 | rejected | | |
| 0.3 | rejected | | |
| 1.0 | rejected | | |
