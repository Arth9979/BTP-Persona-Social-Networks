# Robustness suite for the calibrated cascade benchmark

**Generated:** 2026-11-16 12:54:35  
**Intervals:** bootstrap 95% over evaluation cascades

## D. All 9340 evaluation cascades

Actual size in graph: mean 3.89, median 3.

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 | Mean pred. size |
|---|---|---|---|---|---|---|
| Seed only | 2.89 [2.79, 3.01] | 46.65 [45.01, 48.45] | 0.500 [0.500, 0.500] | 0.0006 [0.0005, 0.0007] | 0.005 [0.004, 0.007] | 1.00 |
| Constant size (calibration median) | 2.12 [2.02, 2.22] | n/a | n/a | n/a | n/a | 3.00 |
| IC (p=0.008, calibrated) | 3.42 [3.30, 3.56] | 33.66 [32.52, 34.93] | 0.752 [0.747, 0.757] | 0.0300 [0.0279, 0.0322] | 0.206 [0.198, 0.213] | 3.38 |
| S-NEM v3 + feed exposure, calibrated | 2.17 [2.07, 2.27] | 21.90 [21.10, 22.79] | 0.960 [0.959, 0.962] | 0.0454 [0.0429, 0.0482] | 0.323 [0.314, 0.332] | 2.41 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.17 [2.07, 2.28] | 22.05 [21.24, 22.96] | 0.956 [0.955, 0.958] | 0.0419 [0.0395, 0.0445] | 0.310 [0.301, 0.319] | 2.36 |
| Logistic: + prior replies (all features) | 2.81 [2.73, 2.91] | 21.55 [20.87, 22.30] | 0.962 [0.960, 0.963] | 0.0507 [0.0479, 0.0537] | 0.335 [0.327, 0.343] | 4.01 |
| Content similarity only (ranking) | n/a | n/a | 0.903 [0.900, 0.905] | 0.0243 [0.0225, 0.0261] | 0.195 [0.188, 0.202] | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.956 [0.955, 0.958] | 0.0419 [0.0395, 0.0446] | 0.310 [0.301, 0.319] | n/a |

Paired difference to calibrated IC:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | -0.53 [-0.62, -0.44] | 12.98 [12.28, 13.72] | -0.252 [-0.257, -0.247] | -0.0294 [-0.0316, -0.0273] | -0.200 [-0.208, -0.193] |
| Constant size (calibration median) | -1.30 [-1.41, -1.21] | n/a | n/a | n/a | n/a |
| S-NEM v3 + feed exposure, calibrated | -1.25 [-1.35, -1.17] | -11.76 [-12.24, -11.32] | 0.208 [0.204, 0.213] | 0.0154 [0.0130, 0.0176] | 0.117 [0.110, 0.125] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -1.25 [-1.35, -1.16] | -11.61 [-12.08, -11.16] | 0.204 [0.200, 0.209] | 0.0119 [0.0097, 0.0140] | 0.104 [0.097, 0.112] |
| Logistic: + prior replies (all features) | -0.61 [-0.71, -0.51] | -12.11 [-12.69, -11.60] | 0.210 [0.205, 0.214] | 0.0207 [0.0188, 0.0225] | 0.129 [0.122, 0.136] |
| Content similarity only (ranking) | n/a | n/a | 0.151 [0.146, 0.155] | -0.0058 [-0.0084, -0.0032] | -0.011 [-0.019, -0.002] |
| Subreddit activity only (ranking) | n/a | n/a | 0.204 [0.200, 0.209] | 0.0119 [0.0097, 0.0140] | 0.104 [0.097, 0.112] |

Paired difference to the model without content resonance:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | 0.72 [0.70, 0.74] | 24.59 [23.72, 25.53] | -0.456 [-0.458, -0.455] | -0.0413 [-0.0439, -0.0389] | -0.305 [-0.313, -0.296] |
| Constant size (calibration median) | -0.05 [-0.07, -0.04] | n/a | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 1.25 [1.16, 1.35] | 11.61 [11.16, 12.08] | -0.204 [-0.209, -0.200] | -0.0119 [-0.0140, -0.0097] | -0.104 [-0.112, -0.097] |
| S-NEM v3 + feed exposure, calibrated | -0.00 [-0.01, 0.00] | -0.15 [-0.19, -0.11] | 0.004 [0.003, 0.005] | 0.0035 [0.0029, 0.0041] | 0.013 [0.010, 0.016] |
| Logistic: + prior replies (all features) | 0.64 [0.60, 0.69] | -0.50 [-0.66, -0.37] | 0.005 [0.005, 0.006] | 0.0088 [0.0071, 0.0104] | 0.025 [0.021, 0.029] |
| Content similarity only (ranking) | n/a | n/a | -0.054 [-0.056, -0.051] | -0.0177 [-0.0205, -0.0149] | -0.115 [-0.124, -0.106] |
| Subreddit activity only (ranking) | n/a | n/a | 0.000 [0.000, 0.000] | 0.0000 [-0.0000, 0.0001] | -0.000 [-0.001, 0.001] |

Paired difference to the logistic model with all features:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Seed only | 0.08 [0.03, 0.14] | 25.10 [24.13, 26.19] | -0.462 [-0.463, -0.460] | -0.0501 [-0.0530, -0.0473] | -0.330 [-0.338, -0.321] |
| Constant size (calibration median) | -0.70 [-0.74, -0.65] | n/a | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 0.61 [0.51, 0.71] | 12.11 [11.60, 12.69] | -0.210 [-0.214, -0.205] | -0.0207 [-0.0225, -0.0188] | -0.129 [-0.136, -0.122] |
| S-NEM v3 + feed exposure, calibrated | -0.65 [-0.69, -0.60] | 0.35 [0.23, 0.50] | -0.001 [-0.002, -0.001] | -0.0053 [-0.0069, -0.0036] | -0.012 [-0.016, -0.008] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.64 [-0.69, -0.60] | 0.50 [0.37, 0.66] | -0.005 [-0.006, -0.005] | -0.0088 [-0.0104, -0.0071] | -0.025 [-0.029, -0.021] |
| Content similarity only (ranking) | n/a | n/a | -0.059 [-0.061, -0.057] | -0.0264 [-0.0295, -0.0235] | -0.140 [-0.149, -0.132] |
| Subreddit activity only (ranking) | n/a | n/a | -0.005 [-0.006, -0.005] | -0.0088 [-0.0104, -0.0071] | -0.025 [-0.029, -0.021] |
