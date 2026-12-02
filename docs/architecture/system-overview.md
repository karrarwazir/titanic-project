# System overview

A one page map of how the parts connect. Keep it current with `/sync`.

```
data/raw/titanic/train.csv ──(audit: code)──> checks only
                │
                └─(split: code, once)──>  data/splits/split.csv
                                              │
experiments/common/  <── imported by ── experiments/NNNN-name/
                                              │
                                              ├─ train ──> results/<exp>/<run id>/ (run.json)
                                              ├─ evaluate ──> metrics.csv
                                              ├─ analyse ──> stats, verdict
                                              └─ make_table ──> writing/tables/
                                                                    │
                                                                    └──> writing/ (report)
```

## Components
| Part | Role | Rules |
|---|---|---|
| `data/` | Kaggle Titanic `train.csv` (see DATA.md) | raw read only, not in git |
| `experiments/common/` | shared code: seed, run log, later data, metrics, stats | only shared code |
| `experiments/NNNN-*` | one per experiment | never import each other |
| `results/` | script outputs | never hand edited, not in git |
| `writing/` | short report | numbers only from generated tables |

## Where things run
Laptop, CPU only, for everything (data is tiny). Recorded in ADR 0001.
