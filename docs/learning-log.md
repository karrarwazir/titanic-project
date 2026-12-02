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

## 2026-12-02 Milestone 3: audit and scope

**What was built.** No code. The audit filled three gaps in the rule files, and the scope (`docs/scope/titanic/scope.md`) lists all 10 features, each with its phase, its status and a "Done when" line.

**New ideas.**
- **Audit**: a check that every folder has the rules the AI needs. It only fills gaps; it never rewrites agreed text. Example: `writing/AGENTS.md` still said "British / American, ask", though you had already chosen British English.
- **Scope**: a coarse plan of features in build order. It is "living": it changes as features ship, and it is never a promise of results.
- **Tracer bullet**: the thinnest version of the whole pipeline, working end to end. Ours uses the majority baseline, because we know in advance what it must score (the share of passengers who died), so a wrong number exposes a broken pipe.
- **Claim feature**: a feature that produces a number or sentence in the report (for example the split, or the random forest). It gets an extra review by a different model, because an examiner will read its output.
- **Decision owed**: a choice nobody has made yet. Code must not quietly make it. Example: the tracer bullet has no spec yet, so `/develop` must stop until one is agreed.

**Question to try.** The tracer bullet scores the development folds only, not the test set. Look at features 8 and 7 in the scope. Why would scoring the test set this early harm the study, even for a "stupid" model?

## 2026-12-02 Milestone 4: the environment (ADR 0001)

**What was built.** ADR 0001, the first decision record. You ran `uv python pin 3.12` and `uv add`, which installed `pandas`, `numpy`, `scikit-learn`, `scipy` and `statsmodels`, and wrote their exact versions to `uv.lock`. The tests and lint still pass.

**New ideas.**
- **ADR (architecture decision record)**: one short file per big choice, listing the options and the reason for the one chosen. Next month, "why not conda?" has a written answer.
- **Lock file**: a list of the exact version of every package (for example `scikit-learn==1.9.1`). In ML, a library update can change a default and so change a score. With the lock file, the same code gives the same number.
- **Direct and indirect dependencies**: you asked for 5 packages, but 16 were installed. For example, `statsmodels` needs `patsy`, and `scikit-learn` needs `joblib`. The lock file pins those too.
- **Fast gates**: quick checks (`pytest -q`, `ruff check .`) run after every change. If they fail, stop before building anything on top.

**Question to try.** Open `uv.lock` and find the `scikit-learn` entry. Which packages does it list under `dependencies`? Then think about this: your random forest scores 0.80 today, and someone reruns it next year after `uv lock --upgrade`. Why might they get 0.79, even with the same seed?

## 2026-12-02 Milestone 5: data download and the E0 spec

**What was built.** No code. You downloaded the Kaggle files to `data/raw/titanic/` (git ignores them), the sha256 of `train.csv` went into `data/DATA.md`, and spec 0002 (`docs/specs/0002-data-audit/`) now says what the data audit must check, in 13 acceptance criteria. The licence and the data dictionary are not recorded yet.

**New ideas.**
- **Hash**: a 64 character fingerprint of a file's exact bytes. Ours starts `7D118FEF`. Change one `Age` from `22` to `23` and the fingerprint changes completely, so every later number can be tied to this exact file.
- **Data audit**: checking the data is what you think it is before any model sees it. Models never complain: a `Sex` column holding `male`, `Male` and `female` would quietly become three groups.
- **Acceptance criterion**: a promise you can test. "The data is fine" is not one; "a file where `Survived` is 2 exits with code 1" is.
- **Staying blind to the outcome**: E0 never counts survivors. Looking at outcome patterns before the analysis plan is frozen can steer later choices without you noticing.
- **Leakage through shared tickets**: a family on one `Ticket` mostly shared one fate. If the mother is in training and the daughter in testing, the model partly knows the answer. E0 counts shared tickets so the split (spec 0003) can stop this.

**Question to try.** The header shows a column called `Survived`, but not what 1 means. If the documentation said 1 = died and we assumed 1 = survived, would the models still run? Which of our conclusions would be wrong?

## 2026-12-02 Milestone 6: the data audit script (E0)

**What was built.** `experiments/0000-data-audit/`: a config, the audit script, a check script, and 30 tests on six made-up passengers. The Kaggle rules and data dictionary are recorded in `data/DATA.md`. You ran the audit on the real `train.csv`: 8 of 8 checks passed. It found 134 tickets shared by 344 passengers (largest group 7), which is why the split must keep ticket groups together.

**New ideas.**
- **Read everything as text first**: `pandas` guesses types. It would read ticket `113803` as a number and `Survived` as `0.0`/`1.0` once a cell is empty. Reading as text means the audit sees exactly what is in the file.
- **Fail loudly, not quietly**: an empty `[allowed_codes]` makes the audit exit 1 instead of skipping the check. A skipped check looks the same as a passed one, and that is how wrong data gets through.
- **Tests with made-up data**: six fake passengers with known answers (tickets A, A, B, C, C, C give largest group 3). If the code says 3, it counts correctly; the real file is never needed, and no Kaggle row is copied (rule 7.B).
- **Exit codes**: 0 means "all good", 1 means "stop". A later script or CI can read this number without reading the text.
- **Dirty runs**: a run made before the code is committed records `dirty: true`. Its number cannot be traced to exact code, so official runs come after the commit.
- **Licence**: "academic, non-commercial use only" allows this study, but not republishing the CSV.

**Question to try.** `audit.py` counts tickets as exact strings, so `"PC 17599"` and `"PC17599"` would be two tickets. If two people in one family had their ticket typed in these two ways, what would happen to the leakage protection in the split (spec 0003)?
