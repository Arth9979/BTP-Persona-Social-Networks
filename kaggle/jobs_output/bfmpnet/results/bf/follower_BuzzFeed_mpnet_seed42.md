# Calibrated Cascade Benchmark

**Generated:** 2026-12-18T13:22:39.177212  
**Graph (shared by all models):** 7290 users, 211348 edges  
**Cascades:** 132 calibration (25-27 May), 136 evaluation (28-31 May), out of 268 usable  
**Actual size in graph (evaluation):** mean 50.40, median 22; 136 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 49.40 [39.45, 59.63] | 0.128 [0.107, 0.151] | 0.500 [0.500, 0.500] | 0.0075 [0.0061, 0.0090] | 0.012 [0.008, 0.017] | 1.00 | n/a |
| Constant size (calibration median) | 40.08 [31.54, 49.23] | n/a | n/a | n/a | n/a | 24.50 | n/a |
| Constant size (calibration mean) | 44.24 [37.45, 51.82] | n/a | n/a | n/a | n/a | 44.73 | nan |
| IC (p=0.01, calibrated) | 46.20 [36.75, 55.81] | 0.128 [0.107, 0.151] | 0.502 [0.488, 0.514] | 0.0082 [0.0066, 0.0100] | 0.014 [0.009, 0.019] | 8.87 | -0.008 |
| S-NEM v3, original settings, fixed topic vector | 49.54 [39.55, 59.68] | 0.128 [0.107, 0.151] | 0.498 [0.492, 0.503] | 0.0081 [0.0067, 0.0097] | 0.016 [0.011, 0.023] | 1.72 | -0.037 |
| S-NEM v3, original settings, root-comment vector | 49.24 [39.30, 59.53] | 0.128 [0.107, 0.151] | 0.498 [0.496, 0.501] | 0.0079 [0.0065, 0.0095] | 0.015 [0.010, 0.021] | 1.16 | -0.045 |
| S-NEM v3, calibrated (network only) | 95.09 [76.36, 115.61] | 0.126 [0.105, 0.149] | 0.513 [0.499, 0.526] | 0.0083 [0.0068, 0.0097] | 0.015 [0.010, 0.022] | 87.85 | -0.068 |
| S-NEM v3 + feed exposure, calibrated | 50.06 [43.47, 57.33] | 0.124 [0.105, 0.145] | 0.781 [0.754, 0.805] | 0.0768 [0.0594, 0.0955] | 0.253 [0.205, 0.301] | 49.62 | -0.157 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 49.54 [43.40, 56.48] | 0.124 [0.105, 0.144] | 0.760 [0.738, 0.782] | 0.0722 [0.0551, 0.0907] | 0.235 [0.190, 0.283] | 53.32 | -0.012 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 48.64 [42.04, 55.90] | 0.125 [0.106, 0.145] | 0.781 [0.754, 0.805] | 0.0768 [0.0594, 0.0955] | 0.253 [0.205, 0.301] | 48.33 | -0.065 |
| Content similarity only (ranking) | n/a | n/a | 0.703 [0.675, 0.732] | 0.0449 [0.0280, 0.0656] | 0.135 [0.107, 0.166] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.760 [0.738, 0.782] | 0.0723 [0.0552, 0.0906] | 0.237 [0.193, 0.285] | n/a | n/a |
| Constant size (calibration median comment count) | 44.18 [37.38, 51.77] | n/a | n/a | n/a | n/a | 44.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.20 [1.09, 5.28] | -0.002 [-0.014, 0.012] | -0.0007 [-0.0018, 0.0002] | -0.002 [-0.009, 0.006] |
| Constant size (calibration median) | -6.12 [-8.89, -3.39] | n/a | n/a | n/a |
| Constant size (calibration mean) | -1.96 [-7.26, 3.04] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 3.34 [1.40, 5.26] | -0.003 [-0.013, 0.007] | -0.0000 [-0.0008, 0.0006] | 0.002 [-0.005, 0.010] |
| S-NEM v3, original settings, root-comment vector | 3.05 [0.84, 5.20] | -0.003 [-0.014, 0.010] | -0.0002 [-0.0013, 0.0005] | 0.001 [-0.006, 0.008] |
| S-NEM v3, calibrated (network only) | 48.89 [29.89, 69.30] | 0.012 [0.002, 0.021] | 0.0001 [-0.0010, 0.0009] | 0.002 [-0.003, 0.006] |
| S-NEM v3 + feed exposure, calibrated | 3.86 [-2.00, 9.63] | 0.279 [0.253, 0.305] | 0.0686 [0.0511, 0.0874] | 0.239 [0.190, 0.289] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 3.35 [-2.97, 9.82] | 0.259 [0.234, 0.283] | 0.0640 [0.0468, 0.0825] | 0.221 [0.174, 0.269] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 2.44 [-3.41, 8.13] | 0.279 [0.253, 0.305] | 0.0686 [0.0511, 0.0874] | 0.239 [0.190, 0.289] |
| Content similarity only (ranking) | n/a | 0.202 [0.171, 0.231] | 0.0367 [0.0202, 0.0576] | 0.121 [0.092, 0.153] |
| Subreddit activity only (ranking) | n/a | 0.259 [0.234, 0.283] | 0.0641 [0.0471, 0.0824] | 0.224 [0.177, 0.272] |
| Constant size (calibration median comment count) | -2.02 [-7.28, 2.94] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.32 [-11.96, -6.65] | n/a | n/a | n/a |
| Constant size (calibration mean) | -5.15 [-10.61, 0.37] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -3.20 [-5.28, -1.09] | 0.002 [-0.012, 0.014] | 0.0007 [-0.0002, 0.0018] | 0.002 [-0.006, 0.009] |
| S-NEM v3, original settings, fixed topic vector | 0.14 [-0.28, 0.82] | -0.002 [-0.008, 0.003] | 0.0006 [0.0000, 0.0013] | 0.004 [-0.003, 0.012] |
| S-NEM v3, original settings, root-comment vector | -0.15 [-0.35, -0.02] | -0.002 [-0.004, 0.001] | 0.0004 [-0.0001, 0.0010] | 0.003 [-0.004, 0.010] |
| S-NEM v3, calibrated (network only) | 45.69 [26.47, 66.60] | 0.013 [-0.001, 0.026] | 0.0008 [0.0001, 0.0015] | 0.003 [-0.004, 0.011] |
| S-NEM v3 + feed exposure, calibrated | 0.66 [-5.33, 6.97] | 0.281 [0.254, 0.305] | 0.0693 [0.0518, 0.0880] | 0.241 [0.193, 0.289] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.15 [-6.29, 7.06] | 0.260 [0.238, 0.282] | 0.0647 [0.0475, 0.0832] | 0.223 [0.178, 0.271] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.76 [-6.69, 5.07] | 0.281 [0.254, 0.305] | 0.0693 [0.0518, 0.0880] | 0.241 [0.193, 0.289] |
| Content similarity only (ranking) | n/a | 0.203 [0.175, 0.232] | 0.0374 [0.0209, 0.0582] | 0.123 [0.093, 0.156] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.238, 0.282] | 0.0648 [0.0479, 0.0832] | 0.225 [0.180, 0.273] |
| Constant size (calibration median comment count) | -5.22 [-10.64, 0.27] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -0.66 [-6.97, 5.33] | -0.281 [-0.305, -0.254] | -0.0693 [-0.0880, -0.0518] | -0.241 [-0.289, -0.193] |
| Constant size (calibration median) | -9.98 [-14.21, -5.95] | n/a | n/a | n/a |
| Constant size (calibration mean) | -5.81 [-8.41, -3.26] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -3.86 [-9.63, 2.00] | -0.279 [-0.305, -0.253] | -0.0686 [-0.0874, -0.0511] | -0.239 [-0.289, -0.190] |
| S-NEM v3, original settings, fixed topic vector | -0.52 [-6.77, 5.47] | -0.283 [-0.306, -0.258] | -0.0686 [-0.0874, -0.0513] | -0.237 [-0.285, -0.188] |
| S-NEM v3, original settings, root-comment vector | -0.81 [-7.18, 5.15] | -0.282 [-0.307, -0.256] | -0.0688 [-0.0876, -0.0514] | -0.238 [-0.286, -0.190] |
| S-NEM v3, calibrated (network only) | 45.03 [26.93, 65.20] | -0.268 [-0.293, -0.241] | -0.0685 [-0.0873, -0.0510] | -0.238 [-0.287, -0.189] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.51 [-3.74, 2.75] | -0.021 [-0.032, -0.009] | -0.0046 [-0.0066, -0.0027] | -0.018 [-0.037, -0.005] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -1.42 [-4.70, 1.98] | 0.000 [0.000, 0.000] | 0.0000 [0.0000, 0.0000] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.078 [-0.091, -0.065] | -0.0319 [-0.0558, -0.0062] | -0.118 [-0.167, -0.072] |
| Subreddit activity only (ranking) | n/a | -0.021 [-0.032, -0.009] | -0.0045 [-0.0063, -0.0028] | -0.016 [-0.035, -0.002] |
| Constant size (calibration median comment count) | -5.88 [-8.47, -3.34] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.090 [0.070, 0.113] | 167.88 [120.56, 216.41] |
| Constant size (calibration median) | n/a | 153.18 [106.58, 201.43] |
| Constant size (calibration mean) | n/a | 148.65 [103.66, 195.60] |
| IC (p=0.01, calibrated) | 0.090 [0.070, 0.113] | 163.33 [116.33, 211.32] |
| S-NEM v3, original settings, fixed topic vector | 0.090 [0.070, 0.113] | 167.22 [119.99, 215.48] |
| S-NEM v3, original settings, root-comment vector | 0.090 [0.070, 0.113] | 167.72 [120.40, 216.10] |
| S-NEM v3, calibrated (network only) | 0.089 [0.069, 0.112] | 182.14 [140.83, 227.71] |
| S-NEM v3 + feed exposure, calibrated | 0.087 [0.069, 0.109] | 153.99 [110.21, 200.78] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.086 [0.069, 0.107] | 153.04 [108.93, 198.32] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.087 [0.069, 0.108] | 152.79 [109.07, 198.80] |
| Constant size (calibration median comment count) | n/a | 148.69 [103.71, 195.66] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.003, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.7, 'community_weight': 0.6, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.0, 'beta_feed': 0.1, 'alpha': 2.0, 'theta': 0.7, 'community_weight': 0.3, 'audience_power': 1.5, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 236.723 | 49.7 | 0.836 |
| 0.001 | 291.539 | 121.2 | 0.827 |
| 0.003 | 1560.294 | 736.0 | 0.813 |
| 0.01 | rejected | | |
| 0.03 | rejected | | |
| 0.1 | rejected | | |
| 0.3 | rejected | | |
| 1.0 | rejected | | |
