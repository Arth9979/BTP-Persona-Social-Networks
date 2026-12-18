# Calibrated Cascade Benchmark

**Generated:** 2026-12-17T21:54:02.246829  
**Graph (shared by all models):** 7290 users, 211348 edges  
**Cascades:** 132 calibration (25-27 May), 136 evaluation (28-31 May), out of 268 usable  
**Actual size in graph (evaluation):** mean 50.40, median 22; 136 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 49.40 [39.19, 59.34] | 0.128 [0.106, 0.152] | 0.500 [0.500, 0.500] | 0.0079 [0.0064, 0.0094] | 0.015 [0.008, 0.025] | 1.00 | n/a |
| Constant size (calibration median) | 40.08 [31.01, 49.00] | n/a | n/a | n/a | n/a | 24.50 | n/a |
| Constant size (calibration mean) | 44.24 [37.10, 51.38] | n/a | n/a | n/a | n/a | 44.73 | nan |
| IC (p=0.01, calibrated) | 46.27 [36.37, 56.38] | 0.128 [0.106, 0.152] | 0.501 [0.487, 0.516] | 0.0081 [0.0067, 0.0096] | 0.024 [0.013, 0.042] | 8.47 | -0.016 |
| S-NEM v3, original settings, fixed topic vector | 49.38 [39.21, 59.37] | 0.128 [0.106, 0.152] | 0.500 [0.498, 0.503] | 0.0082 [0.0067, 0.0099] | 0.015 [0.010, 0.021] | 1.40 | -0.028 |
| S-NEM v3, original settings, root-comment vector | 49.31 [39.12, 59.25] | 0.128 [0.106, 0.152] | 0.503 [0.498, 0.511] | 0.0080 [0.0066, 0.0095] | 0.022 [0.011, 0.039] | 1.08 | -0.035 |
| S-NEM v3, calibrated (network only) | 66.24 [53.76, 79.70] | 0.127 [0.106, 0.151] | 0.513 [0.500, 0.527] | 0.0090 [0.0074, 0.0109] | 0.027 [0.016, 0.045] | 55.23 | -0.031 |
| S-NEM v3 + feed exposure, calibrated | 50.85 [42.49, 59.42] | 0.128 [0.107, 0.153] | 0.755 [0.731, 0.779] | 0.0708 [0.0539, 0.0894] | 0.236 [0.190, 0.286] | 46.11 | 0.013 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 41.13 [32.42, 49.99] | 0.128 [0.106, 0.152] | 0.754 [0.728, 0.778] | 0.0667 [0.0505, 0.0846] | 0.217 [0.174, 0.263] | 29.11 | 0.102 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 41.75 [31.83, 51.52] | 0.128 [0.106, 0.152] | 0.755 [0.728, 0.780] | 0.0764 [0.0588, 0.0958] | 0.250 [0.204, 0.298] | 13.59 | -0.089 |
| Content similarity only (ranking) | n/a | n/a | 0.701 [0.671, 0.729] | 0.0693 [0.0476, 0.0945] | 0.173 [0.134, 0.216] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.760 [0.739, 0.782] | 0.0719 [0.0551, 0.0905] | 0.235 [0.191, 0.283] | n/a | n/a |
| Constant size (calibration median comment count) | 44.18 [37.01, 51.32] | n/a | n/a | n/a | n/a | 44.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.12 [0.75, 5.34] | -0.001 [-0.016, 0.013] | -0.0002 [-0.0008, 0.0003] | -0.009 [-0.028, 0.006] |
| Constant size (calibration median) | -6.19 [-9.11, -3.34] | n/a | n/a | n/a |
| Constant size (calibration mean) | -2.03 [-7.23, 3.10] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 3.11 [0.85, 5.28] | -0.001 [-0.015, 0.012] | 0.0001 [-0.0005, 0.0008] | -0.009 [-0.027, 0.004] |
| S-NEM v3, original settings, root-comment vector | 3.04 [0.59, 5.31] | 0.002 [-0.014, 0.018] | -0.0001 [-0.0007, 0.0005] | -0.003 [-0.025, 0.018] |
| S-NEM v3, calibrated (network only) | 19.97 [8.14, 32.92] | 0.012 [0.003, 0.021] | 0.0009 [0.0001, 0.0021] | 0.003 [-0.003, 0.010] |
| S-NEM v3 + feed exposure, calibrated | 4.57 [-1.89, 11.39] | 0.254 [0.226, 0.281] | 0.0627 [0.0458, 0.0811] | 0.212 [0.167, 0.262] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -5.14 [-8.17, -1.95] | 0.253 [0.227, 0.278] | 0.0586 [0.0426, 0.0767] | 0.193 [0.143, 0.241] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -4.53 [-7.01, -2.13] | 0.253 [0.223, 0.284] | 0.0683 [0.0507, 0.0877] | 0.226 [0.180, 0.273] |
| Content similarity only (ranking) | n/a | 0.200 [0.165, 0.233] | 0.0612 [0.0396, 0.0864] | 0.149 [0.110, 0.189] |
| Subreddit activity only (ranking) | n/a | 0.259 [0.233, 0.284] | 0.0638 [0.0470, 0.0822] | 0.211 [0.166, 0.258] |
| Constant size (calibration median comment count) | -2.10 [-7.27, 3.01] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.32 [-11.82, -6.81] | n/a | n/a | n/a |
| Constant size (calibration mean) | -5.15 [-10.52, 0.14] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -3.12 [-5.34, -0.75] | 0.001 [-0.013, 0.016] | 0.0002 [-0.0003, 0.0008] | 0.009 [-0.006, 0.028] |
| S-NEM v3, original settings, fixed topic vector | -0.01 [-0.19, 0.24] | 0.000 [-0.002, 0.003] | 0.0004 [-0.0004, 0.0013] | -0.000 [-0.011, 0.009] |
| S-NEM v3, original settings, root-comment vector | -0.08 [-0.20, -0.01] | 0.003 [-0.002, 0.011] | 0.0001 [-0.0005, 0.0008] | 0.006 [-0.009, 0.026] |
| S-NEM v3, calibrated (network only) | 16.84 [4.79, 30.69] | 0.013 [-0.000, 0.027] | 0.0011 [0.0002, 0.0024] | 0.012 [-0.003, 0.032] |
| S-NEM v3 + feed exposure, calibrated | 1.45 [-5.38, 8.90] | 0.255 [0.231, 0.279] | 0.0629 [0.0461, 0.0815] | 0.221 [0.173, 0.272] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -8.26 [-11.84, -4.49] | 0.254 [0.228, 0.278] | 0.0588 [0.0427, 0.0770] | 0.201 [0.156, 0.249] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -7.65 [-8.93, -6.33] | 0.255 [0.228, 0.280] | 0.0685 [0.0509, 0.0880] | 0.235 [0.187, 0.286] |
| Content similarity only (ranking) | n/a | 0.201 [0.171, 0.229] | 0.0615 [0.0397, 0.0866] | 0.157 [0.117, 0.200] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.239, 0.282] | 0.0640 [0.0472, 0.0825] | 0.220 [0.174, 0.268] |
| Constant size (calibration median comment count) | -5.22 [-10.56, 0.04] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -1.45 [-8.90, 5.38] | -0.255 [-0.279, -0.231] | -0.0629 [-0.0815, -0.0461] | -0.221 [-0.272, -0.173] |
| Constant size (calibration median) | -10.77 [-17.28, -4.95] | n/a | n/a | n/a |
| Constant size (calibration mean) | -6.60 [-12.26, -1.41] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -4.57 [-11.39, 1.89] | -0.254 [-0.281, -0.226] | -0.0627 [-0.0811, -0.0458] | -0.212 [-0.262, -0.167] |
| S-NEM v3, original settings, fixed topic vector | -1.46 [-8.87, 5.37] | -0.255 [-0.279, -0.231] | -0.0625 [-0.0811, -0.0455] | -0.221 [-0.271, -0.175] |
| S-NEM v3, original settings, root-comment vector | -1.53 [-9.00, 5.33] | -0.252 [-0.275, -0.227] | -0.0628 [-0.0812, -0.0458] | -0.215 [-0.264, -0.171] |
| S-NEM v3, calibrated (network only) | 15.39 [5.57, 26.48] | -0.242 [-0.266, -0.217] | -0.0618 [-0.0804, -0.0447] | -0.209 [-0.259, -0.163] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -9.71 [-15.04, -4.92] | -0.001 [-0.014, 0.011] | -0.0040 [-0.0078, -0.0007] | -0.019 [-0.044, -0.002] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -9.10 [-16.16, -2.55] | -0.000 [-0.009, 0.007] | 0.0056 [0.0041, 0.0073] | 0.014 [0.006, 0.022] |
| Content similarity only (ranking) | n/a | -0.054 [-0.069, -0.040] | -0.0014 [-0.0247, 0.0265] | -0.064 [-0.108, -0.019] |
| Subreddit activity only (ranking) | n/a | 0.005 [-0.006, 0.016] | 0.0011 [-0.0026, 0.0046] | -0.001 [-0.020, 0.014] |
| Constant size (calibration median comment count) | -6.67 [-12.32, -1.48] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.090 [0.069, 0.113] | 167.88 [123.00, 215.82] |
| Constant size (calibration median) | n/a | 153.18 [108.83, 200.19] |
| Constant size (calibration mean) | n/a | 148.65 [105.68, 193.72] |
| IC (p=0.01, calibrated) | 0.090 [0.069, 0.113] | 163.19 [118.46, 210.34] |
| S-NEM v3, original settings, fixed topic vector | 0.090 [0.069, 0.113] | 167.48 [122.64, 215.27] |
| S-NEM v3, original settings, root-comment vector | 0.090 [0.069, 0.113] | 167.79 [122.89, 215.70] |
| S-NEM v3, calibrated (network only) | 0.090 [0.069, 0.113] | 166.44 [123.89, 211.99] |
| S-NEM v3 + feed exposure, calibrated | 0.090 [0.070, 0.113] | 156.67 [113.64, 202.34] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.090 [0.069, 0.113] | 152.69 [109.30, 199.02] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.090 [0.069, 0.113] | 158.42 [113.66, 206.30] |
| Constant size (calibration median comment count) | n/a | 148.69 [105.70, 193.83] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.003, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.5, 'community_weight': 1.0, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.001, 'beta_feed': 0.08, 'alpha': 5.0, 'theta': 0.4, 'community_weight': 0.3, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 264.772 | 13.7 | 0.828 |
| 0.001 | 256.751 | 47.3 | 0.817 |
| 0.003 | 1121.760 | 687.1 | 0.803 |
| 0.01 | rejected | | |
| 0.03 | rejected | | |
| 0.1 | rejected | | |
| 0.3 | rejected | | |
| 1.0 | rejected | | |
