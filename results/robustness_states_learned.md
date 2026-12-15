# Robustness suite for the calibrated cascade benchmark

**Generated:** 2026-11-16 13:46:17  
**Intervals:** bootstrap 95% over evaluation cascades

## A. State ablation

| Variant | Calibrated (feed rate, alpha, theta) | Calibration log-loss | R0 | Infectious time (mean, CV) |
|---|---|---|---|---|
| Seven states (calibrated model) | 0.04, 5.0, 0.4 | 21.582 | 0.566 | 14.47, 0.051 |
| Five states S-E-V-I-R | 0.06, 5.0, 0.3 | 21.158 | 0.745 | 12.69, 0.038 |
| Three states S-I-R (two-step delay) | 0.06, 10.0, 0.4 | 20.982 | 0.748 | 12.76, 0.034 |
| S-I-R, one recovery rate for all users | 0.08, 10.0, 0.5 | 21.211 | 0.782 | 10.00, 0.000 |

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 | Mean pred. size |
|---|---|---|---|---|---|---|
| Seven states (calibrated model) | 2.14 [1.92, 2.39] | 21.68 [19.86, 23.73] | 0.959 [0.956, 0.962] | 0.0425 [0.0376, 0.0480] | 0.321 [0.303, 0.339] | 2.40 |
| Five states S-E-V-I-R | 2.43 [2.22, 2.68] | 21.12 [19.44, 22.99] | 0.959 [0.955, 0.962] | 0.0412 [0.0363, 0.0465] | 0.318 [0.300, 0.336] | 3.88 |
| Three states S-I-R (two-step delay) | 2.47 [2.27, 2.71] | 21.06 [19.44, 22.89] | 0.959 [0.956, 0.962] | 0.0423 [0.0373, 0.0476] | 0.323 [0.306, 0.341] | 3.97 |
| S-I-R, one recovery rate for all users | 2.72 [2.51, 2.96] | 21.18 [19.56, 23.01] | 0.960 [0.957, 0.963] | 0.0445 [0.0393, 0.0500] | 0.331 [0.313, 0.349] | 4.45 |

Paired difference to the seven-state model:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Five states S-E-V-I-R | 0.29 [0.23, 0.36] | -0.56 [-0.75, -0.38] | -0.000 [-0.000, -0.000] | -0.0012 [-0.0021, -0.0006] | -0.003 [-0.005, -0.000] |
| Three states S-I-R (two-step delay) | 0.33 [0.26, 0.41] | -0.61 [-0.87, -0.39] | 0.000 [0.000, 0.000] | -0.0002 [-0.0010, 0.0004] | 0.003 [-0.001, 0.006] |
| S-I-R, one recovery rate for all users | 0.58 [0.49, 0.67] | -0.50 [-0.76, -0.27] | 0.001 [0.001, 0.001] | 0.0020 [0.0008, 0.0033] | 0.010 [0.004, 0.016] |

## B. Learned baselines

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 | Mean pred. size |
|---|---|---|---|---|---|---|
| S-NEM v3 + feed exposure, calibrated | 2.14 [1.92, 2.39] | 21.68 [19.86, 23.73] | 0.959 [0.956, 0.962] | 0.0425 [0.0376, 0.0480] | 0.321 [0.303, 0.339] | 2.40 |
| Logistic: activity + community rate | 2.85 [2.64, 3.09] | 21.59 [20.03, 23.34] | 0.955 [0.951, 0.958] | 0.0380 [0.0334, 0.0430] | 0.307 [0.289, 0.324] | 3.96 |
| Logistic: + content similarity | 2.86 [2.65, 3.10] | 21.28 [19.74, 22.99] | 0.960 [0.957, 0.964] | 0.0453 [0.0401, 0.0511] | 0.335 [0.317, 0.353] | 4.05 |
| Logistic: + prior replies (all features) | 2.82 [2.61, 3.05] | 21.24 [19.71, 22.93] | 0.961 [0.957, 0.964] | 0.0466 [0.0415, 0.0524] | 0.331 [0.313, 0.349] | 4.04 |
| Logistic: + learned resonance | 2.73 [2.51, 2.97] | 22.01 [20.25, 23.97] | 0.956 [0.953, 0.959] | 0.0459 [0.0403, 0.0519] | 0.319 [0.301, 0.338] | 3.68 |
| Logistic: + prior replies (all features) [trained on 4000 cascades] | 3.07 [2.86, 3.31] | 21.25 [19.73, 22.92] | 0.961 [0.958, 0.964] | 0.0483 [0.0430, 0.0544] | 0.338 [0.320, 0.357] | 4.55 |
| Logistic: + learned resonance [trained on 4000 cascades] | 2.63 [2.41, 2.87] | 20.95 [19.33, 22.79] | 0.960 [0.956, 0.963] | 0.0510 [0.0452, 0.0570] | 0.334 [0.316, 0.353] | 4.15 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.14 [1.91, 2.38] | 21.76 [19.93, 23.80] | 0.955 [0.952, 0.958] | 0.0381 [0.0335, 0.0432] | 0.306 [0.287, 0.324] | 2.35 |
| Subreddit activity only (ranking) | n/a | n/a | 0.955 [0.952, 0.958] | 0.0381 [0.0335, 0.0432] | 0.306 [0.288, 0.323] | n/a |

Paired difference to calibrated S-NEM + feed:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| Logistic: activity + community rate | 0.71 [0.62, 0.81] | -0.08 [-0.43, 0.22] | -0.004 [-0.006, -0.003] | -0.0045 [-0.0061, -0.0032] | -0.014 [-0.020, -0.009] |
| Logistic: + content similarity | 0.72 [0.62, 0.83] | -0.40 [-0.76, -0.08] | 0.002 [0.001, 0.002] | 0.0029 [0.0014, 0.0045] | 0.014 [0.007, 0.020] |
| Logistic: + prior replies (all features) | 0.68 [0.58, 0.78] | -0.44 [-0.82, -0.11] | 0.002 [0.001, 0.002] | 0.0041 [0.0007, 0.0075] | 0.010 [0.003, 0.017] |
| Logistic: + learned resonance | 0.59 [0.50, 0.69] | 0.34 [0.13, 0.52] | -0.003 [-0.005, -0.001] | 0.0035 [-0.0003, 0.0075] | -0.002 [-0.015, 0.012] |
| Logistic: + prior replies (all features) [trained on 4000 cascades] | 0.93 [0.82, 1.05] | -0.43 [-0.82, -0.08] | 0.002 [0.002, 0.003] | 0.0058 [0.0030, 0.0087] | 0.017 [0.009, 0.025] |
| Logistic: + learned resonance [trained on 4000 cascades] | 0.49 [0.40, 0.58] | -0.73 [-0.98, -0.49] | 0.001 [-0.001, 0.002] | 0.0085 [0.0051, 0.0122] | 0.014 [0.002, 0.026] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.00 [-0.02, 0.02] | 0.09 [-0.01, 0.17] | -0.004 [-0.005, -0.003] | -0.0044 [-0.0059, -0.0031] | -0.015 [-0.021, -0.010] |
| Subreddit activity only (ranking) | n/a | n/a | -0.004 [-0.005, -0.003] | -0.0044 [-0.0059, -0.0030] | -0.015 [-0.021, -0.009] |

Paired difference to the logistic model without content:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| S-NEM v3 + feed exposure, calibrated | -0.71 [-0.81, -0.62] | 0.08 [-0.22, 0.43] | 0.004 [0.003, 0.006] | 0.0045 [0.0032, 0.0061] | 0.014 [0.009, 0.020] |
| Logistic: + content similarity | 0.01 [-0.04, 0.06] | -0.32 [-0.40, -0.24] | 0.006 [0.004, 0.008] | 0.0074 [0.0053, 0.0096] | 0.028 [0.020, 0.036] |
| Logistic: + prior replies (all features) | -0.03 [-0.08, 0.01] | -0.36 [-0.46, -0.27] | 0.006 [0.004, 0.008] | 0.0086 [0.0053, 0.0123] | 0.024 [0.015, 0.033] |
| Logistic: + learned resonance | -0.12 [-0.23, -0.00] | 0.42 [0.13, 0.74] | 0.002 [-0.001, 0.004] | 0.0080 [0.0042, 0.0122] | 0.013 [-0.001, 0.027] |
| Logistic: + prior replies (all features) [trained on 4000 cascades] | 0.22 [0.15, 0.29] | -0.35 [-0.47, -0.23] | 0.007 [0.005, 0.008] | 0.0104 [0.0073, 0.0136] | 0.031 [0.022, 0.041] |
| Logistic: + learned resonance [trained on 4000 cascades] | -0.22 [-0.31, -0.14] | -0.65 [-0.85, -0.41] | 0.005 [0.003, 0.007] | 0.0130 [0.0094, 0.0169] | 0.028 [0.016, 0.041] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.71 [-0.81, -0.62] | 0.17 [-0.12, 0.51] | 0.001 [-0.001, 0.002] | 0.0001 [-0.0000, 0.0003] | -0.001 [-0.003, 0.001] |
| Subreddit activity only (ranking) | n/a | n/a | 0.001 [-0.001, 0.002] | 0.0001 [0.0000, 0.0003] | -0.001 [-0.003, 0.002] |

Paired difference to the logistic model with all features:

| Method | MAE | Log-loss | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|---|
| S-NEM v3 + feed exposure, calibrated | -0.68 [-0.78, -0.58] | 0.44 [0.11, 0.82] | -0.002 [-0.002, -0.001] | -0.0041 [-0.0075, -0.0007] | -0.010 [-0.017, -0.003] |
| Logistic: activity + community rate | 0.03 [-0.01, 0.08] | 0.36 [0.27, 0.46] | -0.006 [-0.008, -0.004] | -0.0086 [-0.0123, -0.0053] | -0.024 [-0.033, -0.015] |
| Logistic: + content similarity | 0.05 [0.02, 0.07] | 0.04 [-0.00, 0.10] | -0.000 [-0.000, 0.000] | -0.0012 [-0.0050, 0.0024] | 0.004 [-0.003, 0.011] |
| Logistic: + learned resonance | -0.08 [-0.19, 0.02] | 0.78 [0.48, 1.14] | -0.004 [-0.006, -0.003] | -0.0006 [-0.0040, 0.0026] | -0.011 [-0.025, 0.003] |
| Logistic: + prior replies (all features) [trained on 4000 cascades] | 0.26 [0.23, 0.29] | 0.01 [-0.04, 0.06] | 0.001 [0.000, 0.001] | 0.0017 [-0.0001, 0.0034] | 0.007 [0.002, 0.013] |
| Logistic: + learned resonance [trained on 4000 cascades] | -0.19 [-0.27, -0.11] | -0.29 [-0.47, -0.04] | -0.001 [-0.002, 0.000] | 0.0044 [0.0013, 0.0075] | 0.004 [-0.007, 0.015] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.68 [-0.78, -0.58] | 0.53 [0.21, 0.90] | -0.005 [-0.007, -0.004] | -0.0085 [-0.0122, -0.0052] | -0.025 [-0.033, -0.016] |
| Subreddit activity only (ranking) | n/a | n/a | -0.005 [-0.007, -0.004] | -0.0085 [-0.0121, -0.0052] | -0.025 [-0.033, -0.017] |

Standardised coefficients:

- Logistic: activity + community rate: log subreddit activity +1.847, log total activity +0.021, log community rate -0.343 (ridge 0.001, 801138 rows)
- Logistic: + content similarity: log subreddit activity +1.660, log total activity +0.037, log community rate -0.326, cosine to root comment +0.315, cosine to subreddit centroid +0.122 (ridge 0.001, 801138 rows)
- Logistic: + prior replies (all features): log subreddit activity +1.640, log total activity -0.004, log community rate -0.313, cosine to root comment +0.284, cosine to subreddit centroid +0.137, log prior replies to root author +0.038 (ridge 0.001, 801138 rows)
- Logistic: + learned resonance: log subreddit activity +1.374, log total activity +0.119, log community rate -0.097, cosine to root comment -0.085, cosine to subreddit centroid +0.041, log prior replies to root author +0.030 (ridge 100, 801138 rows)
- Logistic: + prior replies (all features) [trained on 4000 cascades]: log subreddit activity +1.578, log total activity +0.023, log community rate -0.422, cosine to root comment +0.404, cosine to subreddit centroid +0.191, log prior replies to root author +0.027 (ridge 0.001, 2012577 rows)
- Logistic: + learned resonance [trained on 4000 cascades]: log subreddit activity +1.864, log total activity +0.001, log community rate -0.431, cosine to root comment -1.320, cosine to subreddit centroid -1.205, log prior replies to root author +0.027 (ridge 1, 2012577 rows)
