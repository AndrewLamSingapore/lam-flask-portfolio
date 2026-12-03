# Mini Project B — Web App with Database
Continuation of Part A for the Cloud Support & DevOps coursework. Submission deadline shown in Canvas: 11 December 2026, 11 pm Singapore time.

## Assignment coverage
- Task A: /login validates a username and stored Werkzeug password hash; session is cleared and recreated at login. POST /logout clears the session and requires CSRF.
- Task B: POST /comments looks up the authenticated user in the database before checking CSRF or accepting data. Anonymous direct POST requests receive HTTP 403. Author is derived from the authenticated account, not a submitted name.
- Bonus A: / is the customised portfolio introduction; /scratchpad is a separate public reading page with authenticated posting.
- Bonus B: the create-user CLI prompts for the lecturer-specified tester username password. Create that account on the deployment host only; never commit its password or database. It is a known coursework credential, so never reuse it elsewhere or treat the demo as private.
- SQLite remains the existing Part A database. The supplied screenshots show MySQL and migration examples; confirm with the lecturer if MySQL is mandatory. The additive SQLite upgrade preserves existing comments, marking their authors as legacy/unverified; new comments reference a user ID and record a timestamp.

## Update existing PythonAnywhere app
Use the existing Web tab configuration. First check the WSGI project directory, virtualenv name and APP_DATABASE_PATH (if set). These must match the Bash commands below. The example assumes the Part A guide's paths and a Git checkout. Stop if git status shows unexpected local modifications, or if the deployed folder is not a Git checkout; do not overwrite or delete the existing project or database.

In a PythonAnywhere Bash console:
```bash
cd ~/lam-flask-portfolio
workon lam-portfolio-env
git status --short
git remote -v
```
If your deployment uses a different folder or environment, use the actual values from the Web tab. If APP_DATABASE_PATH is configured in WSGI, export the same path in Bash before the next step. Backup the live database using SQLite's backup API (works with an active database):
```bash
python - <<'PY'
import os, sqlite3
from pathlib import Path
from datetime import datetime, timezone
p=Path(os.environ.get("APP_DATABASE_PATH","instance/comments.db")).expanduser().resolve()
if not p.is_file():
    raise SystemExit(f"Database not found: {p}; check the WSGI settings")
backup=p.with_name("comments-part-a-"+datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")+".db")
with sqlite3.connect(p.as_uri()+"?mode=ro",uri=True) as source, sqlite3.connect(backup) as target:
    source.backup(target)
backup.chmod(0o600)
print("Private backup:",backup)
PY
```
Once the Part B PR is merged to main and checks pass:
```bash
git switch main
git pull --ff-only origin main
python -m pip install -r requirements.txt
python -m flask --app flask_app init-db
python -m flask --app flask_app create-user tester
```
At the password and confirmation prompts, enter the exact coursework password from Canvas. If the account already exists, no password is overwritten; verify the existing account or ask the instructor before changing it. No password is typed into the shell command. Ensure WSGI uses a private, stable random SECRET_KEY and SESSION_COOKIE_SECURE=1; retain existing values when already configured. Keep the backup and database outside static directories and Git. If the migration fails, do not delete the database.

Go to PythonAnywhere Web and click Reload for the existing site. See PYTHONANYWHERE.md for the original Part A WSGI and virtualenv setup. Do not create a second web app.

## Acceptance before submission
1. Open the public HTTPS root, verify portfolio and Scratchpad navigation.
2. Open /scratchpad signed out. Confirm existing comments remain visible; posting form is absent.
3. Open /login. Try a wrong password; verify generic error.
4. Sign in as the coursework tester. Post one non-sensitive coursework test comment, refresh and confirm author and timestamp.
5. Log out. Confirm posting is unavailable. The automated tests verify direct anonymous requests cannot write even with a valid anonymous CSRF token.
6. Submit the existing public root URL, https://lamportfolio.pythonanywhere.com/, only after the live checks pass. Share demo credentials through the school's private submission channel if needed; remove the known demo account after assessment (the instructor may need access until grading is done). Do not upload your database, WSGI secret or password hashes.
7. Local/CI checks: install requirements-dev.txt, then python -m pytest -q. The conftest points tests at a disposable database. Migration test uses a separate temporary legacy database.

## Learning notes
Authentication establishes who a user is; authorisation checks what they can do. Password hashes are one-way verifiers, not encrypted passwords. CSRF validates form origin within a session and is not a replacement for login. SQLite stores the original comments plus users and nullable user references. The demo is not hardened for production: known test credentials, public comments and no distributed login throttling. No live deployment, grading or instructor acceptance is claimed by this source guide.
