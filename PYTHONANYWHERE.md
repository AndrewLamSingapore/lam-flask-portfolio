# Deploy Mini Project A on PythonAnywhere

This guide uses the **free Beginner account** and the classic **Web** tab workflow. It assumes your project is named `lam-flask-portfolio`, which is the folder in the download.

## 1 — Create your account

1. Open **https://www.pythonanywhere.com/** and create a free Beginner account.
2. Verify your email if prompted and sign in.
3. Remember your PythonAnywhere username. The examples below use `YOUR_USERNAME`: replace it everywhere with your own username.

As of December 2026, PythonAnywhere says new free accounts have **one web app**, **512 MiB storage**, and a **one-month website expiry** that you can renew by logging in and clicking the renewal button. New free accounts do not get MySQL; this project uses **SQLite** instead.

## 2 — Upload your project ZIP

1. Open the **Files** tab on PythonAnywhere.
2. Upload the downloaded `lam-flask-portfolio.zip` file into `/home/YOUR_USERNAME/`.
3. Open **Consoles** → **Bash**.
4. Run:

```bash
cd ~
unzip lam-flask-portfolio.zip
cd lam-flask-portfolio
ls
```

You should see `flask_app.py`, `requirements.txt`, `templates`, and `static`. If `unzip` asks whether to replace an existing file, consider whether you are updating an old copy before confirming.

**Alternative Git approach:** If you pushed the code to a GitHub repository, `git clone https://github.com/YOUR_GITHUB_USERNAME/lam-flask-portfolio.git` from your home directory instead of uploading the ZIP. For a first deployment, the ZIP route is simplest and works without connecting accounts.

## 3 — Create a virtual environment

The Python version must match the version you select later for your web app. The following is an **example for Python 3.12**; if PythonAnywhere offers a different version, use that version consistently.

```bash
mkvirtualenv --python=python3.12 lam-portfolio-env
cd ~/lam-flask-portfolio
python -m pip install -r requirements.txt
```

You can return to the virtual environment in later Bash consoles using `workon lam-portfolio-env`.

## 4 — Create the SQLite database

In the same Bash console, with the virtual environment active:

```bash
cd ~/lam-flask-portfolio
python -m flask --app flask_app init-db
```

Expected output includes something like:

```text
Database ready: /home/YOUR_USERNAME/lam-flask-portfolio/instance/comments.db
```

This is the replacement for the lecturer's MySQL instructions. Behind the scenes it calls `db.create_all()` within Flask's application context.

For upgrades, back up the existing database and rerun `init-db` before reloading the application; this adds the login-attempt table without deleting comments or users. Keep the same private `SECRET_KEY` across workers. Login requests are limited to 20 per minute per server-observed address, using pseudonymized short-lived SQLite counters. Shared proxy addresses may share a limit; confirm the host's trusted client-address handling before deployment. Do not trust arbitrary forwarded headers. This is a bounded coursework safeguard, not distributed abuse protection.

If you want to reproduce the lecturer's explicit Python REPL exercise, open `python` from this same folder and run:

```python
from flask_app import app, db
with app.app_context():
    db.create_all()
```

Press `Ctrl+D` to exit the Python prompt. Do not paste Python statements into Bash directly.

The SQLite file is private server-side storage; you **do not** need to configure a separate database in the PythonAnywhere Databases tab.

## 5 — Create your Flask website

1. Go to PythonAnywhere **Web** → **Add a new web app**.
2. Choose your PythonAnywhere domain (normally `YOUR_USERNAME.pythonanywhere.com`).
3. Choose **Manual configuration**, not the Flask quickstart; you already have your own code.
4. Choose the **same Python version** you used for the virtual environment.
5. On the Web tab, find **Virtualenv** and enter:

```text
/home/YOUR_USERNAME/.virtualenvs/lam-portfolio-env
```

6. Find **Code** → **WSGI configuration file** (its path usually begins `/var/www/`). Click to edit it. Replace the sample app configuration with:

```python
import os
import sys

project_home = '/home/YOUR_USERNAME/lam-flask-portfolio'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Never share this value publicly or commit it to Git.
os.environ['SECRET_KEY'] = 'REPLACE_WITH_A_LONG_RANDOM_SECRET'
os.environ['SESSION_COOKIE_SECURE'] = '1'

# Optional: set real personal contact details.
os.environ['PORTFOLIO_NAME'] = 'Lam'
# os.environ['PORTFOLIO_LINKEDIN'] = 'https://www.linkedin.com/in/YOUR-PROFILE/'
# os.environ['PORTFOLIO_EMAIL'] = 'you@example.com'

from flask_app import app as application
```

Before saving, generate a secret in a Bash console:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the generated value into `REPLACE_WITH_A_LONG_RANDOM_SECRET` in the WSGI file. That WSGI file lives in your PythonAnywhere account and is **not** part of the project Git repository. Do not copy it into your public source code.

7. Save the WSGI file.

## 6 — Configure the static assets

In the **Static files** section on the Web tab, add this mapping if PythonAnywhere has not created it for you:

| URL | Directory |
| --- | --- |
| `/static/` | `/home/YOUR_USERNAME/lam-flask-portfolio/static/` |

This serves the portfolio's stylesheet, JavaScript, and SVG icon. A mismatch here commonly makes the website look unstyled.

## 7 — Reload and test

1. Return to the Web tab and click the large **Reload** button.
2. Open `https://YOUR_USERNAME.pythonanywhere.com/` in your browser.
3. Confirm the Home, About, Selected Work, Toolkit, Guestbook, and Contact sections appear.
4. Enter a name and message in the Guestbook. Click **Post message**.
5. Reload the page: your message should still appear. This demonstrates that **SQLite persistence works**.
6. Confirm mobile navigation works on a narrow screen.
7. Visit `/some-page-that-does-not-exist` to see the custom 404 page.

If you get an error, use **Web → Error log** and **Server log**. A blank/unstyled page often means the static mapping is wrong; `ModuleNotFoundError` often means the virtualenv or `sys.path` is wrong; `no such table: comment` means you need to initialise the database; `attempt to write a readonly database` means the SQLite folder/file permissions are wrong.

## 8 — Update your site later

When you make code changes, either upload the changed project files again or pull from your GitHub repository (if configured), then click **Reload** on the Web tab. Existing messages remain in `instance/comments.db` as long as you **do not delete or overwrite that file**.

For optional real contact details, edit the PythonAnywhere WSGI file, uncomment the appropriate values, save, and reload.

## 9 — Submit the assignment

The Canvas screenshots show **Submitting: a website URL**, so submit the **public HTTPS URL**. Do not submit your PythonAnywhere dashboard link or a local `127.0.0.1` link.

Example format:

```text
https://YOUR_USERNAME.pythonanywhere.com/
```

### Final checklist

- [ ] Free PythonAnywhere account created.
- [ ] Public Flask website opens without errors.
- [ ] Website has your name and a brief personal introduction.
- [ ] Portfolio shows projects and skills.
- [ ] SQLite database was initialised.
- [ ] Posting a comment saves it and it survives refresh.
- [ ] Git repository initialised and at least one commit made.
- [ ] Optional: genuine LinkedIn profile link added.
- [ ] Public website URL submitted on Canvas.

### References

- [PythonAnywhere: Setting up Flask applications](https://help.pythonanywhere.com/pages/Flask/)
- [PythonAnywhere: Web app basics](https://help.pythonanywhere.com/pages/WebAppBasics/)
- [PythonAnywhere: Free account features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures)
- [PythonAnywhere: Database options](https://help.pythonanywhere.com/pages/KindsOfDatabases)
- [PythonAnywhere: Uploading files](https://help.pythonanywhere.com/pages/UploadingAndDownloadingFiles/)

**Note:** A free account is intended for small educational/demo sites. PythonAnywhere recommends a server database rather than SQLite for busy production apps, so treat this as a coursework deployment.
