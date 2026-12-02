"""E0 data audit of Kaggle train.csv (spec 0002).

Run from the repo root:
    uv run python experiments/0000-data-audit/audit.py

Options (used by the tests to point at made-up files):
    --config PATH   config file (default: this folder's config.toml)
    --data PATH     data file (default: data_path in the config)
    --out PATH      results folder (default: out_dir in the config)

Checks that the file is the one we downloaded (hash, columns, rows, value codes), counts
shared tickets, and writes run.json and audit.json. It never computes a survival rate or
counts passengers per Survived value (AC-6). Exit code 0 if every check passes, else 1.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
# This folder's name starts with a digit, so Python cannot import it as a package.
# Adding experiments/ to the search path lets us import the shared code in common/.
sys.path.insert(0, str(HERE.parent))

from common.runlog import config_hash, git_info, load_config, new_run_id, write_run  # noqa: E402
from common.seed import set_seed  # noqa: E402

# The only keys audit.json may hold (AC-6). A test checks this list.
AUDIT_KEYS = [
    "sha256",
    "n_rows",
    "columns",
    "missing_per_column",
    "n_tickets",
    "n_shared_tickets",
    "n_passengers_on_shared_tickets",
    "largest_ticket_group",
    "checks",
]


def file_sha256(path) -> str:
    """SHA-256 of the file's raw bytes (lower case hex)."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_raw(path) -> pd.DataFrame:
    """Read the CSV with every cell as text; only truly empty cells count as missing.

    dtype=str stops pandas turning "1" into 1.0 or ticket "113803" into a number.
    keep_default_na=False stops pandas treating words like "NA" or "None" as missing.
    """
    return pd.read_csv(path, dtype=str, keep_default_na=False, na_values=[""])


def column_problems(actual: list, expected: list) -> list:
    """Describe how the column list differs from the expected one (empty list = same)."""
    problems = []
    missing = [c for c in expected if c not in actual]
    extra = [c for c in actual if c not in expected]
    if missing:
        problems.append(f"missing columns: {missing}")
    if extra:
        problems.append(f"extra columns: {extra}")
    if not missing and not extra and actual != expected:
        problems.append(f"columns out of order: got {actual}")
    return problems


def ticket_counts(tickets: pd.Series) -> dict:
    """Count ticket groups, comparing tickets as exact raw strings (AC-3).

    Example: tickets A, A, B, C, C, C -> 3 tickets, 2 shared (A and C),
    5 passengers on shared tickets, largest group 3.
    """
    sizes = tickets.value_counts(dropna=True)  # passengers per ticket string
    shared = sizes[sizes >= 2]
    return {
        "n_tickets": int(len(sizes)),
        "n_shared_tickets": int(len(shared)),
        "n_passengers_on_shared_tickets": int(shared.sum()),
        "largest_ticket_group": int(sizes.max()) if len(sizes) else 0,
    }


def code_problems(values: pd.Series, allowed: list, missing_ok: bool) -> list:
    """Problems with one column's codes: unexpected values, or missing cells when not allowed."""
    problems = []
    # Config codes may be numbers (0, 1); the file is read as text, so compare as text.
    allowed_text = {str(v) for v in allowed}
    unexpected = sorted(set(values.dropna()) - allowed_text)
    if unexpected:
        problems.append(f"unexpected values {unexpected}")
    n_missing = int(values.isna().sum())
    if n_missing and not missing_ok:
        problems.append(f"{n_missing} missing values")
    return problems


def run_audit(data_path, cfg: dict) -> tuple[dict, dict]:
    """Run every check on one file. Returns (audit dict, problems per failed check)."""
    sha = file_sha256(data_path)
    df = read_raw(data_path)
    columns = list(df.columns)
    problems = {}

    # AC-4: is this the exact file we downloaded?
    if sha.lower() != cfg["expected_sha256"].lower():
        problems["file_hash"] = [f"sha256 {sha} differs from expected {cfg['expected_sha256']}"]

    # AC-1: column names, in order.
    col_issues = column_problems(columns, cfg["expected_columns"])
    if col_issues:
        problems["columns"] = col_issues

    # AC-2: row count.
    if len(df) != cfg["expected_rows"]:
        problems["row_count"] = [f"{len(df)} rows, expected {cfg['expected_rows']}"]

    # AC-5: PassengerId present and unique.
    if "PassengerId" in df:
        ids = df["PassengerId"]
        id_issues = []
        if ids.isna().any():
            id_issues.append(f"{int(ids.isna().sum())} missing values")
        if ids.duplicated().any():
            id_issues.append(f"repeated values {sorted(set(ids[ids.duplicated()].dropna()))}")
        if id_issues:
            problems["passenger_id_unique"] = id_issues
    else:
        problems["passenger_id_unique"] = ["column PassengerId not found"]

    # AC-5: allowed codes, only if they have been recorded from the data dictionary.
    allowed = cfg.get("allowed_codes")
    if not allowed:
        problems["allowed_codes_recorded"] = [
            "no [allowed_codes] in config.toml: record the Kaggle data dictionary in "
            "data/DATA.md first, then copy the codes (spec 0002, open item)"
        ]
    else:
        missing_ok_cols = set(cfg.get("codes_missing_allowed", []))
        for col, codes in allowed.items():
            name = f"codes_{col}"
            if col not in df:
                problems[name] = [f"column {col} not found"]
                continue
            issues = code_problems(df[col], codes, col in missing_ok_cols)
            if issues:
                problems[name] = issues

    # Names of every check that ran, so audit.json lists passes as well as failures.
    check_names = ["file_hash", "columns", "row_count", "passenger_id_unique"]
    check_names += [f"codes_{c}" for c in allowed] if allowed else ["allowed_codes_recorded"]

    tickets = ticket_counts(df["Ticket"]) if "Ticket" in df else {
        "n_tickets": None,
        "n_shared_tickets": None,
        "n_passengers_on_shared_tickets": None,
        "largest_ticket_group": None,
    }
    audit = {
        "sha256": sha,
        "n_rows": int(len(df)),
        "columns": columns,
        "missing_per_column": {c: int(df[c].isna().sum()) for c in columns},
        **tickets,
        "checks": {n: ("fail" if n in problems else "pass") for n in check_names},
    }
    return audit, problems


def print_report(audit: dict, problems: dict) -> None:
    """Print the AC-2 and AC-3 report and one pass/fail line per check (no outcome figures)."""
    print(f"sha256: {audit['sha256']}")
    print(f"rows: {audit['n_rows']}")
    print(f"columns: {', '.join(audit['columns'])}")
    missing = ", ".join(f"{c}={n}" for c, n in audit["missing_per_column"].items())
    print(f"missing values per column: {missing}")
    print(
        f"tickets: {audit['n_tickets']} distinct, {audit['n_shared_tickets']} shared, "
        f"{audit['n_passengers_on_shared_tickets']} passengers on shared tickets, "
        f"largest group {audit['largest_ticket_group']}"
    )
    for name, result in audit["checks"].items():
        detail = f" ({'; '.join(problems[name])})" if name in problems else ""
        print(f"check {name}: {result.upper()}{detail}")


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="E0 data audit (spec 0002)")
    p.add_argument("--config", default=str(HERE / "config.toml"))
    p.add_argument("--data", default=None)
    p.add_argument("--out", default=None)
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    cfg = load_config(args.config)
    seed = cfg["seed"]
    set_seed(seed)  # the audit uses no randomness; the seed is still set and logged
    data_path = Path(args.data or cfg["data_path"])
    run_id = new_run_id(cfg)
    run_dir = Path(args.out or cfg["out_dir"]) / run_id
    print(f"run id {run_id}  config hash {config_hash(cfg)[:12]}  commit {git_info()['commit']}")

    # AC-11: clear message when the file is not there.
    if not data_path.is_file():
        print(f"FAILED: data file not found at {data_path}. See data/DATA.md for how to get it.")
        write_run(run_dir, cfg, seed, "failed", failed_checks=["data_file_exists"],
                  data_path=str(data_path))
        return 1

    audit, problems = run_audit(data_path, cfg)
    print_report(audit, problems)

    # AC-7: the run record. sort_keys makes two runs write byte identical files (AC-12).
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "audit.json").write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")
    failed = sorted(problems)
    status = "failed" if failed else "ok"
    write_run(run_dir, cfg, seed, status, failed_checks=failed, data_path=str(data_path),
              audit_file="audit.json")
    print(f"status {status}: {len(audit['checks']) - len(failed)} of {len(audit['checks'])} "
          f"checks passed; written to {run_dir}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
