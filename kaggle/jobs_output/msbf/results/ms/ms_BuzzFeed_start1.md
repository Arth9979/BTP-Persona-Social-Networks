# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T10:24:19.628578  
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
| S-NEM v3, calibrated (network only) | 70.17 [42.74, 119.43] | 0.127 [0.107, 0.151] | 0.509 [0.502, 0.518] | 0.0086 [0.0069, 0.0105] | 0.019 [0.012, 0.027] | 23.18 | -0.159 |
| S-NEM v3 + feed exposure, calibrated | 45.75 [38.32, 53.52] | 0.135 [0.114, 0.161] | 0.776 [0.749, 0.802] | 0.1022 [0.0774, 0.1290] | 0.263 [0.214, 0.312] | 39.04 | -0.134 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 47.50 [40.39, 54.98] | 0.127 [0.107, 0.150] | 0.760 [0.738, 0.783] | 0.0721 [0.0551, 0.0899] | 0.247 [0.201, 0.296] | 43.87 | -0.086 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 44.61 [36.91, 53.09] | 0.139 [0.117, 0.165] | 0.776 [0.749, 0.802] | 0.1022 [0.0774, 0.1290] | 0.263 [0.214, 0.312] | 36.05 | -0.109 |
| Content similarity only (ranking) | n/a | n/a | 0.704 [0.677, 0.731] | 0.0364 [0.0191, 0.0591] | 0.084 [0.063, 0.111] | n/a | n/a |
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
| S-NEM v3, calibrated (network only) | 24.61 [3.37, 65.52] | 0.003 [-0.011, 0.017] | 0.0007 [-0.0002, 0.0019] | -0.000 [-0.008, 0.008] |
| S-NEM v3 + feed exposure, calibrated | 0.19 [-4.02, 4.43] | 0.269 [0.240, 0.296] | 0.0942 [0.0692, 0.1217] | 0.244 [0.194, 0.294] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 1.94 [-3.13, 7.17] | 0.254 [0.229, 0.278] | 0.0641 [0.0470, 0.0821] | 0.228 [0.181, 0.278] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.95 [-4.95, 3.14] | 0.269 [0.240, 0.296] | 0.0942 [0.0692, 0.1217] | 0.244 [0.194, 0.294] |
| Content similarity only (ranking) | n/a | 0.198 [0.169, 0.226] | 0.0284 [0.0111, 0.0513] | 0.066 [0.043, 0.093] |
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
| S-NEM v3, calibrated (network only) | 20.77 [-0.38, 62.77] | 0.009 [0.002, 0.018] | 0.0009 [-0.0002, 0.0022] | 0.007 [-0.001, 0.016] |
| S-NEM v3 + feed exposure, calibrated | -3.65 [-8.23, 0.87] | 0.276 [0.249, 0.302] | 0.0944 [0.0694, 0.1217] | 0.251 [0.202, 0.301] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -1.90 [-7.32, 3.72] | 0.260 [0.238, 0.283] | 0.0643 [0.0471, 0.0822] | 0.235 [0.188, 0.285] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -4.79 [-9.20, -0.38] | 0.276 [0.249, 0.302] | 0.0944 [0.0694, 0.1217] | 0.251 [0.202, 0.301] |
| Content similarity only (ranking) | n/a | 0.204 [0.177, 0.231] | 0.0286 [0.0115, 0.0515] | 0.073 [0.049, 0.100] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.238, 0.283] | 0.0644 [0.0472, 0.0827] | 0.226 [0.180, 0.275] |
| Constant size (calibration median comment count) | -5.22 [-10.32, 0.26] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.65 [-0.87, 8.23] | -0.276 [-0.302, -0.249] | -0.0944 [-0.1217, -0.0694] | -0.251 [-0.301, -0.202] |
| Constant size (calibration median) | -5.67 [-8.21, -2.99] | n/a | n/a | n/a |
| Constant size (calibration mean) | -1.51 [-3.58, 0.62] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -0.19 [-4.43, 4.02] | -0.269 [-0.296, -0.240] | -0.0942 [-0.1217, -0.0692] | -0.244 [-0.294, -0.194] |
| S-NEM v3, original settings, fixed topic vector | 3.77 [-0.80, 8.19] | -0.279 [-0.307, -0.251] | -0.0943 [-0.1217, -0.0695] | -0.252 [-0.303, -0.203] |
| S-NEM v3, original settings, root-comment vector | 3.48 [-1.06, 8.07] | -0.275 [-0.302, -0.248] | -0.0939 [-0.1212, -0.0691] | -0.245 [-0.294, -0.197] |
| S-NEM v3, calibrated (network only) | 24.42 [1.04, 67.65] | -0.266 [-0.292, -0.239] | -0.0936 [-0.1207, -0.0686] | -0.244 [-0.293, -0.195] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 1.75 [-1.21, 4.83] | -0.015 [-0.031, 0.000] | -0.0301 [-0.0478, -0.0154] | -0.016 [-0.026, -0.006] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -1.14 [-3.16, 1.03] | 0.000 [0.000, 0.000] | 0.0000 [-0.0000, 0.0000] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.071 [-0.080, -0.062] | -0.0658 [-0.0961, -0.0346] | -0.178 [-0.236, -0.122] |
| Subreddit activity only (ranking) | n/a | -0.015 [-0.031, 0.000] | -0.0301 [-0.0480, -0.0152] | -0.025 [-0.044, -0.010] |
| Constant size (calibration median comment count) | -1.58 [-3.64, 0.54] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.089 [0.070, 0.113] | 188.53 [131.76, 254.28] |
| S-NEM v3 + feed exposure, calibrated | 0.096 [0.076, 0.121] | 152.48 [109.27, 202.46] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.090 [0.071, 0.113] | 153.66 [110.99, 202.71] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.100 [0.078, 0.125] | 153.51 [110.12, 203.41] |
| Constant size (calibration median comment count) | n/a | 148.69 [106.50, 197.69] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.3, 'beta_feed': 0.0, 'alpha': 20.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 0.0, 'influence_power': 1.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.0, 'beta_feed': 0.13, 'alpha': 10.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 1.5, 'influence_power': 0.5, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 237.137 | 38.7 | 0.839 |
| 0.001 | 234.040 | 39.8 | 0.838 |
| 0.003 | 235.696 | 41.9 | 0.838 |
| 0.01 | 248.960 | 54.7 | 0.837 |
| 0.03 | 465.547 | 151.3 | 0.833 |
| 0.1 | 2759.626 | 683.2 | 0.825 |
| 0.3 | 9069.065 | 1563.6 | 0.808 |
| 1.0 | 19084.084 | 2747.8 | 0.786 |
