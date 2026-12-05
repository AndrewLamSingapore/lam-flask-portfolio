"""Disposable SQLite recovery exercise, not a live database backup utility.

Creates only fictional records in a temporary directory. No production paths,
credentials, arbitrary SQL, external services or user records are accepted.
"""
import hashlib
import json
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile


def integrity(connection):
    return connection.execute("PRAGMA integrity_check").fetchall() == [("ok",)]


def snapshot(source, target):
    # Internal exercise helper. Refuse any existing target, including symlinks.
    with target.open("xb"):
        pass
    try:
        with closing(sqlite3.connect(source.as_uri() + "?mode=ro", uri=True)) as original:
            with closing(sqlite3.connect(target)) as dest:
                original.backup(dest)
                if not integrity(dest):
                    raise ValueError("SQLite integrity check failed")
    except Exception:
        target.unlink(missing_ok=True)
        raise


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def restore(snapshot_path, expected, destination):
    if sha(snapshot_path) != expected:
        raise ValueError("Snapshot checksum mismatch")
    snapshot(snapshot_path, destination)


def exercise():
    with tempfile.TemporaryDirectory(prefix="portfolio-recovery-fixture-") as work:
        root = Path(work)
        source, backup, restored = (root / name for name in ("fixture.db", "backup.db", "restored.db"))
        with closing(sqlite3.connect(source)) as conn:
            conn.execute("CREATE TABLE demo(id INTEGER PRIMARY KEY, label TEXT NOT NULL)")
            conn.execute("INSERT INTO demo VALUES (1, 'Original fictional record')")
            conn.commit()
            conn.execute("PRAGMA journal_mode=WAL")
            conn.execute("INSERT INTO demo VALUES (2, 'Committed fictional record')")
            conn.commit()
            snapshot(source, backup)
            expected = sha(backup)
            conn.execute("DELETE FROM demo")
            conn.commit()
        restore(backup, expected, restored)
        with closing(sqlite3.connect(restored)) as conn:
            rows = conn.execute("SELECT id,label FROM demo ORDER BY id").fetchall()
            valid = integrity(conn)
        assert rows == [(1, "Original fictional record"), (2, "Committed fictional record")]
        return {"synthetic_only": True, "records_recovered": len(rows), "integrity": valid,
                "backup_sha256": expected, "scope": "disposable SQLite recovery, no coursework data"}


if __name__ == "__main__":
    print(json.dumps(exercise(), indent=2))
