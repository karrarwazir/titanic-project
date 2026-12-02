# experiments/

## Overview
All experiment code. Shared code is in `common/`; each experiment is an `NNNN-name/` folder, numbered in build order.

## Key files (add as they are built)
- `common/seed.py` one function that sets all seeds
- `common/runlog.py` config loading, config hash, git and version info, `run.json`
- `common/data.py` loader and the column / label mapping (import, never redefine) — not built yet
- `common/metrics.py` metrics, with edge case rules defined once — not built yet
- `common/stats.py` statistical tests, each tested on a toy case with a known answer — not built yet
- `NNNN-name/config.toml` one config per experiment
- `0000-data-audit/audit.py`, `check_audit.py` E0 audit of `train.csv` (spec 0002)

## Inside an experiment folder
| File | Job |
|---|---|
| `config.toml` | Every setting, including the seed. The only place settings live |
| `prepare.py` | Optional: `data/raw/` to `data/processed/` |
| `train.py` | Train; writes `results/<exp>/<run id>/run.json` |
| `evaluate.py` | Score a finished run; writes `metrics.csv` (one row per passenger) |
| `analyse.py` | Statistics from `metrics.csv` only; prints the verdict from a fixed template |
| `make_table.py` | Writes Markdown tables to `writing/tables/` with a header naming run id, config hash, commit and seed |
| `check_<name>.py` | Proves a finished run is valid; exit 1 on any failure |

Each script's docstring holds its exact run command. Each has a `--quick` mode on tiny data for tests.

## Conventions
- One config file per experiment; seeds set in one function.
- Outputs go only to `results/<experiment>/`. Generated tables go to `writing/tables/`.
- Each run writes `run.json` (config hash, git commit, dirty flag, seed, versions, status) and prints the config hash and commit.
- Run every script from the repo root (`git_info()` reads the repo in the current folder).
- Notebooks may explore, but results come from scripts.
- Scripts run nothing on import: work goes in `main()` under `if __name__ == "__main__":`.
- Each experiment ships a `check_*.py` script and tests.

## Import direction
Experiments import from `common/`, never from each other. A later experiment runs an earlier one's scripts as commands, never by import.

## Mapping
| E number | Label | Folder |
|---|---|---|
| E0 | Data audit | `0000-data-audit` |
| E1 | Split (made once) | `0001-split` |
| E2 | Majority baseline and logistic regression | `0002-baselines` |
| E3 | Random forest | `0003-random-forest` |
| E4 | Analysis: paired statistics and tables | `0004-analysis` |
| E5 | Optional: RQ3 split comparison | `0005-split-leakage` |
