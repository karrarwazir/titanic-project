# Data

One section per dataset. Fill every field from the provider's own pages, not from memory or the brief. Raw data is never committed. Expected values are in `titanic-project-brief.md` §7; each field stays "verify" until checked on the Kaggle page (milestone 5).

## Kaggle Titanic (primary dataset)

| Field | Value | Status |
|---|---|---|
| Source | <URL of the official data page> | verify |
| Version / release | <...> | verify |
| Licence and terms | <exact terms and link; what is allowed> | verify (never from memory) |
| Citation required | <yes / no; key in `writing/refs.bib`> | verify |
| Access | <how to get it; who has accepted the rules> | verify |
| Local path | `data/raw/titanic/` (not in git) | — |
| Download date | <YYYY-MM-DD, filled by the researcher> | — |
| Hash | <sha256 of `train.csv`, computed by the E0 script> | — |
| Files | <...> | verify |
| Unit of independence | <decided in the split spec> | decide with `/architect` |
| Inputs and order | <column names in order, from the data page> | verify |
| Labels | <`Survived` values and meanings> | verify |
| Known overlap with other datasets | <...> | — |

## Splits
Made by `experiments/0001-split/`, stored in `data/splits/split.csv` (the one CSV allowed in git), never regenerated in place.
