# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T10:55:56.198497  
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
| S-NEM v3, calibrated (network only) | 94.23 [63.86, 134.56] | 0.126 [0.106, 0.150] | 0.504 [0.493, 0.513] | 0.0081 [0.0066, 0.0096] | 0.015 [0.010, 0.021] | 71.30 | -0.018 |
| S-NEM v3 + feed exposure, calibrated | 46.96 [39.79, 55.14] | 0.130 [0.110, 0.153] | 0.788 [0.763, 0.811] | 0.0795 [0.0614, 0.0985] | 0.255 [0.208, 0.304] | 41.88 | -0.134 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 48.02 [40.27, 56.42] | 0.131 [0.110, 0.155] | 0.755 [0.730, 0.779] | 0.0724 [0.0556, 0.0904] | 0.242 [0.198, 0.290] | 46.62 | 0.025 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 44.27 [36.84, 52.45] | 0.127 [0.108, 0.151] | 0.789 [0.765, 0.813] | 0.0797 [0.0614, 0.0987] | 0.255 [0.208, 0.304] | 37.17 | -0.085 |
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
| S-NEM v3, calibrated (network only) | 48.67 [19.51, 86.36] | -0.003 [-0.012, 0.006] | 0.0001 [-0.0004, 0.0006] | -0.004 [-0.013, 0.004] |
| S-NEM v3 + feed exposure, calibrated | 1.40 [-3.41, 6.23] | 0.281 [0.256, 0.305] | 0.0716 [0.0535, 0.0908] | 0.236 [0.187, 0.286] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.46 [-3.45, 8.90] | 0.248 [0.223, 0.272] | 0.0644 [0.0475, 0.0826] | 0.224 [0.177, 0.273] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -1.29 [-5.43, 3.12] | 0.283 [0.256, 0.308] | 0.0718 [0.0536, 0.0911] | 0.236 [0.187, 0.287] |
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
| S-NEM v3, calibrated (network only) | 44.84 [15.12, 83.50] | 0.004 [-0.007, 0.013] | 0.0003 [-0.0004, 0.0010] | 0.003 [-0.004, 0.010] |
| S-NEM v3 + feed exposure, calibrated | -2.44 [-7.82, 3.12] | 0.288 [0.263, 0.311] | 0.0718 [0.0538, 0.0909] | 0.243 [0.196, 0.293] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -1.37 [-8.17, 6.29] | 0.255 [0.230, 0.279] | 0.0646 [0.0475, 0.0828] | 0.230 [0.186, 0.280] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -5.13 [-9.54, -0.61] | 0.289 [0.265, 0.313] | 0.0720 [0.0538, 0.0911] | 0.243 [0.196, 0.293] |
| Content similarity only (ranking) | n/a | 0.204 [0.177, 0.231] | 0.0286 [0.0115, 0.0515] | 0.073 [0.049, 0.100] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.238, 0.283] | 0.0644 [0.0472, 0.0827] | 0.226 [0.180, 0.275] |
| Constant size (calibration median comment count) | -5.22 [-10.32, 0.26] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 2.44 [-3.12, 7.82] | -0.288 [-0.311, -0.263] | -0.0718 [-0.0909, -0.0538] | -0.243 [-0.293, -0.196] |
| Constant size (calibration median) | -6.88 [-10.69, -3.17] | n/a | n/a | n/a |
| Constant size (calibration mean) | -2.72 [-5.61, 0.00] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -1.40 [-6.23, 3.41] | -0.281 [-0.305, -0.256] | -0.0716 [-0.0908, -0.0535] | -0.236 [-0.286, -0.187] |
| S-NEM v3, original settings, fixed topic vector | 2.56 [-2.77, 7.76] | -0.292 [-0.316, -0.266] | -0.0717 [-0.0908, -0.0537] | -0.244 [-0.294, -0.196] |
| S-NEM v3, original settings, root-comment vector | 2.28 [-3.30, 7.75] | -0.288 [-0.311, -0.263] | -0.0713 [-0.0904, -0.0532] | -0.237 [-0.285, -0.190] |
| S-NEM v3, calibrated (network only) | 47.27 [18.71, 84.25] | -0.284 [-0.306, -0.261] | -0.0715 [-0.0906, -0.0536] | -0.240 [-0.289, -0.192] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 1.06 [-2.27, 4.93] | -0.033 [-0.044, -0.023] | -0.0072 [-0.0110, -0.0041] | -0.012 [-0.030, -0.000] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -2.69 [-6.10, 0.35] | 0.002 [-0.003, 0.006] | 0.0002 [-0.0001, 0.0005] | 0.000 [-0.000, 0.001] |
| Content similarity only (ranking) | n/a | -0.084 [-0.099, -0.069] | -0.0432 [-0.0680, -0.0145] | -0.170 [-0.228, -0.114] |
| Subreddit activity only (ranking) | n/a | -0.027 [-0.038, -0.016] | -0.0074 [-0.0114, -0.0043] | -0.017 [-0.035, -0.004] |
| Constant size (calibration median comment count) | -2.78 [-5.66, -0.10] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.089 [0.070, 0.113] | 192.81 [142.95, 248.57] |
| S-NEM v3 + feed exposure, calibrated | 0.092 [0.073, 0.115] | 152.35 [109.75, 201.68] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.093 [0.073, 0.117] | 153.18 [110.86, 202.41] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.090 [0.071, 0.113] | 153.40 [110.59, 203.17] |
| Constant size (calibration median comment count) | n/a | 148.69 [106.50, 197.69] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.03, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.3, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 1.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.003, 'beta_feed': 0.13, 'alpha': 2.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 1.5, 'influence_power': 1.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 239.102 | 36.7 | 0.843 |
| 0.001 | 238.509 | 32.5 | 0.843 |
| 0.003 | 238.734 | 34.9 | 0.841 |
| 0.01 | 243.262 | 49.0 | 0.835 |
| 0.03 | 334.488 | 141.7 | 0.826 |
| 0.1 | 2909.071 | 1196.6 | 0.808 |
| 0.3 | rejected | | |
| 1.0 | rejected | | |
