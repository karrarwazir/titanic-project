# What's built

What exists in the repo right now, in plain words. Updated in the same commit as the work.

- Repo skeleton from the AI research workflow template: rules (`AGENTS.md`), memory files (`context/`), docs folders, data folders (empty), shared code (`experiments/common/seed.py`, `runlog.py`) with tests, a pre-commit hook and CI.
- Project overview and study rules filled in (milestone 2): research questions, data choice, field rules, learning mode. Documents only.
- Audit and scope (milestone 3): every folder's rules are complete, and `docs/scope/titanic/scope.md` holds the plan of 10 features, in build order. Documents only.
- Environment (milestone 4, ADR 0001): uv with a committed `uv.lock`, Python 3.12 pinned in `.python-version`, and `pandas`, `numpy`, `scikit-learn`, `scipy`, `statsmodels` installed. Fast gates pass.
- Data (milestone 5): Kaggle `train.csv`, `test.csv` and `gender_submission.csv` in `data/raw/titanic/` (not in git), sha256 of `train.csv` recorded in `data/DATA.md`. Licence and data dictionary still to record.
- Data audit spec (milestone 5): `docs/specs/0002-data-audit/` says what the E0 audit script must check (13 acceptance criteria).
- Data audit E0 (milestone 6): `experiments/0000-data-audit/` holds `config.toml`, `audit.py` (hash, columns, rows, value codes, shared tickets; never a survival figure) and `check_audit.py`, with 30 fast tests in `tests/test_data_audit.py` on made-up rows. Kaggle rules and data dictionary recorded in `data/DATA.md`. The real `train.csv` passes all 8 checks (hash, columns, 891 rows, unique ids, codes).
- No models yet.
