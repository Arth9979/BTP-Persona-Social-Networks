# Calibrated Cascade Benchmark

**Generated:** 2026-12-19T10:55:55.542443  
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
| S-NEM v3, calibrated (network only) | 68.60 [54.64, 86.95] | 0.127 [0.107, 0.151] | 0.512 [0.499, 0.527] | 0.0097 [0.0077, 0.0122] | 0.024 [0.016, 0.033] | 52.91 | -0.078 |
| S-NEM v3 + feed exposure, calibrated | 49.78 [43.15, 56.78] | 0.129 [0.109, 0.151] | 0.780 [0.754, 0.805] | 0.0817 [0.0633, 0.1014] | 0.248 [0.202, 0.297] | 51.56 | -0.097 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 47.28 [40.70, 54.06] | 0.125 [0.107, 0.146] | 0.760 [0.738, 0.783] | 0.0721 [0.0551, 0.0899] | 0.247 [0.201, 0.296] | 52.83 | 0.133 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 49.65 [42.82, 56.86] | 0.121 [0.104, 0.141] | 0.780 [0.754, 0.805] | 0.0817 [0.0633, 0.1014] | 0.248 [0.202, 0.297] | 49.07 | -0.126 |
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
| S-NEM v3, calibrated (network only) | 23.04 [9.61, 39.73] | 0.006 [-0.004, 0.017] | 0.0018 [0.0006, 0.0037] | 0.005 [-0.001, 0.013] |
| S-NEM v3 + feed exposure, calibrated | 4.21 [-1.90, 10.35] | 0.274 [0.246, 0.299] | 0.0738 [0.0550, 0.0939] | 0.229 [0.181, 0.280] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 1.72 [-4.39, 7.93] | 0.254 [0.229, 0.278] | 0.0641 [0.0470, 0.0821] | 0.228 [0.181, 0.278] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 4.08 [-1.81, 10.32] | 0.274 [0.246, 0.299] | 0.0738 [0.0550, 0.0939] | 0.229 [0.181, 0.280] |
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
| S-NEM v3, calibrated (network only) | 19.21 [4.96, 37.18] | 0.012 [-0.001, 0.027] | 0.0020 [0.0005, 0.0043] | 0.012 [0.003, 0.022] |
| S-NEM v3 + feed exposure, calibrated | 0.38 [-6.26, 7.12] | 0.280 [0.254, 0.305] | 0.0740 [0.0551, 0.0941] | 0.236 [0.189, 0.286] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -2.11 [-8.48, 4.76] | 0.260 [0.238, 0.283] | 0.0643 [0.0471, 0.0822] | 0.235 [0.188, 0.285] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.25 [-6.10, 6.72] | 0.280 [0.254, 0.305] | 0.0740 [0.0551, 0.0941] | 0.236 [0.189, 0.286] |
| Content similarity only (ranking) | n/a | 0.203 [0.175, 0.231] | 0.0371 [0.0200, 0.0591] | 0.123 [0.092, 0.158] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.238, 0.283] | 0.0644 [0.0472, 0.0827] | 0.226 [0.180, 0.275] |
| Constant size (calibration median comment count) | -5.22 [-10.32, 0.26] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -0.38 [-7.12, 6.26] | -0.280 [-0.305, -0.254] | -0.0740 [-0.0941, -0.0551] | -0.236 [-0.286, -0.189] |
| Constant size (calibration median) | -9.70 [-14.56, -4.75] | n/a | n/a | n/a |
| Constant size (calibration mean) | -5.53 [-8.36, -2.76] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -4.21 [-10.35, 1.90] | -0.274 [-0.299, -0.246] | -0.0738 [-0.0939, -0.0550] | -0.229 [-0.280, -0.181] |
| S-NEM v3, original settings, fixed topic vector | -0.26 [-7.16, 6.46] | -0.284 [-0.310, -0.257] | -0.0739 [-0.0939, -0.0553] | -0.238 [-0.288, -0.190] |
| S-NEM v3, original settings, root-comment vector | -0.54 [-7.24, 6.14] | -0.280 [-0.304, -0.254] | -0.0734 [-0.0935, -0.0549] | -0.230 [-0.279, -0.184] |
| S-NEM v3, calibrated (network only) | 18.83 [5.80, 35.71] | -0.268 [-0.295, -0.241] | -0.0720 [-0.0922, -0.0532] | -0.224 [-0.274, -0.176] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -2.49 [-6.09, 0.92] | -0.020 [-0.032, -0.007] | -0.0097 [-0.0152, -0.0053] | -0.001 [-0.009, 0.005] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.13 [-3.24, 3.05] | 0.000 [0.000, 0.000] | 0.0000 [-0.0000, 0.0000] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.077 [-0.089, -0.065] | -0.0368 [-0.0612, -0.0096] | -0.113 [-0.161, -0.067] |
| Subreddit activity only (ranking) | n/a | -0.020 [-0.032, -0.007] | -0.0096 [-0.0153, -0.0051] | -0.011 [-0.030, 0.002] |
| Constant size (calibration median comment count) | -5.60 [-8.43, -2.80] | n/a | n/a | n/a |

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
| S-NEM v3, calibrated (network only) | 0.089 [0.070, 0.112] | 174.01 [131.32, 222.25] |
| S-NEM v3 + feed exposure, calibrated | 0.091 [0.072, 0.112] | 154.01 [112.26, 202.14] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.088 [0.070, 0.108] | 149.27 [107.47, 198.25] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.085 [0.068, 0.105] | 154.45 [112.52, 203.03] |
| Constant size (calibration median comment count) | n/a | 148.69 [106.50, 197.69] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.003, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.6, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.0, 'beta_feed': 0.1, 'alpha': 5.0, 'theta': 0.7, 'community_weight': 0.3, 'audience_power': 1.5, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 236.263 | 47.8 | 0.837 |
| 0.001 | 279.809 | 97.2 | 0.833 |
| 0.003 | 1092.872 | 485.6 | 0.824 |
| 0.01 | 11071.008 | 2665.2 | 0.804 |
| 0.03 | rejected | | |
| 0.1 | rejected | | |
| 0.3 | rejected | | |
| 1.0 | rejected | | |
