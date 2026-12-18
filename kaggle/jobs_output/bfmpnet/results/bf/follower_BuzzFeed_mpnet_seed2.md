# Calibrated Cascade Benchmark

**Generated:** 2026-12-18T12:56:57.444348  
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
| S-NEM v3, original settings, fixed topic vector | 49.55 [40.43, 59.87] | 0.128 [0.107, 0.151] | 0.502 [0.497, 0.508] | 0.0079 [0.0065, 0.0095] | 0.013 [0.008, 0.020] | 1.85 | -0.012 |
| S-NEM v3, original settings, root-comment vector | 49.25 [40.09, 59.78] | 0.128 [0.107, 0.151] | 0.499 [0.497, 0.500] | 0.0079 [0.0065, 0.0095] | 0.016 [0.010, 0.022] | 1.19 | -0.041 |
| S-NEM v3, calibrated (network only) | 79.27 [63.97, 95.92] | 0.127 [0.105, 0.150] | 0.504 [0.490, 0.517] | 0.0085 [0.0070, 0.0100] | 0.018 [0.012, 0.025] | 67.22 | -0.090 |
| S-NEM v3 + feed exposure, calibrated | 50.97 [45.00, 57.70] | 0.126 [0.107, 0.146] | 0.781 [0.756, 0.806] | 0.0760 [0.0600, 0.0952] | 0.253 [0.207, 0.300] | 56.66 | 0.033 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 48.11 [41.50, 55.30] | 0.123 [0.104, 0.143] | 0.760 [0.738, 0.783] | 0.0721 [0.0562, 0.0918] | 0.228 [0.184, 0.274] | 50.95 | -0.069 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 51.35 [44.90, 58.23] | 0.127 [0.107, 0.149] | 0.781 [0.756, 0.806] | 0.0760 [0.0600, 0.0952] | 0.253 [0.207, 0.300] | 54.64 | 0.009 |
| Content similarity only (ranking) | n/a | n/a | 0.703 [0.674, 0.730] | 0.0449 [0.0279, 0.0674] | 0.135 [0.106, 0.167] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.760 [0.738, 0.783] | 0.0722 [0.0563, 0.0913] | 0.239 [0.194, 0.285] | n/a | n/a |
| Constant size (calibration median comment count) | 44.18 [37.44, 51.80] | n/a | n/a | n/a | n/a | 44.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.41 [1.49, 5.30] | -0.004 [-0.017, 0.009] | 0.0003 [-0.0006, 0.0012] | 0.001 [-0.007, 0.010] |
| Constant size (calibration median) | -5.91 [-8.77, -3.16] | n/a | n/a | n/a |
| Constant size (calibration mean) | -1.75 [-7.27, 3.29] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 3.56 [1.77, 5.33] | -0.003 [-0.015, 0.009] | -0.0001 [-0.0006, 0.0004] | 0.000 [-0.007, 0.007] |
| S-NEM v3, original settings, root-comment vector | 3.26 [1.25, 5.23] | -0.006 [-0.018, 0.007] | 0.0000 [-0.0005, 0.0005] | 0.003 [-0.005, 0.010] |
| S-NEM v3, calibrated (network only) | 33.28 [19.13, 49.93] | -0.001 [-0.010, 0.008] | 0.0005 [-0.0002, 0.0013] | 0.005 [0.000, 0.011] |
| S-NEM v3 + feed exposure, calibrated | 4.98 [-2.20, 11.53] | 0.277 [0.249, 0.302] | 0.0681 [0.0522, 0.0873] | 0.240 [0.193, 0.287] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.12 [-4.24, 8.20] | 0.256 [0.231, 0.280] | 0.0642 [0.0480, 0.0839] | 0.215 [0.170, 0.261] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 5.36 [-1.31, 11.61] | 0.277 [0.249, 0.302] | 0.0681 [0.0522, 0.0873] | 0.240 [0.193, 0.287] |
| Content similarity only (ranking) | n/a | 0.199 [0.168, 0.228] | 0.0370 [0.0198, 0.0591] | 0.122 [0.092, 0.155] |
| Subreddit activity only (ranking) | n/a | 0.256 [0.231, 0.280] | 0.0642 [0.0484, 0.0835] | 0.226 [0.179, 0.272] |
| Constant size (calibration median comment count) | -1.82 [-7.30, 3.21] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.32 [-11.83, -6.88] | n/a | n/a | n/a |
| Constant size (calibration mean) | -5.15 [-10.64, 0.10] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -3.41 [-5.30, -1.49] | 0.004 [-0.009, 0.017] | -0.0003 [-0.0012, 0.0006] | -0.001 [-0.010, 0.007] |
| S-NEM v3, original settings, fixed topic vector | 0.15 [-0.39, 1.00] | 0.002 [-0.003, 0.008] | -0.0004 [-0.0012, 0.0004] | -0.001 [-0.009, 0.008] |
| S-NEM v3, original settings, root-comment vector | -0.15 [-0.34, -0.01] | -0.001 [-0.003, 0.000] | -0.0003 [-0.0012, 0.0006] | 0.002 [-0.006, 0.010] |
| S-NEM v3, calibrated (network only) | 29.88 [15.51, 47.01] | 0.004 [-0.010, 0.017] | 0.0002 [-0.0007, 0.0013] | 0.004 [-0.005, 0.013] |
| S-NEM v3 + feed exposure, calibrated | 1.57 [-5.91, 8.47] | 0.281 [0.256, 0.306] | 0.0678 [0.0518, 0.0870] | 0.239 [0.193, 0.286] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -1.29 [-7.79, 5.03] | 0.260 [0.238, 0.283] | 0.0639 [0.0481, 0.0836] | 0.214 [0.171, 0.260] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 1.96 [-4.86, 8.59] | 0.281 [0.256, 0.306] | 0.0678 [0.0518, 0.0870] | 0.239 [0.193, 0.286] |
| Content similarity only (ranking) | n/a | 0.203 [0.174, 0.230] | 0.0367 [0.0197, 0.0588] | 0.121 [0.091, 0.154] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.238, 0.283] | 0.0639 [0.0480, 0.0835] | 0.225 [0.180, 0.271] |
| Constant size (calibration median comment count) | -5.22 [-10.69, 0.02] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -1.57 [-8.47, 5.91] | -0.281 [-0.306, -0.256] | -0.0678 [-0.0870, -0.0518] | -0.239 [-0.286, -0.193] |
| Constant size (calibration median) | -10.89 [-16.08, -5.28] | n/a | n/a | n/a |
| Constant size (calibration mean) | -6.73 [-9.99, -3.18] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -4.98 [-11.53, 2.20] | -0.277 [-0.302, -0.249] | -0.0681 [-0.0873, -0.0522] | -0.240 [-0.287, -0.193] |
| S-NEM v3, original settings, fixed topic vector | -1.42 [-8.21, 5.98] | -0.279 [-0.304, -0.254] | -0.0682 [-0.0874, -0.0522] | -0.240 [-0.288, -0.193] |
| S-NEM v3, original settings, root-comment vector | -1.72 [-8.68, 5.74] | -0.282 [-0.306, -0.257] | -0.0681 [-0.0874, -0.0521] | -0.237 [-0.286, -0.190] |
| S-NEM v3, calibrated (network only) | 28.30 [13.98, 44.47] | -0.277 [-0.304, -0.250] | -0.0676 [-0.0868, -0.0516] | -0.235 [-0.283, -0.187] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -2.86 [-6.37, 0.82] | -0.020 [-0.032, -0.009] | -0.0039 [-0.0056, -0.0021] | -0.025 [-0.049, -0.006] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.38 [-3.64, 4.43] | 0.000 [0.000, 0.000] | 0.0000 [-0.0000, 0.0000] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.078 [-0.092, -0.065] | -0.0311 [-0.0557, -0.0045] | -0.118 [-0.165, -0.071] |
| Subreddit activity only (ranking) | n/a | -0.020 [-0.032, -0.009] | -0.0039 [-0.0056, -0.0021] | -0.014 [-0.033, -0.000] |
| Constant size (calibration median comment count) | -6.79 [-10.06, -3.23] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.090 [0.070, 0.112] | 167.88 [125.25, 216.00] |
| Constant size (calibration median) | n/a | 153.18 [111.21, 201.09] |
| Constant size (calibration mean) | n/a | 148.65 [107.08, 196.09] |
| IC (p=0.01, calibrated) | 0.090 [0.070, 0.112] | 163.11 [120.46, 211.17] |
| S-NEM v3, original settings, fixed topic vector | 0.090 [0.070, 0.112] | 167.05 [124.53, 215.23] |
| S-NEM v3, original settings, root-comment vector | 0.090 [0.070, 0.112] | 167.69 [125.22, 215.86] |
| S-NEM v3, calibrated (network only) | 0.089 [0.069, 0.112] | 175.13 [133.74, 221.77] |
| S-NEM v3 + feed exposure, calibrated | 0.088 [0.070, 0.108] | 152.53 [112.72, 198.12] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.086 [0.068, 0.107] | 152.32 [111.49, 198.11] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.090 [0.071, 0.111] | 152.70 [111.81, 199.19] |
| Constant size (calibration median comment count) | n/a | 148.69 [107.13, 196.16] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.001, 'beta_feed': 0.0, 'alpha': 40.0, 'theta': 0.1, 'community_weight': 0.0, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.0, 'beta_feed': 0.1, 'alpha': 2.0, 'theta': 0.4, 'community_weight': 0.3, 'audience_power': 1.5, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 240.227 | 54.9 | 0.836 |
| 0.001 | 468.472 | 247.6 | 0.820 |
| 0.003 | 5794.278 | 1975.2 | 0.807 |
| 0.01 | rejected | | |
| 0.03 | rejected | | |
| 0.1 | rejected | | |
| 0.3 | rejected | | |
| 1.0 | rejected | | |
