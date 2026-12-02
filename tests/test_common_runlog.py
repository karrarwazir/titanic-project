"""Tests for experiments/common/runlog.py: config hash, run.json round trip, run id format."""

import re

from common import runlog


def test_config_hash_is_stable():
    cfg = {"seed": 42, "model": {"name": "logreg", "C": 1.0}}
    assert runlog.config_hash(cfg) == runlog.config_hash(cfg)


def test_config_hash_ignores_key_order():
    # Same content written in a different order must give the same hash.
    a = {"seed": 42, "model": "logreg"}
    b = {"model": "logreg", "seed": 42}
    assert runlog.config_hash(a) == runlog.config_hash(b)


def test_config_hash_changes_with_content():
    assert runlog.config_hash({"seed": 42}) != runlog.config_hash({"seed": 43})


def test_load_config_reads_toml(tmp_path):
    path = tmp_path / "config.toml"
    path.write_text('seed = 42\n[model]\nname = "logreg"\n')
    assert runlog.load_config(path) == {"seed": 42, "model": {"name": "logreg"}}


def test_write_and_load_run_round_trip(tmp_path):
    cfg = {"seed": 42}
    written = runlog.write_run(tmp_path / "run1", cfg, seed=42, status="ok", rows=891)
    loaded = runlog.load_run(tmp_path / "run1")
    assert loaded == written
    assert loaded["status"] == "ok"
    assert loaded["seed"] == 42
    assert loaded["rows"] == 891
    assert loaded["config_hash"] == runlog.config_hash(cfg)
    assert set(loaded["git"]) == {"commit", "dirty"}


def test_run_id_format():
    run_id = runlog.new_run_id({"seed": 42})
    assert re.fullmatch(r"\d{8}-\d{6}-[0-9a-f]{8}", run_id)
