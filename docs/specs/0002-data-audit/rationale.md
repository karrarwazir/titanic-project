# 0002. Data audit (E0): rationale

Each decision was recommended by the AI and accepted by the researcher on 2026-12-02 ("accept all").

## D1. Where the expected hash comes from

- **Option A (chosen): the researcher's own `Get-FileHash` right after download**, recorded in `DATA.md`.
  - Pros: an independent check. The script's hash is compared with one made by a different tool at the moment of download, so the first run already proves something.
  - Cons: one manual step (copying a 64 character string). AC-9 catches a copying mistake.
- **Option B: the script's first run computes the hash and the researcher pastes it in.**
  - Pros: no manual step.
  - Cons: the first run compares the file with itself. If the file was already damaged (for example opened and saved in Excel), the bad hash becomes the reference.

## D2. Where the script reads the expected facts

- **Option A (chosen): `config.toml`, plus a test that it agrees with `DATA.md`.**
  - Pros: settings live in one config file per experiment (project convention); TOML is easy and safe to read; the test stops the two copies drifting.
  - Cons: the facts exist in two places.
- **Option B: parse the table in `DATA.md`.**
  - Pros: one copy of the facts.
  - Cons: a Markdown table is for people; a moved column or extra space would break the code in confusing ways.

## D3. Value checks beyond the brief's seeds

- **Option A (chosen): check `PassengerId` is unique and `Survived`, `Pclass`, `Sex`, `Embarked` hold only documented codes.**
  - Pros: catches problems that models would learn from silently, for example `Sex` holding both `male` and `Male`, or a repeated passenger who would count twice. Reports only pass or fail, so no outcome information is shown.
  - Cons: a few more tests.
- **Option B: only the four brief seeds** (columns, missing values, shared tickets, hash).
  - Pros: smaller.
  - Cons: a file with the right columns but wrong codes would pass.

## D4. What the script writes

- **Option A (chosen): print, and write `run.json` and `audit.json` under `results/0000-data-audit/<run id>/`.**
  - Pros: follows the rule that every number comes from a logged run; spec 0003 can cite the run id of the ticket counts.
  - Cons: a little more code (most of it is in `common/runlog.py` already).
- **Option B: print only.**
  - Pros: simplest.
  - Cons: no record; the ticket counts used by the split could not be traced.

## D5. Which files are audited

- **Option A (chosen): `train.csv` only.**
  - Pros: matches the field rule that `test.csv` is never used for results; less to read.
  - Cons: a broken `test.csv` would go unnoticed, but it is never used.
- **Option B: also `test.csv`.**
  - Pros: complete.
  - Cons: no use in this study; invites later misuse.

## Smaller choices made in the spec (open to change)

- **Tickets compared as raw strings.** Cleaning (trimming spaces, case) changes which passengers count as a group, so it is a split decision (spec 0003), not an audit decision.
- **Row count checked.** A wrong row count is the simplest sign of a different file version; the hash already catches it, but the message is clearer.
- **No survival information at all, even for the whole file.** The share who survived is not secret, but looking at outcome patterns before the protocol (spec 0006) is frozen can steer later choices. Keeping E0 blind is cheap and easy to defend.

## Sources

- `titanic-project-brief.md` §7 and §11.
- Kaggle data page and rules (to be recorded in `data/DATA.md`; not yet checked).
