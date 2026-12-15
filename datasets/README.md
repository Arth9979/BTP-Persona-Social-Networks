# datasets/

Nothing in this folder is tracked in git (see `.gitignore`). The benchmarks read
the files listed below, so you have to create or download them once.

## What the code expects

| File | What it is | Size | Made by |
|---|---|---|---|
| `bundle/bundle.npz` + `bundle/bundle_meta.json` | The benchmark bundle: 19,996 persona users, 430,460 reply edges, persona embeddings (384-d), per-subreddit activity, 18,546 test cascades; the meta file lists the user ids | 43 MB + 0.3 MB | `kaggle/bundle/snem_bundle.py` (Kaggle kernel `snem-bundle`) |
| `bundle/sub_personas.npz` + `sub_personas_meta.json` | Per-subreddit persona vectors, used by the sub-persona option (switched off after calibration) | 27 MB | same kernel |
| `fandom_reply_network.json`, `fandom_chain_network.json` | Reply graph built from 1-24 May training threads | 20 MB, 7 MB | `pipeline/build_datasets.py` |
| `fandom_train_may2015.csv`, `fandom_test_may2015.csv` | Fandom-subreddit comments, 1-24 May and 25-31 May 2015 | large | `pipeline/build_datasets.py` |
| `fandom_user_embeddings_v2.json` | Persona v2 embeddings for the 20,000 most active users | | `pipeline/generate_fandom_embeddings_v2.py` |

The raw source is the public Kaggle dataset `kaggle/reddit-comments-may-2015`
(`database.sqlite`). Extracting the fandom subreddits from the SQLite file took
about 8 hours; **do not rebuild it** if you can avoid it (see below).

## Easiest route: use the Kaggle kernel outputs

All heavy stages already ran on Kaggle (account `arth99`, private kernels):

| Kernel | Output |
|---|---|
| `snem-pipeline` | the CSVs, networks and embeddings above |
| `snem-bundle` | `bundle.npz`, `sub_personas.npz` (input of every benchmark) |
| `snem-news`, `snem-news-eval` | the news and politics replication |
| `snem-fakenews` | the Twitter follower-graph test |

Ask the owner of the Kaggle account to share the kernels (or download the
`snem-bundle` output once and place it in `datasets/bundle/`). With the bundle in
place, the calibrated cascade benchmark runs on a laptop CPU in about 20 minutes.

## FakeNewsNet (Twitter)

Source: Kaggle dataset `mdepak/fakenewsnet` (Shu et al.). The bundle builder is
`kaggle/fakenews/fnn_bundle.py`; it is run inside the `snem-fakenews` kernel.
