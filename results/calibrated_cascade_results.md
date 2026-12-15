# Calibrated Cascade Benchmark

**Generated:** 2026-11-15T06:45:25.591040  
**Graph (shared by all models):** 19996 users, 430460 edges  
**Cascades:** 400 calibration (25-27 May), 2000 evaluation (28-31 May), out of 18546 usable  
**Actual size in graph (evaluation):** mean 3.84, median 3; 1630 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 2.84 [2.61, 3.09] | 0.571 [0.560, 0.582] | 0.500 [0.500, 0.500] | 0.0006 [0.0005, 0.0007] | 0.006 [0.003, 0.009] | 1.00 | n/a |
| Constant size (calibration median) | 2.10 [1.88, 2.35] | n/a | n/a | n/a | n/a | 3.00 | n/a |
| Constant size (calibration mean) | 2.39 [2.18, 2.64] | n/a | n/a | n/a | n/a | 3.84 | nan |
| IC (p=0.008, calibrated) | 3.43 [3.13, 3.73] | 0.568 [0.557, 0.578] | 0.747 [0.737, 0.757] | 0.0248 [0.0213, 0.0284] | 0.192 [0.177, 0.208] | 3.36 | 0.133 |
| S-NEM v3, original settings, fixed topic vector | 2.79 [2.56, 3.04] | 0.571 [0.560, 0.581] | 0.576 [0.569, 0.583] | 0.0198 [0.0164, 0.0235] | 0.113 [0.101, 0.125] | 1.10 | 0.108 |
| S-NEM v3, original settings, root-comment vector | 2.93 [2.69, 3.20] | 0.569 [0.558, 0.580] | 0.582 [0.575, 0.590] | 0.0210 [0.0174, 0.0249] | 0.120 [0.107, 0.132] | 1.30 | 0.116 |
| S-NEM v3, calibrated (network only) | 2.80 [2.57, 3.05] | 0.569 [0.558, 0.580] | 0.717 [0.708, 0.727] | 0.0258 [0.0217, 0.0302] | 0.197 [0.182, 0.211] | 2.21 | 0.133 |
| S-NEM v3 + feed exposure, calibrated | 2.15 [1.92, 2.40] | 0.571 [0.560, 0.582] | 0.959 [0.956, 0.962] | 0.0425 [0.0376, 0.0480] | 0.321 [0.303, 0.339] | 2.40 | 0.164 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.13 [1.91, 2.38] | 0.571 [0.560, 0.582] | 0.955 [0.952, 0.958] | 0.0380 [0.0335, 0.0431] | 0.307 [0.289, 0.325] | 2.35 | 0.187 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 2.13 [1.91, 2.39] | 0.571 [0.560, 0.582] | 0.959 [0.956, 0.962] | 0.0425 [0.0376, 0.0480] | 0.321 [0.303, 0.339] | 2.42 | 0.172 |
| Content similarity only (ranking) | n/a | n/a | 0.904 [0.898, 0.910] | 0.0255 [0.0216, 0.0299] | 0.202 [0.187, 0.219] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.955 [0.952, 0.958] | 0.0381 [0.0335, 0.0431] | 0.306 [0.288, 0.324] | n/a | n/a |
| Constant size (calibration median comment count) | 4.94 [4.76, 5.16] | n/a | n/a | n/a | n/a | 7.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -0.59 [-0.81, -0.38] | -0.247 [-0.257, -0.237] | -0.0242 [-0.0279, -0.0208] | -0.186 [-0.202, -0.172] |
| Constant size (calibration median) | -1.33 [-1.55, -1.11] | n/a | n/a | n/a |
| Constant size (calibration mean) | -1.03 [-1.25, -0.82] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | -0.64 [-0.86, -0.42] | -0.171 [-0.181, -0.162] | -0.0050 [-0.0068, -0.0032] | -0.079 [-0.091, -0.068] |
| S-NEM v3, original settings, root-comment vector | -0.50 [-0.70, -0.31] | -0.165 [-0.175, -0.156] | -0.0038 [-0.0062, -0.0013] | -0.072 [-0.084, -0.060] |
| S-NEM v3, calibrated (network only) | -0.63 [-0.77, -0.49] | -0.030 [-0.038, -0.022] | 0.0010 [-0.0013, 0.0035] | 0.005 [-0.007, 0.016] |
| S-NEM v3 + feed exposure, calibrated | -1.28 [-1.49, -1.07] | 0.212 [0.201, 0.221] | 0.0177 [0.0129, 0.0227] | 0.129 [0.113, 0.144] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -1.29 [-1.51, -1.08] | 0.208 [0.198, 0.217] | 0.0132 [0.0088, 0.0180] | 0.115 [0.099, 0.130] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -1.29 [-1.51, -1.07] | 0.212 [0.201, 0.221] | 0.0177 [0.0129, 0.0227] | 0.129 [0.113, 0.144] |
| Content similarity only (ranking) | n/a | 0.157 [0.146, 0.167] | 0.0007 [-0.0043, 0.0055] | 0.010 [-0.008, 0.029] |
| Subreddit activity only (ranking) | n/a | 0.208 [0.198, 0.217] | 0.0133 [0.0088, 0.0180] | 0.114 [0.098, 0.130] |
| Constant size (calibration median comment count) | 1.52 [1.27, 1.75] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -0.74 [-0.80, -0.67] | n/a | n/a | n/a |
| Constant size (calibration mean) | -0.44 [-0.53, -0.35] | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 0.59 [0.38, 0.81] | 0.247 [0.237, 0.257] | 0.0242 [0.0208, 0.0279] | 0.186 [0.172, 0.202] |
| S-NEM v3, original settings, fixed topic vector | -0.04 [-0.07, -0.02] | 0.076 [0.069, 0.083] | 0.0192 [0.0158, 0.0230] | 0.107 [0.095, 0.120] |
| S-NEM v3, original settings, root-comment vector | 0.09 [0.02, 0.17] | 0.082 [0.075, 0.090] | 0.0205 [0.0169, 0.0243] | 0.114 [0.101, 0.127] |
| S-NEM v3, calibrated (network only) | -0.04 [-0.13, 0.05] | 0.217 [0.208, 0.227] | 0.0252 [0.0211, 0.0297] | 0.191 [0.176, 0.205] |
| S-NEM v3 + feed exposure, calibrated | -0.69 [-0.73, -0.64] | 0.459 [0.456, 0.462] | 0.0419 [0.0370, 0.0474] | 0.315 [0.298, 0.334] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.70 [-0.75, -0.66] | 0.455 [0.452, 0.458] | 0.0375 [0.0329, 0.0426] | 0.301 [0.283, 0.320] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.70 [-0.75, -0.65] | 0.459 [0.456, 0.462] | 0.0419 [0.0370, 0.0474] | 0.315 [0.298, 0.334] |
| Content similarity only (ranking) | n/a | 0.404 [0.398, 0.410] | 0.0250 [0.0211, 0.0293] | 0.197 [0.182, 0.213] |
| Subreddit activity only (ranking) | n/a | 0.455 [0.452, 0.458] | 0.0375 [0.0329, 0.0426] | 0.300 [0.282, 0.319] |
| Constant size (calibration median comment count) | 2.11 [1.93, 2.27] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 0.69 [0.64, 0.73] | -0.459 [-0.462, -0.456] | -0.0419 [-0.0474, -0.0370] | -0.315 [-0.334, -0.298] |
| Constant size (calibration median) | -0.05 [-0.08, -0.02] | n/a | n/a | n/a |
| Constant size (calibration mean) | 0.24 [0.19, 0.30] | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 1.28 [1.07, 1.49] | -0.212 [-0.221, -0.201] | -0.0177 [-0.0227, -0.0129] | -0.129 [-0.144, -0.113] |
| S-NEM v3, original settings, fixed topic vector | 0.64 [0.59, 0.69] | -0.383 [-0.390, -0.375] | -0.0227 [-0.0279, -0.0175] | -0.208 [-0.226, -0.191] |
| S-NEM v3, original settings, root-comment vector | 0.78 [0.70, 0.87] | -0.377 [-0.384, -0.369] | -0.0214 [-0.0270, -0.0159] | -0.201 [-0.219, -0.184] |
| S-NEM v3, calibrated (network only) | 0.65 [0.55, 0.74] | -0.241 [-0.250, -0.232] | -0.0167 [-0.0220, -0.0116] | -0.124 [-0.142, -0.107] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.02 [-0.04, 0.00] | -0.004 [-0.005, -0.003] | -0.0044 [-0.0059, -0.0031] | -0.014 [-0.020, -0.009] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.01 [-0.04, 0.01] | 0.000 [0.000, 0.000] | 0.0000 [0.0000, 0.0000] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.055 [-0.060, -0.050] | -0.0169 [-0.0227, -0.0111] | -0.118 [-0.137, -0.100] |
| Subreddit activity only (ranking) | n/a | -0.004 [-0.005, -0.003] | -0.0044 [-0.0059, -0.0031] | -0.015 [-0.020, -0.009] |
| Constant size (calibration median comment count) | 2.79 [2.65, 2.93] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.354 [0.347, 0.361] | 11.40 [10.38, 12.59] |
| Constant size (calibration median) | n/a | 9.40 [8.38, 10.59] |
| Constant size (calibration mean) | n/a | 8.55 [7.54, 9.74] |
| IC (p=0.008, calibrated) | 0.351 [0.345, 0.358] | 10.47 [9.47, 11.65] |
| S-NEM v3, original settings, fixed topic vector | 0.354 [0.347, 0.360] | 11.30 [10.30, 12.48] |
| S-NEM v3, original settings, root-comment vector | 0.353 [0.346, 0.359] | 11.26 [10.26, 12.44] |
| S-NEM v3, calibrated (network only) | 0.353 [0.346, 0.360] | 10.53 [9.52, 11.70] |
| S-NEM v3 + feed exposure, calibrated | 0.354 [0.347, 0.361] | 10.00 [8.99, 11.18] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.354 [0.347, 0.361] | 10.05 [9.04, 11.22] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.354 [0.347, 0.361] | 9.98 [8.97, 11.16] |
| Constant size (calibration median comment count) | n/a | 6.72 [5.73, 7.88] |

## Calibrated settings

- IC: p = 0.008
- S-NEM (network only): {'beta_0': 0.0003, 'beta_feed': 0.0, 'alpha': 20.0, 'theta': 0.5, 'community_weight': 1.0, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.0, 'beta_feed': 0.04, 'alpha': 5.0, 'theta': 0.4, 'community_weight': 0.3, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 1.0, 'sub_persona': 0, 'lambda_t': 0.0}
