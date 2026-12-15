# Calibrated Cascade Benchmark

**Generated:** 2026-11-14T18:39:07.999744  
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
| S-NEM v3, original settings, fixed topic vector | 2.79 [2.57, 3.05] | 0.571 [0.560, 0.581] | 0.574 [0.567, 0.582] | 0.0198 [0.0163, 0.0235] | 0.111 [0.099, 0.124] | 1.09 | 0.108 |
| S-NEM v3, original settings, root-comment vector | 2.91 [2.68, 3.18] | 0.569 [0.558, 0.580] | 0.579 [0.571, 0.586] | 0.0212 [0.0176, 0.0251] | 0.118 [0.105, 0.130] | 1.26 | 0.115 |
| S-NEM v3, calibrated (network only) | 4.96 [4.54, 5.40] | 0.564 [0.553, 0.575] | 0.797 [0.788, 0.807] | 0.0261 [0.0225, 0.0300] | 0.222 [0.205, 0.238] | 5.89 | 0.140 |
| S-NEM v3 + feed exposure, calibrated | 2.27 [2.06, 2.52] | 0.571 [0.560, 0.582] | 0.959 [0.956, 0.962] | 0.0425 [0.0376, 0.0480] | 0.321 [0.303, 0.339] | 3.60 | 0.210 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.20 [1.99, 2.45] | 0.571 [0.560, 0.582] | 0.955 [0.952, 0.958] | 0.0380 [0.0335, 0.0431] | 0.307 [0.289, 0.325] | 3.47 | 0.216 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 2.28 [2.06, 2.52] | 0.571 [0.560, 0.582] | 0.959 [0.956, 0.962] | 0.0425 [0.0376, 0.0480] | 0.321 [0.303, 0.339] | 3.63 | 0.195 |
| Content similarity only (ranking) | n/a | n/a | 0.904 [0.898, 0.910] | 0.0255 [0.0216, 0.0299] | 0.202 [0.187, 0.219] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.955 [0.952, 0.958] | 0.0381 [0.0335, 0.0431] | 0.306 [0.288, 0.324] | n/a | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -0.59 [-0.81, -0.38] | -0.247 [-0.257, -0.237] | -0.0242 [-0.0279, -0.0208] | -0.186 [-0.202, -0.172] |
| Constant size (calibration median) | -1.33 [-1.55, -1.11] | n/a | n/a | n/a |
| Constant size (calibration mean) | -1.03 [-1.25, -0.82] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | -0.63 [-0.85, -0.42] | -0.173 [-0.182, -0.164] | -0.0050 [-0.0068, -0.0032] | -0.081 [-0.093, -0.069] |
| S-NEM v3, original settings, root-comment vector | -0.51 [-0.72, -0.32] | -0.169 [-0.178, -0.159] | -0.0036 [-0.0060, -0.0012] | -0.075 [-0.087, -0.063] |
| S-NEM v3, calibrated (network only) | 1.53 [1.32, 1.77] | 0.050 [0.042, 0.058] | 0.0013 [-0.0003, 0.0029] | 0.029 [0.018, 0.041] |
| S-NEM v3 + feed exposure, calibrated | -1.15 [-1.37, -0.93] | 0.212 [0.201, 0.221] | 0.0177 [0.0129, 0.0227] | 0.129 [0.113, 0.144] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -1.22 [-1.44, -1.01] | 0.208 [0.198, 0.217] | 0.0132 [0.0088, 0.0180] | 0.115 [0.099, 0.130] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -1.15 [-1.36, -0.93] | 0.212 [0.201, 0.221] | 0.0177 [0.0129, 0.0227] | 0.129 [0.113, 0.144] |
| Content similarity only (ranking) | n/a | 0.157 [0.146, 0.167] | 0.0007 [-0.0043, 0.0055] | 0.010 [-0.008, 0.029] |
| Subreddit activity only (ranking) | n/a | 0.208 [0.198, 0.217] | 0.0133 [0.0088, 0.0180] | 0.114 [0.098, 0.130] |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -0.74 [-0.80, -0.67] | n/a | n/a | n/a |
| Constant size (calibration mean) | -0.44 [-0.53, -0.35] | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 0.59 [0.38, 0.81] | 0.247 [0.237, 0.257] | 0.0242 [0.0208, 0.0279] | 0.186 [0.172, 0.202] |
| S-NEM v3, original settings, fixed topic vector | -0.04 [-0.06, -0.02] | 0.074 [0.067, 0.082] | 0.0192 [0.0157, 0.0230] | 0.106 [0.094, 0.118] |
| S-NEM v3, original settings, root-comment vector | 0.08 [0.02, 0.15] | 0.079 [0.071, 0.086] | 0.0206 [0.0170, 0.0246] | 0.112 [0.099, 0.124] |
| S-NEM v3, calibrated (network only) | 2.12 [1.74, 2.54] | 0.297 [0.288, 0.307] | 0.0255 [0.0219, 0.0294] | 0.216 [0.199, 0.233] |
| S-NEM v3 + feed exposure, calibrated | -0.56 [-0.65, -0.48] | 0.459 [0.456, 0.462] | 0.0419 [0.0370, 0.0474] | 0.315 [0.298, 0.334] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.63 [-0.71, -0.55] | 0.455 [0.452, 0.458] | 0.0375 [0.0329, 0.0426] | 0.301 [0.283, 0.320] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.56 [-0.64, -0.47] | 0.459 [0.456, 0.462] | 0.0419 [0.0370, 0.0474] | 0.315 [0.298, 0.334] |
| Content similarity only (ranking) | n/a | 0.404 [0.398, 0.410] | 0.0250 [0.0211, 0.0293] | 0.197 [0.182, 0.213] |
| Subreddit activity only (ranking) | n/a | 0.455 [0.452, 0.458] | 0.0375 [0.0329, 0.0426] | 0.300 [0.282, 0.319] |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 0.56 [0.48, 0.65] | -0.459 [-0.462, -0.456] | -0.0419 [-0.0474, -0.0370] | -0.315 [-0.334, -0.298] |
| Constant size (calibration median) | -0.17 [-0.21, -0.14] | n/a | n/a | n/a |
| Constant size (calibration mean) | 0.12 [0.09, 0.15] | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 1.15 [0.93, 1.37] | -0.212 [-0.221, -0.201] | -0.0177 [-0.0227, -0.0129] | -0.129 [-0.144, -0.113] |
| S-NEM v3, original settings, fixed topic vector | 0.52 [0.44, 0.60] | -0.385 [-0.392, -0.377] | -0.0227 [-0.0279, -0.0175] | -0.210 [-0.227, -0.192] |
| S-NEM v3, original settings, root-comment vector | 0.64 [0.54, 0.74] | -0.380 [-0.388, -0.372] | -0.0213 [-0.0268, -0.0158] | -0.203 [-0.221, -0.186] |
| S-NEM v3, calibrated (network only) | 2.68 [2.32, 3.09] | -0.161 [-0.170, -0.152] | -0.0164 [-0.0216, -0.0115] | -0.099 [-0.116, -0.083] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.07 [-0.09, -0.05] | -0.004 [-0.005, -0.003] | -0.0044 [-0.0059, -0.0031] | -0.014 [-0.020, -0.009] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.00 [-0.02, 0.03] | 0.000 [0.000, 0.000] | 0.0000 [0.0000, 0.0000] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.055 [-0.060, -0.050] | -0.0169 [-0.0227, -0.0111] | -0.118 [-0.137, -0.100] |
| Subreddit activity only (ranking) | n/a | -0.004 [-0.005, -0.003] | -0.0044 [-0.0059, -0.0031] | -0.015 [-0.020, -0.009] |

## Calibrated settings

- IC: p = 0.008
- S-NEM (network only): {'beta_0': 0.001, 'beta_feed': 0.0, 'alpha': 20.0, 'theta': 0.5, 'community_weight': 1.0, 'audience_power': 0.0, 'influence_power': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.0, 'beta_feed': 0.08, 'alpha': 5.0, 'theta': 0.4, 'community_weight': 0.3, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 1.0, 'sub_persona': 0}
