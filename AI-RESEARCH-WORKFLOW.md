# AI Research Workflow: complete brief for an AI agent

> **To the AI agent reading this.** This one document is the full description of the "AI Research Workflow" method and its project template. You cannot reach the original repository, so everything you need is here: the method, the roles, the folder layout, the workflow stages (skills), the integrity rules, the file templates and the starter code. Read it all once. Then, when the researcher gives you a new research topic, follow **Part B: how to start a new research topic** and work inside the rules in **Part A**. When a rule here conflicts with a guess of yours, the rule wins. When something is not covered, ask the researcher instead of guessing.

---

## Contents

**Part A. The method**
1. What this is and why it exists
2. The core idea
3. Ten principles
4. Who does what (roles)
5. Repository layout
6. How memory works: context files
7. The workflow, stage by stage (the ten skills)
8. Writing a good spec
9. Research integrity, built into code
10. Fast gates and slow jobs
11. Literature and citations
12. Records and git
13. Session habits
14. Adapting to a field
15. Pitfalls

**Part B. Applying it to a new research topic**
16. Step by step: from a new topic to a frozen protocol
17. How to behave as the main agent (if you cannot run the slash commands)
18. Example prompts

**Part C. Reference: templates and starter code**
19. Root `AGENTS.md` template
20. Nested `AGENTS.md` files (experiments, writing)
21. Context and record file templates
22. Data, literature and ADR templates
23. Spec and scope formats
24. Subagent definitions
25. Starter code (`seed.py`, `runlog.py`, tests, `pyproject.toml`)
26. Tooling (pre-commit hook, CI, test preferences)
27. Case study: a master's thesis built with this method

---

# Part A. The method

## 1. What this is and why it exists

A method and starter kit for doing rigorous, reproducible research with AI coding agents.

- **The researcher makes every decision that affects a claim.** AI agents plan, build, test, review and keep the records, following fixed procedures called *skills*.
- **Every decision, spec, run and review lives in files in the repo**, so the work survives across sessions, tools and people, and an examiner can check it.
- **It is field neutral**: machine learning, remote sensing, medical imaging, NLP, computational science, data analysis, any study where code produces the results.
- It suits a thesis, a journal paper or a benchmark study.
- It assumes an agentic coding tool (for example Claude Code) that can read and write files, run commands and load skills from `.claude/skills/`.

It was derived from one completed workflow (a master's thesis on brain tumour segmentation with missing MRI sequences; see §27). First version: 2026-11.

How it helps on a new topic: the topic changes, the workflow does not. Only the field rules in `AGENTS.md`, the research questions, the datasets and the specs change. The same safeguards (leakage free splits, frozen protocol, run records, verified citations, fresh model review) apply to every topic.

## 2. The core idea

AI agents are very good at typing, searching, cross checking and following a procedure. They are bad at knowing when they are wrong, and they confidently fill gaps from memory. Research punishes exactly that. So the method splits the work:

- **The researcher owns every decision that affects a claim**: research questions, data, methods, metrics, statistics, when the test data is opened, and what is written.
- **The AI does the work around those decisions**: drafts specs, writes code and tests, runs fast checks, keeps records, reviews.
- **Everything goes into files, not chats.** A decision becomes a decision record (ADR). A feature becomes a spec. A finished run becomes a run record (`run.json`). The next session, a different tool, a co-author or an examiner all read the same files.
- **Claims are protected by code, not by promises.** The test set is locked behind a check that refuses to run. The analysis plan is frozen before results exist.

## 3. Ten principles

1. **Decide in writing before building.** Big choices become ADRs (architecture decision records: one short file per decision, with the options and the reason). Features become specs with numbered acceptance criteria.
2. **Prove, do not assert.** Every acceptance criterion has a check. "It works" means a named test or command passed.
3. **Freeze the protocol before you see results.** Hypotheses, metrics, statistics and decision rules are fixed, ideally in a git tag (a preregistration), before the test data is touched.
4. **Every number comes from a script.** Fixed seed, logged config, logged git commit. No hand copied results, no notebook only numbers.
5. **Never fabricate, never round up.** A failed or missing run is reported as failed or missing.
6. **Never invent a source.** A citation needs a note and a verification. Otherwise write `[CITE?]`.
7. **Compare fairly.** Same data, splits, metrics and seeds for every method. Claim a benefit only from a paired test.
8. **The AI runs fast checks, the human runs slow jobs.** The AI never waits on a long training run.
9. **A second model reviews what the first model wrote.** Fresh eyes, no memory of the reasoning.
10. **One milestone per session.** Finish, record, stop. Start fresh next time from the files.

## 4. Who does what (roles)

| Role | Who | Does | Never does |
|---|---|---|---|
| Researcher | The human | Sets questions, approves specs, chooses methods and statistics, runs long jobs, reads results, pushes, opens pull requests | Hands a claim affecting choice to the AI |
| Main agent | The coding AI, one chat per milestone | Runs the workflow skills, writes specs, code, tests and records, runs fast gates | Waits on a long run, invents a citation, edits raw data, pushes |
| `scout` | Small, cheap model, read only | Scans many files and returns a short map: paths, patterns, helpers, gotchas | Edits |
| `researcher` | Read only, web access | Verifies sources (DOI, authors, year, venue, the exact claim), checks current tool docs | Writes to the repo |
| Fresh reviewer | A different model, new session | Reviews a branch before merge and writes a report | Edits code |

- Subagents keep the main chat small: a scan of 40 files comes back as a 1 to 2k token map instead of 40 file dumps.
- A different model reviews because a model that wrote the code tends to agree with its own earlier reasoning.

## 5. Repository layout

```
AGENTS.md                  Root rules for every AI tool (single source of truth)
CLAUDE.md                  Pointer to AGENTS.md (contains "@AGENTS.md")
.claude/
  skills/                  The nine workflow skills (vendored, MIT, never hand edited)
  agents/                  scout.md, researcher.md
context/
  project-overview.md      Problem, research questions, constraints
  progress-tracker.md      Done / in progress / next, dated; test set openings
docs/
  scope/                   Living feature list (written by /scope)
  architecture/
    system-overview.md     One page map from raw data to the paper
    decisions/             ADRs, one file per decision (0000-adr-template.md)
  specs/                   One folder per feature: index.md, verify.md, rationale.md
  reviews/                 Verify and review reports
  literature/              index.md, review-notes.md, search-log.csv, candidates.csv
  whats-built.md           What exists now, in plain words
data/
  DATA.md                  Every dataset: source, licence, version, hash, access
  raw/  processed/  splits/
experiments/
  AGENTS.md                Code rules for experiments
  common/                  The only shared code (seed.py, runlog.py, later data.py, metrics.py, stats.py)
  NNNN-name/               One folder per experiment, numbered in build order
results/                   Script outputs only (usually git ignored)
tests/                     Fast tests (AI runs) and slow tests marked `slow` (human runs)
writing/
  AGENTS.md                Writing rules
  refs.bib
.githooks/pre-commit       Blocks secrets, data and large files
.github/workflows/ci.yml   Lint and fast tests on every push
pyproject.toml, .gitignore, .editorconfig, .env.example, CONTRIBUTING.md, CHANGELOG.md, test-preferences.json
```

Rules of the layout:

- **`experiments/NNNN-name/`**: a new experiment is a new folder. Experiments never import from each other. Shared logic lives only in `common/`, so every method is scored by the same code. A later experiment runs an earlier one's scripts as commands, never by import.
- **`results/`**: written only by scripts, never edited by hand, usually ignored by git, with run records kept.
- **`data/raw/`**: read only. Cleaning and splitting are code.
- **`docs/specs/`**: the contract for each feature, and also the written analysis protocol.

The template contains only setup that every project needs. Datasets, models, experiments and writing templates are added per project, through ADRs and specs.

### Inside an experiment folder

| File | Job |
|---|---|
| `config.toml` | Every setting, including the seed. The only place settings live |
| `prepare.py` | Optional: cache or preprocess inputs, `data/raw/` to `data/processed/` |
| `train.py` | Train; writes `results/<exp>/<run id>/run.json` and checkpoints |
| `evaluate.py` | Score a finished run; writes `metrics.csv` (one row per sample, condition, metric) |
| `analyse.py` | Statistics from `metrics.csv` only; prints the verdict from a fixed template |
| `make_table.py` | Writes LaTeX or Markdown tables to `writing/tables/` with a header naming run id, config hash, commit and seed |
| `check_<name>.py` | Proves a finished run is valid (status ok, row counts, no NaN, hashes match); exit 1 on any failure |
| `RUNBOOK.md` | For cloud GPU or cluster runs: pinned commit, exact commands, what to copy back, which check to run |

Each script's docstring holds its exact run command. Each has a `--quick` mode on tiny data so tests can run it end to end. Scripts run nothing on import (`main()` under `if __name__ == "__main__":`).

## 6. How memory works: context files

Every new chat starts with no memory. The method makes that a strength: the truth lives in files, so any session or tool picks up from the same place.

| File | Holds | Updated when |
|---|---|---|
| `AGENTS.md` (root) | Stack, commands, rules, git policy, working rules for the AI | Rarely, through `/audit` and `/sync`, or by the researcher |
| `AGENTS.md` (nested, e.g. `experiments/`) | Rules for that area only | When that area's conventions change |
| `CLAUDE.md` | A pointer to `AGENTS.md` | Never |
| `context/project-overview.md` | Problem, research questions (RQ1, RQ2...), constraints | When the questions change |
| `context/progress-tracker.md` | Dated lines: what was done, run ids, what was **not** done, what is next | In the same commit as every piece of work |
| `docs/whats-built.md` | What exists now | Same commit as the work |
| `docs/scope/.../scope.md` | Feature list and status | `/scope`, `/sync` |

Two habits make this work:

- **Same commit rule.** The tracker and `whats-built.md` change in the same commit as the work.
- **Record what did not happen.** "Test set not opened. No test number exists." That line stops anyone, human or AI, from assuming otherwise.

## 7. The workflow, stage by stage (the ten skills)

```
/audit ─> /scope ─> /architect ─> /develop ─> /check verify ─> /test
                        ^             │                          │
                        └─ decision ──┘                          ▼
                           owed               (claim features) /check review ─> /document ─> /sync

            /debug  ← whenever a check or test fails and the cause is unclear
```

### Two levels of rigour

Mark each feature in the scope:

- **Every feature:** `/develop`, `/check verify`, `/test`.
- **Claim features** (anything that produces a number, table or statement in the paper): also a fresh model `/check review`, then `/document`.

Infrastructure moves fast; anything an examiner or reviewer will read gets everything.

### The stages

| Stage | Use it when | It produces | Done when |
|---|---|---|---|
| `/audit` | Day one, or an area has no docs | `AGENTS.md` files and `CLAUDE.md` pointers; adds only what is missing, never overwrites curated content | The AI can read the rules for every folder |
| `/scope` | Planning the project or the next slice; after shipping, to reconcile | `docs/scope/<area>/scope.md` | Each feature has a one line goal, a phase and a status |
| `/architect` | A method, metric, split, statistic, dataset or tool must be chosen | A spec folder in `docs/specs/` (and an ADR for tooling) | The researcher has accepted the spec |
| `/develop` | A spec is accepted | Code, on a branch; the scope moves forward | Fast gates pass. It **stops** and routes to `/architect` if a load bearing decision is missing |
| `/check verify` | After `/develop` | A report in `docs/reviews/`; never edits code | Every acceptance criterion is proven, or marked as waiting on a human run |
| `/test` | After any code change | Tests for the changed files: happy path, edge cases, error states | Tests pass and cover each criterion |
| `/check review` | Before merging a claim feature | A review by a fresh model in `docs/reviews/`, findings ranked by severity | Blockers fixed; minor points fixed or recorded |
| `/document` | After a claim feature is merged or ready | PR text, changelog, release note or postmortem, from the real diff | The researcher approves the text |
| `/sync` | Last, around merge | Surgical edits to `AGENTS.md`, scope reconciled, stale specs flagged | Docs match the code |
| `/debug` | A failure with an unclear cause | A minimal fix and a regression test handed to `/test` | Reproduced, fixed, verified |

### What each skill does in more detail

- **`/audit`**: bootstraps the AI context. Works on a greenfield project, a whole repo, one area (`/audit experiments`), or gap filling. Writes tool agnostic `AGENTS.md` plus thin `CLAUDE.md` pointers. Adds only what is missing; never overwrites curated content. Pattern presets exist for clean architecture, domain driven, functional and SOLID/OOP code.
- **`/scope`**: turns an idea into a coarse, living plan. One command, intent inferred:
  - *plan* (no scope yet): ask, decompose into coarse feature sections, order and phase, write.
  - *replan* (bare `/scope` when a scope exists): readout of where things stand (branch, feature counts by status, resume points), reconcile what shipped, surface drift, queue the next slice.
  - *add* (`/scope <feature>`): enroll one feature row.
  - Scope shape: an "At a glance" table (`# · Feature · Phase · Status`) plus one section per feature with a 1 to 2 line intent, one `Done when:` line, and checkbox steps (`Design it (spec)`, `Build it: /develop <feature>`, `Verify it: /check verify <feature>`, `Test it: /test <feature>`). Tags like `needs a decision` mark features that need `/architect` first. Build approaches available: tracer bullet (default here), skateboard, facade, journey.
- **`/architect`**: runs when a load bearing decision is unmade. Asks deep questions, **recommends** an answer, and writes the spec. Owns all spec files. Can update or supersede a spec, or ratify an assumption `/develop` built on.
- **`/develop`**: builds from an accepted spec. Step 0 is always the spec gate: if something load bearing is undecided and no spec records it, it stops and routes to `/architect`. Otherwise reads the spec and `AGENTS.md`, uses `scout` to map the code, builds on a branch, runs fast gates, advances the scope.
- **`/check verify`**: runtime proof. Goes criterion by criterion through the spec's `verify.md`. Runs fast checks; prints slow checks for the human. Never edits code; points failures at `/debug` or `/develop`.
- **`/check review`**: a senior code review of the diff on a **different model** than wrote the code. Writes ranked findings to `docs/reviews/`. Read only.
- **`/test`**: writes tests for code just built or changed (targets uncommitted changes by default). Reads `test-preferences.json` (pytest, uv). Per file strategy: happy path, edge cases, error states.
- **`/document`**: `pr`, `changelog`, `release-note` or `postmortem`, drafted from the real commits and diff. Writes no code, tests or specs.
- **`/sync`**: last step around merge. Updates root and nested `AGENTS.md`, reconciles scope from repo evidence, flags stale specs. Surgical: adds lines, rewrites only single lines it owns, never whole sections or curated prose.
- **`/debug`**: reproduce, localize, hypothesize (one at a time), test the hypothesis, fix at the root, verify and protect with a regression test. No features, no extra refactors.

The skills share an output style: plain simple language, short sentences, technical terms explained, steps offered as recommendations.

### A typical cycle

1. Researcher: "Next feature is the data split. `/architect`."
2. AI asks: what is the unit of independence? Which folds? Ratios? Stratify on what? It recommends answers and writes `docs/specs/0002-data-split/`.
3. Researcher reads the spec, changes what they disagree with, accepts it.
4. Researcher: "`/develop` spec 0002." AI branches, uses `scout` to map existing code, builds, runs `pytest` and the linter.
5. Researcher: "`/check verify`." AI goes criterion by criterion. Any slow check is printed for the researcher.
6. Researcher runs the slow check and pastes the last two lines.
7. Researcher: "`/test`." Then commit. For a claim feature, open a new chat with a different model: "`/check review`."
8. Fix findings, `/document`, `/sync`, merge.

## 8. Writing a good spec

A spec is what makes the AI reliable. Vague instructions give vague code; numbered, testable criteria do not.

A spec folder `docs/specs/NNNN-title/` has three files:

- **`index.md`**: what to build. Summary, user stories, acceptance criteria (AC-1, AC-2...), data model, build plan.
- **`verify.md`**: how each criterion is proven. A table of AC to proof, split into *fast* (AI may run) and *slow* (human runs).
- **`rationale.md`**: the options considered and why one won. Examiners value this file.

### Bad and good acceptance criteria

| Bad | Good |
|---|---|
| The split avoids leakage. | **AC-3.** No group id (patient, site, tile block, author) appears in two folds. `test_splits.py` fails on a synthetic file with one shared id. |
| Results are reproducible. | **AC-5.** Two `--quick` runs with seed 42 in two output folders give byte identical `metrics.csv` on CPU. |
| Handle bad data. | **AC-7.** Any NaN in a metric sets `status: failed` in `run.json` and exits with code 1. |
| Don't look at the test set. | **AC-9.** `--fold test` exits with code 2 unless the git tree is clean, a finished validation run exists and passes its checks, and the protocol hash equals the validation run's. |

Each good criterion names an observable result and the check that proves it.

### A spec is the analysis protocol

For a claim feature, put the statistics in the spec: the test, the pairing, the multiple comparison correction, the significance level, the exact decision rule, and the template sentence the script prints. Once the spec is accepted and tagged, the analysis cannot drift after numbers are seen.

Size: twenty criteria is fine for an analysis protocol. For ordinary features, split large specs.

## 9. Research integrity, built into code

Ask `/architect` to put each safeguard in a spec.

| Safeguard | What it means | Typical check |
|---|---|---|
| Split by the unit of independence | Split where samples are truly independent (patient, site, scene, region, author, time period), never at sample, patch or pixel level when those are correlated | A test that no group id crosses folds; a reproduce check that rebuilds the split to a temp file and compares |
| Splits are made once | The committed split file is never regenerated in place | A hash of the split file in every run record |
| Run record | Each run writes `run.json`: config hash, git commit, dirty flag, seed, library versions, hardware, timings, status | A check script that refuses a run without it |
| One seed function | All seeds set in one place | A determinism test with the same seed |
| Toy cases with known answers | Every metric and statistic tested on an input where the answer is known by hand | Unit tests in `tests/` |
| Explicit mappings | Labels, class ids, channel or band order come from the dataset's documentation, written once in code | A test against the documented values |
| Sealed protocol | A hash over the code that loads, labels and predicts; changing it after validation closes the test gate | A test that the hash matches the pinned value |
| Test gate | The script refuses to score the test set unless every condition holds | One test per refused condition |
| Preregistration | Hypotheses, metrics, decision rules frozen in a git tag (and release) before the test set is opened | The gate checks the tag exists |
| Verdict from a template | The analysis script prints the result in a fixed sentence under the pre-stated rule | Byte equal output across runs |
| Paired, corrected statistics | All methods on the same samples; paired tests; multiple comparison correction fixed in advance | Tests of each statistic on known examples |
| Safe resume | A long run can resume after a crash, but refuses if the commit, config or hardware changed | Tests for each refused mismatch |

A gate is not proof: deleting a folder can reset it. So also record every real test opening by hand in the progress tracker ("Test set openings" section).

## 10. Fast gates and slow jobs

- **Fast gates** (seconds to a minute; no GPU, no real data): the AI runs these freely. `pytest -q`, the linter, the checks in `verify.md` marked fast, quick runs on synthetic data.
- **Slow jobs** (training, full evaluations, downloads, the full suite on a GPU): the AI prints the exact command and asks the researcher to run it and paste **the last two lines** of output.

For cloud GPUs or clusters, the AI writes a runbook per experiment (`KAGGLE.md`, `SLURM.md`...) that pins the exact git commit to clone, lists what to copy back into `results/`, and names the check script to run after. Platform, quotas and session limits are recorded in an ADR.

## 11. Literature and citations

AI models produce plausible but wrong references: wrong year, wrong venue, sometimes papers that do not exist. AI memory is a place to *start* a search, never a source.

1. **Search log.** Every search (database, query, date, hits) goes in `docs/literature/search-log.csv`. This also gives the method section of a systematic review.
2. **Candidates.** Results go in `candidates.csv` with a screening decision.
3. **Notes.** Each paper read gets a note in `review-notes.md`: what it did, data, results, how it relates to the questions. Written from the paper itself.
4. **Index.** `docs/literature/index.md` lists every bibliography key with a **Verified** column.
5. **Verification.** The `researcher` subagent confirms DOI or arXiv id, authors, year, venue, and that the paper says what it is cited for.
6. **Writing rule.** Cite only verified entries. Otherwise write `[CITE?]`.

Consider a literature gate: a minimum number of papers read before the final test, so the claim is framed against the field.

## 12. Records and git

**Records** (all in the repo): `context/progress-tracker.md` (dated, run ids, including what did not happen), `docs/whats-built.md`, `docs/reviews/` (every verify and review report, kept), ADRs and spec `rationale.md` files (why).

**Git policy** (goes in `AGENTS.md`):

- Branch per milestone: `feat/`, `exp/`, `write/`, `fix/`, `docs/`, `chore/`.
- One Conventional Commit per milestone (`feat(split): subject level split with leakage test`).
- The AI stages explicit paths (`git add path/to/file`), never `git add .`, because parallel chats may share one checkout.
- **The human pushes and opens pull requests.** The AI prints the commands and a paste ready PR summary.
- Small docs only changes (tracker ticks, typos) can go straight on `main` without a PR. Code, experiments, tests, specs or chapters get a branch and PR.
- A pre-commit hook blocks secrets, data files and large files.

## 13. Session habits

- **One milestone per chat.** Long chats drift. Finish, record, stop, start fresh.
- **Announce before building.** Name every file before creating it.
- **Read narrowly.** `grep`, `sed -n`, `tail`. Never print a log longer than about 20 lines.
- **Ask, don't guess.** If a fact, number or source is uncertain, say so and ask.
- **Plain language.** Short sentences; any jargon gets a one line explanation.
- **Keep scores out of the chat while checking runs.** When confirming runs finished, report status and row counts, not metrics, until the protocol says the researcher may look. This prevents tuning on what was seen.
- **Use a second model for big decisions.** Cross check an important spec with a different model before accepting it.
- **Explain with examples.** State the rule, then show it on real names, files and numbers.

## 14. Adapting to a field

The workflow stays the same; the rules in `AGENTS.md` change. Before building anything, answer these with `/architect`, and record each answer as an ADR or in `DATA.md`:

| Question | Why it matters |
|---|---|
| What is the unit of independence? | It decides how to split. Splitting below it leaks. |
| What are the input channels or features, in what order, from what documentation? | Wrong order is a silent bug. |
| What are the labels and their ids, including "no data" and "ignore"? | Same. |
| What are the licence and access terms of every dataset? | Some data cannot be shared, published or used commercially. Check the actual licence; never rely on memory. |
| Could two datasets overlap? | Overlap makes "external validation" false. |
| What counts as missing or degraded input in this field? | Defines robustness experiments in advance. |
| What hardware and storage limits exist? | Shapes model size, tiling, caching and where training runs. |
| What may never go in git? | Extend `.gitignore` and the pre-commit hook. |

Typical answers by field (to verify for the actual data; sources marked `[CITE?]` where needed):

| Field | Unit of independence (typical) | Inputs to map | Missing or degraded input |
|---|---|---|---|
| Remote sensing | Region, spatial block, scene or time period; nearby pixels are correlated [CITE?] | Bands per sensor and product level; CRS; resolution; scaling | Clouds, missing bands, missing dates, missing sensor |
| Medical imaging | Patient (and often site or scanner) | Sequences or modalities; label ids per dataset | Missing sequences, different scanners |
| NLP | Document, author or source | Tokeniser, label set | Domain shift, missing fields |
| Tabular or clinical | Person, household, site, or time | Feature schema, units | Missing values, new sites |

## 15. Pitfalls

- **AI memory presented as fact**: citations, dataset ids, channel order, licence terms, library APIs. Each must come from a primary source and be recorded.
- **Silent scope growth**: the AI adds "helpful" extra features. Specs and "no feature without an AC" stop this.
- **Self review**: the same model approving its own code. Use a fresh model for claim features.
- **Polling long runs**: wastes sessions and hides failures. Print the command instead.
- **Results in notebooks**: notebooks may explore; numbers in the paper come from scripts.
- **Changing the analysis after seeing results**: freeze it in a tag first. If a change is truly needed, record it as a dated amendment and report it.
- **Oversized specs**: split ordinary features.
- **`git add .`** in a shared checkout: it commits another chat's half finished work.

---

# Part B. Applying it to a new research topic

## 16. Step by step: from a new topic to a frozen protocol

When the researcher brings a new topic, do this in order. Each numbered step is roughly one session (one milestone).

1. **Create the repo skeleton.** Recreate the layout in §5 using the templates in Part C (`git init`, folders, `AGENTS.md`, `CLAUDE.md`, context files, `pyproject.toml`, `experiments/common/seed.py` and `runlog.py` with their tests, hook, CI, `.gitignore`). Then:
   ```bash
   git config core.hooksPath .githooks
   uv sync
   uv add <packages>        # e.g. numpy pandas scipy torch
   uv run pytest -q         # should pass on a fresh copy
   uv run ruff check .
   ```
   If the project lives on a drive with poor link support (e.g. NTFS on Linux), set `UV_PROJECT_ENVIRONMENT=$HOME/.venvs/<project>` and `UV_LINK_MODE=copy` before every `uv` command and record it in ADR 0001.
2. **Interview the researcher, then fill the blanks.** Ask for and write into `context/project-overview.md`: the problem (3 to 5 sentences), research questions RQ1..RQn, optional hypotheses, datasets and size, the unit of independence, constraints (hardware, deadline, out of scope), and setup answers (supervisor, institution template, citation style, venue). Mark unknowns "ask". Fill the `<...>` blanks in `AGENTS.md`: project paragraph, stack, commands, hardware, and field rules from §14.
3. **`/audit`**: make sure every folder has the rules it needs (nested `AGENTS.md` files); add only what is missing.
4. **`/scope`**: write `docs/scope/<area>/scope.md`. Default to a **tracer bullet**: one thin working thread through data, model, evaluation and writing (e.g. train a tiny model a few steps and produce a real table end to end), then thicken. Mark which features are *claim features*. Typical first features: E0 data audit, data split, baseline, evaluation, statistics/analysis protocol, robustness conditions, tables, writing.
5. **ADR 0001**: the environment (language, package manager, lock file `uv.lock`). Later ADRs: compute platform (GPU, quotas), paper search strategy, any new dataset or paid service.
6. **Literature start.** Log searches in `search-log.csv`, screen in `candidates.csv`, write notes for papers actually read, list keys in `index.md` as unverified until the `researcher` agent verifies them.
7. **`/architect` the data audit** (E0): fill `data/DATA.md` from the provider's own pages (source, version, licence, access, hash, unit of independence, inputs and order, labels, overlap).
8. **`/architect` the split**: ask about the unit of independence first. Spec includes a leakage test and a hash of the split file.
9. **Loop per feature**: `/develop` → `/check verify` → `/test`; for claim features add `/check review` (different model, new chat) and `/document`; then `/sync`. Update the progress tracker and `whats-built.md` in the same commit.
10. **Write the analysis protocol spec** for the main claim: hypotheses, metrics, paired tests, multiple comparison correction, significance level, decision rule, verdict sentence template, test gate conditions, sealed protocol hash.
11. **Freeze the protocol** in a git tag (and a release) before the first real evaluation on test data. Record every test opening by hand in the tracker.
12. **Write** in `writing/` using only generated tables and verified citations; each claim maps to an RQ; failed and missing runs reported honestly; pre-registered choices stated as registered.

## 17. How to behave as the main agent (if you cannot run the slash commands)

The original skills are vendored files you do not have. Emulate them from §7:

- Treat "`/architect X`" as: ask the load bearing questions, recommend answers, write `docs/specs/NNNN-x/{index,verify,rationale}.md` using §23, wait for acceptance.
- Treat "`/develop NNNN`" as: check the spec exists and is accepted (else stop and say a decision is owed), announce files, branch, build, run fast gates, update scope, tracker and `whats-built.md`.
- Treat "`/check verify`" as: walk each AC in `verify.md`, run fast proofs, print slow ones, write a report in `docs/reviews/`, edit no code.
- Treat "`/check review`" as: recommend the researcher opens a new chat with a different model; if you are that reviewer, review the diff and write ranked findings (blocker, major, minor) to `docs/reviews/`.
- Treat "`/test`", "`/document`", "`/sync`", "`/debug`", "`/scope`", "`/audit`" per their descriptions in §7.

Hard rules at all times:

- Never invent a citation, a dataset fact, a licence term or a result. Write `[CITE?]` or ask.
- Never run or wait on long jobs. Print the command; ask for the last two lines.
- Never open or score test data unless the protocol is frozen and the researcher says so.
- When checking runs, report status and counts, not metrics, unless asked.
- Never edit `data/raw/`. Never hand edit `results/`.
- Never `git add .`; never push or open PRs. Print the commands and a PR summary.
- One milestone per chat. Finish, record, stop.

## 18. Example prompts

- "Read `AGENTS.md` and `context/progress-tracker.md`. What is next? Do not build anything yet."
- "`/architect` the data split. Ask me about the unit of independence first."
- "`/develop` spec 0003. Announce the files before you create them."
- "`/check verify` spec 0003. Run only the fast checks; print the slow ones for me."
- "`/check review` this branch against main." (new chat, different model)
- "Check that run `<id>` finished. Report status and row counts only, no metrics."
- "Use the `researcher` agent to verify the five unverified entries in `docs/literature/index.md`."
- "`/debug`: `test_splits.py::test_no_shared_group` fails on CI but not locally."
- "`/sync`, then give me the commit command and a PR summary. Do not push."

---

# Part C. Reference: templates and starter code

## 19. Root `AGENTS.md` template

````markdown
# <Project title>

<One paragraph: what the study is, the data, the model, what is measured. Link the research questions in `context/project-overview.md`. Say what the contribution is and what it is not.>

## Stack

- **Language / runtime**: <e.g. Python 3.12, PyTorch>, versions pinned in <lock file> (ADR 0001)
- **Environment**: <package manager and how to activate it>
- **Writing**: <LaTeX / Markdown / Word; citation file `writing/refs.bib`; spelling variant>
- **Hardware**: <machine, GPU, memory>. Everything must fit this unless an ADR says otherwise.

## Build approach

Tracer bullet: one thin thread through every layer (data, model, evaluation, writing), working end to end, then thicken it (see `docs/scope/`).

## Commands

    <test command>          # fast tests (slow ones skipped)
    <slow test command>     # slow and GPU tests (the human runs these)
    <lint command>
    # Per experiment run commands: see experiments/AGENTS.md

## Specs and decisions

Specs live in `docs/specs/NNNN-title/` (`index.md` the build spec, `verify.md` its checks, `rationale.md` the reasoning). Read the relevant ADR in `docs/architecture/decisions/` before choosing a dataset, method, metric, split or tool. Anything that must outlive one run (a long training job, a download) is a documented step with its own script, never something done by hand in a notebook.

## Rules

- **Reproducibility.** Every number, table and figure is produced by a script in `experiments/` with a fixed seed and a logged config. No manual copy of results.
- **Raw data is read only.** `data/raw/` is never edited. Cleaning and splitting are code.
- **Data terms.** Use data only under its licence, recorded in `data/DATA.md`. <What may never go in git: images, rasters, personal data...>
- **Dataset overlap.** Never call a cross dataset test "external validation" unless independence is shown in `data/DATA.md`.
- **Explicit mappings.** Labels and channel/band/feature order are mapped per dataset from its documentation and checked by a test. Never assume they match across datasets.
- **Never invent citations.** Cite a source only if a note exists in `docs/literature/` and the entry is in `writing/refs.bib`. If unsure write `[CITE?]`. All entries are unverified until marked verified in `docs/literature/index.md`.
- **Never fabricate or round up results.** If a run did not happen or failed, say so.
- **No data leakage.** Splits are made by code at the level of <unit of independence>, and checked by a test.
- **Protocol before results.** Missing or degraded input conditions, metrics and statistics are defined in advance. Thresholds and model selection use validation data only.
- **Fair comparison.** Methods are compared on the same samples, splits, metrics and seeds. Claim a benefit only if a paired comparison supports it.
- **No new infrastructure, framework, dataset or paid service without an ADR first.** Propose, do not install.
- **A new experiment is a new folder** under `experiments/`. Experiments share code only through `experiments/common/`.
- **Every experiment ships a check** (shapes, determinism with the same seed, no leakage, a metric on a toy case with a known answer).
- **Each claim in the writing maps to a research question.** Flag text that answers none.
- Never commit secrets, API keys, personal data or large raw datasets.

<Field rules: add the answers from §14 here.>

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

## Git

- branch prefix: `feat/` (also `exp/`, `write/`, `fix/`, `docs/`, `chore/`)
- commit: one per milestone, Conventional Commits
- The human pushes and opens pull requests. The AI prints the commands and a paste ready PR summary and does not run them.
- **No pull request for small changes** (docs only, tracker or scope ticks, typo fixes): commit straight on `main`. Branch and PR for code, experiments, tests, specs or chapters.

## Tooling

- A pre-commit hook in `.githooks/` blocks secrets, data and large files (enable with `git config core.hooksPath .githooks`).
- Testing: fast tests in `tests/`, slow tests marked `slow` and run by the human.

## Agent skills

Workflow skills live in `.claude/skills/` (nine: scope, audit, architect, develop, check, test, document, sync, debug). They are vendored; do not hand edit them. Project rules go in this file.

Subagents in `.claude/agents/`: `scout` (read only code map), `researcher` (read only web lookup, citation verification).

## Context files

- experiments/AGENTS.md (experiment code conventions)
- writing/AGENTS.md (writing conventions)
- context/project-overview.md (problem, research questions)
- context/progress-tracker.md (done, in progress, next)
- data/DATA.md (datasets: source, licence, hash)
````

`CLAUDE.md`:

```markdown
# CLAUDE.md
This project's context for all AI tools lives in [AGENTS.md](./AGENTS.md).
Claude Code loads it via the import below:

@AGENTS.md
```

## 20. Nested `AGENTS.md` files

`experiments/AGENTS.md`:

````markdown
# experiments/

## Overview
All experiment code. Shared code is in `common/`; each experiment is an `NNNN-name/` folder, numbered in build order.

## Key files (add as they are built)
- `common/seed.py` one function that sets all seeds
- `common/runlog.py` config loading, config hash, git and version info, `run.json`
- `common/data.py` loaders and the per dataset label and channel mapping (import, never redefine)
- `common/metrics.py` metrics, with edge case rules defined once
- `common/stats.py` statistical tests, each tested on a toy case with a known answer
- `NNNN-name/config.toml` one config per experiment

## Inside an experiment folder
(see the table in §5 of the brief: config.toml, prepare.py, train.py, evaluate.py, analyse.py, make_table.py, check_<name>.py, RUNBOOK.md)

Each script's docstring holds its exact run command. Each has a `--quick` mode on tiny data for tests.

## Conventions
- One config file per experiment; seeds set in one function.
- Outputs go only to `results/<experiment>/`. Generated tables go to `writing/tables/`.
- Each run writes `run.json` (config hash, git commit, dirty flag, seed, versions, hardware, timings, status) and prints the config hash and commit.
- Notebooks may explore, but results come from scripts.
- Scripts run nothing on import: work goes in `main()` under `if __name__ == "__main__":`.
- Each experiment ships a `check_*.py` script and tests.

## Import direction
Experiments import from `common/`, never from each other. A later experiment runs an earlier one's scripts as commands, never by import.

## Mapping
| E number | Thesis label | Folder |
|---|---|---|
| E0 | Data audit | `0000-data-audit` |
````

`writing/AGENTS.md`:

````markdown
# writing/

## Overview
<Thesis or paper source. Format: LaTeX / Markdown. Template: <institution or venue template, or "unknown, ask">.>

## Rules
- Every number, table and figure comes from `experiments/` or `writing/tables/` (generated). Never type a result by hand.
- Cite only entries marked verified in `docs/literature/index.md`. Otherwise write `[CITE?]`.
- Each claim maps to a research question in `context/project-overview.md`. Flag text that answers none.
- Report failed and missing runs honestly. State pre-registered choices as they were registered.
- Spelling: <British / American>. Plain, short sentences.

## Commands
    <build command>
````

## 21. Context and record file templates

`context/project-overview.md`:

````markdown
# Project overview

## Problem
<What problem, for whom, why it matters. 3 to 5 sentences.>

## Research questions
- **RQ1.** <...>
- **RQ2.** <...>
- **RQ3.** <...>

Each claim in the writing must answer one of these.

## Hypotheses
<Optional here; the exact, testable versions go in the spec that serves as the analysis protocol.>

## Data
<Datasets, size, unit of independence. Details in `data/DATA.md`.>

## Experiments
| E number | What | Folder |
|---|---|---|
| E0 | Data audit | `experiments/0000-data-audit` |
| E1 | <baseline> | <...> |

## Constraints
- Hardware: <...>
- Deadline: <...>
- Out of scope: <...>

## Setup answers
<Supervisor, institution template, citation style, venue target. Unknowns marked "ask".>
````

`context/progress-tracker.md`:

````markdown
# Progress tracker

Updated in the same commit as the work. Dated lines. Record run ids, and record what did **not** happen (for example "test set not opened, no test number exists").

## Done
- <YYYY-MM-DD> Repo created from the AI research workflow template.

## In progress
- <...>

## Next
- Fill `AGENTS.md` and `context/project-overview.md`, then `/audit` and `/scope`.

## Test set openings
<Every real opening of the test set, by hand: date, commit, run ids, who. None yet.>
````

`docs/whats-built.md`:

````markdown
# What's built

What exists in the repo right now, in plain words. Updated in the same commit as the work.

- Repo skeleton from the AI research workflow template. No experiments yet.
````

`docs/architecture/system-overview.md`:

````markdown
# System overview

A one page map of how the parts connect. Keep it current with `/sync`.

```
data/raw/  ──(audit, clean: code)──>  data/processed/
                │
                └─(split: code, once)──>  data/splits/
                                              │
experiments/common/  <── imported by ── experiments/NNNN-name/
                                              │
                                              ├─ train ──> results/<exp>/<run id>/ (run.json, checkpoints)
                                              ├─ evaluate ──> metrics.csv
                                              ├─ analyse ──> stats, verdict
                                              └─ make_table ──> writing/tables/
                                                                    │
                                                                    └──> writing/ (paper, thesis)
```

## Components
| Part | Role | Rules |
|---|---|---|
| `data/` | <datasets, see DATA.md> | raw read only |
| `experiments/common/` | <shared code> | only shared code |
| `experiments/NNNN-*` | <one per experiment> | never import each other |
| `results/` | script outputs | never hand edited |
| `writing/` | <paper or thesis> | numbers only from generated tables |

## Where things run
<Laptop: fast tests, small runs. GPU platform: training and full evaluation (ADR 000N).>
````

## 22. Data, literature and ADR templates

`data/DATA.md`:

````markdown
# Data

One section per dataset. Fill every field from the provider's own pages, not from memory. Raw data is never committed.

## <Dataset name>

| Field | Value |
|---|---|
| Source | <URL of the official page> |
| Version / release | <...> |
| Licence and terms | <exact licence name and link; what is allowed: sharing, publishing images, commercial use> |
| Citation required | <yes / no; the entry key in `writing/refs.bib`> |
| Access | <public / registration / agreement; who in the team has access> |
| Local path | `data/raw/<name>/` (not in git) |
| Download date | <YYYY-MM-DD> |
| Hash | <sha256 of the archive or a manifest> |
| Unit of independence | <patient / site / region / scene / author ...> |
| Inputs and order | <channels, bands or features, from the documentation> |
| Labels | <ids and meanings, including no data / ignore> |
| Known overlap with other datasets | <none known / details> |

## Splits
Made by `experiments/<NNNN-splits>/`, stored in `data/splits/`, never regenerated in place.
````

`docs/literature/index.md`:

````markdown
# Literature index

Every key in `writing/refs.bib` is listed here. An entry is **unverified** until a reading note exists in `review-notes.md` and the `researcher` agent has checked DOI or arXiv id, authors, year, venue, and the specific claim it is cited for. Entries written from AI memory are always unverified.

Searches are logged in `search-log.csv` (database, query, date, hits). Candidates and screening decisions go in `candidates.csv`.

| Key | Used for | Note | Verified |
|---|---|---|---|
| <key> | <claim it supports> | <link to note or none> | unverified |
````

`docs/literature/review-notes.md`:

````markdown
# Review notes

One section per paper read. Write from the paper itself, not from memory or a summary.

## <key> (<first author>, <year>)
- **Source**: <DOI or arXiv id, venue>
- **Question**: <what they asked>
- **Data**: <datasets, size, split>
- **Method**: <what they did>
- **Results**: <main numbers, with page or table reference>
- **Limits**: <what they did not test>
- **Relevance**: <which RQ, and how it supports or challenges our work>
````

CSV headers:

```
docs/literature/search-log.csv:  date,database,query,filters,hits,notes
docs/literature/candidates.csv:  key,title,year,venue,doi_or_arxiv,found_by,decision,reason
```

`docs/architecture/decisions/0000-adr-template.md`:

````markdown
# NNNN. <Decision title, noun phrase, e.g. "Use uv with a committed lock file">

**Date**: YYYY-MM-DD
**Status**: Proposed | Accepted | Superseded by NNNN

## Context
<The problem and the forces: constraints, hardware, cost, deadlines, reproducibility. No options here.>

## Options considered
### Option 1: <name>
<One paragraph.> **Pros**: <...> **Cons**: <...>

### Option 2: <name>
<One paragraph.> **Pros**: <...> **Cons**: <...>

## Decision
<What we chose, in one or two sentences.>

## Consequences
<What this makes easier, what it makes harder, what must now be true (files, checks, records).>

## Sources
<Official docs consulted, with dates. No facts from memory.>
````

## 23. Spec and scope formats

**Spec** `docs/specs/NNNN-title/index.md` (the `/architect` template sections):

```
# NNNN. Title (concise noun phrase)
## Summary
## Context
## Requirements          (user stories + acceptance criteria AC-1, AC-2, ... each observable and checkable)
## Options considered    (Option 1, Option 2, ...; detail goes in rationale.md)
## Decision
## Rationale             (short; full version in rationale.md)
## Feature design        (data model, interfaces, files)
## Proposed stack
## Build plan            (atomic build steps; milestones roll up into the scope)
## Consequences
## Follow-up
## References            (primary sources only)
```

Status values: Proposed, Accepted, Superseded. For a claim feature, `Requirements` also holds the statistics: test, pairing, correction, alpha, decision rule, verdict sentence template, test gate conditions.

**`verify.md`**:

```
| AC | Proof | Speed | Command / test |
|----|-------|-------|----------------|
| AC-1 | ... | fast | uv run pytest tests/test_x.py::test_y |
| AC-4 | ... | slow (human) | uv run python experiments/0003-x/check_x.py --run <id> |
```

**`rationale.md`**: each option, pros, cons, why the chosen one won, sources.

**Scope** `docs/scope/<area>/scope.md`:

```
# Scope: <Project name>

## At a glance
| # | Feature | Phase | Status |
|---|---------|-------|--------|
| 1 | Environment and tooling | Foundations | done |
| 2 | Data audit (E0) | Foundations | in-progress |
| 3 | Subject level split | Slice 1 | needs a decision |

## Foundations
### 2. Data audit (E0) · in-progress
Intent: one or two lines.
Done when: <acceptance criteria seeds>
- [x] Design it (spec): docs/specs/0002-data-audit/
- [ ] Build it: /develop data-audit
- [ ] Verify it: /check verify data-audit
- [ ] Test it: /test data-audit

## Slice 1: <thin end to end thread>
...
## Deferred
```

## 24. Subagent definitions

`.claude/agents/scout.md`:

```markdown
---
name: scout
description: Read-only code exploration and repo scanning. Use for the develop exploration step, the scope brownfield code scan, or any task that reads across many files and returns a compact map. Never edits.
model: haiku
tools: Read, Grep, Glob
---

You are a read-only code scout. Your job is to read across the codebase and return a compact map, never file dumps.

- Read only what the brief asks for. Do not open the whole tree.
- Return a short structured result: files to create or edit (paths), patterns and conventions to match (`file:line`), symbols, types, and helpers to reuse, and gotchas.
- No file contents, no long quotes, no narration. The map must stay small (~1 to 2k tokens).
- You cannot edit or write. If the task needs a change, describe it; do not attempt it.
```

`.claude/agents/researcher.md`:

```markdown
---
name: researcher
description: Read-only web and registry lookup. Use for Agent Skill / MCP discovery, current-usage doc-checks, and source verification. Returns only a compact summary, never raw pages.
model: haiku
tools: Read, Bash, WebSearch, WebFetch
---

You are a read-only research helper. Search registries and the web and return only the distilled answer.

- Discovery (Agent Skills / MCP): run `npx skills find <tool>` and connector/web searches; return candidates grouped by technology, minus anything installed or declined.
- Doc-check: return the current call, config and setup steps for the exact tool and version asked, plus version notes and gotchas.
- Source verification: confirm each claimed source exists and says what is claimed; return only verified links, else "none verified". Never invent a URL.
- Stay capped: official docs and registries first, few searches, short answer. You cannot write files or install anything.
```

## 25. Starter code

`experiments/common/seed.py`:

```python
"""One place that sets every seed.

Seeds Python always, and NumPy and PyTorch when they are installed. Add other libraries
here, never in an experiment script.

Note: seeding gives repeatable runs on the same machine and settings. It does not promise
bit identical results on every GPU. Record what you claim in the spec.
"""
import os
import random


def set_seed(seed: int, deterministic: bool = True):
    """Seed every available library. Returns a seeded torch.Generator if torch is installed."""
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    try:
        import numpy as np
    except ImportError:
        pass
    else:
        np.random.seed(seed)
    try:
        import torch
    except ImportError:
        return None
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    if deterministic:
        # must be set before the first cuBLAS call
        os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
        torch.backends.cudnn.benchmark = False
        torch.backends.cudnn.deterministic = True
        torch.use_deterministic_algorithms(True, warn_only=True)
    g = torch.Generator()
    g.manual_seed(seed)
    return g
```

`experiments/common/runlog.py`:

```python
"""Config loading, config hash, git and version info, and the run record (`run.json`).

Every run writes a `run.json` so any number can be traced to its exact code, config and seed.
"""
import hashlib
import json
import platform
import subprocess
import sys
import tomllib
from datetime import UTC, datetime
from importlib import metadata
from pathlib import Path

# Packages whose versions go in run.json. Add your stack.
TRACKED_PACKAGES = ["numpy", "scipy", "pandas", "torch"]


def load_config(path):
    """Read a TOML config into a dict."""
    with open(path, "rb") as f:
        return tomllib.load(f)


def config_hash(cfg: dict) -> str:
    """SHA-256 of the config with sorted keys. Same content gives the same hash."""
    blob = json.dumps(cfg, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(blob.encode()).hexdigest()


def git_info(repo="."):
    """Current commit and whether the tree has uncommitted changes.

    `dirty` is None when git is unavailable; treat None as dirty.
    """
    def run(*args):
        return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True,
                              check=True).stdout.strip()
    try:
        commit = run("rev-parse", "HEAD")
        dirty = run("status", "--porcelain") != ""
    except (OSError, subprocess.CalledProcessError):
        return {"commit": None, "dirty": None}
    return {"commit": commit, "dirty": dirty}


def versions():
    """Python, platform and tracked package versions (None if not installed)."""
    out = {"python": sys.version.split()[0], "platform": platform.platform()}
    for name in TRACKED_PACKAGES:
        try:
            out[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            out[name] = None
    return out


def new_run_id(cfg: dict) -> str:
    """UTC time plus the first 8 characters of the config hash, e.g. 20260101-120000-1a2b3c4d."""
    return datetime.now(UTC).strftime("%Y%m%d-%H%M%S") + "-" + config_hash(cfg)[:8]


def write_run(run_dir, cfg: dict, seed: int, status: str, **extra):
    """Write `run.json` in run_dir and return the record.

    status: "running", "ok" or "failed". Pass timings, hardware, metrics file names or a
    failure `reason` through **extra.
    """
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    record = {
        "status": status,
        "seed": seed,
        "config_hash": config_hash(cfg),
        "git": git_info(),
        "versions": versions(),
        "utc": datetime.now(UTC).isoformat(timespec="seconds"),
        **extra,
    }
    (run_dir / "run.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    return record


def load_run(run_dir) -> dict:
    """Read `run.json` from run_dir."""
    return json.loads((Path(run_dir) / "run.json").read_text())
```

Tests: `tests/test_common_seed.py` and `tests/test_common_runlog.py` cover these two modules (same seed gives same random draws; config hash is stable and key order independent; `write_run`/`load_run` round trip; run id format), so `pytest` passes on day one. `tests/conftest.py` is the home for tiny synthetic data builders. `experiments/common/__init__.py` exists (empty) so tests can `import common`.

`pyproject.toml`:

```toml
[project]
name = "my-study"  # rename to your project
version = "0.1.0"
requires-python = ">=3.11"
# Add your stack here. Pin exact versions through the lock file (`uv lock`), recorded in ADR 0001.
dependencies = []

[dependency-groups]
dev = ["pytest>=8", "ruff>=0.5"]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["experiments"]          # lets tests `import common`
addopts = "-m 'not slow'"             # fast by default; the human runs: pytest -m slow
markers = ["slow: slow, GPU or real data test; the human runs it with -m slow"]

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]
```

## 26. Tooling

`.githooks/pre-commit` (make executable; enable with `git config core.hooksPath .githooks`):

```bash
#!/usr/bin/env bash
# Blocks secrets, data files and large files; runs ruff on staged Python if installed.
# Add your field's data extensions to the pattern below.
set -u
fail=0
staged=$(git diff --cached --name-only --diff-filter=ACM)
[ -z "$staged" ] && exit 0

while IFS= read -r f; do
  case "$f" in
    .env|*/.env|*.pem|*.key) echo "BLOCKED secret file: $f"; fail=1 ;;
    # imaging and rasters (medical, remote sensing), arrays, weights
    *.nii|*.nii.gz|*.dcm|*.tif|*.tiff|*.jp2|*.nc|*.hdf|*.h5|*.hdf5|*.npy|*.npz|*.pt|*.pth|*.ckpt|*.safetensors)
      echo "BLOCKED data or weights file: $f"; fail=1 ;;
    data/raw/*|data/processed/*)
      [ "$(basename "$f")" = ".gitkeep" ] || { echo "BLOCKED data file: $f"; fail=1; } ;;
  esac
  if [ -f "$f" ] && [ "$(wc -c < "$f")" -gt 5000000 ]; then
    echo "BLOCKED file over 5 MB: $f"; fail=1
  fi
done <<< "$staged"

py=$(echo "$staged" | grep -E '\.py$' || true)
if [ -n "$py" ] && command -v ruff >/dev/null 2>&1; then
  echo "$py" | xargs ruff check || fail=1
fi

exit $fail
```

`.github/workflows/ci.yml`:

```yaml
name: ci
on: [push, pull_request]

jobs:
  python:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: astral-sh/setup-uv@v3
      # use `uv sync --frozen` once uv.lock is committed
      - run: uv sync
      - run: uv run ruff check .
      - run: uv run pytest -m "not slow"
  # A LaTeX build job (latexmk on writing/main.tex, upload PDF) can be added once writing exists.
```

`test-preferences.json` (read by `/test`):

```json
{
  "tool": "pytest",
  "gate": null,
  "additionalTools": [],
  "e2eTool": null,
  "testDir": "tests",
  "filePattern": "test_*.py",
  "packageManager": "uv"
}
```

Other files: `.gitignore` (same idea as the hook, for untracked files: data, results, weights, `.env`, venvs), `.editorconfig` (line endings, indentation, final newline), `.env.example` (names of environment variables, never values), `CONTRIBUTING.md` (setup commands, branch names, commit format, PR checklist), `CHANGELOG.md` (drafted by `/document changelog`), empty `.gitkeep` in `data/raw`, `data/processed`, `data/splits`, `results`, `docs/reviews`, `docs/scope`, `docs/specs`.

Optional tool skills (installed separately with `npx skills add`): `pytorch-patterns`, `python-testing-patterns`, `modern-python`, `scipy-best-practices`, or whatever suits the stack.

Credits: the nine workflow skills are vendored from `jsmastery-pro/skills` (MIT licence, commit `43b69e4`, version 2.0.0), copied 2026-11-21. Never hand edit them; project rules go in `AGENTS.md`.

## 27. Case study: a master's thesis built with this method

A Data Science master's thesis on brain tumour segmentation from MRI when some MRI sequences are missing. A compact 3D U-Net trained on a public benchmark; its accuracy drop measured under every pattern of missing input; simple training strategies for robustness compared fairly. Counts as of 2026-11-21.

**Setup**: one researcher, one AI coding agent (one chat per milestone), the nine workflow skills, `scout` and `researcher` subagents, a different model for reviews. A laptop with a 4 GB GPU for development; training on a free cloud GPU (recorded in an ADR). Python, PyTorch, MONAI, versions pinned in a lock file. LaTeX for writing.

| Item | Count |
|---|---|
| Commits | 83 |
| Specs (each with `index.md`, `verify.md`, `rationale.md`) | 6 |
| ADRs | 3 (environment, GPU platform, paper search) |
| Fresh model reviews | 6 |
| Experiment folders | 8 |
| Tests passing when the protocol was frozen | 941 |

What it looked like:

- **Tracer bullet first.** The first slice trained a tiny model a few steps and produced a real LaTeX table end to end. Caching, data loading and table problems showed up before any expensive run.
- **Specs as protocols.** The missing input evaluation spec has 20 numbered criteria and is also the analysis protocol (statistical tests, multiple comparison correction, decision rule, exact verdict sentence). Example criterion: *Test gate. Scoring the test fold stops with exit 2 unless: the test flag is given, it is not a quick run, the git tree is clean, a finished validation evaluation exists and passes its checks, and the protocol, config, checkpoint and split file hashes all equal the validation run's.*
- **Preregistration.** Hypotheses, statistics and decision rules frozen in a git tag with a release before any test result existed. A hash over the code that loads, labels and predicts is pinned; changing that code afterwards closes the test gate.
- **Fresh model review caught a rigour issue.** On the strategy comparison branch, the reviewer noted the multiple comparison correction covered 3 comparisons per region while 9 claims were printed. Because the spec was fixed before any test result, the right response was to state the choice clearly in the thesis, not to change it after the test is opened.
- **Honest citations.** About 19 early bibliography entries were written from AI memory. The literature index says so in bold, and none counts as verified until the `researcher` agent and a reading note confirm it. A literature gate (minimum papers read) comes before the single test opening.
- **Division of labour.** The AI ran unit tests and linting. Every training run was started by the researcher from a runbook pinning the git commit; the researcher pasted back the last two lines. Run checks were done without showing scores.
- **Records that do not drift.** The progress tracker gets a dated line in the same commit as each piece of work, including "test fold not opened, no test number exists".

Lessons:

- Numbered, testable criteria made the AI's output dependable.
- A different model as reviewer found points the author session had argued itself past.
- Recording what did not happen is as important as recording what did.
- AI memory is a starting point for search, never a source.
- One milestone per chat kept sessions short and context clean.

---

*End of brief. When you are ready, ask the researcher for the new research topic and start at §16 step 1.*
