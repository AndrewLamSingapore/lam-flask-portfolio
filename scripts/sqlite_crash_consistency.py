"""Isolated process-crash consistency lab; no application or user database access."""
import json
import sqlite3
import subprocess
import sys
import tempfile
from contextlib import closing
from pathlib import Path

def integrity(connection):
    return connection.execute("PRAGMA integrity_check").fetchall() == [("ok",)]

# A fresh interpreter owns each transaction. os._exit skips Python cleanup.
_CHILD = """
import os, sqlite3, sys
db, stage = sys.argv[1:]
c = sqlite3.connect(db)
c.execute('PRAGMA synchronous=FULL')
c.execute('BEGIN IMMEDIATE')
c.execute("INSERT INTO messages VALUES (2, 'fictional message')")
if stage == 'partial':
    os._exit(73)
c.execute("INSERT INTO receipts VALUES (2, 'fictional receipt')")
if stage == 'before_commit':
    os._exit(73)
c.commit()
os._exit(73)
"""


def exercise():
    results = []
    for stage in ("partial", "before_commit", "after_commit"):
        with tempfile.TemporaryDirectory(prefix="flask-crash-fixture-") as directory:
            path = Path(directory) / "fictional.db"
            with closing(sqlite3.connect(path)) as conn:
                mode = conn.execute("PRAGMA journal_mode=WAL").fetchone()[0]
                if mode != "wal":
                    raise RuntimeError("WAL fixture unavailable")
                conn.execute("PRAGMA synchronous=FULL")
                conn.execute("CREATE TABLE messages(id INTEGER PRIMARY KEY, body TEXT NOT NULL)")
                conn.execute("CREATE TABLE receipts(id INTEGER PRIMARY KEY, note TEXT NOT NULL)")
                conn.execute("INSERT INTO messages VALUES (1, 'baseline')")
                conn.execute("INSERT INTO receipts VALUES (1, 'baseline')")
                conn.commit()
            child = subprocess.run([sys.executable, "-c", _CHILD, str(path), stage],
                                   capture_output=True, timeout=15, check=False)
            if child.returncode != 73:
                raise RuntimeError("Child did not reach intentional process exit")
            with closing(sqlite3.connect(path)) as recovered:
                messages = [r[0] for r in recovered.execute("SELECT id FROM messages ORDER BY id")]
                receipts = [r[0] for r in recovered.execute("SELECT id FROM receipts ORDER BY id")]
                valid = integrity(recovered)
            expected = [1, 2] if stage == "after_commit" else [1]
            results.append({"stage": stage, "messages": messages, "receipts": receipts,
                            "integrity": valid, "passed": valid and messages == receipts == expected})
    return {"synthetic_only": True, "cases": results,
            "all_passed": all(row["passed"] for row in results),
            "limitations": "Controlled process exit on local disposable SQLite WAL only; "
                           "not power-loss, filesystem, live database or disaster recovery certification."}


if __name__ == "__main__":
    result = exercise()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["all_passed"] else 1)
