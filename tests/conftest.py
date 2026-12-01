"""Point all tests at a disposable database before flask_app is imported."""

import os
import tempfile
from pathlib import Path


_test_database_dir = tempfile.TemporaryDirectory(prefix="lam-portfolio-tests-")
os.environ["APP_DATABASE_PATH"] = str(Path(_test_database_dir.name) / "comments.db")
