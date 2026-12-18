**Twitter follower graphs: mean over independent calibrations (range in parentheses; PolitiFact 5 including the original seed 42, BuzzFeed 3 per persona recipe).**

| Platform | Model | log-loss | AUC | AP | Recall@100 |
|---|---|---|---|---|---|
| PolitiFact | IC (calibrated) | 428.08 (423.39-430.34) | 0.4962 (0.4918-0.5001) | 0.0106 (0.0103-0.0111) | 0.019 (0.014-0.023) |
| PolitiFact | S-NEM v3, calibrated (network only) | 430.87 (421.40-444.11) | 0.5095 (0.5028-0.5134) | 0.0116 (0.0112-0.0124) | 0.031 (0.028-0.036) |
| PolitiFact | S-NEM v3 + feed exposure, calibrated | 150.59 (146.19-159.37) | 0.7510 (0.7006-0.7646) | 0.1713 (0.1691-0.1727) | 0.314 (0.290-0.322) |
| PolitiFact | S-NEM v3 + feed exposure, content resonance off (alpha=0) | 438.51 (214.66-1216.40) | 0.7068 (0.7000-0.7113) | 0.1482 (0.1277-0.1608) | 0.266 (0.258-0.278) |
| PolitiFact | Subreddit activity only (ranking) | n/a | 0.7248 (0.7248-0.7248) | 0.1743 (0.1734-0.1749) | 0.291 (0.289-0.292) |
| BuzzFeed (MiniLM persona) | IC (calibrated) | 624.58 (617.34-631.91) | 0.5024 (0.5013-0.5044) | 0.0081 (0.0079-0.0081) | 0.018 (0.013-0.024) |
| BuzzFeed (MiniLM persona) | S-NEM v3, calibrated (network only) | 572.35 (566.75-576.80) | 0.5144 (0.5133-0.5159) | 0.0090 (0.0086-0.0095) | 0.026 (0.020-0.031) |
| BuzzFeed (MiniLM persona) | S-NEM v3 + feed exposure, calibrated | 291.11 (290.00-292.43) | 0.7527 (0.7437-0.7592) | 0.0699 (0.0686-0.0708) | 0.233 (0.223-0.241) |
| BuzzFeed (MiniLM persona) | S-NEM v3 + feed exposure, content resonance off (alpha=0) | 286.67 (283.84-289.20) | 0.7555 (0.7540-0.7574) | 0.0700 (0.0667-0.0718) | 0.228 (0.217-0.234) |
| BuzzFeed (MiniLM persona) | Subreddit activity only (ranking) | n/a | 0.7605 (0.7605-0.7605) | 0.0721 (0.0719-0.0724) | 0.234 (0.228-0.239) |
| BuzzFeed (MPNet + smoothed persona) | IC (calibrated) | 623.51 (617.34-628.71) | 0.5024 (0.5013-0.5044) | 0.0081 (0.0079-0.0082) | 0.014 (0.013-0.016) |
| BuzzFeed (MPNet + smoothed persona) | S-NEM v3, calibrated (network only) | 574.77 (559.86-591.64) | 0.5081 (0.5036-0.5130) | 0.0085 (0.0083-0.0088) | 0.018 (0.015-0.019) |
| BuzzFeed (MPNet + smoothed persona) | S-NEM v3 + feed exposure, calibrated | 285.66 (278.67-296.95) | 0.7792 (0.7756-0.7810) | 0.0850 (0.0760-0.1022) | 0.256 (0.253-0.263) |
| BuzzFeed (MPNet + smoothed persona) | S-NEM v3 + feed exposure, content resonance off (alpha=0) | 279.67 (277.29-283.36) | 0.7605 (0.7605-0.7605) | 0.0724 (0.0721-0.0730) | 0.231 (0.228-0.235) |
| BuzzFeed (MPNet + smoothed persona) | Subreddit activity only (ranking) | n/a | 0.7605 (0.7605-0.7605) | 0.0723 (0.0722-0.0724) | 0.235 (0.228-0.239) |
