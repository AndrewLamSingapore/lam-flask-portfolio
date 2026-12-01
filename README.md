# Lam's Flask Portfolio — Mini Project A

[**Open the live Flask portfolio**](https://lamportfolio.pythonanywhere.com/) · [**Inspect the source**](https://github.com/AndrewLamSingapore/lam-flask-portfolio)

The site is publicly hosted on PythonAnywhere with a live SQLite-backed guestbook. Treat the guestbook as a coursework demonstration: do not include private contact information or sensitive details in public messages.

A responsive, single-page portfolio with a **working guestbook** backed by **SQLite**. Built for the class assignment *Portfolio Website and Simple Web App in Python using Flask*.

![Project overview](docs/project-preview.svg)

## What you get

- Home, About, Selected Work, Toolkit, Guestbook, and Contact sections.
- Editable portfolio name and optional LinkedIn/email links.
- Responsive design, keyboard-friendly navigation, and a mobile menu.
- Public comment form that saves messages using Flask-SQLAlchemy and SQLite.
- Input validation, CSRF protection, a bot honeypot, HTML escaping, and security headers.
- Git configuration, automatic tests, and step-by-step PythonAnywhere deployment.

The VELYQUA section is intentionally described as an **exploration**. Replace or expand the content before claiming completed projects or achievements.

## Project files

```text
lam-flask-portfolio/
├── flask_app.py               # Flask routes, SQLite model, guestbook logic
├── wsgi.py                    # WSGI import example
├── requirements.txt           # Runtime dependencies
├── requirements-dev.txt       # Runtime + pytest
├── templates/
│   ├── base.html              # Shared header/footer
│   ├── index.html             # Portfolio and live guestbook
│   └── 404.html               # Custom error page
├── static/
│   ├── css/styles.css         # Responsive design
│   ├── js/main.js             # Mobile nav + character counter
│   └── favicon.svg
├── tests/test_app.py          # Automated checks
├── PYTHONANYWHERE.md          # Complete deployment guide
├── .env.example               # Optional environment settings reference
└── .gitignore                 # Keeps secrets and database out of Git
```

## Run it on your own computer

From the project folder:

```bash
python -m venv .venv
```

On macOS/Linux, activate with `source .venv/bin/activate`; on Windows PowerShell, use `.venv\Scripts\Activate.ps1`.

Then:

```bash
python -m pip install -r requirements-dev.txt
python -m flask --app flask_app init-db
python -m flask --app flask_app run
```

Open **http://127.0.0.1:5000**. Visit the Guestbook section and post a message. The app creates the file `instance/comments.db` to save messages.

For local testing only, you may use `python flask_app.py`. PythonAnywhere does **not** use `app.run()` to serve your site; it uses its own WSGI entry point.

## Run the tests

```bash
python -m pytest -q
```

Tests verify that the portfolio renders, comments persist, validation works, HTML is escaped, CSRF prevents unauthorised posts, and essential security headers are set.

## Run the same app in Docker

The optional Docker version uses a non-root Gunicorn server, initializes SQLite on
startup and persists guestbook messages in a named volume. See **[DOCKER.md](DOCKER.md)**
for Windows/macOS/Linux setup, the private session key, smoke tests and safe
shutdown. It runs independently of PythonAnywhere.

To publish a second, HTTPS-enabled container instance with a persistent SQLite
guestbook, follow **[RAILWAY.md](RAILWAY.md)** for Railway's GitHub connection,
service variables, volume and public domain settings.

## Personalise your content

| Change | Where |
| --- | --- |
| Portfolio name | Environment variable `PORTFOLIO_NAME` (defaults to Lam) |
| Bio, featured projects, skills | `templates/index.html` |
| Colours, spacing, fonts | `static/css/styles.css` |
| Real LinkedIn profile | `PORTFOLIO_LINKEDIN` (full `https://...` URL) |
| Email contact | `PORTFOLIO_EMAIL` |
| SQLite file | `APP_DATABASE_PATH` (optional absolute path) |

Optional contact links are hidden until you configure real values. The guestbook is available either way.

### Set optional local settings

These examples work on macOS/Linux Bash (Windows PowerShell uses `$env:VARIABLE="value"`):

```bash
export PORTFOLIO_NAME="Lam"
export PORTFOLIO_LINKEDIN="https://www.linkedin.com/in/YOUR-PROFILE/"
export PORTFOLIO_EMAIL="you@example.com"
```

For a stable session secret across restarts, also set `SECRET_KEY` to a securely generated random value. A random secret is created automatically when unset, but it changes at restart and logs visitors out. The `.env.example` file is only a reference: this project does **not** automatically load `.env` files.

## Git & GitHub: fulfil Task A

Run these commands **inside `lam-flask-portfolio`**:

```bash
git init
git branch -M main
git add .
git commit -m "Build Flask portfolio with SQLite guestbook"
git status
```

`git status` should say your working tree is clean. To back up your code to GitHub, create a new *empty* repository called `lam-flask-portfolio` in your own GitHub account, then:

```bash
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/lam-flask-portfolio.git
git push -u origin main
```

Replace the placeholder with your real username. GitHub may prompt for browser authentication or an appropriate token; do not paste passwords or tokens into files. **Never commit `instance/comments.db`, `.env`, or private API keys.** The `.gitignore` already excludes them.

## Deploy the site for your lecturer

Follow **[PYTHONANYWHERE.md](PYTHONANYWHERE.md)**. It includes the upload route, virtual environment, database creation, WSGI configuration, static file mapping, troubleshooting, and a final submission checklist.

You will submit your personal public URL, for example `https://YOUR_USERNAME.pythonanywhere.com/`, in the Canvas assignment. The URL is an example; your site is not live until you complete deployment.

## Notes for class

- SQLite is appropriate for this small coursework site. PythonAnywhere warns that it is not a good choice for busy, multi-worker production websites.
- This guestbook is public. Avoid publishing private contact details in comments; for a public long-term site, add moderation or disable the form when you no longer need it for coursework.
- `db.create_all()` creates missing tables; it is **not** a database schema-migration system. Back up existing comments before structural changes.
- If you edit the code on PythonAnywhere, click **Reload** in the **Web** tab to apply the changes.

## License

This starter project is provided for learning and customisation. Replace placeholder content with information you want to make public.
