import os
from pathlib import Path
import sqlite3
import subprocess
import sys

import pytest

from scripts.sqlite_recovery_lab import exercise, restore, sha, snapshot
from scripts.offline_wheelhouse import inventory

ROOT = Path(__file__).resolve().parents[1]


def test_disposable_recovery():
    result = exercise()
    assert result["synthetic_only"] and result["integrity"]
    assert result["records_recovered"] == 2


def test_restored_coursework_schema_is_readable_by_original_app(tmp_path):
    source = tmp_path / "fixture.db"
    env = dict(os.environ, APP_DATABASE_PATH=str(source))
    subprocess.run([sys.executable, "-m", "flask", "--app", "flask_app", "init-db"],
                   cwd=ROOT, env=env, check=True, capture_output=True, timeout=30)
    with sqlite3.connect(source) as conn:
        conn.execute("INSERT INTO comment(author,body,created_at) VALUES(?,?,?)",
                     ("Fictional CI learner", "Synthetic restoration message", "2026-12-01 00:00:00"))
    backup, restored = tmp_path / "backup.db", tmp_path / "restored.db"
    snapshot(source, backup)
    expected = sha(backup)
    restore(backup, expected, restored)
    with pytest.raises(FileExistsError):
        restore(backup, expected, restored)
    env["APP_DATABASE_PATH"] = str(restored)
    code = ("from flask_app import app; "
            "r=app.test_client().get('/scratchpad'); "
            "assert r.status_code==200 and b'Synthetic restoration message' in r.data")
    subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=env,
                   check=True, capture_output=True, timeout=30)
    with backup.open("ab") as out:
        out.write(b"tamper")
    with pytest.raises(ValueError, match="checksum"):
        restore(backup, expected, tmp_path / "bad.db")
    assert not (tmp_path / "bad.db").exists()


def test_wheel_inventory_detects_changes_and_extra_files(tmp_path):
    wheel = tmp_path / "fixture-1.0-py3-none-any.whl"
    wheel.write_bytes(b"fixture only, never installed")
    first = inventory(tmp_path)
    wheel.write_bytes(b"changed")
    assert inventory(tmp_path) != first
    (tmp_path / "unexpected.txt").write_text("reject")
    with pytest.raises(ValueError):
        inventory(tmp_path)
