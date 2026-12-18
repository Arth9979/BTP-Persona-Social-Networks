# Calibrated Cascade Benchmark

**Generated:** 2026-12-18T08:55:25.050446  
**Graph (shared by all models):** 3428 users, 18002 edges  
**Cascades:** 78 calibration (25-27 May), 77 evaluation (28-31 May), out of 155 usable  
**Actual size in graph (evaluation):** mean 32.04, median 17; 77 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 31.04 [23.56, 39.44] | 0.133 [0.106, 0.160] | 0.500 [0.500, 0.500] | 0.0109 [0.0085, 0.0136] | 0.033 [0.023, 0.044] | 1.00 | n/a |
| Constant size (calibration median) | 21.68 [15.37, 28.80] | n/a | n/a | n/a | n/a | 18.50 | n/a |
| Constant size (calibration mean) | 24.07 [18.75, 30.16] | n/a | n/a | n/a | n/a | 30.23 | nan |
| IC (p=0.05, calibrated) | 28.19 [21.12, 36.31] | 0.133 [0.106, 0.160] | 0.500 [0.488, 0.511] | 0.0103 [0.0081, 0.0126] | 0.018 [0.011, 0.026] | 11.88 | 0.097 |
| S-NEM v3, original settings, fixed topic vector | 31.03 [23.56, 39.44] | 0.133 [0.106, 0.160] | 0.499 [0.499, 0.500] | 0.0105 [0.0081, 0.0132] | 0.027 [0.019, 0.037] | 1.01 | 0.109 |
| S-NEM v3, original settings, root-comment vector | 31.04 [23.56, 39.44] | 0.133 [0.106, 0.160] | 0.499 [0.499, 0.500] | 0.0113 [0.0088, 0.0143] | 0.029 [0.019, 0.039] | 1.00 | 0.087 |
| S-NEM v3, calibrated (network only) | 29.88 [22.00, 38.84] | 0.132 [0.106, 0.160] | 0.509 [0.497, 0.520] | 0.0114 [0.0089, 0.0139] | 0.036 [0.025, 0.050] | 17.13 | 0.112 |
| S-NEM v3 + feed exposure, calibrated | 22.25 [16.78, 28.41] | 0.131 [0.105, 0.159] | 0.764 [0.733, 0.794] | 0.1727 [0.1290, 0.2211] | 0.322 [0.262, 0.380] | 24.93 | 0.121 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 133.67 [116.76, 152.73] | 0.174 [0.138, 0.210] | 0.709 [0.674, 0.744] | 0.1581 [0.1194, 0.1985] | 0.270 [0.214, 0.330] | 164.11 | 0.160 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 22.87 [17.20, 29.40] | 0.138 [0.112, 0.166] | 0.764 [0.733, 0.795] | 0.1721 [0.1288, 0.2193] | 0.322 [0.262, 0.380] | 23.19 | 0.052 |
| Content similarity only (ranking) | n/a | n/a | 0.723 [0.693, 0.753] | 0.0888 [0.0545, 0.1328] | 0.200 [0.152, 0.255] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.725 [0.691, 0.758] | 0.1741 [0.1318, 0.2182] | 0.290 [0.234, 0.349] | n/a | n/a |
| Constant size (calibration median comment count) | 23.36 [17.95, 29.53] | n/a | n/a | n/a | n/a | 27.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 2.85 [-0.53, 5.80] | -0.000 [-0.011, 0.012] | 0.0006 [-0.0002, 0.0014] | 0.015 [0.004, 0.028] |
| Constant size (calibration median) | -6.50 [-9.95, -3.42] | n/a | n/a | n/a |
| Constant size (calibration mean) | -4.11 [-8.68, 0.10] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 2.85 [-0.53, 5.80] | -0.001 [-0.012, 0.011] | 0.0002 [-0.0007, 0.0013] | 0.009 [-0.003, 0.021] |
| S-NEM v3, original settings, root-comment vector | 2.85 [-0.53, 5.80] | -0.001 [-0.012, 0.011] | 0.0010 [0.0001, 0.0022] | 0.010 [-0.001, 0.022] |
| S-NEM v3, calibrated (network only) | 1.70 [-3.06, 6.41] | 0.008 [-0.001, 0.019] | 0.0011 [-0.0001, 0.0025] | 0.018 [0.006, 0.032] |
| S-NEM v3 + feed exposure, calibrated | -5.93 [-10.13, -1.98] | 0.263 [0.233, 0.293] | 0.1624 [0.1200, 0.2097] | 0.303 [0.244, 0.363] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 105.48 [85.93, 125.28] | 0.209 [0.177, 0.241] | 0.1478 [0.1102, 0.1878] | 0.251 [0.195, 0.314] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -5.31 [-9.11, -1.81] | 0.264 [0.233, 0.294] | 0.1618 [0.1198, 0.2082] | 0.303 [0.244, 0.363] |
| Content similarity only (ranking) | n/a | 0.223 [0.193, 0.252] | 0.0785 [0.0442, 0.1217] | 0.182 [0.134, 0.237] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.192, 0.256] | 0.1638 [0.1225, 0.2073] | 0.272 [0.215, 0.332] |
| Constant size (calibration median comment count) | -4.83 [-9.03, -0.88] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.36 [-11.55, -7.20] | n/a | n/a | n/a |
| Constant size (calibration mean) | -6.97 [-11.16, -2.63] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | -2.85 [-5.80, 0.53] | 0.000 [-0.012, 0.011] | -0.0006 [-0.0014, 0.0002] | -0.015 [-0.028, -0.004] |
| S-NEM v3, original settings, fixed topic vector | -0.01 [-0.01, -0.00] | -0.001 [-0.001, -0.000] | -0.0004 [-0.0012, 0.0004] | -0.006 [-0.018, 0.007] |
| S-NEM v3, original settings, root-comment vector | -0.00 [-0.01, -0.00] | -0.001 [-0.001, -0.000] | 0.0005 [-0.0004, 0.0014] | -0.004 [-0.017, 0.007] |
| S-NEM v3, calibrated (network only) | -1.16 [-6.73, 4.49] | 0.009 [-0.003, 0.020] | 0.0005 [-0.0007, 0.0021] | 0.004 [-0.013, 0.021] |
| S-NEM v3 + feed exposure, calibrated | -8.78 [-12.93, -4.43] | 0.264 [0.233, 0.294] | 0.1618 [0.1198, 0.2092] | 0.289 [0.229, 0.349] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 102.63 [82.66, 123.63] | 0.209 [0.174, 0.244] | 0.1472 [0.1094, 0.1873] | 0.237 [0.179, 0.299] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -8.17 [-11.64, -4.57] | 0.264 [0.233, 0.295] | 0.1613 [0.1195, 0.2073] | 0.289 [0.229, 0.349] |
| Content similarity only (ranking) | n/a | 0.223 [0.193, 0.253] | 0.0779 [0.0436, 0.1211] | 0.167 [0.120, 0.224] |
| Subreddit activity only (ranking) | n/a | 0.225 [0.191, 0.258] | 0.1632 [0.1218, 0.2067] | 0.257 [0.199, 0.319] |
| Constant size (calibration median comment count) | -7.68 [-11.34, -3.89] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 8.78 [4.43, 12.93] | -0.264 [-0.294, -0.233] | -0.1618 [-0.2092, -0.1198] | -0.289 [-0.349, -0.229] |
| Constant size (calibration median) | -0.57 [-3.64, 2.29] | n/a | n/a | n/a |
| Constant size (calibration mean) | 1.82 [-1.10, 4.40] | n/a | n/a | n/a |
| IC (p=0.05, calibrated) | 5.93 [1.98, 10.13] | -0.263 [-0.293, -0.233] | -0.1624 [-0.2097, -0.1200] | -0.303 [-0.363, -0.244] |
| S-NEM v3, original settings, fixed topic vector | 8.78 [4.43, 12.92] | -0.264 [-0.295, -0.233] | -0.1622 [-0.2093, -0.1197] | -0.295 [-0.354, -0.236] |
| S-NEM v3, original settings, root-comment vector | 8.78 [4.43, 12.92] | -0.264 [-0.295, -0.233] | -0.1614 [-0.2085, -0.1192] | -0.293 [-0.353, -0.237] |
| S-NEM v3, calibrated (network only) | 7.63 [2.00, 13.52] | -0.255 [-0.288, -0.223] | -0.1613 [-0.2086, -0.1191] | -0.285 [-0.344, -0.225] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 111.41 [92.88, 130.84] | -0.054 [-0.088, -0.023] | -0.0146 [-0.0683, 0.0284] | -0.052 [-0.106, -0.007] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.62 [-1.40, 2.52] | 0.001 [-0.001, 0.002] | -0.0006 [-0.0021, 0.0004] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.040 [-0.050, -0.031] | -0.0839 [-0.1081, -0.0598] | -0.121 [-0.168, -0.077] |
| Subreddit activity only (ranking) | n/a | -0.039 [-0.073, -0.008] | 0.0014 [-0.0523, 0.0452] | -0.032 [-0.088, 0.014] |
| Constant size (calibration median comment count) | 1.10 [-1.70, 3.55] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.057 [0.044, 0.071] | 76.47 [60.44, 95.42] |
| Constant size (calibration median) | n/a | 60.88 [45.10, 79.32] |
| Constant size (calibration mean) | n/a | 54.03 [38.96, 71.66] |
| IC (p=0.05, calibrated) | 0.057 [0.044, 0.071] | 69.14 [53.15, 87.36] |
| S-NEM v3, original settings, fixed topic vector | 0.057 [0.044, 0.071] | 76.46 [60.44, 95.41] |
| S-NEM v3, original settings, root-comment vector | 0.057 [0.044, 0.071] | 76.46 [60.44, 95.41] |
| S-NEM v3, calibrated (network only) | 0.056 [0.043, 0.070] | 67.72 [54.12, 84.18] |
| S-NEM v3 + feed exposure, calibrated | 0.057 [0.044, 0.071] | 59.33 [45.01, 76.14] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.083 [0.062, 0.106] | 103.47 [86.67, 122.04] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.060 [0.046, 0.074] | 59.02 [44.00, 76.93] |
| Constant size (calibration median comment count) | n/a | 55.34 [40.11, 73.02] |

## Calibrated settings

- IC: p = 0.05
- S-NEM (network only): {'beta_0': 0.03, 'beta_feed': 0.0, 'alpha': 5.0, 'theta': 0.6, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.01, 'beta_feed': 0.1, 'alpha': 10.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 119.198 | 21.9 | 0.810 |
| 0.001 | 118.965 | 20.7 | 0.809 |
| 0.003 | 116.795 | 21.1 | 0.809 |
| 0.01 | 114.456 | 24.8 | 0.808 |
| 0.03 | 115.982 | 30.2 | 0.807 |
| 0.1 | 151.429 | 48.2 | 0.802 |
| 0.3 | 221.031 | 83.3 | 0.793 |
| 1.0 | 716.970 | 242.0 | 0.782 |
