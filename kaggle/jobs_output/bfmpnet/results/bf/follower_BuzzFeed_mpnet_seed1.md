# Calibrated Cascade Benchmark

**Generated:** 2026-12-18T12:56:01.803556  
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
| S-NEM v3, original settings, fixed topic vector | 49.39 [39.29, 60.14] | 0.128 [0.106, 0.152] | 0.499 [0.496, 0.502] | 0.0079 [0.0064, 0.0094] | 0.011 [0.008, 0.016] | 1.57 | -0.032 |
| S-NEM v3, original settings, root-comment vector | 49.26 [39.13, 60.02] | 0.128 [0.106, 0.152] | 0.500 [0.497, 0.504] | 0.0078 [0.0063, 0.0094] | 0.012 [0.007, 0.017] | 1.14 | -0.039 |
| S-NEM v3, calibrated (network only) | 89.46 [71.60, 108.96] | 0.127 [0.105, 0.151] | 0.508 [0.494, 0.521] | 0.0088 [0.0072, 0.0104] | 0.019 [0.013, 0.027] | 87.32 | -0.031 |
| S-NEM v3 + feed exposure, calibrated | 42.54 [34.35, 51.72] | 0.126 [0.107, 0.147] | 0.776 [0.748, 0.802] | 0.1022 [0.0772, 0.1287] | 0.263 [0.217, 0.310] | 27.27 | -0.157 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 42.75 [35.01, 51.54] | 0.128 [0.106, 0.152] | 0.760 [0.738, 0.783] | 0.0730 [0.0557, 0.0926] | 0.230 [0.188, 0.277] | 32.56 | -0.020 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 42.50 [33.94, 51.82] | 0.133 [0.112, 0.155] | 0.776 [0.748, 0.802] | 0.1022 [0.0772, 0.1287] | 0.263 [0.217, 0.310] | 26.81 | -0.148 |
| Content similarity only (ranking) | n/a | n/a | 0.704 [0.676, 0.732] | 0.0364 [0.0192, 0.0561] | 0.084 [0.062, 0.110] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.760 [0.738, 0.783] | 0.0724 [0.0557, 0.0917] | 0.228 [0.186, 0.274] | n/a | n/a |
| Constant size (calibration median comment count) | 44.18 [37.56, 51.77] | n/a | n/a | n/a | n/a | 44.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.03 [0.96, 5.17] | -0.001 [-0.014, 0.010] | -0.0002 [-0.0011, 0.0008] | -0.003 [-0.011, 0.005] |
| Constant size (calibration median) | -6.29 [-8.90, -3.60] | n/a | n/a | n/a |
| Constant size (calibration mean) | -2.12 [-7.15, 3.08] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 3.02 [1.15, 4.99] | -0.003 [-0.013, 0.008] | -0.0003 [-0.0008, 0.0003] | -0.004 [-0.012, 0.002] |
| S-NEM v3, original settings, root-comment vector | 2.90 [0.70, 5.10] | -0.001 [-0.013, 0.010] | -0.0003 [-0.0008, 0.0001] | -0.004 [-0.012, 0.002] |
| S-NEM v3, calibrated (network only) | 43.09 [24.83, 62.40] | 0.006 [-0.003, 0.016] | 0.0007 [0.0001, 0.0013] | 0.003 [-0.002, 0.010] |
| S-NEM v3 + feed exposure, calibrated | -3.83 [-7.10, -0.38] | 0.274 [0.246, 0.302] | 0.0941 [0.0689, 0.1210] | 0.247 [0.200, 0.295] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -3.61 [-7.39, 0.39] | 0.259 [0.234, 0.284] | 0.0649 [0.0477, 0.0846] | 0.214 [0.170, 0.262] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -3.86 [-6.91, -0.73] | 0.274 [0.246, 0.302] | 0.0941 [0.0689, 0.1210] | 0.247 [0.200, 0.295] |
| Content similarity only (ranking) | n/a | 0.203 [0.173, 0.232] | 0.0283 [0.0111, 0.0471] | 0.069 [0.046, 0.094] |
| Subreddit activity only (ranking) | n/a | 0.259 [0.234, 0.284] | 0.0643 [0.0474, 0.0835] | 0.212 [0.169, 0.259] |
| Constant size (calibration median comment count) | -2.19 [-7.19, 2.98] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.32 [-11.90, -6.59] | n/a | n/a | n/a |
| Constant size (calibration mean) | -5.15 [-10.70, 0.56] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -3.03 [-5.17, -0.96] | 0.001 [-0.010, 0.014] | 0.0002 [-0.0008, 0.0011] | 0.003 [-0.005, 0.011] |
| S-NEM v3, original settings, fixed topic vector | -0.01 [-0.33, 0.48] | -0.001 [-0.004, 0.002] | -0.0000 [-0.0011, 0.0008] | -0.002 [-0.009, 0.005] |
| S-NEM v3, original settings, root-comment vector | -0.14 [-0.34, -0.02] | 0.000 [-0.003, 0.004] | -0.0001 [-0.0011, 0.0007] | -0.001 [-0.009, 0.006] |
| S-NEM v3, calibrated (network only) | 40.06 [21.01, 60.22] | 0.008 [-0.006, 0.021] | 0.0009 [-0.0003, 0.0019] | 0.006 [-0.003, 0.015] |
| S-NEM v3 + feed exposure, calibrated | -6.86 [-10.22, -3.43] | 0.276 [0.248, 0.302] | 0.0943 [0.0695, 0.1211] | 0.250 [0.205, 0.298] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -6.64 [-10.59, -2.57] | 0.260 [0.238, 0.283] | 0.0651 [0.0478, 0.0845] | 0.217 [0.174, 0.264] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -6.89 [-9.90, -3.86] | 0.276 [0.248, 0.302] | 0.0943 [0.0695, 0.1211] | 0.250 [0.205, 0.298] |
| Content similarity only (ranking) | n/a | 0.204 [0.176, 0.232] | 0.0285 [0.0114, 0.0473] | 0.071 [0.047, 0.097] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.238, 0.283] | 0.0645 [0.0476, 0.0837] | 0.215 [0.173, 0.262] |
| Constant size (calibration median comment count) | -5.22 [-10.74, 0.48] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 6.86 [3.43, 10.22] | -0.276 [-0.302, -0.248] | -0.0943 [-0.1211, -0.0695] | -0.250 [-0.298, -0.205] |
| Constant size (calibration median) | -2.46 [-4.11, -0.79] | n/a | n/a | n/a |
| Constant size (calibration mean) | 1.70 [-1.53, 5.01] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | 3.83 [0.38, 7.10] | -0.274 [-0.302, -0.246] | -0.0941 [-0.1210, -0.0689] | -0.247 [-0.295, -0.200] |
| S-NEM v3, original settings, fixed topic vector | 6.85 [3.43, 10.22] | -0.277 [-0.303, -0.249] | -0.0943 [-0.1212, -0.0692] | -0.251 [-0.300, -0.205] |
| S-NEM v3, original settings, root-comment vector | 6.72 [3.30, 10.09] | -0.275 [-0.301, -0.248] | -0.0944 [-0.1214, -0.0693] | -0.251 [-0.299, -0.205] |
| S-NEM v3, calibrated (network only) | 46.92 [28.57, 66.67] | -0.268 [-0.294, -0.240] | -0.0934 [-0.1205, -0.0683] | -0.243 [-0.293, -0.195] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.21 [-1.90, 2.42] | -0.015 [-0.031, 0.001] | -0.0292 [-0.0459, -0.0144] | -0.032 [-0.057, -0.013] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -0.04 [-1.54, 1.52] | 0.000 [0.000, 0.000] | -0.0000 [-0.0000, 0.0000] | 0.000 [0.000, 0.000] |
| Content similarity only (ranking) | n/a | -0.071 [-0.081, -0.063] | -0.0658 [-0.0990, -0.0356] | -0.178 [-0.235, -0.125] |
| Subreddit activity only (ranking) | n/a | -0.015 [-0.031, 0.001] | -0.0298 [-0.0466, -0.0148] | -0.034 [-0.059, -0.015] |
| Constant size (calibration median comment count) | 1.64 [-1.58, 4.92] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.090 [0.069, 0.113] | 167.88 [124.00, 219.28] |
| Constant size (calibration median) | n/a | 153.18 [110.56, 203.54] |
| Constant size (calibration mean) | n/a | 148.65 [107.01, 197.26] |
| IC (p=0.01, calibrated) | 0.090 [0.069, 0.113] | 163.25 [119.66, 214.31] |
| S-NEM v3, original settings, fixed topic vector | 0.090 [0.069, 0.113] | 167.30 [123.48, 218.72] |
| S-NEM v3, original settings, root-comment vector | 0.090 [0.069, 0.113] | 167.74 [123.94, 219.10] |
| S-NEM v3, calibrated (network only) | 0.089 [0.069, 0.112] | 180.45 [140.32, 226.65] |
| S-NEM v3 + feed exposure, calibrated | 0.089 [0.070, 0.110] | 155.63 [113.24, 205.14] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.090 [0.069, 0.113] | 153.06 [111.24, 202.78] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.093 [0.074, 0.115] | 155.14 [112.52, 204.96] |
| Constant size (calibration median comment count) | n/a | 148.69 [107.02, 197.32] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.001, 'beta_feed': 0.0, 'alpha': 20.0, 'theta': 0.3, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.0, 'beta_feed': 0.1, 'alpha': 10.0, 'theta': 0.7, 'community_weight': 0.0, 'audience_power': 1.5, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 235.146 | 27.1 | 0.839 |
| 0.001 | 236.739 | 31.6 | 0.838 |
| 0.003 | 257.216 | 47.8 | 0.837 |
| 0.01 | 732.932 | 219.1 | 0.833 |
| 0.03 | 3885.370 | 800.7 | 0.822 |
| 0.1 | 11704.126 | 1814.5 | 0.802 |
| 0.3 | rejected | | |
| 1.0 | rejected | | |
