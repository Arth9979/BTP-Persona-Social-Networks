**Twitter follower graphs (FakeNewsNet), evaluation cascades.**

| Platform | Model | log-loss | AUC | AP | Recall@100 |
|---|---|---|---|---|---|
| PolitiFact | IC (p=0.05, calibrated) | 429.96 | 0.4918 | 0.0103 | 0.023 |
| PolitiFact | S-NEM v3, calibrated (network only) | 435.89 | 0.5134 | 0.0115 | 0.030 |
| PolitiFact | S-NEM v3 + feed exposure, calibrated | 153.51 | 0.7006 | 0.1694 | 0.290 |
| BuzzFeed | IC (p=0.01, calibrated) | 628.71 | 0.5015 | 0.0082 | 0.014 |
| BuzzFeed | S-NEM v3, calibrated (network only) | 567.63 | 0.5138 | 0.0085 | 0.024 |
| BuzzFeed | S-NEM v3 + feed exposure, calibrated | 296.62 | 0.7534 | 0.0747 | 0.235 |
