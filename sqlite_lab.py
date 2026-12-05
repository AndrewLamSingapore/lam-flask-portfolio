"""Bounded, anonymous SQLite teaching exercise. Never opens the coursework database."""
from contextlib import closing
import sqlite3

SCENARIOS = {
    "commit": "Commit a fictional record",
    "rollback": "Roll back a fictional record",
    "constraint": "Reject a duplicate key",
}


def run_lab(scenario: str) -> dict:
    if scenario not in SCENARIOS:
        raise ValueError("Unknown lab scenario")
    with closing(sqlite3.connect(":memory:")) as conn:
        conn.execute("CREATE TABLE demo (id INTEGER PRIMARY KEY, label TEXT NOT NULL)")
        conn.execute("INSERT INTO demo VALUES (?, ?)", (1, "Original fictional record"))
        conn.commit()
        initial = conn.execute("SELECT COUNT(*) FROM demo").fetchone()[0]
        conn.execute("BEGIN")
        if scenario == "constraint":
            try:
                conn.execute("INSERT INTO demo VALUES (?, ?)", (1, "Duplicate fictional record"))
            except sqlite3.IntegrityError:
                conn.rollback()
                outcome = "Duplicate key rejected"
            else:
                raise AssertionError("Expected database constraint to reject duplicate")
        else:
            conn.execute("INSERT INTO demo VALUES (?, ?)", (2, "New fictional record"))
            if scenario == "commit":
                conn.commit()
                outcome = "Transaction committed"
            else:
                conn.rollback()
                outcome = "Transaction rolled back"
        rows = conn.execute("SELECT id, label FROM demo ORDER BY id").fetchall()
        return {"initial": initial, "final": len(rows), "rows": rows, "outcome": outcome}
