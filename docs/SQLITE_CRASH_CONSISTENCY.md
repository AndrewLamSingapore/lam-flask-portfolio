# Independent process-crash consistency laboratory

This separate post-submission teaching experiment uses fresh, temporary fictional SQLite WAL databases. It does not import Flask, open the coursework database, change its schema, or use a live account. A child interpreter begins one transaction containing a fictional message and its receipt; it exits abruptly without Python cleanup after the first write, after both writes but before commit, or after commit. The parent opens the disposable database and checks SQLite integrity and exact paired record identifiers. Uncommitted work must disappear; committed work must survive. The existing backup/restore and local-wheel inventory labs remain unchanged.

Run from repository root:
```sh
python3 scripts/sqlite_crash_consistency.py
python -m pytest -q tests/test_sqlite_crash_consistency.py
```

The existing pytest workflow discovers the new test. The three cases model process termination, not sudden power loss, disk corruption, concurrent production load, or disaster recovery. Passing does not demonstrate atomicity of the existing Flask routes or production security. The submitted coursework, live PythonAnywhere deployment, credentials, and user records remain untouched. No grade or independent acceptance claim.
