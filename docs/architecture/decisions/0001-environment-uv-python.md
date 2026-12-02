# 0001. Use uv with a committed lock file, Python 3.12, and the scientific Python stack

**Date**: 2026-12-02
**Status**: Accepted (2026-12-02, by the researcher)

## Context

Every number in this study must be reproducible (`AGENTS.md`, Rules). The same code can give a different answer if a library version changes. For example, a new `scikit-learn` release may change a default in `RandomForestClassifier`. So the exact version of every package must be recorded and must be the same on every machine.

Forces:

- **Hardware**: one laptop (HP ZBook Firefly 14 G8, Intel Core i5-1135G7, about 16 GB RAM, CPU only). 891 rows and three small models need no GPU and no cloud.
- **Two machines run the code**: the researcher's Windows laptop and GitHub Actions CI (`ubuntu-latest`, see `.github/workflows/`). One lock file must serve both.
- **Already in the repo** (checked 2026-12-02): `pyproject.toml` with `requires-python = ">=3.11"` and dev tools `pytest`, `ruff`; a committed `uv.lock` (8 packages, dev tools only); a `.venv` built by uv on Python 3.12. Installed on the laptop: uv 0.13.11, Python 3.12.16 (uv managed) and Python 3.14.6.
- **Beginner researcher**: one tool with few commands is better than several tools.
- **Brief §8** recommends: Python 3.11 or newer, `uv`, `pandas`, `numpy`, `scikit-learn`, `scipy`, `statsmodels`, plus `pytest` and `ruff`.

## Options considered

### Option 1: uv with a committed `uv.lock` (recommended)

uv makes the environment, installs packages and writes the exact version of each one to `uv.lock`. Running `uv sync` on any machine rebuilds the same environment. **Pros**: one tool. It is already set up in this repo and in CI. The lock file works on every platform, so the same file serves Windows and Linux. It is fast. **Cons**: a newer tool than pip, so there are fewer answers online. The researcher must remember to commit `uv.lock` after each `uv add`.

### Option 2: pip with `venv` and a `requirements.txt`

This is the classic approach: `python -m venv`, then `pip install`, then `pip freeze > requirements.txt`. **Pros**: the best-known approach, with the most tutorials. **Cons**: `pip freeze` records only the machine it ran on, so the file is not cross-platform. Updates are manual and easy to forget. It would replace a setup that already works in this repo and in CI.

### Option 3: conda (Anaconda or Miniconda)

conda installs Python and the packages from its own channels. **Pros**: common in data science, and it handles non-Python libraries. **Cons**: this stack needs no non-Python libraries. It is a large install, solving the environment is slower, and exact cross-platform locking needs an extra tool (`conda-lock`).

### Python version

- **3.12 (recommended)**: the existing `.venv` already uses it. The current statsmodels install page lists support for 3.12, and scikit-learn 1.9 needs 3.11 or newer.
- **3.14**: also installed, but it is very new. Some of the five libraries may not have released ready-built packages for it yet, and building them from source on Windows often fails.
- `requires-python` stays at `>=3.11`, so the lock file also covers 3.11. A `.python-version` file pins day-to-day work to 3.12.

## Decision

Use **uv** with a committed **`uv.lock`**, pin **Python 3.12** in `.python-version`, and add `pandas`, `numpy`, `scikit-learn`, `scipy` and `statsmodels` as runtime dependencies. The dev tools `pytest` and `ruff` stay in the `dev` group. Exact versions are whatever `uv add` resolves on 2026-12-02. They are recorded in `uv.lock`, not in this file.

## Consequences

- **Must now be true**: `pyproject.toml`, `uv.lock` and `.python-version` are committed together. Every run, test and lint goes through `uv run ...`.
- **Adding a package later** (for example `matplotlib` for figures) needs a new ADR first, then `uv add`, then a commit of `pyproject.toml` and `uv.lock` (`AGENTS.md`: no new tool without an ADR).
- **Run records**: each run's `run.json` should record the package versions, so a number can be traced to its environment.
- **Follow-up for CI** (not done in this milestone): `.github/workflows/` runs plain `uv sync`. Since `uv.lock` is committed, switch it to `uv sync --locked`. With `--locked`, CI fails if the lock file is stale instead of quietly updating it.
- **Harder**: upgrading a library is a deliberate act (`uv lock --upgrade-package <name>`), and it can change results. Any upgrade after the protocol freeze (milestone 14) must be recorded in the tracker.
- **Drive note**: the project is on drive `E:` and the uv cache is on `C:`. If uv warns that it cannot hardlink and falls back to copying, that is harmless. Setting `UV_LINK_MODE=copy` silences the warning. Record it here if it is used. Seen on 2026-12-02 during `uv sync` and `uv add`; left as is (`UV_LINK_MODE` not set).

## Outcome (2026-12-02)

The researcher ran `uv python pin 3.12` and `uv add pandas numpy scikit-learn scipy statsmodels`: 26 packages resolved, 16 installed. `uv run pytest -q`: 9 passed. `uv run ruff check .`: all checks passed. Exact versions are in `uv.lock`.

## Sources

Consulted 2026-12-02:

- uv docs, "Structure and files": `uv.lock` is a universal, cross-platform lock file and should be checked into version control. https://docs.astral.sh/uv/concepts/projects/layout/
- uv docs, "Resolution": universal resolution, portable across platforms. https://docs.astral.sh/uv/concepts/resolution/
- uv docs, "Commands": `--locked` asserts that `uv.lock` is up to date. https://docs.astral.sh/uv/reference/cli/
- statsmodels 0.15.0, "Installing": supported Python versions include 3.12. https://www.statsmodels.org/stable/install.html
- scikit-learn 1.9.1, "Installing scikit-learn": the Python version requirement. https://scikit-learn.org/stable/install.html
- Not checked: SciPy's and pandas' own Python support tables. `uv add` will fail loudly if a version cannot be installed on 3.12.
