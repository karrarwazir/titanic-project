# Data

One section per dataset. Fill every field from the provider's own pages, not from memory or the brief. Raw data is never committed. Expected values are in `titanic-project-brief.md` §7; each field stays "verify" until checked on the Kaggle page (milestone 5).

## Kaggle Titanic (primary dataset)

| Field | Value | Status |
|---|---|---|
| Source | https://www.kaggle.com/competitions/titanic/data (downloaded with "Download All"). Competition "Titanic - Machine Learning from Disaster", sponsor Kaggle, start 9/28/2012, no end date (rules page) | checked (rules text pasted by researcher, 2026-12-02) |
| Version / release | No version number on the rules page. The sha256 below identifies the exact file | checked (rules page has none) |
| Licence and terms | Data page: "License: Subject to Competition Rules". Competition rules, https://www.kaggle.com/competitions/titanic/rules. "DATA ACCESS AND USE: Competition Use and Academic, Non-Commercial Use Only". Rule 7.A: "You may access and use the Competition Data for non-commercial purposes only, including for participating in the Competition and on Kaggle.com forums, and for academic research and education." Rule 7.B: you agree "not to transmit, duplicate, publish, redistribute or otherwise provide or make available the Competition Data to any party not participating in the Competition." Rule 5: "Submissions may not use or incorporate information from hand labeling or human prediction of the validation dataset or test data records." | checked (text pasted by researcher, 2026-12-02) |
| Citation required | The rules text does not ask for a citation. Whether to cite the competition page anyway is a writing decision; no `refs.bib` key yet | checked (rules page silent) |
| Access | Free Kaggle account; the researcher joined the competition and downloaded on 2026-12-02 | checked (researcher) |
| Local path | `data/raw/titanic/` (not in git) | — |
| Download date | 2026-12-02 | checked (file dates) |
| Hash | sha256 of `train.csv`: `7D118FEF8B6CCF7F81111877BC388536F7B1E498A655E3D649D19AAA010E9F6F` (PowerShell `Get-FileHash`, 2026-12-02, before any code read the file; E0 must match it) | checked |
| Files | `train.csv` (61,194 bytes; 891 data lines plus header), `test.csv` (28,629 bytes; 418 data lines plus header, no `Survived` column), `gender_submission.csv` (3,258 bytes). Line counts by `wc -l`; E0 confirms rows properly | checked (local files) |
| Unit of independence | <decided in the split spec> | decide with `/architect` |
| Inputs and order | `PassengerId, Survived, Pclass, Name, Sex, Age, SibSp, Parch, Ticket, Fare, Cabin, Embarked` | order checked against the file header; meanings from the data dictionary below |
| Labels | `Survived`: 0 = No (did not survive), 1 = Yes (survived). The dictionary calls the column `survival` | checked (data dictionary pasted by researcher, 2026-12-02) |
| Known overlap with other datasets | <...> | — |

**What the rules mean for this project (2026-12-02).**
- Our use (a learning study, non-commercial) fits rule 7.A ("academic research and education").
- Rule 7.B forbids redistributing the data. So no Kaggle CSV goes in git (already blocked by `.gitignore` and the pre-commit hook), tests use made-up rows only, and the writing never reproduces rows of the file.
- `data/splits/split.csv` holds only `PassengerId` and fold numbers, not passenger data.
- Rule 5 and the closing note ("looking up the answers defeats the entire purpose") mean the OpenML backup, which holds the answers for Kaggle's `test.csv` passengers, must never be used to score a Kaggle submission.

### Data dictionary (Kaggle data page, pasted by the researcher 2026-12-02)

The dictionary writes variable names in lower case (`survival`, `pclass`, ...). The file header uses `Survived`, `Pclass`, and so on. The mapping below is by name and meaning; `PassengerId` and `Name` are not in the dictionary.

| Dictionary name | File column | Definition | Key (allowed codes) |
|---|---|---|---|
| survival | `Survived` | Survival | 0 = No, 1 = Yes |
| pclass | `Pclass` | Ticket class | 1 = 1st, 2 = 2nd, 3 = 3rd |
| sex | `Sex` | Sex | **none given** (E0 assumes `male`, `female`; see decision below) |
| Age | `Age` | Age in years | none |
| sibsp | `SibSp` | # of siblings / spouses aboard the Titanic | none |
| parch | `Parch` | # of parents / children aboard the Titanic | none |
| ticket | `Ticket` | Ticket number | none |
| fare | `Fare` | Passenger fare | none |
| cabin | `Cabin` | Cabin number | none |
| embarked | `Embarked` | Port of Embarkation | C = Cherbourg, Q = Queenstown, S = Southampton |

Variable notes (quoted):
- pclass: "A proxy for socio-economic status (SES)": 1st = Upper, 2nd = Middle, 3rd = Lower.
- age: "Age is fractional if less than 1. If the age is estimated, is it in the form of xx.5".
- sibsp: Sibling = brother, sister, stepbrother, stepsister; Spouse = husband, wife ("mistresses and fiancés were ignored").
- parch: Parent = mother, father; Child = daughter, son, stepdaughter, stepson. "Some children travelled only with a nanny, therefore parch=0 for them."

**Decision (researcher, 2026-12-02):** the dictionary gives no codes for `sex`. E0 assumes `Sex` holds only `male` and `female` (exact lower case). This is our assumption, not a Kaggle fact; the audit tests it on the real file and fails if any other value or a blank appears.

## Splits
Made by `experiments/0001-split/`, stored in `data/splits/split.csv` (the one CSV allowed in git), never regenerated in place.
