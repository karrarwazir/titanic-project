# 0002. Data audit of Kaggle `train.csv` (E0)

Status: **Accepted** 2026-12-02 (decisions D1 to D5 and the spec text accepted by the researcher)

**Open before building:** the allowed codes and label meanings (AC-5) are still unverified. `/develop` must not copy them into `config.toml` until `data/DATA.md` records the Kaggle data dictionary.
Experiment: E0, folder `experiments/0000-data-audit/`
Scope feature: 2. Data audit (E0)
Claim feature: no (it produces no number for the report; its counts feed the split spec 0003)

## Summary

A short script that checks that `data/raw/titanic/train.csv` is the exact file we downloaded and has the columns and value codes we expect. It also measures how often passengers share a `Ticket`. It is a data check, not an analysis: it never computes a survival rate or a model score.

## Context

- Every later experiment (split, models, statistics) reads this one file. If the file is wrong (another version, edited by hand, a column renamed), every later number is wrong without any error.
- The split (spec 0003) is planned at ticket group level, because passengers on one ticket often shared their fate. E0 measures how many tickets are shared, so spec 0003 can decide with real counts.
- Facts about the data (columns, value codes, licence) come from the Kaggle pages, recorded in `data/DATA.md`. They are **not** taken from this spec. The values below marked "expected" come from `titanic-project-brief.md` §7 and stay unverified until `DATA.md` marks them checked.

## Requirements

### User stories

- As the researcher, I want one command that tells me whether my `train.csv` is the right file, so I can trust every later number.
- As the researcher, I want to know how many passengers share a ticket, so I can design the split without leakage.
- As a reader of the study, I want the audit to show no survival patterns, so I know the analysis plan was not shaped by looking at the outcome.

### Acceptance criteria

- **AC-1. Columns.** The script reads the file named in `config.toml` and compares its column names, **in order**, with `expected_columns` in `config.toml`. If they differ, it prints which columns are missing, extra or out of order, and exits with code 1. (Expected, to verify: `PassengerId, Survived, Pclass, Name, Sex, Age, SibSp, Parch, Ticket, Fare, Cabin, Embarked`.)
- **AC-2. Basic report.** The script prints the row count, the column names, and the number of missing values in each column. If the row count differs from `expected_rows` in `config.toml`, it exits with code 1. (Expected, to verify: 891.)
- **AC-3. Shared tickets.** The script prints: the number of distinct `Ticket` values; how many of them are held by two or more passengers; how many passengers are on such shared tickets; and the largest group size. Tickets are compared as exact raw strings (no trimming or case changes; any cleaning is decided in spec 0003).
- **AC-4. Hash.** The script computes the SHA-256 of the file's raw bytes and prints it. If it differs from `expected_sha256` in `config.toml`, it exits with code 1. The expected value is the one the researcher computed with `Get-FileHash` right after download (decision D1), not one produced by this script.
- **AC-5. Value checks.** The script checks, and prints pass or fail for each:
  - `PassengerId` has no missing values and no repeats;
  - `Survived`, `Pclass` and `Sex` have no missing values and only the codes listed in `config.toml`;
  - `Embarked` has only the codes listed in `config.toml`, with missing values allowed (their count is in the AC-2 report).
  Allowed codes come from the Kaggle data dictionary as recorded in `DATA.md` (expected, to verify: `Survived` 0, 1; `Pclass` 1, 2, 3; `Sex` male, female; `Embarked` C, Q, S). On any failure it names the column and the unexpected values and exits with code 1.
- **AC-6. No outcome analysis.** The script never prints or saves a survival rate, the number of passengers per `Survived` value, any figure grouped by `Survived`, or any model output. For `Survived` it reports only pass or fail of AC-5. The keys of `audit.json` are a fixed list written in the spec's build plan, checked by a test.
- **AC-7. Run record.** Each run writes `results/0000-data-audit/<run id>/run.json` (via `common/runlog.write_run`: status `ok` or `failed`, seed, config hash, git commit, dirty flag, versions) and `audit.json` (the counts from AC-2, AC-3 and AC-5, and the hash). It prints the run id, config hash and commit. On any failed check, `run.json` has `status: failed` with the names of the failed checks, and the exit code is 1.
- **AC-8. Train file only.** The script reads only the one file named in `config.toml`. It never opens `test.csv` or `gender_submission.csv`.
- **AC-9. Config agrees with `DATA.md`.** A fast test fails if the `expected_sha256` or the `expected_columns` (in order) in `config.toml` do not appear in `data/DATA.md`. This keeps the two copies of the facts (decision D2) from drifting apart.
- **AC-10. Raw data untouched.** The script opens the data file for reading only. A test runs it on a synthetic file and checks the file's bytes are unchanged afterwards.
- **AC-11. Clear error when the file is missing.** If the data file does not exist, the script prints the expected path and a pointer to `data/DATA.md`, and exits with code 1.
- **AC-12. Deterministic.** Two runs on the same file give identical `audit.json`. (The script uses no randomness; seed 42 is still set and logged, as for every experiment.)
- **AC-13. Check script.** `check_audit.py --run <run id>` exits 0 only if `run.json` has `status: ok`, `audit.json` exists with exactly the AC-6 keys, and its hash equals `expected_sha256`. Otherwise it exits 1.

## Options considered

1. **Hash source (D1).** Researcher's own `Get-FileHash` (chosen) vs the script's first run.
2. **Where expected facts live (D2).** `config.toml` plus an agreement test (chosen) vs parsing the `DATA.md` table.
3. **Value checks (D3).** Codes and uniqueness checked (chosen) vs only the four brief seeds.
4. **Outputs (D4).** Print plus `run.json` and `audit.json` (chosen) vs print only.
5. **Files audited (D5).** `train.csv` only (chosen) vs `train.csv` and `test.csv`.

Detail in `rationale.md`.

## Decision

Build a single audit script with checks AC-1 to AC-13, reading expected facts from `config.toml`, with the hash taken from the researcher's download step.

## Rationale

The audit must catch a wrong file before anything is built on it, record what it found, and show nothing about the outcome. Each choice above serves one of these three goals. Full reasons in `rationale.md`.

## Feature design

### Files (built in milestone 6, not now)

| File | Job |
|---|---|
| `experiments/0000-data-audit/config.toml` | `data_path`, `expected_sha256`, `expected_rows`, `expected_columns`, allowed codes per column, `seed = 42`, `out_dir` |
| `experiments/0000-data-audit/audit.py` | The audit (AC-1 to AC-8, AC-10 to AC-12). Arguments `--config` (default the folder's `config.toml`), `--data` and `--out` (to point tests at synthetic files) |
| `experiments/0000-data-audit/check_audit.py` | AC-13 |
| `tests/test_data_audit.py` | Fast tests on small synthetic CSVs created inside `tmp_path` (no CSV file is committed) |

### `config.toml` shape (values filled from `DATA.md` in milestone 6)

```toml
seed = 42
data_path = "data/raw/titanic/train.csv"
out_dir = "results/0000-data-audit"
expected_sha256 = "<from DATA.md>"
expected_rows = 891          # to verify
expected_columns = ["PassengerId", "Survived", "Pclass", "Name", "Sex", "Age",
                    "SibSp", "Parch", "Ticket", "Fare", "Cabin", "Embarked"]   # to verify

[allowed_codes]               # to verify against the data dictionary
Survived = [0, 1]
Pclass = [1, 2, 3]
Sex = ["male", "female"]
Embarked = ["C", "Q", "S"]
```

### `audit.json` keys (fixed list, AC-6)

`sha256`, `n_rows`, `columns`, `missing_per_column`, `n_tickets`, `n_shared_tickets`, `n_passengers_on_shared_tickets`, `largest_ticket_group`, `checks` (check name to `pass` or `fail`).

### Exit codes

0 all checks pass; 1 any check fails or the file is missing.

## Proposed stack

`pandas` (read the CSV, count missing values and ticket groups), `hashlib` (SHA-256), `tomllib` (via `common/runlog.load_config`), `experiments/common/runlog.py` and `seed.py`. Nothing new to install.

## Build plan

1. `config.toml` with values copied from `DATA.md` (once `DATA.md` is filled and checked).
2. `audit.py`: hash, columns, rows, missing values, value checks, ticket counts, records.
3. `check_audit.py`.
4. `tests/test_data_audit.py`: one test per AC that can run on synthetic data, including failing cases (wrong column order, wrong hash, a bad `Sex` code, a repeated `PassengerId`, a missing file).
5. Fast gates (`uv run pytest -q`, `uv run ruff check .`).
6. Researcher runs the real audit once and pastes the last two lines.

## Consequences

- Every later experiment can assume a known file with known columns and codes.
- The ticket counts become the input to spec 0003 (split).
- If Kaggle ever changes the file, the hash check fails loudly instead of results changing quietly.

## Follow-up

- Spec 0003 decides whether tickets need cleaning (for example spaces or case) before grouping.
- The column list and code mapping move into `experiments/common/data.py` when E2 needs them; then E0's config and `data.py` must agree, checked by a test.

## References

- Kaggle Titanic data page: https://www.kaggle.com/competitions/titanic/data (facts recorded in `data/DATA.md`, status "verify" until checked)
- `titanic-project-brief.md` §7 (dataset card), §11 (spec seed 0002)
- `AI-RESEARCH-WORKFLOW.md` §8 (writing a good spec)
