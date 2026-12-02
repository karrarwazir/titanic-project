"""Fast tests for the E0 data audit (spec 0002). Test names carry the verify.md -k keywords.

Every test builds a tiny made-up CSV inside tmp_path. No real Kaggle row is used or committed
(Kaggle rule 7.B forbids redistributing the data).
"""

import hashlib
import importlib.util
import json
import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments" / "0000-data-audit"


def _load(name, filename):
    # The folder name starts with a digit, so load the scripts by file path instead of import.
    spec = importlib.util.spec_from_file_location(name, EXP / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


audit = _load("e0_audit", "audit.py")
check_audit = _load("e0_check_audit", "check_audit.py")

COLUMNS = ["PassengerId", "Survived", "Pclass", "Name", "Sex", "Age",
           "SibSp", "Parch", "Ticket", "Fare", "Cabin", "Embarked"]

# Six made-up passengers. Tickets A, A, B, C, C, C (verify.md AC-3 example).
# Gaps on purpose: Age missing twice, Cabin missing five times, Embarked missing once.
ROWS = [
    ["1", "0", "3", "Person One", "male", "22", "1", "0", "A", "7.25", "", "S"],
    ["2", "1", "1", "Person Two", "female", "38", "1", "0", "A", "71.28", "C1", "C"],
    ["3", "1", "3", "Person Three", "female", "", "0", "0", "B", "7.92", "", "S"],
    ["4", "0", "2", "Person Four", "male", "35", "0", "0", "C", "8.05", "", "Q"],
    ["5", "0", "2", "Person Five", "male", "", "0", "0", "C", "8.46", "", ""],
    ["6", "0", "2", "Person Six", "male", "2", "0", "1", "C", "21.07", "", "S"],
]

# Codes for the made-up file only. The real codes wait for the Kaggle data dictionary.
TEST_CODES = {"Survived": [0, 1], "Pclass": [1, 2, 3], "Sex": ["male", "female"],
              "Embarked": ["C", "Q", "S"]}


def write_csv(path, rows=ROWS, columns=COLUMNS):
    lines = [",".join(columns)] + [",".join(r) for r in rows]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def write_config(path, data_path, *, sha=None, rows=6, columns=COLUMNS, codes=TEST_CODES):
    sha = sha or hashlib.sha256(Path(data_path).read_bytes()).hexdigest()
    text = (
        "seed = 42\n"
        f"data_path = {json.dumps(str(data_path))}\n"
        f"out_dir = {json.dumps(str(path.parent / 'results'))}\n"
        f'expected_sha256 = "{sha}"\n'
        f"expected_rows = {rows}\n"
        f"expected_columns = {json.dumps(columns)}\n"
        'codes_missing_allowed = ["Embarked"]\n'
    )
    if codes:
        text += "[allowed_codes]\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in codes.items())
    path.write_text(text, encoding="utf-8")
    return path


@pytest.fixture
def setup(tmp_path):
    """A valid made-up file and matching config. Returns (data, config, out) paths."""
    data = write_csv(tmp_path / "train.csv")
    cfg = write_config(tmp_path / "config.toml", data)
    return data, cfg, tmp_path / "results"


def run(cfg, data, out):
    return audit.main(["--config", str(cfg), "--data", str(data), "--out", str(out)])


def only_run_dir(out):
    (run_dir,) = list(Path(out).iterdir())
    return run_dir


def edited(rows, row, col, value):
    """Copy of rows with one cell changed."""
    new = [list(r) for r in rows]
    new[row][COLUMNS.index(col)] = value
    return new


# AC-1 columns
def test_columns_valid_passes(setup):
    data, cfg, out = setup
    assert run(cfg, data, out) == 0


@pytest.mark.parametrize("columns, message", [
    (["Survived", "PassengerId"] + COLUMNS[2:], "out of order"),
    (COLUMNS[:-1], "missing columns: ['Embarked']"),
    (COLUMNS + ["Boat"], "extra columns: ['Boat']"),
])
def test_columns_problems_fail(tmp_path, capsys, columns, message):
    rows = [r + ["x"] if len(columns) > len(COLUMNS) else r[: len(columns)] for r in ROWS]
    data = write_csv(tmp_path / "train.csv", rows, columns)
    cfg = write_config(tmp_path / "config.toml", data)
    assert run(cfg, data, tmp_path / "results") == 1
    assert message in capsys.readouterr().out


# AC-2 report
def test_report_rows_and_missing(setup, capsys):
    data, cfg, out = setup
    run(cfg, data, out)
    text = capsys.readouterr().out
    assert "rows: 6" in text
    assert "columns: " + ", ".join(COLUMNS) in text
    assert "Age=2" in text and "Cabin=5" in text and "Embarked=1" in text


def test_report_wrong_row_count_fails(tmp_path, capsys):
    data = write_csv(tmp_path / "train.csv")
    cfg = write_config(tmp_path / "config.toml", data, rows=891)
    assert run(cfg, data, tmp_path / "results") == 1
    assert "check row_count: FAIL" in capsys.readouterr().out


# AC-3 tickets
def test_tickets_counts(setup):
    data, cfg, out = setup
    run(cfg, data, out)
    result = json.loads((only_run_dir(out) / "audit.json").read_text())
    assert result["n_tickets"] == 3
    assert result["n_shared_tickets"] == 2
    assert result["n_passengers_on_shared_tickets"] == 5
    assert result["largest_ticket_group"] == 3


def test_tickets_compared_as_exact_strings():
    import pandas as pd
    # "A" and "a " are different raw strings; cleaning is decided in spec 0003.
    counts = audit.ticket_counts(pd.Series(["A", "a ", "113803", "113803"]))
    assert counts["n_tickets"] == 3 and counts["n_shared_tickets"] == 1


# AC-4 hash
def test_hash_matches_hashlib(setup):
    data, cfg, out = setup
    run(cfg, data, out)
    result = json.loads((only_run_dir(out) / "audit.json").read_text())
    assert result["sha256"] == hashlib.sha256(data.read_bytes()).hexdigest()


def test_hash_upper_case_expected_passes(tmp_path):
    # DATA.md holds Get-FileHash's upper case form; it must still match.
    data = write_csv(tmp_path / "train.csv")
    sha = hashlib.sha256(data.read_bytes()).hexdigest().upper()
    cfg = write_config(tmp_path / "config.toml", data, sha=sha)
    assert run(cfg, data, tmp_path / "results") == 0


def test_hash_wrong_fails(tmp_path, capsys):
    data = write_csv(tmp_path / "train.csv")
    cfg = write_config(tmp_path / "config.toml", data, sha="0" * 64)
    assert run(cfg, data, tmp_path / "results") == 1
    assert "check file_hash: FAIL" in capsys.readouterr().out


# AC-5 values
@pytest.mark.parametrize("rows, check", [
    (edited(ROWS, 1, "PassengerId", "1"), "passenger_id_unique"),
    (edited(ROWS, 0, "Sex", "Male"), "codes_Sex"),
    (edited(ROWS, 0, "Survived", "2"), "codes_Survived"),
    (edited(ROWS, 0, "Pclass", ""), "codes_Pclass"),
])
def test_values_bad_cell_fails(tmp_path, capsys, rows, check):
    data = write_csv(tmp_path / "train.csv", rows)
    cfg = write_config(tmp_path / "config.toml", data)
    assert run(cfg, data, tmp_path / "results") == 1
    assert f"check {check}: FAIL" in capsys.readouterr().out


def test_values_names_unexpected_value(tmp_path, capsys):
    data = write_csv(tmp_path / "train.csv", edited(ROWS, 0, "Sex", "Male"))
    cfg = write_config(tmp_path / "config.toml", data)
    run(cfg, data, tmp_path / "results")
    assert "unexpected values ['Male']" in capsys.readouterr().out


def test_values_missing_embarked_passes(setup, capsys):
    # ROWS already has one empty Embarked cell.
    data, cfg, out = setup
    assert run(cfg, data, out) == 0
    assert "check codes_Embarked: PASS" in capsys.readouterr().out


def test_values_codes_not_recorded_fails(tmp_path, capsys):
    # The real config has no codes until the data dictionary is recorded: must fail loudly.
    data = write_csv(tmp_path / "train.csv")
    cfg = write_config(tmp_path / "config.toml", data, codes=None)
    assert run(cfg, data, tmp_path / "results") == 1
    assert "check allowed_codes_recorded: FAIL" in capsys.readouterr().out


# AC-6 no outcome analysis
def test_no_outcome_keys_and_output(setup, capsys):
    data, cfg, out = setup
    run(cfg, data, out)
    result = json.loads((only_run_dir(out) / "audit.json").read_text())
    assert sorted(result) == sorted(audit.AUDIT_KEYS)
    assert audit.AUDIT_KEYS == ["sha256", "n_rows", "columns", "missing_per_column",
                                "n_tickets", "n_shared_tickets",
                                "n_passengers_on_shared_tickets", "largest_ticket_group",
                                "checks"]
    # Survived may appear only in the column list, the missing count and its pass/fail line.
    for line in capsys.readouterr().out.splitlines():
        if "Survived" in line:
            assert re.match(r"(columns: |missing values per column: |check codes_Survived: )",
                            line), line
    assert "rate" not in json.dumps(result).lower()


# AC-7 run record
def test_record_ok(setup):
    data, cfg, out = setup
    run(cfg, data, out)
    run_dir = only_run_dir(out)
    record = json.loads((run_dir / "run.json").read_text())
    assert record["status"] == "ok" and record["seed"] == 42
    assert record["failed_checks"] == []
    for key in ["config_hash", "git", "versions"]:
        assert key in record
    assert (run_dir / "audit.json").is_file()


def test_record_failed(tmp_path):
    data = write_csv(tmp_path / "train.csv", edited(ROWS, 0, "Sex", "Male"))
    cfg = write_config(tmp_path / "config.toml", data, sha="0" * 64)
    out = tmp_path / "results"
    assert run(cfg, data, out) == 1
    record = json.loads((only_run_dir(out) / "run.json").read_text())
    assert record["status"] == "failed"
    assert record["failed_checks"] == ["codes_Sex", "file_hash"]


# AC-8 train file only
def test_train_only(setup):
    data, cfg, out = setup
    # The folder holds only the made-up train file, and the audit still passes.
    assert sorted(p.name for p in data.parent.glob("*.csv")) == ["train.csv"]
    assert run(cfg, data, out) == 0
    source = (EXP / "audit.py").read_text(encoding="utf-8")
    assert "test.csv" not in source and "gender_submission" not in source


# AC-9 config agrees with DATA.md
def test_data_md_agrees_with_config():
    with open(EXP / "config.toml", "rb") as f:
        cfg = tomllib.load(f)
    data_md = (ROOT / "data" / "DATA.md").read_text(encoding="utf-8")
    assert cfg["expected_sha256"] in data_md
    assert ", ".join(cfg["expected_columns"]) in data_md


# AC-10 raw data untouched
def test_untouched(setup):
    data, cfg, out = setup
    before = data.read_bytes()
    run(cfg, data, out)
    assert data.read_bytes() == before


# AC-11 missing file
def test_missing_file(tmp_path, capsys):
    data = write_csv(tmp_path / "train.csv")
    cfg = write_config(tmp_path / "config.toml", data)
    gone = tmp_path / "nowhere" / "train.csv"
    assert run(cfg, gone, tmp_path / "results") == 1
    text = capsys.readouterr().out
    assert str(gone) in text and "DATA.md" in text


# AC-12 deterministic
def test_deterministic(setup, tmp_path):
    data, cfg, _ = setup
    run(cfg, data, tmp_path / "first")
    run(cfg, data, tmp_path / "second")
    first = (only_run_dir(tmp_path / "first") / "audit.json").read_bytes()
    second = (only_run_dir(tmp_path / "second") / "audit.json").read_bytes()
    assert first == second


# AC-13 check script
def check(cfg, out, run_id):
    return check_audit.main(["--config", str(cfg), "--out", str(out), "--run", run_id])


def test_check_script_ok(setup):
    data, cfg, out = setup
    run(cfg, data, out)
    assert check(cfg, out, only_run_dir(out).name) == 0


def test_check_script_failed_run(tmp_path):
    data = write_csv(tmp_path / "train.csv", edited(ROWS, 0, "Sex", "Male"))
    cfg = write_config(tmp_path / "config.toml", data)
    out = tmp_path / "results"
    run(cfg, data, out)
    assert check(cfg, out, only_run_dir(out).name) == 1


def test_check_script_changed_hash(setup, tmp_path):
    data, cfg, out = setup
    run(cfg, data, out)
    # Same run, but the config now expects another file.
    other = write_config(tmp_path / "other.toml", data, sha="f" * 64)
    assert check(other, out, only_run_dir(out).name) == 1


def test_check_script_extra_key(setup):
    data, cfg, out = setup
    run(cfg, data, out)
    run_dir = only_run_dir(out)
    result = json.loads((run_dir / "audit.json").read_text())
    result["survival_rate"] = 0.5
    (run_dir / "audit.json").write_text(json.dumps(result))
    assert check(cfg, out, run_dir.name) == 1
