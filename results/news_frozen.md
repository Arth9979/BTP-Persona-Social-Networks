# Calibrated Cascade Benchmark

**Generated:** 2026-11-17T09:03:44.257429  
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
| S-NEM v3, calibrated (network only) | 3.77 [3.42, 4.17] | 0.489 [0.478, 0.499] | 0.741 [0.731, 0.751] | 0.0309 [0.0272, 0.0352] | 0.213 [0.199, 0.227] | 2.90 | 0.101 |
| S-NEM v3 + feed exposure, calibrated | 2.92 [2.58, 3.30] | 0.489 [0.479, 0.500] | 0.950 [0.946, 0.954] | 0.0542 [0.0491, 0.0596] | 0.371 [0.355, 0.387] | 2.35 | 0.094 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.94 [2.61, 3.33] | 0.489 [0.479, 0.500] | 0.941 [0.936, 0.945] | 0.0525 [0.0474, 0.0578] | 0.359 [0.343, 0.375] | 2.29 | 0.084 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 2.93 [2.59, 3.31] | 0.489 [0.479, 0.500] | 0.950 [0.946, 0.954] | 0.0542 [0.0491, 0.0596] | 0.371 [0.355, 0.387] | 2.34 | 0.074 |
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
| S-NEM v3, calibrated (network only) | -1.59 [-1.84, -1.35] | -0.026 [-0.033, -0.020] | -0.0009 [-0.0028, 0.0011] | -0.009 [-0.019, -0.000] |
| S-NEM v3 + feed exposure, calibrated | -2.44 [-2.79, -2.10] | 0.182 [0.173, 0.191] | 0.0224 [0.0181, 0.0267] | 0.149 [0.134, 0.165] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -2.41 [-2.77, -2.08] | 0.173 [0.164, 0.182] | 0.0207 [0.0162, 0.0250] | 0.137 [0.122, 0.153] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -2.43 [-2.79, -2.09] | 0.182 [0.173, 0.191] | 0.0224 [0.0181, 0.0267] | 0.149 [0.134, 0.165] |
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
| S-NEM v3, calibrated (network only) | -0.08 [-0.20, 0.05] | 0.241 [0.231, 0.251] | 0.0303 [0.0266, 0.0347] | 0.208 [0.194, 0.223] |
| S-NEM v3 + feed exposure, calibrated | -0.93 [-0.97, -0.89] | 0.450 [0.446, 0.454] | 0.0537 [0.0486, 0.0590] | 0.366 [0.350, 0.383] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.90 [-0.94, -0.86] | 0.441 [0.436, 0.445] | 0.0519 [0.0468, 0.0572] | 0.354 [0.338, 0.371] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.91 [-0.96, -0.88] | 0.450 [0.446, 0.454] | 0.0537 [0.0486, 0.0590] | 0.366 [0.350, 0.383] |
| Content similarity only (ranking) | n/a | 0.358 [0.351, 0.366] | 0.0216 [0.0188, 0.0245] | 0.181 [0.168, 0.195] |
| Subreddit activity only (ranking) | n/a | 0.441 [0.436, 0.445] | 0.0520 [0.0468, 0.0572] | 0.355 [0.338, 0.371] |
| Constant size (calibration median comment count) | 1.20 [1.00, 1.40] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 0.93 [0.89, 0.97] | -0.450 [-0.454, -0.446] | -0.0537 [-0.0590, -0.0486] | -0.366 [-0.383, -0.350] |
| Constant size (calibration median) | -0.24 [-0.27, -0.21] | n/a | n/a | n/a |
| Constant size (calibration mean) | 0.00 [-0.08, 0.08] | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 2.44 [2.10, 2.79] | -0.182 [-0.191, -0.173] | -0.0224 [-0.0267, -0.0181] | -0.149 [-0.165, -0.134] |
| S-NEM v3, original settings, fixed topic vector | 0.84 [0.79, 0.89] | -0.333 [-0.341, -0.325] | -0.0294 [-0.0342, -0.0244] | -0.222 [-0.239, -0.204] |
| S-NEM v3, original settings, root-comment vector | 0.95 [0.85, 1.05] | -0.317 [-0.326, -0.309] | -0.0254 [-0.0303, -0.0204] | -0.209 [-0.226, -0.192] |
| S-NEM v3, calibrated (network only) | 0.85 [0.73, 0.98] | -0.209 [-0.217, -0.199] | -0.0233 [-0.0279, -0.0187] | -0.159 [-0.175, -0.142] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.03 [0.01, 0.05] | -0.009 [-0.011, -0.007] | -0.0017 [-0.0033, -0.0001] | -0.012 [-0.018, -0.006] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.01 [-0.01, 0.03] | 0.000 [0.000, 0.000] | 0.0000 [0.0000, 0.0000] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.092 [-0.098, -0.085] | -0.0321 [-0.0379, -0.0265] | -0.185 [-0.203, -0.169] |
| Subreddit activity only (ranking) | n/a | -0.009 [-0.011, -0.007] | -0.0017 [-0.0033, -0.0001] | -0.012 [-0.018, -0.005] |
| Constant size (calibration median comment count) | 2.13 [1.95, 2.30] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.343 [0.336, 0.350] | 14.16 [12.35, 16.18] |
| S-NEM v3 + feed exposure, calibrated | 0.343 [0.336, 0.350] | 14.06 [12.26, 16.09] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.343 [0.336, 0.350] | 14.13 [12.33, 16.15] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.343 [0.336, 0.350] | 14.07 [12.27, 16.10] |
| Constant size (calibration median comment count) | n/a | 10.29 [8.52, 12.33] |

## Calibrated settings

- IC: p = 0.008
- S-NEM (network only): {'beta_0': 0.0003, 'beta_feed': 0.0, 'alpha': 20.0, 'theta': 0.5, 'community_weight': 1.0, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.0, 'beta_feed': 0.04, 'alpha': 5.0, 'theta': 0.4, 'community_weight': 0.3, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 1.0, 'sub_persona': 0, 'lambda_t': 0.0}
