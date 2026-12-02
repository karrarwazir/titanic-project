# Project overview

Filled in milestone 2 (interview, 2026-12-02). Recommended answers came from `titanic-project-brief.md` §6; the researcher confirmed each one.

## Problem
The Titanic sank in April 1912 and most people on board died. Survival was not random: who you were and where you travelled seem to have mattered. This project asks how well simple, explainable models can predict survival from passenger records. It also asks whether a more flexible model does truly better than a simple one when both are tested fairly. It is a training project: the goal is to learn a rigorous, reproducible workflow on a small, well known dataset.

## Research questions
- **RQ1.** Does a simple logistic regression predict survival better than always guessing the most common outcome ("did not survive")?
- **RQ2.** Does a random forest predict survival better than logistic regression, when both use the same features, splits and seed?
- **RQ3 (optional, stretch).** Does splitting by ticket group, instead of by single passenger, change the measured accuracy? (This shows how data leakage can make results look better than they are.) It can be dropped without affecting RQ1 or RQ2.

Each claim in the writing must answer one of these.

## Hypotheses
Made exact (metric, test, significance level, decision rule) in the analysis protocol spec (milestone 13), before any test number exists.
- **H1.** Logistic regression accuracy on the held out test set is higher than the majority baseline.
- **H2.** Random forest accuracy on the held out test set is higher than logistic regression.

## Data
- Kaggle "Titanic: Machine Learning from Disaster", file `train.csv` only (891 passengers with a known `Survived` value, expected; checked in E0).
- Kaggle `test.csv` has no answers and is never used for any reported number. The "test set" in this project is a part of `train.csv` we hold back ourselves.
- OpenML Titanic is a backup only, used only if the Kaggle download fails, and only after an ADR.
- Unit of independence: **ticket group** (planned). No `Ticket` value may appear in both the development set and the test set. Confirmed in the split spec (milestone 7).
- Source, licence and hash: `data/DATA.md` (filled from the Kaggle pages in milestone 5, not from memory).

## Experiments
| E number | What | Folder |
|---|---|---|
| E0 | Data audit | `experiments/0000-data-audit` |
| E1 | Split (made once) | `experiments/0001-split` |
| E2 | Majority baseline and logistic regression | `experiments/0002-baselines` |
| E3 | Random forest | `experiments/0003-random-forest` |
| E4 | Analysis: paired statistics and tables | `experiments/0004-analysis` |
| E5 | Optional: RQ3 split comparison | `experiments/0005-split-leakage` |

## Constraints
- Hardware: HP ZBook Firefly 14 G8 laptop, Intel Core i5-1135G7 (4 cores), about 16 GB RAM, CPU only, no GPU.
- Deadline: none (self-paced).
- Out of scope: deep learning, heavy feature engineering, chasing the Kaggle leaderboard.

## Setup answers
- Supervisor: none (self-directed).
- Institution template: none.
- Citation style: author-year (APA-like), for example "Breiman (2001)". Entries in `writing/refs.bib`.
- Writing format: Markdown.
- Spelling: British English (colour, modelling, organise).
