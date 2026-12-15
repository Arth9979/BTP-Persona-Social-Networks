# Robustness suite for the calibrated cascade benchmark

**Generated:** 2026-11-16 14:15:30  
**Intervals:** bootstrap 95% over evaluation cascades

## C. Repeated calibration

| Seed | IC p | Calibrated S-NEM + feed settings |
|---|---|---|
| 1 | 0.008 | {'beta_0': 0.0, 'beta_feed': 0.06, 'alpha': 5.0, 'theta': 0.6, 'community_weight': 0.0, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 1.0, 'sub_persona': 0, 'lambda_t': 0.0} |
| 2 | 0.01 | {'beta_0': 0.0, 'beta_feed': 0.06, 'alpha': 10.0, 'theta': 0.4, 'community_weight': 0.0, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 1.0, 'sub_persona': 0, 'lambda_t': 0.0} |
| 3 | 0.008 | {'beta_0': 0.0, 'beta_feed': 0.04, 'alpha': 10.0, 'theta': 0.5, 'community_weight': 1.0, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 1.0, 'sub_persona': 0, 'lambda_t': 0.0} |

### Seed 1

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 | Mean pred. size |
|---|---|---|---|---|---|---|
| Seed only | 2.80 [2.62, 3.00] | 45.17 [42.22, 48.44] | 0.500 [0.500, 0.500] | 0.0009 [0.0006, 0.0014] | 0.007 [0.004, 0.010] | 1.00 |
| Constant size (calibration median) | 2.04 [1.87, 2.22] | n/a | n/a | n/a | n/a | 3.00 |
| IC, calibrated | 3.28 [3.04, 3.53] | 32.41 [30.22, 34.75] | 0.758 [0.748, 0.768] | 0.0329 [0.0279, 0.0386] | 0.219 [0.202, 0.234] | 3.31 |
| S-NEM v3 + feed exposure, calibrated | 2.47 [2.30, 2.63] | 20.46 [19.17, 21.83] | 0.962 [0.959, 0.965] | 0.0504 [0.0446, 0.0564] | 0.349 [0.331, 0.367] | 3.98 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.49 [2.33, 2.65] | 20.77 [19.46, 22.17] | 0.958 [0.954, 0.961] | 0.0432 [0.0378, 0.0488] | 0.322 [0.304, 0.341] | 4.01 |
| Subreddit activity only (ranking) | n/a | n/a | 0.958 [0.954, 0.961] | 0.0431 [0.0378, 0.0487] | 0.323 [0.305, 0.342] | n/a |

Paired difference to calibrated IC:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | -0.47 [-0.67, -0.29] | 12.76 [11.63, 14.02] | -0.258 [-0.268, -0.248] | -0.0320 [-0.0376, -0.0270] | -0.212 [-0.228, -0.195] |
| Constant size (calibration median) | -1.24 [-1.44, -1.06] | n/a | n/a | n/a | n/a |
| S-NEM v3 + feed exposure, calibrated | -0.81 [-1.02, -0.62] | -11.95 [-13.08, -10.91] | 0.204 [0.194, 0.214] | 0.0175 [0.0113, 0.0235] | 0.130 [0.114, 0.147] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.79 [-1.00, -0.60] | -11.63 [-12.76, -10.61] | 0.199 [0.189, 0.210] | 0.0103 [0.0047, 0.0161] | 0.103 [0.088, 0.119] |
| Subreddit activity only (ranking) | n/a | n/a | 0.199 [0.189, 0.210] | 0.0102 [0.0047, 0.0161] | 0.104 [0.089, 0.120] |

Paired difference to the model without content resonance:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | 0.31 [0.21, 0.42] | 24.40 [22.69, 26.28] | -0.458 [-0.461, -0.454] | -0.0423 [-0.0478, -0.0370] | -0.315 [-0.334, -0.297] |
| Constant size (calibration median) | -0.45 [-0.52, -0.38] | n/a | n/a | n/a | n/a |
| IC, calibrated | 0.79 [0.60, 1.00] | 11.63 [10.61, 12.76] | -0.199 [-0.210, -0.189] | -0.0103 [-0.0161, -0.0047] | -0.103 [-0.119, -0.088] |
| S-NEM v3 + feed exposure, calibrated | -0.02 [-0.08, 0.03] | -0.31 [-0.42, -0.22] | 0.004 [0.003, 0.006] | 0.0072 [0.0049, 0.0096] | 0.027 [0.019, 0.036] |
| Subreddit activity only (ranking) | n/a | n/a | 0.000 [0.000, 0.000] | -0.0000 [-0.0001, 0.0000] | 0.001 [-0.000, 0.003] |

### Seed 2

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 | Mean pred. size |
|---|---|---|---|---|---|---|
| Seed only | 2.95 [2.74, 3.20] | 47.59 [44.18, 51.62] | 0.500 [0.500, 0.500] | 0.0005 [0.0004, 0.0006] | 0.003 [0.002, 0.006] | 1.00 |
| Constant size (calibration median) | 2.19 [1.99, 2.42] | n/a | n/a | n/a | n/a | 3.00 |
| IC, calibrated | 5.16 [4.69, 5.67] | 34.15 [31.59, 37.05] | 0.777 [0.766, 0.787] | 0.0290 [0.0246, 0.0335] | 0.210 [0.194, 0.227] | 5.83 |
| S-NEM v3 + feed exposure, calibrated | 2.66 [2.47, 2.88] | 21.68 [20.13, 23.50] | 0.963 [0.959, 0.965] | 0.0505 [0.0449, 0.0562] | 0.343 [0.324, 0.361] | 4.17 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.63 [2.43, 2.85] | 21.87 [20.34, 23.68] | 0.957 [0.953, 0.960] | 0.0413 [0.0362, 0.0464] | 0.317 [0.299, 0.335] | 4.07 |
| Subreddit activity only (ranking) | n/a | n/a | 0.957 [0.953, 0.960] | 0.0413 [0.0363, 0.0464] | 0.317 [0.299, 0.335] | n/a |

Paired difference to calibrated IC:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | -2.21 [-2.64, -1.78] | 13.44 [12.09, 15.06] | -0.277 [-0.287, -0.266] | -0.0285 [-0.0329, -0.0242] | -0.207 [-0.223, -0.190] |
| Constant size (calibration median) | -2.97 [-3.41, -2.53] | n/a | n/a | n/a | n/a |
| S-NEM v3 + feed exposure, calibrated | -2.50 [-2.95, -2.05] | -12.48 [-13.76, -11.33] | 0.186 [0.176, 0.196] | 0.0216 [0.0166, 0.0267] | 0.133 [0.116, 0.149] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -2.53 [-2.99, -2.09] | -12.28 [-13.53, -11.16] | 0.180 [0.170, 0.190] | 0.0123 [0.0076, 0.0173] | 0.106 [0.090, 0.121] |
| Subreddit activity only (ranking) | n/a | n/a | 0.180 [0.170, 0.190] | 0.0123 [0.0076, 0.0174] | 0.106 [0.090, 0.121] |

Paired difference to the model without content resonance:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | 0.33 [0.22, 0.44] | 25.72 [23.75, 27.96] | -0.457 [-0.460, -0.453] | -0.0408 [-0.0459, -0.0358] | -0.314 [-0.331, -0.295] |
| Constant size (calibration median) | -0.44 [-0.51, -0.36] | n/a | n/a | n/a | n/a |
| IC, calibrated | 2.53 [2.09, 2.99] | 12.28 [11.16, 13.53] | -0.180 [-0.190, -0.170] | -0.0123 [-0.0173, -0.0076] | -0.106 [-0.121, -0.090] |
| S-NEM v3 + feed exposure, calibrated | 0.04 [-0.03, 0.10] | -0.20 [-0.33, -0.07] | 0.006 [0.005, 0.008] | 0.0093 [0.0063, 0.0122] | 0.026 [0.016, 0.037] |
| Subreddit activity only (ranking) | n/a | n/a | 0.000 [0.000, 0.000] | 0.0000 [-0.0000, 0.0001] | 0.000 [-0.002, 0.002] |

### Seed 3

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 | Mean pred. size |
|---|---|---|---|---|---|---|
| Seed only | 3.03 [2.78, 3.31] | 48.90 [44.87, 53.42] | 0.500 [0.500, 0.500] | 0.0005 [0.0005, 0.0006] | 0.006 [0.003, 0.008] | 1.00 |
| Constant size (calibration median) | 2.27 [2.03, 2.54] | n/a | n/a | n/a | n/a | 3.00 |
| IC, calibrated | 3.66 [3.36, 3.98] | 35.48 [32.52, 38.77] | 0.761 [0.751, 0.770] | 0.0287 [0.0249, 0.0331] | 0.212 [0.196, 0.228] | 3.51 |
| S-NEM v3 + feed exposure, calibrated | 2.37 [2.13, 2.63] | 22.78 [20.88, 24.94] | 0.957 [0.954, 0.960] | 0.0396 [0.0351, 0.0445] | 0.304 [0.287, 0.323] | 3.22 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.32 [2.09, 2.58] | 22.83 [20.90, 25.00] | 0.955 [0.952, 0.958] | 0.0377 [0.0333, 0.0425] | 0.302 [0.285, 0.321] | 3.01 |
| Subreddit activity only (ranking) | n/a | n/a | 0.955 [0.952, 0.958] | 0.0377 [0.0333, 0.0426] | 0.302 [0.285, 0.321] | n/a |

Paired difference to calibrated IC:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | -0.63 [-0.84, -0.43] | 13.42 [11.90, 15.20] | -0.261 [-0.270, -0.251] | -0.0282 [-0.0325, -0.0244] | -0.206 [-0.222, -0.190] |
| Constant size (calibration median) | -1.39 [-1.62, -1.18] | n/a | n/a | n/a | n/a |
| S-NEM v3 + feed exposure, calibrated | -1.30 [-1.52, -1.09] | -12.70 [-14.04, -11.52] | 0.197 [0.187, 0.206] | 0.0109 [0.0063, 0.0155] | 0.093 [0.076, 0.108] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -1.34 [-1.57, -1.13] | -12.65 [-13.98, -11.44] | 0.194 [0.185, 0.204] | 0.0090 [0.0045, 0.0135] | 0.090 [0.074, 0.106] |
| Subreddit activity only (ranking) | n/a | n/a | 0.194 [0.185, 0.204] | 0.0090 [0.0045, 0.0135] | 0.091 [0.074, 0.106] |

Paired difference to the model without content resonance:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | 0.72 [0.64, 0.78] | 26.07 [23.94, 28.49] | -0.455 [-0.458, -0.452] | -0.0372 [-0.0419, -0.0327] | -0.296 [-0.316, -0.279] |
| Constant size (calibration median) | -0.05 [-0.08, -0.02] | n/a | n/a | n/a | n/a |
| IC, calibrated | 1.34 [1.13, 1.57] | 12.65 [11.44, 13.98] | -0.194 [-0.204, -0.185] | -0.0090 [-0.0135, -0.0045] | -0.090 [-0.106, -0.074] |
| S-NEM v3 + feed exposure, calibrated | 0.05 [0.01, 0.08] | -0.05 [-0.18, 0.06] | 0.002 [0.001, 0.003] | 0.0019 [0.0012, 0.0027] | 0.002 [-0.002, 0.006] |
| Subreddit activity only (ranking) | n/a | n/a | 0.000 [0.000, 0.000] | 0.0000 [-0.0000, 0.0002] | 0.000 [-0.001, 0.002] |
