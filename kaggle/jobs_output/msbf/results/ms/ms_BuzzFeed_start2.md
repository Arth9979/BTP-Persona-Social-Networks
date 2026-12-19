# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T11:06:41.573228  
**Graph (shared by all models):** 7290 users, 211348 edges  
**Cascades:** 132 calibration (25-27 May), 136 evaluation (28-31 May), out of 268 usable  
**Actual size in graph (evaluation):** mean 50.40, median 22; 136 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 49.40 [39.97, 59.88] | 0.128 [0.108, 0.152] | 0.500 [0.500, 0.500] | 0.0078 [0.0063, 0.0093] | 0.012 [0.008, 0.017] | 1.00 | n/a |
| Constant size (calibration median) | 40.08 [31.77, 49.27] | n/a | n/a | n/a | n/a | 24.50 | n/a |
| Constant size (calibration mean) | 44.24 [37.59, 51.51] | n/a | n/a | n/a | n/a | 44.73 | nan |
| IC (p=0.01, calibrated) | 45.56 [36.45, 55.86] | 0.128 [0.108, 0.152] | 0.507 [0.493, 0.519] | 0.0079 [0.0066, 0.0095] | 0.019 [0.012, 0.027] | 9.20 | 0.018 |
| S-NEM v3, original settings, fixed topic vector | 49.52 [39.88, 60.04] | 0.128 [0.108, 0.152] | 0.496 [0.492, 0.500] | 0.0079 [0.0064, 0.0094] | 0.010 [0.007, 0.014] | 1.82 | -0.037 |
| S-NEM v3, original settings, root-comment vector | 49.24 [39.77, 59.77] | 0.128 [0.108, 0.152] | 0.500 [0.499, 0.502] | 0.0083 [0.0068, 0.0099] | 0.018 [0.012, 0.025] | 1.16 | -0.032 |
| S-NEM v3, calibrated (network only) | 71.66 [54.18, 97.03] | 0.127 [0.107, 0.151] | 0.503 [0.490, 0.515] | 0.0078 [0.0065, 0.0093] | 0.017 [0.011, 0.022] | 47.20 | -0.037 |
| S-NEM v3 + feed exposure, calibrated | 57.37 [46.35, 71.67] | 0.127 [0.107, 0.149] | 0.762 [0.736, 0.786] | 0.0732 [0.0566, 0.0906] | 0.251 [0.205, 0.301] | 55.62 | -0.074 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 42.44 [34.19, 51.32] | 0.131 [0.110, 0.156] | 0.759 [0.734, 0.782] | 0.0723 [0.0553, 0.0906] | 0.234 [0.190, 0.281] | 33.04 | 0.159 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 41.08 [32.10, 51.12] | 0.128 [0.108, 0.152] | 0.781 [0.755, 0.805] | 0.0760 [0.0589, 0.0946] | 0.253 [0.207, 0.302] | 16.87 | -0.078 |
| Content similarity only (ranking) | n/a | n/a | 0.703 [0.675, 0.731] | 0.0449 [0.0276, 0.0665] | 0.135 [0.105, 0.168] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.760 [0.738, 0.783] | 0.0721 [0.0551, 0.0903] | 0.238 [0.191, 0.285] | n/a | n/a |
| Constant size (calibration median comment count) | 44.18 [37.51, 51.45] | n/a | n/a | n/a | n/a | 44.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.83 [1.72, 5.93] | -0.007 [-0.019, 0.007] | -0.0002 [-0.0008, 0.0005] | -0.007 [-0.016, 0.001] |
| Constant size (calibration median) | -5.48 [-8.22, -2.66] | n/a | n/a | n/a |
| Constant size (calibration mean) | -1.32 [-6.27, 3.86] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 3.95 [1.92, 6.02] | -0.010 [-0.023, 0.002] | -0.0001 [-0.0005, 0.0003] | -0.008 [-0.017, -0.001] |
| S-NEM v3, original settings, root-comment vector | 3.67 [1.43, 5.85] | -0.006 [-0.018, 0.006] | 0.0003 [-0.0001, 0.0008] | -0.001 [-0.010, 0.008] |
| S-NEM v3, calibrated (network only) | 26.09 [9.56, 48.85] | -0.004 [-0.013, 0.005] | -0.0001 [-0.0005, 0.0003] | -0.002 [-0.009, 0.004] |
| S-NEM v3 + feed exposure, calibrated | 11.81 [2.33, 23.87] | 0.256 [0.231, 0.279] | 0.0652 [0.0488, 0.0831] | 0.232 [0.184, 0.282] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -3.13 [-6.91, 1.10] | 0.252 [0.227, 0.276] | 0.0644 [0.0473, 0.0826] | 0.215 [0.169, 0.266] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -4.48 [-6.89, -2.23] | 0.274 [0.247, 0.300] | 0.0681 [0.0508, 0.0866] | 0.235 [0.185, 0.285] |
| Content similarity only (ranking) | n/a | 0.197 [0.166, 0.226] | 0.0370 [0.0199, 0.0589] | 0.116 [0.086, 0.150] |
| Subreddit activity only (ranking) | n/a | 0.254 [0.229, 0.278] | 0.0642 [0.0469, 0.0824] | 0.219 [0.170, 0.268] |
| Constant size (calibration median comment count) | -1.39 [-6.31, 3.76] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.32 [-11.74, -6.71] | n/a | n/a | n/a |
| Constant size (calibration mean) | -5.15 [-10.29, 0.35] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -3.83 [-5.93, -1.72] | 0.007 [-0.007, 0.019] | 0.0002 [-0.0005, 0.0008] | 0.007 [-0.001, 0.016] |
| S-NEM v3, original settings, fixed topic vector | 0.12 [-0.41, 0.94] | -0.004 [-0.008, 0.000] | 0.0001 [-0.0006, 0.0008] | -0.002 [-0.008, 0.004] |
| S-NEM v3, original settings, root-comment vector | -0.16 [-0.37, -0.03] | 0.000 [-0.001, 0.002] | 0.0005 [-0.0003, 0.0014] | 0.006 [-0.002, 0.015] |
| S-NEM v3, calibrated (network only) | 22.26 [5.27, 46.14] | 0.003 [-0.010, 0.015] | 0.0001 [-0.0005, 0.0006] | 0.005 [-0.003, 0.012] |
| S-NEM v3 + feed exposure, calibrated | 7.98 [-2.64, 21.53] | 0.262 [0.236, 0.286] | 0.0654 [0.0491, 0.0832] | 0.239 [0.192, 0.289] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -6.96 [-11.88, -1.67] | 0.259 [0.234, 0.282] | 0.0645 [0.0472, 0.0832] | 0.222 [0.178, 0.270] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -8.31 [-9.86, -6.62] | 0.281 [0.255, 0.305] | 0.0683 [0.0508, 0.0869] | 0.241 [0.194, 0.291] |
| Content similarity only (ranking) | n/a | 0.203 [0.175, 0.231] | 0.0371 [0.0200, 0.0591] | 0.123 [0.092, 0.158] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.238, 0.283] | 0.0644 [0.0472, 0.0827] | 0.226 [0.180, 0.275] |
| Constant size (calibration median comment count) | -5.22 [-10.32, 0.26] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -7.98 [-21.53, 2.64] | -0.262 [-0.286, -0.236] | -0.0654 [-0.0832, -0.0491] | -0.239 [-0.289, -0.192] |
| Constant size (calibration median) | -17.29 [-30.26, -7.65] | n/a | n/a | n/a |
| Constant size (calibration mean) | -13.13 [-25.51, -4.38] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -11.81 [-23.87, -2.33] | -0.256 [-0.279, -0.231] | -0.0652 [-0.0831, -0.0488] | -0.232 [-0.282, -0.184] |
| S-NEM v3, original settings, fixed topic vector | -7.85 [-20.87, 2.57] | -0.266 [-0.291, -0.240] | -0.0653 [-0.0831, -0.0489] | -0.241 [-0.291, -0.194] |
| S-NEM v3, original settings, root-comment vector | -8.14 [-21.91, 2.61] | -0.262 [-0.286, -0.236] | -0.0649 [-0.0827, -0.0485] | -0.233 [-0.282, -0.187] |
| S-NEM v3, calibrated (network only) | 14.28 [2.65, 29.40] | -0.259 [-0.282, -0.236] | -0.0653 [-0.0829, -0.0490] | -0.234 [-0.284, -0.186] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -14.94 [-24.15, -7.70] | -0.004 [-0.009, 0.002] | -0.0009 [-0.0031, 0.0023] | -0.017 [-0.034, -0.006] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -16.29 [-29.36, -6.15] | 0.019 [0.008, 0.030] | 0.0029 [0.0013, 0.0057] | 0.002 [-0.002, 0.007] |
| Content similarity only (ranking) | n/a | -0.059 [-0.079, -0.038] | -0.0283 [-0.0518, -0.0022] | -0.116 [-0.164, -0.069] |
| Subreddit activity only (ranking) | n/a | -0.002 [-0.010, 0.007] | -0.0010 [-0.0033, 0.0020] | -0.013 [-0.032, -0.001] |
| Constant size (calibration median comment count) | -13.20 [-25.61, -4.44] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.090 [0.071, 0.113] | 167.88 [122.58, 219.33] |
| Constant size (calibration median) | n/a | 153.18 [108.96, 203.88] |
| Constant size (calibration mean) | n/a | 148.65 [106.48, 197.63] |
| IC (p=0.01, calibrated) | 0.090 [0.071, 0.113] | 162.29 [117.49, 213.34] |
| S-NEM v3, original settings, fixed topic vector | 0.090 [0.071, 0.113] | 167.09 [121.73, 218.17] |
| S-NEM v3, original settings, root-comment vector | 0.090 [0.071, 0.113] | 167.71 [122.47, 219.14] |
| S-NEM v3, calibrated (network only) | 0.089 [0.070, 0.113] | 178.34 [133.15, 229.35] |
| S-NEM v3 + feed exposure, calibrated | 0.090 [0.071, 0.112] | 159.69 [116.70, 210.23] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.093 [0.073, 0.118] | 151.65 [108.56, 201.53] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.090 [0.071, 0.113] | 156.84 [111.96, 207.63] |
| Constant size (calibration median comment count) | n/a | 148.69 [106.50, 197.69] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.01, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.5, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.003, 'beta_feed': 0.1, 'alpha': 2.0, 'theta': 0.4, 'community_weight': 0.3, 'audience_power': 1.5, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 254.505 | 17.1 | 0.836 |
| 0.001 | 251.727 | 21.8 | 0.829 |
| 0.003 | 247.298 | 48.8 | 0.824 |
| 0.01 | 1343.662 | 691.7 | 0.802 |
| 0.03 | rejected | | |
| 0.1 | rejected | | |
| 0.3 | rejected | | |
| 1.0 | rejected | | |
