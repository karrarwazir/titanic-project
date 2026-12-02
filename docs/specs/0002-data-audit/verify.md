# 0002. Data audit (E0): verification

Fast checks use small synthetic CSVs made inside the test (`tmp_path`); the AI may run them. Slow checks touch the real Kaggle file; the researcher runs them and pastes the last two lines.

| AC | Proof | Speed | Command / test |
|----|-------|-------|----------------|
| AC-1 | Valid file passes; file with columns swapped, one missing and one extra each exit 1 and name the problem | fast | `uv run pytest tests/test_data_audit.py -k columns` |
| AC-2 | Report shows rows, columns, missing per column on a synthetic file with known gaps; wrong row count exits 1 | fast | `uv run pytest tests/test_data_audit.py -k report` |
| AC-3 | Synthetic file with tickets `A, A, B, C, C, C` gives 3 tickets, 2 shared, 5 passengers on shared tickets, largest group 3 | fast | `uv run pytest tests/test_data_audit.py -k tickets` |
| AC-4 | Hash of a synthetic file equals `hashlib.sha256` of its bytes; wrong expected hash exits 1 | fast | `uv run pytest tests/test_data_audit.py -k hash` |
| AC-4 | Real file hash equals the one in `DATA.md` | slow (human) | `uv run python experiments/0000-data-audit/audit.py` |
| AC-5 | Repeated `PassengerId`, `Sex = "Male"`, `Survived = 2`, missing `Pclass` each exit 1 naming the column; missing `Embarked` passes | fast | `uv run pytest tests/test_data_audit.py -k values` |
| AC-6 | `audit.json` keys equal the fixed list; printed output has no line per `Survived` value | fast | `uv run pytest tests/test_data_audit.py -k no_outcome` |
| AC-6 | Code read: no `groupby("Survived")`, `value_counts` or mean on `Survived` | review | `/check verify` reads `audit.py` |
| AC-7 | `run.json` and `audit.json` written; failed run has `status: failed`, failed check names and exit 1 | fast | `uv run pytest tests/test_data_audit.py -k record` |
| AC-8 | Script runs on a folder holding only the synthetic train file; config names one path | fast | `uv run pytest tests/test_data_audit.py -k train_only` |
| AC-9 | Hash and column list in `config.toml` appear in `data/DATA.md` | fast | `uv run pytest tests/test_data_audit.py -k data_md` |
| AC-10 | File bytes identical before and after a run | fast | `uv run pytest tests/test_data_audit.py -k untouched` |
| AC-11 | Missing file exits 1 and the message names the path and `DATA.md` | fast | `uv run pytest tests/test_data_audit.py -k missing_file` |
| AC-12 | Two runs on one synthetic file give identical `audit.json` | fast | `uv run pytest tests/test_data_audit.py -k deterministic` |
| AC-13 | `check_audit.py` exits 0 on a good run, 1 on a failed run or a changed hash | fast | `uv run pytest tests/test_data_audit.py -k check_script` |
| AC-13 | Check the real run | slow (human) | `uv run python experiments/0000-data-audit/check_audit.py --run <run id>` |

Note: AC-9 can only pass once `DATA.md` holds the real hash and columns (pasted by the researcher in milestone 5).
