"""Check a finished E0 audit run (spec 0002, AC-13).

Run from the repo root:
    uv run python experiments/0000-data-audit/check_audit.py --run <run id>

Exit 0 only if run.json says status "ok", audit.json exists with exactly the AC-6 keys,
and its sha256 equals expected_sha256 in the config. Otherwise exit 1.
"""

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# experiments/ for the shared code in common/; this folder for audit.py, which is the same
# experiment, so importing its key list is allowed.
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))

from audit import AUDIT_KEYS  # noqa: E402

from common.runlog import load_config, load_run  # noqa: E402


def check_run(run_dir, cfg: dict) -> list:
    """Return a list of problems with one run (empty list = valid)."""
    run_dir = Path(run_dir)
    if not (run_dir / "run.json").is_file():
        return [f"no run.json in {run_dir}"]
    problems = []
    run = load_run(run_dir)
    if run.get("status") != "ok":
        problems.append(f"run status is {run.get('status')!r}, failed checks "
                        f"{run.get('failed_checks')}")
    audit_path = run_dir / "audit.json"
    if not audit_path.is_file():
        return problems + ["no audit.json"]
    audit = json.loads(audit_path.read_text())
    if sorted(audit) != sorted(AUDIT_KEYS):
        problems.append(f"audit.json keys {sorted(audit)} differ from {sorted(AUDIT_KEYS)}")
    if str(audit.get("sha256", "")).lower() != cfg["expected_sha256"].lower():
        problems.append(f"audit sha256 {audit.get('sha256')} differs from expected_sha256")
    return problems


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Check an E0 audit run")
    p.add_argument("--run", required=True, help="run id (folder name under out_dir)")
    p.add_argument("--config", default=str(HERE / "config.toml"))
    p.add_argument("--out", default=None, help="results folder (default: out_dir in config)")
    args = p.parse_args(argv)
    cfg = load_config(args.config)
    run_dir = Path(args.out or cfg["out_dir"]) / args.run
    problems = check_run(run_dir, cfg)
    for line in problems:
        print(f"FAIL: {line}")
    print(f"check_audit {run_dir}: {'FAILED' if problems else 'OK'}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
