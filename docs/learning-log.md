# Learning log

One dated entry per milestone: what was built, the new ideas, and one question to try on your own.

## 2026-12-02 Milestone 1: repo skeleton

**What was built.** The folders and rule files every later step relies on, two small shared Python modules (`seed.py`, `runlog.py`) with tests, a git hook and a CI file.

**New ideas.**
- **Repository (repo)**: the project folder plus its git history. Git records every change so you can always go back.
- **Virtual environment**: a private set of Python packages for this project only. `uv sync` builds it from `pyproject.toml`; `uv.lock` pins exact versions so anyone gets the same ones.
- **Seed**: the starting number for "random" choices. Same seed, same choices, so a run can be repeated exactly (for example, the same passengers go to the test set every time).
- **Test (pytest)**: a tiny program that checks another program gives a known answer. `tests/test_common_seed.py` checks that seed 42 gives the same random numbers twice.
- **Pre-commit hook**: a script git runs before every commit. Ours refuses to commit data files, so the Kaggle CSV can never slip into git.

**Question to try.** Open `experiments/common/runlog.py`. Why does `config_hash` sort the keys before hashing? What would go wrong without it? (Hint: `tests/test_common_runlog.py` has the answer.)

## 2026-12-02 Milestone 2: interview and fill the blanks

**What was built.** No code. `context/project-overview.md` now states the problem, the research questions, the hypotheses, the data, the constraints and the setup answers. `AGENTS.md` now has the project paragraph, the stack, the hardware, the field rules and the learning mode rules.

**New ideas.**
- **Research question (RQ)**: the exact question a result must answer. Every sentence in the final report must map to RQ1 or RQ2 (or the optional RQ3), so we cannot drift into claims we never planned.
- **Majority baseline**: a "model" that always guesses the most common answer. Most Titanic passengers died, so it always says `Survived = 0`. Any real model must beat it, or it has learnt nothing useful (RQ1).
- **Pre-specifying**: writing questions and rules down *before* seeing results. If you try ten models and report the best, one may win by luck alone.
- **Unit of independence**: what must stay together when we split data. Passengers sharing a `Ticket` (for example a family) often shared their fate. If one sister is in training and the other is in the test set, the model has partly seen the answer. This is **data leakage**: the test score looks better than the model really is. So we plan to split by ticket group.
- **Held out test set**: Kaggle's `test.csv` has no `Survived` column, so it cannot score anything. We hold back part of `train.csv` and open it only once, at the end.

**Question to try.** Suppose 62% of passengers in `train.csv` died. What accuracy does the majority baseline get? Why does that make 62% accuracy a bad result for logistic regression, even though it sounds fine?
