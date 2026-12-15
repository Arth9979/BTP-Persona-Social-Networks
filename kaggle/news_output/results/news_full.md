# Robustness suite for the calibrated cascade benchmark

**Generated:** 2026-11-17 10:04:09  
**Intervals:** bootstrap 95% over evaluation cascades

## D. All 6802 evaluation cascades

Actual size in graph: mean 4.82, median 3.

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 | Mean pred. size |
|---|---|---|---|---|---|---|
| Seed only | 3.82 [3.67, 3.98] | 61.63 [59.15, 64.11] | 0.500 [0.500, 0.500] | 0.0007 [0.0006, 0.0008] | 0.005 [0.004, 0.006] | 1.00 |
| Constant size (calibration median) | 2.61 [2.46, 2.75] | n/a | n/a | n/a | n/a | 3.00 |
| IC (p=0.008, calibrated) | 5.21 [4.99, 5.43] | 43.80 [41.70, 45.85] | 0.775 [0.769, 0.780] | 0.0327 [0.0308, 0.0349] | 0.224 [0.216, 0.232] | 5.61 |
| S-NEM v3 + feed exposure, calibrated | 3.22 [3.08, 3.36] | 27.42 [26.23, 28.61] | 0.951 [0.949, 0.953] | 0.0545 [0.0518, 0.0572] | 0.370 [0.361, 0.379] | 5.29 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 3.14 [3.00, 3.28] | 27.59 [26.40, 28.78] | 0.942 [0.939, 0.944] | 0.0520 [0.0493, 0.0546] | 0.355 [0.346, 0.364] | 5.16 |
| Logistic: + prior replies (all features) | 3.21 [3.07, 3.35] | 27.40 [26.26, 28.52] | 0.952 [0.949, 0.954] | 0.0581 [0.0553, 0.0610] | 0.384 [0.376, 0.394] | 4.64 |
| Content similarity only (ranking) | n/a | n/a | 0.861 [0.857, 0.865] | 0.0239 [0.0222, 0.0259] | 0.184 [0.177, 0.191] | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.942 [0.939, 0.944] | 0.0520 [0.0493, 0.0546] | 0.355 [0.346, 0.364] | n/a |

Paired difference to calibrated IC:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | -1.39 [-1.57, -1.22] | 17.82 [17.07, 18.58] | -0.275 [-0.280, -0.269] | -0.0320 [-0.0342, -0.0301] | -0.219 [-0.227, -0.211] |
| Constant size (calibration median) | -2.61 [-2.78, -2.44] | n/a | n/a | n/a | n/a |
| S-NEM v3 + feed exposure, calibrated | -2.00 [-2.17, -1.82] | -16.38 [-17.29, -15.45] | 0.176 [0.171, 0.181] | 0.0218 [0.0195, 0.0241] | 0.146 [0.138, 0.155] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -2.07 [-2.25, -1.90] | -16.21 [-17.10, -15.30] | 0.167 [0.162, 0.172] | 0.0193 [0.0171, 0.0216] | 0.131 [0.123, 0.139] |
| Logistic: + prior replies (all features) | -2.00 [-2.18, -1.83] | -16.41 [-17.37, -15.42] | 0.177 [0.172, 0.182] | 0.0254 [0.0233, 0.0277] | 0.160 [0.153, 0.169] |
| Content similarity only (ranking) | n/a | n/a | 0.086 [0.081, 0.091] | -0.0088 [-0.0113, -0.0064] | -0.040 [-0.049, -0.031] |
| Subreddit activity only (ranking) | n/a | n/a | 0.167 [0.162, 0.172] | 0.0193 [0.0171, 0.0216] | 0.131 [0.123, 0.139] |

Paired difference to the model without content resonance:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | 0.68 [0.62, 0.75] | 34.04 [32.70, 35.38] | -0.442 [-0.444, -0.439] | -0.0513 [-0.0540, -0.0487] | -0.350 [-0.359, -0.341] |
| Constant size (calibration median) | -0.53 [-0.59, -0.48] | n/a | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 2.07 [1.90, 2.25] | 16.21 [15.30, 17.10] | -0.167 [-0.172, -0.162] | -0.0193 [-0.0216, -0.0171] | -0.131 [-0.139, -0.123] |
| S-NEM v3 + feed exposure, calibrated | 0.08 [0.04, 0.12] | -0.17 [-0.25, -0.10] | 0.009 [0.008, 0.010] | 0.0025 [0.0016, 0.0035] | 0.016 [0.012, 0.019] |
| Logistic: + prior replies (all features) | 0.07 [0.03, 0.12] | -0.20 [-0.32, -0.08] | 0.010 [0.009, 0.011] | 0.0061 [0.0045, 0.0077] | 0.030 [0.025, 0.035] |
| Content similarity only (ranking) | n/a | n/a | -0.081 [-0.085, -0.077] | -0.0281 [-0.0311, -0.0251] | -0.171 [-0.180, -0.161] |
| Subreddit activity only (ranking) | n/a | n/a | 0.000 [0.000, 0.000] | -0.0000 [-0.0000, 0.0000] | 0.000 [-0.001, 0.001] |

Paired difference to the logistic model with all features:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | 0.61 [0.54, 0.68] | 34.23 [32.86, 35.62] | -0.452 [-0.454, -0.449] | -0.0574 [-0.0603, -0.0546] | -0.380 [-0.389, -0.371] |
| Constant size (calibration median) | -0.61 [-0.66, -0.55] | n/a | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 2.00 [1.83, 2.18] | 16.41 [15.42, 17.37] | -0.177 [-0.182, -0.172] | -0.0254 [-0.0277, -0.0233] | -0.160 [-0.169, -0.153] |
| S-NEM v3 + feed exposure, calibrated | 0.01 [-0.05, 0.06] | 0.03 [-0.08, 0.14] | -0.001 [-0.001, -0.001] | -0.0036 [-0.0050, -0.0023] | -0.014 [-0.018, -0.010] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.07 [-0.12, -0.03] | 0.20 [0.08, 0.32] | -0.010 [-0.011, -0.009] | -0.0061 [-0.0077, -0.0045] | -0.030 [-0.035, -0.025] |
| Content similarity only (ranking) | n/a | n/a | -0.091 [-0.094, -0.087] | -0.0342 [-0.0372, -0.0313] | -0.200 [-0.209, -0.191] |
| Subreddit activity only (ranking) | n/a | n/a | -0.010 [-0.011, -0.009] | -0.0061 [-0.0077, -0.0045] | -0.029 [-0.035, -0.025] |
