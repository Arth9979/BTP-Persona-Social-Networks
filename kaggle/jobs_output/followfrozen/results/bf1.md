# Calibrated Cascade Benchmark

**Generated:** 2026-12-17T22:00:50.098583  
**Graph (shared by all models):** 7290 users, 211348 edges  
**Cascades:** 132 calibration (25-27 May), 136 evaluation (28-31 May), out of 268 usable  
**Actual size in graph (evaluation):** mean 50.40, median 22; 136 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 49.40 [39.24, 60.19] | 0.128 [0.106, 0.152] | 0.500 [0.500, 0.500] | 0.0079 [0.0064, 0.0095] | 0.013 [0.008, 0.019] | 1.00 | n/a |
| Constant size (calibration median) | 40.08 [31.61, 49.41] | n/a | n/a | n/a | n/a | 24.50 | n/a |
| Constant size (calibration mean) | 44.24 [37.67, 51.85] | n/a | n/a | n/a | n/a | 44.73 | nan |
| IC (p=0.01, calibrated) | 46.37 [36.82, 56.55] | 0.128 [0.106, 0.152] | 0.501 [0.490, 0.514] | 0.0081 [0.0066, 0.0097] | 0.016 [0.011, 0.022] | 8.86 | -0.015 |
| S-NEM v3, original settings, fixed topic vector | 49.42 [39.28, 60.26] | 0.128 [0.106, 0.152] | 0.499 [0.497, 0.501] | 0.0080 [0.0065, 0.0097] | 0.011 [0.007, 0.014] | 1.35 | -0.020 |
| S-NEM v3, original settings, root-comment vector | 49.31 [39.18, 60.08] | 0.128 [0.106, 0.152] | 0.499 [0.497, 0.500] | 0.0077 [0.0062, 0.0093] | 0.011 [0.007, 0.014] | 1.09 | -0.037 |
| S-NEM v3, calibrated (network only) | 74.15 [59.85, 91.01] | 0.126 [0.104, 0.150] | 0.514 [0.499, 0.530] | 0.0095 [0.0077, 0.0114] | 0.031 [0.018, 0.048] | 63.92 | -0.033 |
| S-NEM v3 + feed exposure, calibrated | 56.86 [49.41, 65.25] | 0.128 [0.107, 0.151] | 0.759 [0.736, 0.782] | 0.0705 [0.0538, 0.0893] | 0.241 [0.197, 0.288] | 61.22 | -0.019 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 40.48 [32.21, 49.59] | 0.128 [0.106, 0.152] | 0.755 [0.731, 0.779] | 0.0713 [0.0544, 0.0904] | 0.232 [0.188, 0.281] | 29.83 | 0.104 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 41.38 [31.92, 51.77] | 0.128 [0.106, 0.152] | 0.763 [0.736, 0.788] | 0.0736 [0.0571, 0.0927] | 0.251 [0.207, 0.299] | 13.10 | -0.028 |
| Content similarity only (ranking) | n/a | n/a | 0.701 [0.671, 0.730] | 0.0691 [0.0461, 0.0936] | 0.175 [0.133, 0.214] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.760 [0.738, 0.783] | 0.0724 [0.0557, 0.0917] | 0.228 [0.186, 0.274] | n/a | n/a |
| Constant size (calibration median comment count) | 44.18 [37.56, 51.77] | n/a | n/a | n/a | n/a | 44.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.03 [0.96, 5.17] | -0.001 [-0.014, 0.010] | -0.0002 [-0.0011, 0.0008] | -0.003 [-0.011, 0.005] |
| Constant size (calibration median) | -6.29 [-8.90, -3.60] | n/a | n/a | n/a |
| Constant size (calibration mean) | -2.12 [-7.15, 3.08] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 3.05 [1.08, 5.11] | -0.003 [-0.015, 0.009] | -0.0001 [-0.0007, 0.0005] | -0.005 [-0.013, 0.001] |
| S-NEM v3, original settings, root-comment vector | 2.94 [0.77, 5.12] | -0.003 [-0.015, 0.009] | -0.0004 [-0.0009, 0.0001] | -0.005 [-0.012, 0.001] |
| S-NEM v3, calibrated (network only) | 27.78 [13.42, 43.79] | 0.013 [0.001, 0.025] | 0.0014 [0.0005, 0.0025] | 0.015 [0.002, 0.032] |
| S-NEM v3 + feed exposure, calibrated | 10.49 [2.44, 18.63] | 0.258 [0.234, 0.282] | 0.0623 [0.0457, 0.0813] | 0.225 [0.179, 0.272] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -5.88 [-9.19, -2.57] | 0.254 [0.229, 0.279] | 0.0632 [0.0463, 0.0823] | 0.216 [0.170, 0.264] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -4.99 [-7.08, -2.82] | 0.261 [0.232, 0.290] | 0.0654 [0.0489, 0.0843] | 0.235 [0.189, 0.285] |
| Content similarity only (ranking) | n/a | 0.200 [0.166, 0.233] | 0.0609 [0.0381, 0.0855] | 0.159 [0.117, 0.200] |
| Subreddit activity only (ranking) | n/a | 0.259 [0.234, 0.284] | 0.0643 [0.0474, 0.0835] | 0.212 [0.169, 0.259] |
| Constant size (calibration median comment count) | -2.19 [-7.19, 2.98] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.32 [-11.90, -6.59] | n/a | n/a | n/a |
| Constant size (calibration mean) | -5.15 [-10.70, 0.56] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -3.03 [-5.17, -0.96] | 0.001 [-0.010, 0.014] | 0.0002 [-0.0008, 0.0011] | 0.003 [-0.005, 0.011] |
| S-NEM v3, original settings, fixed topic vector | 0.02 [-0.11, 0.24] | -0.001 [-0.003, 0.001] | 0.0001 [-0.0010, 0.0012] | -0.002 [-0.009, 0.004] |
| S-NEM v3, original settings, root-comment vector | -0.09 [-0.22, -0.01] | -0.001 [-0.003, 0.000] | -0.0002 [-0.0012, 0.0006] | -0.002 [-0.009, 0.004] |
| S-NEM v3, calibrated (network only) | 24.75 [9.87, 41.23] | 0.014 [-0.001, 0.030] | 0.0016 [0.0002, 0.0032] | 0.017 [0.003, 0.036] |
| S-NEM v3 + feed exposure, calibrated | 7.46 [-1.40, 16.32] | 0.259 [0.236, 0.282] | 0.0626 [0.0461, 0.0811] | 0.227 [0.184, 0.276] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -8.91 [-13.08, -4.57] | 0.255 [0.231, 0.279] | 0.0634 [0.0466, 0.0824] | 0.219 [0.175, 0.268] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -8.02 [-9.18, -6.80] | 0.263 [0.236, 0.288] | 0.0656 [0.0492, 0.0844] | 0.238 [0.193, 0.287] |
| Content similarity only (ranking) | n/a | 0.201 [0.171, 0.230] | 0.0612 [0.0383, 0.0858] | 0.162 [0.121, 0.202] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.238, 0.283] | 0.0645 [0.0476, 0.0837] | 0.215 [0.173, 0.262] |
| Constant size (calibration median comment count) | -5.22 [-10.74, 0.48] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -7.46 [-16.32, 1.40] | -0.259 [-0.282, -0.236] | -0.0626 [-0.0811, -0.0461] | -0.227 [-0.276, -0.184] |
| Constant size (calibration median) | -16.77 [-24.57, -9.25] | n/a | n/a | n/a |
| Constant size (calibration mean) | -12.61 [-19.15, -6.48] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -10.49 [-18.63, -2.44] | -0.258 [-0.282, -0.234] | -0.0623 [-0.0813, -0.0457] | -0.225 [-0.272, -0.179] |
| S-NEM v3, original settings, fixed topic vector | -7.44 [-16.35, 1.39] | -0.261 [-0.284, -0.237] | -0.0624 [-0.0813, -0.0458] | -0.230 [-0.278, -0.186] |
| S-NEM v3, original settings, root-comment vector | -7.54 [-16.50, 1.36] | -0.261 [-0.284, -0.237] | -0.0627 [-0.0817, -0.0463] | -0.230 [-0.279, -0.186] |
| S-NEM v3, calibrated (network only) | 17.29 [6.40, 29.29] | -0.245 [-0.268, -0.222] | -0.0609 [-0.0797, -0.0445] | -0.210 [-0.256, -0.165] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -16.37 [-22.92, -9.82] | -0.004 [-0.011, 0.002] | 0.0009 [-0.0006, 0.0024] | -0.008 [-0.025, 0.001] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -15.47 [-24.23, -6.99] | 0.004 [-0.011, 0.017] | 0.0031 [0.0019, 0.0042] | 0.011 [0.004, 0.018] |
| Content similarity only (ranking) | n/a | -0.058 [-0.080, -0.037] | -0.0014 [-0.0252, 0.0246] | -0.066 [-0.113, -0.023] |
| Subreddit activity only (ranking) | n/a | 0.001 [-0.007, 0.010] | 0.0019 [0.0005, 0.0035] | -0.012 [-0.036, 0.004] |
| Constant size (calibration median comment count) | -12.68 [-19.22, -6.55] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.090 [0.069, 0.113] | 167.88 [124.00, 219.28] |
| Constant size (calibration median) | n/a | 153.18 [110.56, 203.54] |
| Constant size (calibration mean) | n/a | 148.65 [107.01, 197.26] |
| IC (p=0.01, calibrated) | 0.090 [0.069, 0.113] | 163.25 [119.66, 214.31] |
| S-NEM v3, original settings, fixed topic vector | 0.090 [0.069, 0.113] | 167.52 [123.67, 218.97] |
| S-NEM v3, original settings, root-comment vector | 0.090 [0.069, 0.113] | 167.79 [123.96, 219.16] |
| S-NEM v3, calibrated (network only) | 0.088 [0.068, 0.111] | 173.26 [131.30, 221.72] |
| S-NEM v3 + feed exposure, calibrated | 0.090 [0.071, 0.113] | 157.02 [116.49, 204.23] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.090 [0.070, 0.113] | 151.85 [109.65, 201.64] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.090 [0.069, 0.113] | 158.49 [115.25, 209.73] |
| Constant size (calibration median comment count) | n/a | 148.69 [107.02, 197.32] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.003, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.3, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.001, 'beta_feed': 0.08, 'alpha': 2.0, 'theta': 0.2, 'community_weight': 0.3, 'audience_power': 1.5, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 258.181 | 13.1 | 0.828 |
| 0.001 | 251.202 | 52.5 | 0.814 |
| 0.003 | 1844.409 | 892.7 | 0.798 |
| 0.01 | rejected | | |
| 0.03 | rejected | | |
| 0.1 | rejected | | |
| 0.3 | rejected | | |
| 1.0 | rejected | | |
