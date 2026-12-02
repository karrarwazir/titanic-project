# Progress tracker

Updated in the same commit as the work. Dated lines. Record run ids, and record what did **not** happen (for example "test set not opened, no test number exists").

## Done
- 2026-12-02 Milestone 1: repo skeleton created from the AI research workflow template. Method file renamed to `AI-RESEARCH-WORKFLOW.md` to match the brief. No data downloaded. No experiments. No dependencies beyond pytest and ruff.
- 2026-12-02 Researcher's own rules added to `AGENTS.md`: one milestone per chat, key points in a box, explain the ML behind every step.
- 2026-12-02 Milestone 2: interview done. `context/project-overview.md` filled (RQ1, RQ2, optional RQ3; Kaggle `train.csv` only; ticket group split planned; no deadline; no supervisor; Markdown, author-year, British English). `AGENTS.md` blanks, field rules and learning mode rules filled. No data, no code, no runs.

- 2026-12-02 Milestone 1 and 2 work committed (`cb655b3`).
- 2026-12-02 Milestone 3: `/audit` and `/scope`. Audit filled gaps only: E1 to E5 rows in `experiments/AGENTS.md`, format and spelling blanks in `writing/AGENTS.md`. Scope written to `docs/scope/titanic/scope.md` (10 features). Tracer bullet (feature 4) marked `needs a decision`: it has no spec step in brief §12. No data, no code, no runs.
- 2026-12-02 Milestone 4: ADR 0001 accepted (uv, committed `uv.lock`, Python 3.12). Researcher ran `uv python pin 3.12` and `uv add pandas numpy scikit-learn scipy statsmodels` (16 packages installed). Fast gates: `pytest -q` 9 passed, `ruff check .` passed. Pre-commit hook enabled (`core.hooksPath .githooks`). CI still uses plain `uv sync` (switch to `--locked` noted in ADR 0001). No data, no runs.

- 2026-12-02 Milestone 5: spec 0002 (data audit, E0) written and accepted (`docs/specs/0002-data-audit/`; decisions D1 to D5 and spec text). Researcher downloaded the three Kaggle files on 2026-12-02; AI moved them unchanged from `data/` to `data/raw/titanic/` (git ignores them) and recorded the sha256 of `train.csv` (`Get-FileHash`), file sizes and header in `data/DATA.md`. Not done: licence, citation and data dictionary rows of `DATA.md` (automatic read of the Kaggle pages returned only the page title). No code, no runs, no survival figures looked at.

## In progress
- Nothing.

## Next
- Milestone 6: `/develop` spec 0002 (brief §12, row 6). New chat. First step: the researcher pastes the Kaggle rules text and data dictionary so `DATA.md` and the allowed codes in `config.toml` can be checked.

## Test set openings
None. Data downloaded 2026-12-02; no split and no model exist, so no test number exists.
