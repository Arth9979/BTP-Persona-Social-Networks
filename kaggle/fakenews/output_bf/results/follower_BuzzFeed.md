# Calibrated Cascade Benchmark

**Generated:** 2026-12-16T08:37:32.719986  
**Graph (shared by all models):** 7290 users, 211348 edges  
**Cascades:** 132 calibration (25-27 May), 136 evaluation (28-31 May), out of 268 usable  
**Actual size in graph (evaluation):** mean 50.40, median 22; 136 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size rank corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 49.40 [39.45, 59.63] | 0.128 [0.107, 0.151] | 0.500 [0.500, 0.500] | 0.0075 [0.0061, 0.0090] | 0.012 [0.008, 0.017] | 1.00 | n/a |
| Constant size (calibration median) | 40.08 [31.54, 49.23] | n/a | n/a | n/a | n/a | 24.50 | n/a |
| Constant size (calibration mean) | 44.24 [37.45, 51.82] | n/a | n/a | n/a | n/a | 44.73 | nan |
| IC (p=0.01, calibrated) | 46.20 [36.75, 55.81] | 0.128 [0.107, 0.151] | 0.502 [0.488, 0.514] | 0.0082 [0.0066, 0.0100] | 0.014 [0.009, 0.019] | 8.87 | -0.008 |
| S-NEM v3, original settings, fixed topic vector | 49.38 [39.41, 59.58] | 0.128 [0.107, 0.151] | 0.501 [0.498, 0.504] | 0.0084 [0.0068, 0.0100] | 0.016 [0.011, 0.022] | 1.30 | -0.037 |
| S-NEM v3, original settings, root-comment vector | 49.33 [39.38, 59.58] | 0.128 [0.107, 0.151] | 0.500 [0.498, 0.502] | 0.0080 [0.0065, 0.0095] | 0.013 [0.009, 0.019] | 1.07 | -0.037 |
| S-NEM v3, calibrated (network only) | 113.74 [90.40, 140.09] | 0.125 [0.104, 0.149] | 0.514 [0.499, 0.529] | 0.0085 [0.0070, 0.0099] | 0.024 [0.012, 0.043] | 115.96 | -0.002 |
| S-NEM v3 + feed exposure, calibrated | 44.17 [35.54, 53.25] | 0.128 [0.107, 0.151] | 0.753 [0.728, 0.777] | 0.0747 [0.0567, 0.0940] | 0.235 [0.189, 0.283] | 27.82 | -0.137 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 40.50 [32.34, 49.08] | 0.128 [0.107, 0.151] | 0.753 [0.727, 0.778] | 0.0672 [0.0507, 0.0848] | 0.218 [0.175, 0.261] | 30.51 | 0.210 |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 41.46 [32.03, 51.28] | 0.128 [0.107, 0.151] | 0.754 [0.727, 0.780] | 0.0779 [0.0595, 0.0979] | 0.241 [0.195, 0.288] | 13.50 | -0.047 |
| Content similarity only (ranking) | n/a | n/a | 0.701 [0.672, 0.731] | 0.0693 [0.0473, 0.0943] | 0.172 [0.134, 0.214] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.760 [0.738, 0.782] | 0.0723 [0.0552, 0.0906] | 0.237 [0.193, 0.285] | n/a | n/a |
| Constant size (calibration median comment count) | 44.18 [37.38, 51.77] | n/a | n/a | n/a | n/a | 44.50 | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 3.20 [1.09, 5.28] | -0.002 [-0.014, 0.012] | -0.0007 [-0.0018, 0.0002] | -0.002 [-0.009, 0.006] |
| Constant size (calibration median) | -6.12 [-8.89, -3.39] | n/a | n/a | n/a |
| Constant size (calibration mean) | -1.96 [-7.26, 3.04] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | 3.18 [1.14, 5.25] | -0.001 [-0.012, 0.012] | 0.0002 [-0.0004, 0.0007] | 0.002 [-0.004, 0.009] |
| S-NEM v3, original settings, root-comment vector | 3.13 [0.96, 5.25] | -0.002 [-0.014, 0.011] | -0.0002 [-0.0011, 0.0005] | -0.001 [-0.008, 0.006] |
| S-NEM v3, calibrated (network only) | 67.54 [43.21, 93.02] | 0.012 [0.003, 0.023] | 0.0003 [-0.0009, 0.0012] | 0.011 [-0.001, 0.029] |
| S-NEM v3 + feed exposure, calibrated | -2.03 [-5.36, 1.30] | 0.252 [0.224, 0.279] | 0.0665 [0.0483, 0.0857] | 0.222 [0.173, 0.270] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -5.70 [-9.08, -2.39] | 0.252 [0.226, 0.276] | 0.0590 [0.0426, 0.0768] | 0.204 [0.161, 0.248] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -4.74 [-6.85, -2.52] | 0.253 [0.222, 0.282] | 0.0698 [0.0513, 0.0894] | 0.228 [0.179, 0.275] |
| Content similarity only (ranking) | n/a | 0.200 [0.167, 0.232] | 0.0611 [0.0390, 0.0865] | 0.159 [0.120, 0.200] |
| Subreddit activity only (ranking) | n/a | 0.259 [0.234, 0.283] | 0.0641 [0.0471, 0.0824] | 0.224 [0.177, 0.272] |
| Constant size (calibration median comment count) | -2.02 [-7.28, 2.94] | n/a | n/a | n/a |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -9.32 [-11.96, -6.65] | n/a | n/a | n/a |
| Constant size (calibration mean) | -5.15 [-10.61, 0.37] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | -3.20 [-5.28, -1.09] | 0.002 [-0.012, 0.014] | 0.0007 [-0.0002, 0.0018] | 0.002 [-0.006, 0.009] |
| S-NEM v3, original settings, fixed topic vector | -0.02 [-0.10, 0.10] | 0.001 [-0.002, 0.004] | 0.0008 [0.0001, 0.0018] | 0.004 [-0.003, 0.011] |
| S-NEM v3, original settings, root-comment vector | -0.07 [-0.16, -0.01] | -0.000 [-0.002, 0.002] | 0.0004 [-0.0001, 0.0011] | 0.001 [-0.006, 0.008] |
| S-NEM v3, calibrated (network only) | 64.34 [40.00, 90.37] | 0.014 [-0.001, 0.029] | 0.0009 [0.0002, 0.0017] | 0.012 [-0.001, 0.031] |
| S-NEM v3 + feed exposure, calibrated | -5.22 [-8.85, -1.41] | 0.253 [0.228, 0.277] | 0.0672 [0.0491, 0.0867] | 0.223 [0.177, 0.270] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -8.89 [-12.84, -4.81] | 0.253 [0.227, 0.278] | 0.0597 [0.0435, 0.0773] | 0.206 [0.163, 0.247] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -7.93 [-9.14, -6.69] | 0.254 [0.227, 0.280] | 0.0704 [0.0520, 0.0902] | 0.229 [0.183, 0.276] |
| Content similarity only (ranking) | n/a | 0.201 [0.172, 0.231] | 0.0618 [0.0396, 0.0872] | 0.160 [0.121, 0.202] |
| Subreddit activity only (ranking) | n/a | 0.260 [0.238, 0.282] | 0.0648 [0.0479, 0.0832] | 0.225 [0.180, 0.273] |
| Constant size (calibration median comment count) | -5.22 [-10.64, 0.27] | n/a | n/a | n/a |

## Paired difference to calibrated S-NEM + feed exposure

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | 5.22 [1.41, 8.85] | -0.253 [-0.277, -0.228] | -0.0672 [-0.0867, -0.0491] | -0.223 [-0.270, -0.177] |
| Constant size (calibration median) | -4.09 [-6.61, -1.69] | n/a | n/a | n/a |
| Constant size (calibration mean) | 0.07 [-3.79, 3.63] | n/a | n/a | n/a |
| IC (p=0.01, calibrated) | 2.03 [-1.30, 5.36] | -0.252 [-0.279, -0.224] | -0.0665 [-0.0857, -0.0483] | -0.222 [-0.270, -0.173] |
| S-NEM v3, original settings, fixed topic vector | 5.21 [1.36, 8.85] | -0.253 [-0.277, -0.228] | -0.0663 [-0.0854, -0.0483] | -0.220 [-0.267, -0.172] |
| S-NEM v3, original settings, root-comment vector | 5.15 [1.35, 8.81] | -0.254 [-0.278, -0.229] | -0.0667 [-0.0860, -0.0488] | -0.222 [-0.269, -0.175] |
| S-NEM v3, calibrated (network only) | 69.57 [46.95, 94.18] | -0.240 [-0.265, -0.212] | -0.0662 [-0.0857, -0.0483] | -0.211 [-0.257, -0.165] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -3.67 [-6.50, -1.00] | -0.000 [-0.017, 0.015] | -0.0075 [-0.0128, -0.0028] | -0.018 [-0.044, 0.007] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | -2.71 [-5.81, 0.36] | 0.001 [-0.005, 0.006] | 0.0033 [0.0024, 0.0042] | 0.006 [-0.000, 0.013] |
| Content similarity only (ranking) | n/a | -0.052 [-0.064, -0.039] | -0.0054 [-0.0287, 0.0214] | -0.063 [-0.107, -0.020] |
| Subreddit activity only (ranking) | n/a | 0.007 [-0.005, 0.019] | -0.0024 [-0.0077, 0.0021] | 0.002 [-0.020, 0.024] |
| Constant size (calibration median comment count) | 0.00 [-3.84, 3.54] | n/a | n/a | n/a |

## Same predictions scored with the earlier benchmarks' definitions

F1 against every participant of the thread (also users without a persona, whom no model can predict) and size error against the number of comments, as in `run_v3_benchmarks.py`.

| Method | F1 (all participants) | MAE (vs. comment count) |
|---|---|---|
| Seed only | 0.090 [0.070, 0.113] | 167.88 [120.56, 216.41] |
| Constant size (calibration median) | n/a | 153.18 [106.58, 201.43] |
| Constant size (calibration mean) | n/a | 148.65 [103.66, 195.60] |
| IC (p=0.01, calibrated) | 0.090 [0.070, 0.113] | 163.33 [116.33, 211.32] |
| S-NEM v3, original settings, fixed topic vector | 0.090 [0.070, 0.113] | 167.57 [120.41, 215.90] |
| S-NEM v3, original settings, root-comment vector | 0.090 [0.070, 0.113] | 167.80 [120.47, 216.29] |
| S-NEM v3, calibrated (network only) | 0.088 [0.068, 0.111] | 194.32 [152.76, 240.11] |
| S-NEM v3 + feed exposure, calibrated | 0.090 [0.070, 0.113] | 155.72 [109.90, 203.49] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 0.090 [0.070, 0.113] | 151.16 [104.81, 199.22] |
| S-NEM v3 + feed exposure, network off (beta_0=0) | 0.090 [0.070, 0.113] | 158.36 [111.16, 206.62] |
| Constant size (calibration median comment count) | n/a | 148.69 [103.71, 195.66] |

## Calibrated settings

- IC: p = 0.01
- S-NEM (network only): {'beta_0': 0.003, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.2, 'community_weight': 0.3, 'audience_power': 0.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.001, 'beta_feed': 0.08, 'alpha': 5.0, 'theta': 0.5, 'community_weight': 0.3, 'audience_power': 1.0, 'influence_power': 0.0, 'community_rate_power': 0.0, 'sub_persona': 0, 'lambda_t': 0.0}

## Calibration log-loss as a function of beta_0 (network rate), other settings calibrated

| beta_0 | log-loss | mean size | AUC |
|---|---|---|---|
| 0.0 | 260.903 | 13.4 | 0.827 |
| 0.001 | 253.783 | 28.4 | 0.820 |
| 0.003 | 430.988 | 250.0 | 0.810 |
| 0.01 | 7803.878 | 2304.0 | 0.795 |
| 0.03 | rejected | | |
| 0.1 | rejected | | |
| 0.3 | rejected | | |
| 1.0 | rejected | | |
