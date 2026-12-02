# Data

One section per dataset. Fill every field from the provider's own pages, not from memory or the brief. Raw data is never committed. Expected values are in `titanic-project-brief.md` §7; each field stays "verify" until checked on the Kaggle page (milestone 5).

## Kaggle Titanic (primary dataset)

| Field | Value | Status |
|---|---|---|
| Source | https://www.kaggle.com/competitions/titanic/data (downloaded with "Download All") | verify (page text not yet recorded) |
| Version / release | <...> | verify |
| Licence and terms | <exact terms and link; what is allowed> | verify (never from memory) |
| Citation required | <yes / no; key in `writing/refs.bib`> | verify |
| Access | Free Kaggle account; the researcher joined the competition and downloaded on 2026-12-02 | checked (researcher) |
| Local path | `data/raw/titanic/` (not in git) | — |
| Download date | 2026-12-02 | checked (file dates) |
| Hash | sha256 of `train.csv`: `7D118FEF8B6CCF7F81111877BC388536F7B1E498A655E3D649D19AAA010E9F6F` (PowerShell `Get-FileHash`, 2026-12-02, before any code read the file; E0 must match it) | checked |
| Files | `train.csv` (61,194 bytes; 891 data lines plus header), `test.csv` (28,629 bytes; 418 data lines plus header, no `Survived` column), `gender_submission.csv` (3,258 bytes). Line counts by `wc -l`; E0 confirms rows properly | checked (local files) |
| Unit of independence | <decided in the split spec> | decide with `/architect` |
| Inputs and order | `PassengerId, Survived, Pclass, Name, Sex, Age, SibSp, Parch, Ticket, Fare, Cabin, Embarked` | order checked against the file header; meanings still to check on the data page |
| Labels | <`Survived` values and meanings> | verify |
| Known overlap with other datasets | <...> | — |

**Open (2026-12-02):** the licence, citation, label and column-meaning rows are not yet recorded. An automatic read of the Kaggle data and rules pages returned only the page title (the pages render in a browser only). The researcher must paste the rules text on data use and the data dictionary before milestone 6 fills `config.toml`. The column order and files above were checked on the local files.

## Splits
Made by `experiments/0001-split/`, stored in `data/splits/split.csv` (the one CSV allowed in git), never regenerated in place.
