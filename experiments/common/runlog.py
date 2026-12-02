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

# Packages whose versions go in run.json (this project's stack, see ADR 0001).
TRACKED_PACKAGES = ["numpy", "pandas", "scikit-learn", "scipy", "statsmodels"]


def load_config(path):
    """Read a TOML config into a dict."""
    with open(path, "rb") as f:
        return tomllib.load(f)


def config_hash(cfg: dict) -> str:
    """SHA-256 of the config with sorted keys. Same content gives the same hash."""
    # sort_keys makes {"a": 1, "b": 2} and {"b": 2, "a": 1} give the same text, so the same hash
    blob = json.dumps(cfg, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(blob.encode()).hexdigest()


def git_info(repo="."):
    """Current commit and whether the tree has uncommitted changes.

    `dirty` is None when git is unavailable; treat None as dirty.
    """

    def run(*args):
        return subprocess.run(
            ["git", *args], cwd=repo, capture_output=True, text=True, check=True
        ).stdout.strip()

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
