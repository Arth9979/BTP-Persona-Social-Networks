# Calibrated Cascade Benchmark

**Generated:** 2026-11-17T09:41:40.828158  
**Graph (shared by all models):** 19992 users, 421126 edges  
**Cascades:** 400 calibration (25-27 May), 2000 evaluation (28-31 May), out of 13520 usable  
**Actual size in graph (evaluation):** mean 4.84, median 3; 1797 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 3.84 [3.50, 4.24] | 0.489 [0.479, 0.500] | 0.500 [0.500, 0.500] | 0.0006 [0.0005, 0.0006] | 0.005 [0.003, 0.007] | 1.00 | n/a |
| Constant size (calibration median) | 2.68 [2.35, 3.06] | n/a | n/a | n/a | n/a | 3.00 | n/a |
| Constant size (calibration mean) | 2.92 [2.60, 3.28] | n/a | n/a | n/a | n/a | 4.55 | nan |
| IC (p=0.008, calibrated) | 5.36 [4.91, 5.84] | 0.486 [0.475, 0.496] | 0.768 [0.758, 0.777] | 0.0318 [0.0279, 0.0359] | 0.222 [0.208, 0.237] | 5.69 | 0.119 |
| S-NEM v3, original settings, fixed topic vector | 3.76 [3.41, 4.15] | 0.489 [0.479, 0.500] | 0.617 [0.609, 0.625] | 0.0248 [0.0213, 0.0287] | 0.150 [0.137, 0.161] | 1.29 | 0.082 |
| S-NEM v3, original settings, root-comment vector | 3.86 [3.50, 4.26] | 0.489 [0.479, 0.499] | 0.632 [0.624, 0.641] | 0.0289 [0.0247, 0.0336] | 0.162 [0.149, 0.175] | 1.58 | 0.096 |
| S-NEM v3, calibrated (network only) | 4.00 [3.62, 4.41] | 0.488 [0.478, 0.499] | 0.750 [0.740, 0.759] | 0.0323 [0.0284, 0.0366] | 0.220 [0.206, 0.235] | 3.45 | 0.115 |
| S-NEM v3 + feed exposure, calibrated | 3.34 [3.03, 3.71] | 0.489 [0.479, 0.500] | 0.950 [0.946, 0.954] | 0.0558 [0.0505, 0.0615] | 0.375 [0.358, 0.391] | 5.27 | 0.076 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 3.33 [3.02, 3.69] | 0.489 [0.479, 0.500] | 0.941 [0.936, 0.945] | 0.0525 [0.0474, 0.0578] | 0.359 [0.343, 0.375] | 5.21 | 0.031 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 3.38 [3.06, 3.72] | 0.489 [0.479, 0.500] | 0.950 [0.946, 0.954] | 0.0558 [0.0505, 0.0615] | 0.375 [0.358, 0.391] | 5.33 | 0.049 |
| Content similarity only (ranking) | n/a | n/a | 0.858 [0.851, 0.866] | 0.0221 [0.0194, 0.0251] | 0.186 [0.172, 0.200] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.941 [0.936, 0.945] | 0.0525 [0.0474, 0.0578] | 0.360 [0.343, 0.376] | n/a | n/a |
| Constant size (calibration median comment count) | 5.04 [4.76, 5.39] | n/a | n/a | n/a | n/a | 8.00 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -1.51 [-1.87, -1.17] | -0.268 [-0.277, -0.258] | -0.0312 [-0.0353, -0.0273] | -0.217 [-0.232, -0.202] |
| Constant size (calibration median) | -2.68 [-3.03, -2.35] | n/a | n/a | n/a |
| Constant size (calibration mean) | -2.44 [-2.80, -2.10] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | -1.60 [-1.95, -1.27] | -0.151 [-0.160, -0.143] | -0.0070 [-0.0092, -0.0047] | -0.072 [-0.083, -0.062] |
| S-NEM v3, original settings, root-comment vector | -1.50 [-1.81, -1.20] | -0.135 [-0.144, -0.127] | -0.0029 [-0.0056, -0.0001] | -0.060 [-0.071, -0.049] |
| S-NEM v3, calibrated (network only) | -1.36 [-1.59, -1.13] | -0.018 [-0.024, -0.012] | 0.0005 [-0.0016, 0.0026] | -0.002 [-0.010, 0.007] |
| S-NEM v3 + feed exposure, calibrated | -2.02 [-2.37, -1.68] | 0.182 [0.173, 0.191] | 0.0240 [0.0194, 0.0286] | 0.153 [0.137, 0.168] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -2.03 [-2.38, -1.68] | 0.173 [0.164, 0.182] | 0.0207 [0.0162, 0.0250] | 0.137 [0.122, 0.153] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -1.98 [-2.34, -1.63] | 0.182 [0.173, 0.191] | 0.0240 [0.0194, 0.0286] | 0.153 [0.137, 0.168] |
| Content similarity only (ranking) | n/a | 0.091 [0.081, 0.100] | -0.0096 [-0.0141, -0.0052] | -0.036 [-0.053, -0.020] |
| Subreddit activity only (ranking) | n/a | 0.173 [0.164, 0.182] | 0.0207 [0.0162, 0.0250] | 0.138 [0.123, 0.153] |
| Constant size (calibration median comment count) | -0.32 [-0.67, 0.04] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -1.17 [-1.22, -1.11] | n/a | n/a | n/a |
| Constant size (calibration mean) | -0.93 [-1.04, -0.82] | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 1.51 [1.17, 1.87] | 0.268 [0.258, 0.277] | 0.0312 [0.0273, 0.0353] | 0.217 [0.202, 0.232] |
| S-NEM v3, original settings, fixed topic vector | -0.09 [-0.12, -0.05] | 0.117 [0.109, 0.125] | 0.0243 [0.0207, 0.0282] | 0.145 [0.132, 0.157] |
| S-NEM v3, original settings, root-comment vector | 0.02 [-0.07, 0.12] | 0.132 [0.124, 0.141] | 0.0283 [0.0242, 0.0331] | 0.157 [0.144, 0.171] |
| S-NEM v3, calibrated (network only) | 0.15 [-0.00, 0.33] | 0.250 [0.240, 0.259] | 0.0317 [0.0279, 0.0361] | 0.216 [0.201, 0.230] |
| S-NEM v3 + feed exposure, calibrated | -0.50 [-0.64, -0.37] | 0.450 [0.446, 0.454] | 0.0552 [0.0500, 0.0610] | 0.370 [0.353, 0.386] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.52 [-0.65, -0.38] | 0.441 [0.436, 0.445] | 0.0519 [0.0468, 0.0572] | 0.354 [0.338, 0.371] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.47 [-0.60, -0.33] | 0.450 [0.446, 0.454] | 0.0552 [0.0500, 0.0610] | 0.370 [0.353, 0.386] |
| Content similarity only (ranking) | n/a | 0.358 [0.351, 0.366] | 0.0216 [0.0188, 0.0245] | 0.181 [0.168, 0.195] |
| Subreddit activity only (ranking) | n/a | 0.441 [0.436, 0.445] | 0.0520 [0.0468, 0.0572] | 0.355 [0.338, 0.371] |
| Constant size (calibration median comment count) | 1.20 [1.00, 1.40] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 0.50 [0.37, 0.64] | -0.450 [-0.454, -0.446] | -0.0552 [-0.0610, -0.0500] | -0.370 [-0.386, -0.353] |
| Constant size (calibration median) | -0.66 [-0.77, -0.56] | n/a | n/a | n/a |
| Constant size (calibration mean) | -0.42 [-0.50, -0.36] | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 2.02 [1.68, 2.37] | -0.182 [-0.191, -0.173] | -0.0240 [-0.0286, -0.0194] | -0.153 [-0.168, -0.137] |
| S-NEM v3, original settings, fixed topic vector | 0.42 [0.27, 0.55] | -0.333 [-0.341, -0.325] | -0.0310 [-0.0362, -0.0258] | -0.225 [-0.242, -0.208] |
| S-NEM v3, original settings, root-comment vector | 0.52 [0.36, 0.68] | -0.318 [-0.326, -0.309] | -0.0269 [-0.0319, -0.0218] | -0.212 [-0.229, -0.195] |
| S-NEM v3, calibrated (network only) | 0.66 [0.46, 0.85] | -0.200 [-0.209, -0.192] | -0.0235 [-0.0283, -0.0187] | -0.154 [-0.170, -0.139] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.01 [-0.09, 0.06] | -0.009 [-0.012, -0.007] | -0.0033 [-0.0054, -0.0013] | -0.015 [-0.022, -0.008] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.04 [-0.04, 0.12] | 0.000 [0.000, 0.000] | 0.0000 [0.0000, 0.0000] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.092 [-0.098, -0.085] | -0.0336 [-0.0398, -0.0279] | -0.189 [-0.206, -0.172] |
| Subreddit activity only (ranking) | n/a | -0.009 [-0.012, -0.007] | -0.0033 [-0.0054, -0.0012] | -0.015 [-0.022, -0.008] |
| Constant size (calibration median comment count) | 1.70 [1.60, 1.80] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.343 [0.336, 0.350] | 15.41 [13.61, 17.44] |
| Constant size (calibration median) | n/a | 13.41 [11.61, 15.44] |
| Constant size (calibration mean) | n/a | 11.87 [10.07, 13.89] |
| IC (p=0.008, calibrated) | 0.341 [0.333, 0.348] | 14.14 [12.32, 16.19] |
| S-NEM v3, original settings, fixed topic vector | 0.343 [0.336, 0.350] | 15.20 [13.39, 17.23] |
| S-NEM v3, original settings, root-comment vector | 0.343 [0.336, 0.350] | 15.11 [13.31, 17.15] |
| S-NEM v3, calibrated (network only) | 0.343 [0.336, 0.350] | 14.02 [12.21, 16.09] |
| S-NEM v3 + feed exposure, calibrated | 0.343 [0.336, 0.350] | 11.57 [9.78, 13.60] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.343 [0.336, 0.350] | 11.56 [9.78, 13.60] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.343 [0.336, 0.350] | 11.53 [9.73, 13.55] |
| Constant size (calibration median comment count) | n/a | 10.29 [8.52, 12.33] |

## Calibrated settings

- IC: p = 0.008
- S-NEM (network only): {'beta_0': 0.001, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.4, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.0, 'beta_feed': 0.06, 'alpha': 5.0, 'theta': 0.5, 'community_weight': 0.3, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
