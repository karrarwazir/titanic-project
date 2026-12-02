# Titanic survival: a first machine learning study

A small, reproducible study of who survived the Titanic. It uses the 891 passengers in Kaggle's `train.csv` (Kaggle's `test.csv` has no answers and is never used for results). It compares three models on the same splits, features and seed: always guessing the most common outcome (majority baseline), logistic regression, and a random forest. It measures accuracy on a held out part of `train.csv`, split by ticket group so families do not end up on both sides, and uses paired tests defined before any test number exists. Research questions live in `context/project-overview.md`. The contribution is a careful, honest workflow on a well known dataset, written by a beginner who is learning ML. It is not a new method, not a leaderboard entry and not a historical claim about why people died.

## Stack

- **Language / runtime**: Python 3.11 or newer with `pandas`, `numpy`, `scikit-learn`, `scipy`, `statsmodels`; dev tools `pytest`, `ruff`. Decided in ADR 0001 (milestone 4): Python pinned to 3.12 in `.python-version`; versions pinned in `uv.lock`
- **Environment**: `uv` (`uv sync`, then `uv run <command>`)
- **Writing**: Markdown; author-year citations (APA-like) from `writing/refs.bib`; British English
- **Hardware**: HP ZBook Firefly 14 G8 laptop, Intel Core i5-1135G7 (4 cores), about 16 GB RAM, CPU only. Everything must fit this unless an ADR says otherwise.

## Build approach

Tracer bullet: one thin thread through every layer (data, model, evaluation, writing), working end to end, then thicken it (see `docs/scope/`).

## Commands

    uv run pytest -q             # fast tests (slow ones skipped)
    uv run pytest -m slow        # slow and real data tests (the human runs these)
    uv run ruff check .          # lint
    # Per experiment run commands: see experiments/AGENTS.md

## Specs and decisions

Specs live in `docs/specs/NNNN-title/` (`index.md` the build spec, `verify.md` its checks, `rationale.md` the reasoning). Read the relevant ADR in `docs/architecture/decisions/` before choosing a dataset, method, metric, split or tool. Anything that must outlive one run (a long training job, a download) is a documented step with its own script, never something done by hand in a notebook.

## Rules

- **Reproducibility.** Every number, table and figure is produced by a script in `experiments/` with a fixed seed and a logged config. No manual copy of results.
- **Raw data is read only.** `data/raw/` is never edited. Cleaning and splitting are code.
- **Data terms.** Use data only under its licence, recorded in `data/DATA.md`. No Kaggle `.csv`, no `results/`, no model files (`*.pkl`, `*.joblib`) in git. The one allowed CSV is `data/splits/split.csv` (passenger ids and fold numbers only).
- **Dataset overlap.** Never call a cross dataset test "external validation" unless independence is shown in `data/DATA.md`.
- **Explicit mappings.** Labels and feature order are mapped per dataset from its documentation and checked by a test. Never assume they match across datasets.
- **Never invent citations.** Cite a source only if a note exists in `docs/literature/` and the entry is in `writing/refs.bib`. If unsure write `[CITE?]`. All entries are unverified until marked verified in `docs/literature/index.md`.
- **Never fabricate or round up results.** If a run did not happen or failed, say so.
- **No data leakage.** Splits are made by code at the level of the ticket group (planned; confirmed in the split spec), and checked by a test.
- **Protocol before results.** Metrics and statistics are defined in advance. Thresholds and model selection use validation data only.
- **Fair comparison.** Methods are compared on the same samples, splits, metrics and seeds. Claim a benefit only if a paired comparison supports it.
- **No new infrastructure, framework, dataset or paid service without an ADR first.** Propose, do not install.
- **A new experiment is a new folder** under `experiments/`. Experiments share code only through `experiments/common/`.
- **Every experiment ships a check** (shapes, determinism with the same seed, no leakage, a metric on a toy case with a known answer).
- **Each claim in the writing maps to a research question.** Flag text that answers none.
- Never commit secrets, API keys, personal data or large raw datasets.

## Field rules

- **Unit of independence**: ticket group (planned; confirmed in the split spec). No `Ticket` value appears in both the development set and the test set.
- **Target**: `Survived` only (0 = did not survive, 1 = survived; to be checked against the Kaggle data dictionary). It must never appear in the model's inputs.
- **Features for the tracer bullet**: `Pclass, Sex, Age, SibSp, Parch, Fare, Embarked`. `Name, Ticket, Cabin, PassengerId` are not model inputs at first. Any new feature needs a spec.
- **Missing values**: filled using numbers learned from the training part only (for example the median `Age` of the training passengers), never from the whole file.
- **Encoding**: `Sex` and `Embarked` mapped to numbers in one place, `experiments/common/data.py`. A test checks this.
- **Kaggle `test.csv`**: never used for any reported number. A Kaggle submission at the very end is optional, just for fun, and is not a result.
- **What may never go in git**: any `.csv` from Kaggle, `results/`, model files (`*.pkl`, `*.joblib`). Already blocked by `.gitignore` and `.githooks/pre-commit`; the one allowed CSV is `data/splits/split.csv`.
- **Backup data**: OpenML Titanic only with an ADR. Its `boat` and `body` columns are known only after the sinking and must be dropped. Never call it an external test of Kaggle: same passengers.

## Working rules for the AI

- **Never poll a long command.** Run fast gates only. For anything slow, print the command and ask the human to run it and paste the last two lines.
- **Read narrowly.** Prefer `grep`, `sed -n` and `tail`. Never print a log longer than about 20 lines.
- **One milestone per chat.** Finish, report, stop.
- **Announce before building.** Name every file you will create before you create it.
- **Explain with examples.** State the rule, then show it on real names, files and numbers.
- **Keep `docs/whats-built.md` and `context/progress-tracker.md` current** in the same change as the work.
- **Parallel chats share one checkout.** Always `git add` explicit paths, never `git add .`.
- When a fact, number or source is uncertain, say so and ask. Never guess.
- When checking that a run finished, report status and counts, not metrics, unless asked.
- Plain language: short sentences, no jargon without a one line explanation.
- **Learning mode** applies (the researcher is a beginner; from `titanic-project-brief.md` §5):
  - **Explain before you build.** Before each file, say in one or two plain sentences what it does and why the project needs it.
  - **Explain after you build.** After each milestone, give a short "what you just learned" summary: three to five points, no jargon without a one line meaning.
  - **Let the researcher run things.** Print commands for the researcher to run, even fast ones, the first time each kind of command appears. After that you may run fast gates yourself.
  - **One new idea at a time.** If a step needs two new ideas (for example "imputation" and "cross validation"), explain them one after the other, with a tiny example on real Titanic columns.
  - **Ask, recommend, explain.** For every decision, give your recommendation and one sentence on the main alternative, then wait.
  - **Keep a learning log.** Append a dated entry to `docs/learning-log.md` in the same commit as each milestone: what was built, the new ideas and one question to try on your own.
  - **Short code.** Prefer simple, readable code over clever code. Add a comment above each block that a beginner would not follow.
  - **No shortcuts in rigour.** Learning mode changes how you explain, never what the method requires.

## Researcher's own rules (always apply, set 2026-12-02)

1. **One milestone per chat, strictly.** This keeps each chat small and saves tokens. When a milestone is done, stop and tell the researcher to open a new chat with the next prompt from `titanic-project-brief.md` §12. Never start the next milestone in the same chat, even if asked to "continue": point to the new chat instead.
2. **Important points go in a box.** Put every key point, decision or warning in a Markdown blockquote box headed `> **📌 Key points**` (or `> **⚠️ Warning**`), so it stands out from the rest of the reply.
3. **Teach the machine learning behind every step.** The researcher wants to learn ML, not only finish the project. For each step, explain what is being done, why it matters in ML, and how it would go wrong otherwise, with a small example on real Titanic columns (for example `Age`, `Sex`, `Pclass`). Explain new terms in plain words the first time they appear.

## Git

- branch prefix: `feat/` (also `exp/`, `write/`, `fix/`, `docs/`, `chore/`)
- commit: one per milestone, Conventional Commits
- The human pushes and opens pull requests. The AI prints the commands and a paste ready PR summary and does not run them.
- **No pull request for small changes** (docs only, tracker or scope ticks, typo fixes): commit straight on `main`. Branch and PR for code, experiments, tests, specs or chapters.

## Tooling

- A pre-commit hook in `.githooks/` blocks secrets, data and large files (enable with `git config core.hooksPath .githooks`).
- Testing: fast tests in `tests/`, slow tests marked `slow` and run by the human.

## Agent skills

The nine workflow skills (scope, audit, architect, develop, check, test, document, sync, debug) are **not installed** in `.claude/skills/`. The AI emulates them from `AI-RESEARCH-WORKFLOW.md` §7 and §17.

Subagents in `.claude/agents/`: `scout` (read only code map), `researcher` (read only web lookup, citation verification).

## Context files

- AI-RESEARCH-WORKFLOW.md (the full method)
- titanic-project-brief.md (topic, plan, session prompts)
- experiments/AGENTS.md (experiment code conventions)
- writing/AGENTS.md (writing conventions)
- context/project-overview.md (problem, research questions)
- context/progress-tracker.md (done, in progress, next)
- data/DATA.md (datasets: source, licence, hash)
- docs/learning-log.md (what the researcher learned, per milestone)
