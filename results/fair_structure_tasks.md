# Like-for-like structure tasks

**Generated:** 2026-11-15T10:08:31.087876  
All methods are scored on the same users (those with a persona); features from 1-24 May, labels from 25-31 May 2015. Brackets are bootstrap 95% intervals.

## Link prediction (AUC)

20000 new ties; 65% of them have a common neighbour in training.

| Method | uniform negatives | degree negatives | community negatives |
|---|---|---|---|
| Common neighbours | 0.786 [0.782, 0.790] | 0.756 [0.752, 0.760] | 0.606 [0.601, 0.611] |
| Jaccard | 0.787 [0.784, 0.791] | 0.767 [0.763, 0.771] | 0.589 [0.584, 0.594] |
| Adamic-Adar | 0.787 [0.783, 0.790] | 0.758 [0.754, 0.763] | 0.606 [0.601, 0.612] |
| Preferential attachment | 0.631 [0.626, 0.636] | 0.482 [0.476, 0.487] | 0.614 [0.609, 0.619] |
| Persona cosine | 0.859 [0.855, 0.862] | 0.838 [0.835, 0.842] | 0.594 [0.588, 0.600] |
| Learned: topology features | 0.779 [0.775, 0.784] | 0.815 [0.810, 0.818] | 0.625 [0.619, 0.630] |
| Learned: topology + persona cosine | 0.887 [0.883, 0.890] | 0.875 [0.872, 0.879] | 0.632 [0.627, 0.638] |
| Gain from adding persona cosine | +0.1074 [+0.1033, +0.1111] | +0.0606 [+0.0577, +0.0642] | +0.0079 [+0.0060, +0.0100] |

## Community detection

20000 users, 62 primary subreddits; 17 users have no reply tie to another persona user and form their own graph community.

| Method | NMI | Adjusted MI | Adjusted Rand | Clusters |
|---|---|---|---|---|
| Louvain (reply graph) | 0.760 | 0.758 | 0.706 | 31 |
| Label propagation (reply graph) | 0.805 | 0.803 | 0.769 | 46 |
| K-means on personas (k=62) | 0.603 | 0.594 | 0.189 | 62 |
| K-means on PCA-64 personas (k=62) | 0.603 | 0.594 | 0.192 | 62 |
| K-means on personas (k=31, as Louvain) | 0.616 | 0.611 | 0.329 | 31 |

## Churn (AUC)

20000 users, churn rate 6.6%.

| Method | AUC |
|---|---|
| Low activity (comment count) | 0.624 [0.610, 0.640] |
| Recency (days since last comment) | 0.823 [0.810, 0.836] |
| Low degree (reply ties) | 0.644 [0.629, 0.659] |
| Semantic drift from community | 0.616 [0.600, 0.632] |
| Learned: activity + recency + degree | 0.835 [0.821, 0.844] |
| Learned: + semantic drift | 0.836 [0.824, 0.848] |
| Gain from adding semantic drift | +0.0014 [-0.0007, +0.0039] |
| Gain from adding semantic drift to degree only | +0.0141 [+0.0054, +0.0214] |
