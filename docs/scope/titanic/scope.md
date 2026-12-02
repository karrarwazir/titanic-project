# Scope: Titanic survival study

Living plan. Written in milestone 3 (2026-12-02) from `titanic-project-brief.md` §9. Updated by `/scope` (replan) and `/sync` as features ship.

**Build approach: tracer bullet.** First one thin thread through every layer (data, split, model, evaluation, table), working end to end with the majority baseline. Then thicken it with real models, statistics and writing.

**Two levels of rigour** (`AI-RESEARCH-WORKFLOW.md` §7):
- Every feature: design (spec or ADR), `/develop`, `/check verify`, `/test`.
- Claim features (produce a number, table or statement in the report): also `/check review` by a different model, then `/document`.

**Status values:** `todo` · `needs a decision` (run `/architect` first) · `in progress` · `done`.

## At a glance

| # | Feature | Phase | Claim feature? | Status | Milestones (brief §12) |
|---|---|---|---|---|---|
| 1 | Environment and tooling (ADR 0001) | Foundations | no | done | 4 |
| 2 | Data audit (E0) | Foundations | no | in-progress | 5, 6 |
| 3 | Split by ticket group, made once (E1) | Foundations | yes | needs a decision | 7, 8 |
| 4 | Tracer bullet: majority baseline, end to end to one Markdown table | Slice 1 | no | needs a decision | 9 |
| 5 | Logistic regression (E2) | Slice 2 | yes | needs a decision | 10, 12 |
| 6 | Random forest (E3) | Slice 2 | yes | needs a decision | 11, 12 |
| 7 | Analysis protocol: paired tests and verdict (E4) | Slice 3 | yes | needs a decision | 13 |
| 8 | Freeze protocol (git tag), then one test opening | Slice 3 | yes | todo | 14, 15 |
| 9 | Short write-up in `writing/` | Slice 4 | yes | todo | 16 |
| 10 | Optional: RQ3 split leakage study (E5) | Deferred | yes | todo | not planned |

Counts: 10 features · 1 done · 1 in progress · 4 need a decision · 4 todo.

## 1. Environment and tooling (ADR 0001)

Pin Python 3.11+, `pandas`, `numpy`, `scikit-learn`, `scipy`, `statsmodels` with `uv`, recorded in an ADR before anything is installed.

Done when: ADR 0001 is accepted, the researcher has run `uv add`, and `uv run pytest -q` and `uv run ruff check .` pass.

- [x] Design it: ADR 0001 in `docs/architecture/decisions/`
- [x] Build it: researcher runs the printed `uv add` command
- [x] Verify it: fast gates pass
- [x] Test it: existing tests still pass

## 2. Data audit (E0)

Download Kaggle `train.csv` by hand, record source, licence and sha256 in `data/DATA.md`, and check its rows, columns and missing values. No survival rates, no model scores.

Done when: the audit script prints the rows, columns, missing values, shared `Ticket` count and hash, and fails (exit 1) if the columns differ from `DATA.md`.

- [x] Design it: spec 0002 accepted 2026-12-02 (`docs/specs/0002-data-audit/`)
- [ ] Build it: `/develop 0002` in `experiments/0000-data-audit/`
- [ ] Verify it: `/check verify 0002` (real data run printed for the researcher)
- [ ] Test it: `/test`

## 3. Split by ticket group, made once (E1)

Hold back about 20% of passengers as the test set, grouped by `Ticket` and stratified by `Survived`. Give the development set five grouped folds. Save once to `data/splits/split.csv`.

Done when: no `Ticket` is in both sets (checked by a test), the split file exists with its hash recorded, and a rebuild with seed 42 gives an identical file.

- [ ] Design it: spec 0003 (`/architect`; confirm the unit of independence first)
- [ ] Build it: `/develop 0003` in `experiments/0001-split/`
- [ ] Verify it: `/check verify 0003`
- [ ] Test it: `/test` (synthetic file with one shared ticket must fail)
- [ ] Review it: `/check review` (different model)
- [ ] Document it: `/document`

## 4. Tracer bullet: majority baseline end to end

Load `train.csv`, apply the frozen split, predict the majority class, score it on the **development folds only**, write `metrics.csv` and `run.json`, then make one generated Markdown table in `writing/tables/`. Proves every pipe before any real model.

Done when: one command produces `run.json` (status, seed, config hash, commit, split hash), a per passenger `metrics.csv`, and a table whose header names the run id, config hash, commit and seed. The baseline accuracy equals the share of non survivors in each fold (a check with a known answer).

Decision owed: brief §12 has no `/architect` step for this feature, but `/develop` needs an accepted spec. Recommended: a short spec before milestone 9 (which spec number and folder, likely `experiments/0002-baselines/`, to be agreed then).

- [ ] Design it: short spec (decision owed, see above)
- [ ] Build it: `/develop`; first versions of `common/data.py` and `common/metrics.py`
- [ ] Verify it: `/check verify`
- [ ] Test it: `/test`

## 5. Logistic regression (E2)

Add logistic regression to the same pipeline. Missing values are filled and numbers scaled inside a scikit-learn `Pipeline`, learned from training folds only.

Done when: validation runs on the development folds finish and pass their check, and a test proves that test set rows never reach `fit`.

- [ ] Design it: spec 0004 (`/architect`)
- [ ] Build it: `/develop 0004` in `experiments/0002-baselines/`
- [ ] Verify it: `/check verify 0004`
- [ ] Test it: `/test`
- [ ] Review it: `/check review` (milestone 12, together with feature 6)
- [ ] Document it: `/document`

## 6. Random forest (E3)

Same features, splits, seed and `common/` code as feature 5. Any tuning uses the development folds only.

Done when: validation runs finish and pass their check, with the same per passenger `metrics.csv` format as feature 5.

- [ ] Design it: spec 0005 (`/architect`)
- [ ] Build it: `/develop 0005` in `experiments/0003-random-forest/`
- [ ] Verify it: `/check verify 0005`
- [ ] Test it: `/test`
- [ ] Review it: `/check review` (milestone 12)
- [ ] Document it: `/document`

## 7. Analysis protocol: paired tests and verdict (E4)

Fix in advance the primary metric, the comparisons (H1, H2), McNemar's exact test, Holm correction, the decision rule and the verdict sentence. Includes the test set gate (exit code 2 unless the conditions hold).

Done when: spec 0006 is accepted, `common/stats.py` passes toy cases with known answers, and every refused gate condition has its own test.

- [ ] Design it: spec 0006 (`/architect`; seeds in brief §11)
- [ ] Build it: `/develop 0006` in `experiments/0004-analysis/`
- [ ] Verify it: `/check verify 0006`
- [ ] Test it: `/test`
- [ ] Review it: `/check review`
- [ ] Document it: `/document`

## 8. Freeze protocol, then one test opening

Tag the protocol in git (preregistration). Then the researcher scores the held out test set **once** and records the opening in the tracker.

Done when: the tag exists, exactly one test opening is logged in `context/progress-tracker.md`, and the verdict lines are printed by `analyse.py`.

- [ ] Freeze: researcher runs the printed `git tag` command
- [ ] Open: researcher runs the printed test command and pastes the last two lines
- [ ] Record: tracker "Test set openings" updated

## 9. Short write-up

About two pages of Markdown in `writing/`, using only generated tables. Each claim maps to RQ1 or RQ2.

Done when: every number traces to a generated table, every claim names its RQ, and citations are verified or marked `[CITE?]`.

- [ ] Draft it: milestone 16
- [ ] Review it: `/check review`
- [ ] Document it: `/document`

## 10. Optional: RQ3 split leakage study (E5)

Compare accuracy measured with a per passenger split versus the ticket group split. Deferred; can be dropped without affecting RQ1 or RQ2.

Done when: decided later. Needs its own spec before any work.

- [ ] Decide whether to do it (after feature 9)
