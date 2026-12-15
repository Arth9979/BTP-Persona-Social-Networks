# Calibrated Cascade Benchmark

**Generated:** 2026-11-13T22:25:14.050474  
**Graph (shared by all models):** 19996 users, 430460 edges  
**Cascades:** 400 calibration (25-27 May), 2000 evaluation (28-31 May), out of 18546 usable  
**Actual size in graph (evaluation):** mean 3.84, median 3; 1630 cascades have a participant besides the root (ranking metrics use these)  
**Intervals:** bootstrap 95% over evaluation cascades

| Method | MAE | F1 | AUC | Avg. precision | Recall@100 | Mean pred. size | Size corr. |
|---|---|---|---|---|---|---|---|
| Seed only | 2.84 [2.61, 3.09] | 0.571 [0.560, 0.582] | 0.500 [0.500, 0.500] | 0.0006 [0.0005, 0.0007] | 0.006 [0.003, 0.009] | 1.00 | n/a |
| Constant size (calibration median) | 2.10 [1.88, 2.35] | n/a | n/a | n/a | n/a | 3.00 | n/a |
| IC (p=0.008, calibrated) | 3.43 [3.14, 3.74] | 0.567 [0.557, 0.578] | 0.746 [0.736, 0.756] | 0.0256 [0.0220, 0.0296] | 0.199 [0.183, 0.215] | 3.35 | 0.069 |
| S-NEM v3, original settings, fixed topic vector | 2.80 [2.57, 3.05] | 0.571 [0.560, 0.582] | 0.569 [0.562, 0.576] | 0.0195 [0.0160, 0.0233] | 0.108 [0.096, 0.120] | 1.09 | 0.041 |
| S-NEM v3, original settings, root-comment vector | 2.91 [2.68, 3.18] | 0.570 [0.559, 0.580] | 0.578 [0.571, 0.586] | 0.0216 [0.0178, 0.0254] | 0.116 [0.104, 0.129] | 1.27 | 0.033 |
| S-NEM v3, calibrated (network only) | 3.49 [3.18, 3.82] | 0.567 [0.556, 0.577] | 0.631 [0.621, 0.641] | 0.0225 [0.0187, 0.0265] | 0.140 [0.127, 0.153] | 2.36 | 0.061 |
| S-NEM v3 + feed exposure, calibrated | 2.21 [2.00, 2.46] | 0.571 [0.560, 0.582] | 0.960 [0.957, 0.963] | 0.0445 [0.0393, 0.0500] | 0.331 [0.313, 0.349] | 3.33 | 0.018 |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | 2.19 [1.97, 2.43] | 0.571 [0.560, 0.582] | 0.955 [0.952, 0.958] | 0.0380 [0.0334, 0.0431] | 0.306 [0.288, 0.324] | 3.26 | 0.056 |
| Content similarity only (ranking) | n/a | n/a | 0.904 [0.898, 0.910] | 0.0255 [0.0216, 0.0299] | 0.202 [0.187, 0.219] | n/a | n/a |
| Subreddit activity only (ranking) | n/a | n/a | 0.955 [0.952, 0.958] | 0.0381 [0.0335, 0.0431] | 0.305 [0.287, 0.323] | n/a | n/a |

## Paired difference to calibrated IC

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Seed only | -0.60 [-0.82, -0.39] | -0.246 [-0.256, -0.236] | -0.0250 [-0.0291, -0.0214] | -0.193 [-0.209, -0.178] |
| Constant size (calibration median) | -1.33 [-1.56, -1.12] | n/a | n/a | n/a |
| S-NEM v3, original settings, fixed topic vector | -0.64 [-0.86, -0.43] | -0.177 [-0.187, -0.168] | -0.0061 [-0.0084, -0.0038] | -0.091 [-0.105, -0.079] |
| S-NEM v3, original settings, root-comment vector | -0.52 [-0.73, -0.33] | -0.167 [-0.177, -0.158] | -0.0040 [-0.0060, -0.0019] | -0.083 [-0.095, -0.071] |
| S-NEM v3, calibrated (network only) | 0.06 [-0.08, 0.21] | -0.115 [-0.124, -0.106] | -0.0031 [-0.0055, -0.0007] | -0.059 [-0.072, -0.047] |
| S-NEM v3 + feed exposure, calibrated | -1.22 [-1.44, -1.01] | 0.214 [0.204, 0.224] | 0.0189 [0.0138, 0.0241] | 0.132 [0.115, 0.149] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -1.25 [-1.47, -1.03] | 0.209 [0.200, 0.219] | 0.0125 [0.0079, 0.0175] | 0.107 [0.090, 0.123] |
| Content similarity only (ranking) | n/a | 0.158 [0.148, 0.169] | -0.0000 [-0.0051, 0.0049] | 0.003 [-0.016, 0.023] |
| Subreddit activity only (ranking) | n/a | 0.209 [0.200, 0.219] | 0.0125 [0.0079, 0.0175] | 0.106 [0.090, 0.123] |

## Paired difference to "Seed only"

| Method | MAE | AUC | Avg. precision | Recall@100 |
|---|---|---|---|---|
| Constant size (calibration median) | -0.74 [-0.80, -0.67] | n/a | n/a | n/a |
| IC (p=0.008, calibrated) | 0.60 [0.39, 0.82] | 0.246 [0.236, 0.256] | 0.0250 [0.0214, 0.0291] | 0.193 [0.178, 0.209] |
| S-NEM v3, original settings, fixed topic vector | -0.04 [-0.06, -0.02] | 0.069 [0.062, 0.076] | 0.0189 [0.0155, 0.0227] | 0.102 [0.090, 0.114] |
| S-NEM v3, original settings, root-comment vector | 0.08 [0.01, 0.15] | 0.078 [0.071, 0.086] | 0.0210 [0.0173, 0.0249] | 0.111 [0.098, 0.123] |
| S-NEM v3, calibrated (network only) | 0.66 [0.43, 0.89] | 0.131 [0.121, 0.141] | 0.0219 [0.0181, 0.0260] | 0.134 [0.121, 0.148] |
| S-NEM v3 + feed exposure, calibrated | -0.63 [-0.70, -0.55] | 0.460 [0.457, 0.463] | 0.0439 [0.0388, 0.0495] | 0.325 [0.308, 0.343] |
| S-NEM v3 + feed exposure, content resonance off (alpha=0) | -0.65 [-0.72, -0.57] | 0.455 [0.452, 0.458] | 0.0375 [0.0329, 0.0425] | 0.300 [0.282, 0.318] |
| Content similarity only (ranking) | n/a | 0.404 [0.398, 0.410] | 0.0250 [0.0211, 0.0293] | 0.197 [0.182, 0.213] |
| Subreddit activity only (ranking) | n/a | 0.455 [0.452, 0.458] | 0.0375 [0.0329, 0.0426] | 0.300 [0.281, 0.318] |

## Calibrated settings

- IC: p = 0.008
- S-NEM (network only): {'beta_0': 0.01, 'beta_feed': 0.0, 'alpha': 2.0, 'theta': 0.1, 'community_weight': 0.6, 'audience_power': 0.0}
- S-NEM + feed exposure: {'beta_0': 0.0, 'beta_feed': 0.1, 'alpha': 10.0, 'theta': 0.5, 'community_weight': 0.3, 'audience_power': 1.0}
