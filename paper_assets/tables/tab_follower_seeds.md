**Twitter follower graphs: mean over independent calibrations (range in parentheses; PolitiFact 5 including the original seed 42, BuzzFeed 3).**

| Platform | Model | log-loss | AUC | AP | Recall@100 |
|---|---|---|---|---|---|
| PolitiFact | IC (calibrated) | 428.08 (423.39-430.34) | 0.4962 (0.4918-0.5001) | 0.0106 (0.0103-0.0111) | 0.019 (0.014-0.023) |
| PolitiFact | S-NEM v3, calibrated (network only) | 430.87 (421.40-444.11) | 0.5095 (0.5028-0.5134) | 0.0116 (0.0112-0.0124) | 0.031 (0.028-0.036) |
| PolitiFact | S-NEM v3 + feed exposure, calibrated | 150.59 (146.19-159.37) | 0.7510 (0.7006-0.7646) | 0.1713 (0.1691-0.1727) | 0.314 (0.290-0.322) |
| BuzzFeed | IC (calibrated) | 624.58 (617.34-631.91) | 0.5024 (0.5013-0.5044) | 0.0081 (0.0079-0.0081) | 0.018 (0.013-0.024) |
| BuzzFeed | S-NEM v3, calibrated (network only) | 572.35 (566.75-576.80) | 0.5144 (0.5133-0.5159) | 0.0090 (0.0086-0.0095) | 0.026 (0.020-0.031) |
| BuzzFeed | S-NEM v3 + feed exposure, calibrated | 291.11 (290.00-292.43) | 0.7527 (0.7437-0.7592) | 0.0699 (0.0686-0.0708) | 0.233 (0.223-0.241) |
