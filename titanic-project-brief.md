# Titanic survival: a first machine learning project using the AI Research Workflow

> **To the AI agent reading this.** This file is the project brief for one new research topic. It goes with `AI-RESEARCH-WORKFLOW.md` (the full method). Read that file first, then this one. Follow the method exactly. This file only gives you the topic, the data, the research questions and the plan. Where this file says "recommended", the researcher still decides: ask, recommend, then wait for a yes. Where this file says "verify", check the fact on the provider's own page before you write it into the repo.
>
> **The researcher is a beginner.** He knows some computer science but is new to coding for machine learning. Read Part 2 ("Learning mode") before your first reply. It adds teaching rules on top of the method.

---

## Contents

**Part 1. For the human (start here)**
1. What this project is
2. What you need before you start
3. How to start: step by step
4. The kickoff prompt (copy and paste)

**Part 2. For the AI agent: rules for this project**
5. Learning mode
6. Project facts for `context/project-overview.md`
7. Dataset card for `data/DATA.md`
8. Field rules for `AGENTS.md`

**Part 3. For the AI agent: the plan**
9. Scope (tracer bullet first)
10. Experiments and folders
11. Spec seeds (recommended acceptance criteria)
12. Session by session plan with prompts
13. Titanic pitfalls to guard against
14. Useful links

---

# Part 1. For the human (start here)

## 1. What this project is

You will build a small machine learning project that predicts whether a passenger survived the Titanic, using facts such as ticket class, sex and age.

The aim is not a clever model. The aim is to learn the full research cycle once, on easy data:

- load and check data
- split it fairly so the model is tested on passengers it has never seen
- train a very simple model and a slightly stronger one
- measure them in the same way and compare them with a proper statistical test
- write up the result honestly, with every number coming from a script

An AI agent does most of the typing. **You make the decisions**: what to ask, how to split, which models, which test. The agent explains each step in plain words so you learn as you go.

Once you have done this once, you can use the same workflow for your real thesis topic. Only the data and the questions change.

## 2. What you need before you start

| What | Why | Where |
|---|---|---|
| A laptop (any normal one) | The data is tiny, so no graphics card is needed | — |
| Python 3.11 or newer | The language the project uses | [python.org](https://www.python.org/downloads/) |
| `uv` | Installs Python packages and keeps versions fixed | [docs.astral.sh/uv](https://docs.astral.sh/uv/) |
| Git | Keeps a history of every change | [git-scm.com](https://git-scm.com/downloads) |
| An AI coding agent | Does the building, following the workflow | For example Claude Code |
| A free Kaggle account | To download the Titanic data | [kaggle.com](https://www.kaggle.com/) |
| Two files | `AI-RESEARCH-WORKFLOW.md` (the method) and this file | From Muhammad |

## 3. How to start: step by step

1. **Make an empty folder** for the project, for example `titanic-study`
2. **Put both files in it**: `AI-RESEARCH-WORKFLOW.md` and `titanic-project-brief.md` (this file)
3. **Open the folder in your AI coding agent**
4. **Paste the kickoff prompt** from section 4 below
5. **Answer the agent's questions.** If you do not know an answer, say "I don't know, what do you recommend and why?"
6. **Do one milestone per chat.** When the agent says a milestone is finished, close the chat and start a new one next time. The agent picks up from the files, not from memory
7. **Download the data yourself** when the agent asks (see section 7). The agent should not do it for you

> **Tip.** Whenever the agent shows you a command to run, run it yourself and paste back the last two lines of what it printed. That is how the workflow keeps you in control.

## 4. The kickoff prompt (copy and paste)

Paste this into the first chat:

```text
Read AI-RESEARCH-WORKFLOW.md in full, then read titanic-project-brief.md in full.

I am a beginner in machine learning. Follow "Learning mode" in section 5 of the
Titanic brief at all times.

This chat is milestone 1 only: §16 step 1 of the workflow (create the repo skeleton).
Before you create anything, list every file and folder you will create and explain
in one line each what it is for. Wait for my "go".

After the skeleton is built, run only the fast checks (pytest and ruff), show me
the result and stop. Do not download data. Do not start step 2.
```

The session by session plan in section 12 has a ready prompt for every later chat.

---

# Part 2. For the AI agent: rules for this project

## 5. Learning mode

The researcher is learning. Add these rules to the "Working rules for the AI" section of the root `AGENTS.md`:

- **Explain before you build.** Before each file, say in one or two plain sentences what it does and why the project needs it
- **Explain after you build.** After each milestone, give a short "what you just learned" summary: three to five points, no jargon without a one line meaning
- **Let him run things.** Print commands for him to run, even fast ones, the first time each kind of command appears. After that you may run fast gates yourself
- **One new idea at a time.** If a step needs two new ideas (for example "imputation" and "cross validation"), explain them one after the other, with a tiny example on real Titanic columns
- **Ask, recommend, explain.** For every decision, give your recommendation and one sentence on the main alternative, then wait
- **Keep a learning log.** Append a dated entry to `docs/learning-log.md` in the same commit as each milestone: what was built, the new ideas and one question he can try to answer on his own
- **Short code.** Prefer simple, readable code over clever code. Add a comment above each block that a beginner would not follow
- **No shortcuts in rigour.** Learning mode changes how you explain, never what the method requires

## 6. Project facts for `context/project-overview.md`

These are **recommended** answers. Confirm each one with the researcher in §16 step 2 before writing it.

### Problem

The Titanic sank in April 1912 and most people on board died. Survival was not random: who you were and where you travelled seem to have mattered. This project asks how well simple, explainable models can predict survival from passenger records. It also asks whether a more flexible model does truly better than a simple one when both are tested fairly. It is a training project: the goal is to learn a rigorous, reproducible workflow on a small, well known dataset.

### Research questions (recommended)

- **RQ1.** Does a simple logistic regression predict survival better than always guessing the most common outcome ("did not survive")?
- **RQ2.** Does a random forest predict survival better than logistic regression, when both use the same features, splits and seed?
- **RQ3 (optional, stretch).** Does splitting by ticket group, instead of by single passenger, change the measured accuracy? (This shows how data leakage can make results look better than they are)

### Hypotheses (recommended, to be made exact in the analysis protocol spec)

- **H1.** Logistic regression accuracy on the held out test set is higher than the majority baseline
- **H2.** Random forest accuracy on the held out test set is higher than logistic regression

### Data

Kaggle "Titanic: Machine Learning from Disaster", file `train.csv` only. Full details in `data/DATA.md` (section 7 below).

### Experiments

| E number | What | Folder |
|---|---|---|
| E0 | Data audit | `experiments/0000-data-audit` |
| E1 | Split (made once) | `experiments/0001-split` |
| E2 | Majority baseline and logistic regression | `experiments/0002-baselines` |
| E3 | Random forest | `experiments/0003-random-forest` |
| E4 | Analysis: paired statistics and tables | `experiments/0004-analysis` |
| E5 | Optional: RQ3 split comparison | `experiments/0005-split-leakage` |

### Constraints

- Hardware: a normal laptop, CPU only
- Deadline: ask
- Out of scope: deep learning, heavy feature engineering, chasing the Kaggle leaderboard

### Setup answers

Supervisor: ask. Institution template: ask. Citation style: ask. Writing format: Markdown recommended for a first project (LaTeX later if needed). Spelling: ask (the researcher may prefer British English).

## 7. Dataset card for `data/DATA.md`

**Rule.** Fill every field from the provider's own page, not from this brief. The values below are what we expect to find. Mark each one "checked" only after the researcher or the `researcher` subagent has confirmed it on the Kaggle pages.

### Kaggle Titanic (primary dataset)

| Field | Expected value | Status |
|---|---|---|
| Source | https://www.kaggle.com/competitions/titanic/data | verify |
| Version / release | Kaggle "Getting Started" competition files | verify |
| Licence and terms | Governed by the competition rules at https://www.kaggle.com/competitions/titanic/rules. Read them before use. Do not commit the CSV files to git | verify (never from memory) |
| Citation required | Check the rules page; record the key in `writing/refs.bib` | verify |
| Access | Free Kaggle account; the researcher must accept the competition rules to download | verify |
| Local path | `data/raw/titanic/` (not in git) | — |
| Download date | Filled in by the researcher | — |
| Hash | sha256 of `train.csv`, computed by the E0 script | — |
| Files | `train.csv` (891 passengers, with the `Survived` answer), `test.csv` (418 passengers, **no** answer), `gender_submission.csv` (an example submission) | verify |
| Unit of independence | Passenger, **but** passengers sharing a `Ticket` (families, friends, servants) often shared their fate. Recommended: group by `Ticket` when splitting. E0 measures how many tickets are shared | decide with `/architect` |
| Inputs and order | `PassengerId, Survived, Pclass, Name, Sex, Age, SibSp, Parch, Ticket, Fare, Cabin, Embarked` | verify against the data page |
| Labels | `Survived`: 0 = did not survive, 1 = survived | verify against the data dictionary |
| Known overlap with other datasets | The OpenML Titanic set (below) covers the same passengers. Never call one an external test of the other | — |

Meanings to copy from the Kaggle data dictionary and check: `Pclass` (ticket class: 1, 2, 3), `SibSp` (siblings or spouses aboard), `Parch` (parents or children aboard), `Fare`, `Cabin`, `Embarked` (port: C, Q, S).

**Important: Kaggle's `test.csv` has no answers**, so it cannot be used to measure accuracy. In this project the "test set" is a part of `train.csv` that we hold back ourselves (see the split spec). Kaggle's `test.csv` is not used for any claim. A Kaggle submission can be done at the very end, just for fun. It is not part of the results.

### OpenML Titanic (backup only)

If Kaggle download is a problem, the OpenML version (https://www.openml.org/d/40945, 1,309 passengers) can be loaded in Python with `sklearn.datasets.fetch_openml`. It is a different, larger version, so record the choice in an ADR. **Warning:** it has columns such as `boat` and `body` that are only known after the sinking. They give away the answer and must be dropped. Check its licence on the OpenML page.

## 8. Field rules for `AGENTS.md`

Add these under "Field rules" in the root `AGENTS.md`:

- **Unit of independence**: ticket group (recommended; confirm in the split spec). No `Ticket` value appears in both the development set and the test set
- **Target**: `Survived` only. It must never appear in the model's inputs
- **Features for the tracer bullet**: `Pclass, Sex, Age, SibSp, Parch, Fare, Embarked`. `Name, Ticket, Cabin, PassengerId` are not model inputs at first. Any new feature needs a spec
- **Missing values**: filled using numbers learned from the training part only (for example the median age of the training passengers), never from the whole file
- **Encoding**: `Sex` and `Embarked` mapped to numbers in one place, `experiments/common/data.py`. A test checks this
- **Kaggle `test.csv`**: never used for any reported number
- **What may never go in git**: any `.csv` from Kaggle, `results/`, model files (`*.pkl`, `*.joblib`). Add `*.csv`, `*.pkl` and `*.joblib` under `data/` and `results/` to `.gitignore` and to the pre-commit hook
- **Stack** (recommended, record in ADR 0001): Python 3.11 or newer, `uv`, `pandas`, `numpy`, `scikit-learn`, `scipy`, `statsmodels`, plus `pytest` and `ruff` for development

---

# Part 3. For the AI agent: the plan

## 9. Scope (tracer bullet first)

Write this into `docs/scope/titanic/scope.md` with `/scope`. Recommended order:

| # | Feature | Phase | Claim feature? | Status |
|---|---|---|---|---|
| 1 | Environment and tooling (ADR 0001) | Foundations | no | todo |
| 2 | Data audit (E0) | Foundations | no | needs a decision |
| 3 | Split by ticket group, made once (E1) | Foundations | yes | needs a decision |
| 4 | Tracer bullet: majority baseline, end to end to one Markdown table | Slice 1 | no | todo |
| 5 | Logistic regression (E2) | Slice 2 | yes | needs a decision |
| 6 | Random forest (E3) | Slice 2 | yes | needs a decision |
| 7 | Analysis protocol: paired tests and verdict (E4) | Slice 3 | yes | needs a decision |
| 8 | Freeze protocol (git tag), then one test opening | Slice 3 | yes | todo |
| 9 | Short write-up in `writing/` | Slice 4 | yes | todo |
| 10 | Optional: RQ3 split leakage study (E5) | Deferred | yes | todo |

**Tracer bullet (feature 4)**: load `train.csv`, apply the frozen split, "predict" the majority class, score it on the development folds, write `metrics.csv` and `run.json` then produce one real Markdown table in `writing/tables/`. This proves every pipe works before any real model.

## 10. Experiments and folders

Follow §5 of the workflow for what goes inside each folder. Shared code lives only in `experiments/common/`:

- `data.py`: load `train.csv`, check columns, map `Sex` and `Embarked` to numbers, return features and target
- `metrics.py`: accuracy plus per passenger correct or wrong (needed for the paired test)
- `stats.py`: McNemar's test and Holm correction, each tested on a toy case with a known answer

Every model is trained and scored with the same `common/` code, the same split file and seed 42.

## 11. Spec seeds (recommended acceptance criteria)

`/architect` writes the real specs. These are starting points to discuss with the researcher.

### Spec 0002: data audit (E0)

- **AC-1.** The script prints the row count, column names and missing values per column for `train.csv`. It fails with exit code 1 if the columns differ from those recorded in `DATA.md`
- **AC-2.** The script prints how many `Ticket` values are shared by two or more passengers
- **AC-3.** The sha256 hash of `train.csv` is printed and matches `DATA.md`
- **AC-4.** No survival rates or model scores are computed (this is a data check, not an analysis)

### Spec 0003: split (E1)

- **AC-1.** About 80 percent of passengers go to the development set and about 20 percent to the test set, grouped by `Ticket` and stratified by `Survived` (recommended tool: scikit-learn `StratifiedGroupKFold` or `GroupShuffleSplit`)
- **AC-2.** No `Ticket` appears in both sets. `tests/test_split.py` fails on a tiny synthetic file with one shared ticket
- **AC-3.** The development set gets five grouped folds for validation
- **AC-4.** The split is saved once to `data/splits/split.csv` (`PassengerId, set, fold`) and never regenerated in place. Its hash goes into every `run.json`
- **AC-5.** A reproduce check rebuilds the split to a temporary file with seed 42 and confirms it is identical

### Specs 0004 and 0005: models (E2, E3)

- **AC-1.** Missing values are filled and numbers scaled inside a scikit-learn `Pipeline`, so they are learned from the training folds only. A test proves the test set rows never reach `fit`
- **AC-2.** Settings live in `config.toml` only. Any tuning uses the development folds only
- **AC-3.** Each run writes `run.json` with status, seed, config hash, git commit and split hash
- **AC-4.** `evaluate.py` writes `metrics.csv` with one row per passenger: `passenger_id, model, fold_or_set, correct`
- **AC-5.** `--quick` runs on 50 rows in under a minute for the tests

### Spec 0006: analysis protocol (E4, the main claim)

Recommended statistics, to be agreed and then frozen:

- **Primary metric**: accuracy on the held out test set
- **Comparisons**: (H1) logistic regression vs majority baseline; (H2) random forest vs logistic regression
- **Test**: McNemar's exact test on paired per passenger results (same passengers, both models)
- **Correction**: Holm over the two comparisons; significance level 0.05
- **Decision rule**: a model "beats" another only if its accuracy is higher **and** the Holm corrected p value is below 0.05
- **Verdict sentence template**, printed by `analyse.py`: `H<n>: <model A> accuracy <x> vs <model B> accuracy <y> on <n> test passengers; McNemar exact p = <p> (Holm corrected); verdict: <supported / not supported>.`
- **Test gate**: `--set test` exits with code 2 unless the git tree is clean, the protocol tag exists and validation runs for every model have finished and passed their checks
- Every refused gate condition has its own test

## 12. Session by session plan with prompts

One milestone per chat. Each prompt below starts a new chat.

| # | Milestone | Prompt to paste |
|---|---|---|
| 1 | Repo skeleton | The kickoff prompt in section 4 |
| 2 | Interview and fill blanks | "Read `AGENTS.md`, the progress tracker and `titanic-project-brief.md` sections 5 to 8. Do §16 step 2: interview me one question at a time, recommend an answer each time, then fill `context/project-overview.md` and the blanks in `AGENTS.md`. Add the learning mode rules." |
| 3 | Audit and scope | "`/audit`, then `/scope` using section 9 of the Titanic brief. Explain what a tracer bullet is before you start." |
| 4 | ADR 0001 environment | "Write ADR 0001 for the environment using section 8 of the brief. Give me the `uv add` command to run myself." |
| 5 | Data download and E0 spec | "Tell me exactly how to download `train.csv` from Kaggle and where to put it. Then `/architect` the data audit (E0)." |
| 6 | Build E0 | "`/develop` spec 0002. Announce the files first. Then `/check verify` and `/test`." |
| 7 | Split spec | "`/architect` the split. Ask me about the unit of independence first and explain why ticket groups matter." |
| 8 | Build split | "`/develop` spec 0003, then `/check verify` and `/test`." |
| 9 | Tracer bullet | "`/develop` the tracer bullet: majority baseline end to end to one Markdown table. Development folds only." |
| 10 | Logistic regression | "`/architect` then `/develop` logistic regression (E2). Explain what a Pipeline is and why it stops leakage." |
| 11 | Random forest | "`/architect` then `/develop` random forest (E3)." |
| 12 | Review | New chat, different model: "`/check review` this branch against main." |
| 13 | Analysis protocol | "`/architect` the analysis protocol (E4) using section 11 of the brief. Explain McNemar's test with a tiny example first." |
| 14 | Freeze | "Give me the commands to tag the protocol (preregistration). Do not run the test set." |
| 15 | One test opening | "Give me the command to score the test set once. I will run it and paste the last two lines. Record the opening in the tracker." |
| 16 | Write-up | "Help me write a two page report in `writing/` using only generated tables. Map each claim to RQ1 or RQ2." |

## 13. Titanic pitfalls to guard against

| Pitfall | Why it is wrong | How the project stops it |
|---|---|---|
| Filling missing ages using the whole file | Information from test passengers leaks into training | Fill inside a `Pipeline`, fitted on training folds only |
| Splitting passengers one by one | Family members on one ticket land on both sides, so scores look better than they are | Split by `Ticket` group, checked by a test |
| Using Kaggle `test.csv` for scores | It has no answers | Rule in `AGENTS.md`; not loaded by any scoring script |
| Using `boat` or `body` (OpenML version) | Only known after the sinking: it gives away the answer | Dropped in `common/data.py`, checked by a test |
| Trying many models and reporting the best test score | The test set becomes part of tuning | All choices on development folds; test opened once after the freeze |
| Saying "random forest is better" from accuracy alone | A small gap on about 180 passengers can be chance | Paired McNemar test with Holm correction, decided in advance |
| Copying numbers into the write-up by hand | Typos and drift | Tables generated by `make_table.py` |

## 14. Useful links

**Data**
- Kaggle Titanic competition: https://www.kaggle.com/competitions/titanic
- Kaggle Titanic data page and data dictionary: https://www.kaggle.com/competitions/titanic/data
- Kaggle Titanic rules: https://www.kaggle.com/competitions/titanic/rules
- OpenML Titanic (backup): https://www.openml.org/d/40945

**Learning (for the human)**
- Kaggle Learn, Intro to Machine Learning (free, short): https://www.kaggle.com/learn/intro-to-machine-learning
- Kaggle Learn, Python (free, short): https://www.kaggle.com/learn/python
- scikit-learn getting started: https://scikit-learn.org/stable/getting_started.html
- scikit-learn pipelines (why they prevent leakage): https://scikit-learn.org/stable/common_pitfalls.html

**Tools**
- uv: https://docs.astral.sh/uv/
- Claude Code: https://docs.claude.com/en/docs/claude-code/overview

All links were chosen as starting points. As the workflow says, check each source before it is cited in the write-up.

---

*End of the Titanic brief. Agent: when you have read both files, reply with a three line summary of the project in plain words, then start milestone 1.*
