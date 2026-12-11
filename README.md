# Lam's Flask Portfolio — Mini Project B: Web App with Database

> 简体中文：[README.zh-CN.md](README.zh-CN.md)

## First-time visitor

This is a Flask and SQLite coursework demonstration of web development, authentication and database persistence. It is not Andrew Lam's canonical professional portfolio.

[Open coursework demo](https://lamportfolio.pythonanywhere.com/) · [Read the assignment guide](MINI_PROJECT_B.md) · [Professional portfolio](https://authority-engine-app.vercel.app/)

**What is established:** The submitted coursework and later learning extensions have separate deployment and grading status; never enter sensitive data into the public guestbook.

[Browse the complete portfolio](https://github.com/AndrewLamSingapore#selected-projects).


[**Open the published Flask demo**](https://lamportfolio.pythonanywhere.com/) · [**Inspect the source**](https://github.com/AndrewLamSingapore/lam-flask-portfolio)

This coursework repository links to a PythonAnywhere deployment with a SQLite-backed guestbook. On 3 December 2026 the learner demonstrated the live PythonAnywhere scratchpad, authenticated posting and preserved Part A comment, and reported submitting the assignment. Grading remains pending. Never include private contact information or sensitive details in public guestbook messages.

A responsive public portfolio introduction and separate authenticated scratchpad backed by **SQLite**. Built for the class assignment *Portfolio Website and Simple Web App in Python using Flask*.

![Project overview](docs/project-preview.svg)

<!-- portfolio-public-update-20261202 -->
## Independent SQLite learning extension

The proposed `/database-lab` route demonstrates real commit, rollback and primary-key constraint behaviour in a fresh in-memory database. It accepts only fixed fictional scenarios, not arbitrary SQL, and never writes to the coursework guestbook. No account or external AI service is required for the lab. Run the existing local Flask setup, open `http://127.0.0.1:5000/database-lab`, and run `python -m pytest -q`. This extension is separate from the submitted coursework milestone and has not been deployed to PythonAnywhere.

## Public verification pathway

[Portfolio public Trust Centre](https://authority-engine-app.vercel.app/about#trust) · [Dated public browser audit history](https://github.com/AndrewLamSingapore/authority-engine/actions/workflows/live-public-browser-evidence.yml) · [Ecosystem evidence profile](https://github.com/AndrewLamSingapore).

Authority Engine's live browser evidence pipeline captures its public production surface using Chromium and WebKit. Its permanent navigation and recurring checks are tracked in [PR #181](https://github.com/AndrewLamSingapore/authority-engine/pull/181). These links are a shared discovery pathway, not a claim that this repository's latest deployed revision was tested by that pipeline. Inspect the owning project's source, current CI and deployment separately. No private data, runtime authority or product ownership is transferred.

## How it works — public engine and evidence

**Flask and SQLite coursework — template rendering, validated public guestbook and deployment exercises.**

**Decision/data flow:** Browser request → hashed-password authentication → session and user lookup → server-side authorisation → CSRF and input validation → SQLite comment persistence → escaped template response.

**Inspect the implementation:** [Flask app](flask_app.py), [template](templates/index.html), [tests](tests/test_app.py), [container guide](DOCKER.md), [deployment](PYTHONANYWHERE.md).

**Reproduce and understand the limits:** Run `python -m pytest -q` after following the documented setup. Coursework, not the canonical portfolio or a production-scale backend. Guestbook is public; never enter sensitive information. The learner's live browser evidence is recorded below; independent runtime verification and final live logout evidence remain separate.

[Public CI history](https://github.com/AndrewLamSingapore/lam-flask-portfolio/actions) · [Reviewed source](https://github.com/AndrewLamSingapore/lam-flask-portfolio/tree/c74733c6781c51be4e9ce47b6cd5c5cb5c06a87e). Source, CI, deployment and independent outcomes are distinct. Keep credentials, private database contents and session material outside public source.

## Wider portfolio

This repository remains an independent Flask and SQLite coursework demonstration, not the canonical professional portfolio. Explore the [current professional portfolio](https://authority-engine-app.vercel.app/), [GitHub project directory and release register](https://github.com/AndrewLamSingapore/AndrewLamSingapore#my-work-and-study-journey), or [LinkedIn profile](https://www.linkedin.com/in/lam-teck-sing-andrew-79886719/). The Part B deployment was demonstrated by the learner on 3 December 2026.
<!-- /portfolio-public-update-20261202 -->

## Mini Project B

[**Part B upgrade and PythonAnywhere submission guide**](MINI_PROJECT_B.md) — login/logout, hashed user passwords, server-side authorisation, separate scratchpad, and an interactive user-creation command. Existing Part A comments are preserved through an additive database upgrade. For a new installation, run the upgrade and create the assigned test account on the host before submitting. The original Part A deployment instructions are retained as historical setup context; follow the Part B guide for updates.

## Coursework milestone — 3 December 2026

- [Merged Part B implementation](https://github.com/AndrewLamSingapore/lam-flask-portfolio/pull/7), revision `c74733c6781c51be4e9ce47b6cd5c5cb5c06a87e`.
- [Successful regression and Docker persistence workflow](https://github.com/AndrewLamSingapore/lam-flask-portfolio/actions/runs/47010960505) on the reviewed PR head.
- Learner-provided console and browser evidence: existing SQLite backup, schema upgrade, coursework user creation, successful login and authenticated comment with a username and timestamp, and preserved original Part A comment.
- Assignment submitted to the school on 3 December 2026, as reported by the learner. Grade, lecturer acceptance of SQLite and final live logout/refresh checks are not established here.
- AI-assisted coursework; no production security certification or independent authorship claim. Known coursework account credentials are not published; remove or disable the demo account after grading, with instructor access requirements respected.

[Portfolio](https://lamportfolio.pythonanywhere.com/) · [Scratchpad](https://lamportfolio.pythonanywhere.com/scratchpad) · [Login](https://lamportfolio.pythonanywhere.com/login)

## What you get

- Home, About, Selected Work, Toolkit, Guestbook, and Contact sections.
- Editable portfolio name and optional LinkedIn/email links.
- Responsive design, keyboard-friendly navigation, and a mobile menu.
- Authenticated scratchpad comment form that saves messages using Flask-SQLAlchemy and SQLite.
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

Open **http://127.0.0.1:5000**. Run `python -m flask --app flask_app create-user learner` in another console, choose a private test password, then sign in at `/login` and post a message at `/scratchpad`. The app creates the file `instance/comments.db` to save messages.

For local testing only, you may use `python flask_app.py`. PythonAnywhere does **not** use `app.run()` to serve your site; it uses its own WSGI entry point.

## Run the tests

```bash
python -m pytest -q
```

Tests cover authentication, logout, server-side authorisation, CSRF, validation, escaping, persistence, account creation and preservation of Part A data. The database used by tests is disposable.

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
export PORTFOLIO_LINKEDIN="https://www.linkedin.com/in/lam-teck-sing-andrew-79886719/"
export PORTFOLIO_EMAIL="you@example.com"
```

For a stable session secret across restarts, also set `SECRET_KEY` to a securely generated random value. A random secret is created automatically when unset, but it changes at restart and logs visitors out. The `.env.example` file is only a reference: this project does **not** automatically load `.env` files.

## Git and GitHub

This coursework project is already public at [AndrewLamSingapore/lam-flask-portfolio](https://github.com/AndrewLamSingapore/lam-flask-portfolio). Clone the existing repository rather than creating another copy:

```bash
git clone https://github.com/AndrewLamSingapore/lam-flask-portfolio.git
cd lam-flask-portfolio
git status
```

Keep local guestbook data and credentials out of Git. **Never commit `instance/comments.db`, `.env`, or private API keys.** The `.gitignore` excludes these files.

## Deployment and maintenance

The [PythonAnywhere deployment](https://lamportfolio.pythonanywhere.com/) is the published coursework destination. See [PYTHONANYWHERE.md](PYTHONANYWHERE.md) for the WSGI, virtual environment, SQLite, static-file and maintenance instructions. Verify the endpoint and guestbook before presenting them as currently available.

## Technical limitations

- SQLite is appropriate for this small coursework site. PythonAnywhere warns that it is not a good choice for busy, multi-worker production websites.
- This guestbook is public. Avoid publishing private contact details in comments; for a public long-term site, add moderation or disable the form when you no longer need it for coursework.
- `db.create_all()` creates missing tables; it is **not** a database schema-migration system. Back up existing comments before structural changes.
- If you edit the code on PythonAnywhere, click **Reload** in the **Web** tab to apply the changes.

## License

This starter project is provided for learning and customisation. Replace placeholder content with information you want to make public.

## Cinematic experience standard

[Shared Authority cinematic design standard](https://github.com/AndrewLamSingapore/authority-engine/blob/main/docs/CINEMATIC-STANDARD.md) · [Cinematic showcase source](https://github.com/AndrewLamSingapore/authority-engine/blob/main/src/pages/CinematicShowcase.jsx).

The coursework interface remains responsive and accessible; the [SVG project preview](docs/project-preview.svg) is a suitable lightweight visual aid. Use cinematic presentation only on the public portfolio surface, not in guestbook input or moderation. The GitHub source and externally hosted PythonAnywhere deployment are separate publication targets.

<!-- portfolio-cinematic-alignment-20261202 -->
## The wider journey — from experience to possibility

Flask and SQLite coursework supporting the applied cloud learning journey. This is one chapter in Andrew Lam's wider work connecting operations experience, applied AI, scientific curiosity and ongoing cloud engineering learning.

[Follow the cinematic journey](https://authority-engine-app.vercel.app/cinematic) · [Inspect operating evidence](https://authority-engine-app.vercel.app/evidence) · [Explore the complete GitHub portfolio](https://github.com/AndrewLamSingapore) · [Connect on LinkedIn](https://www.linkedin.com/in/lam-teck-sing-andrew-79886719/)

Authority Engine's updated cinematic journey has merged and its Maxwell V2 revision was confirmed READY. Genesis V1–V7 remains a source candidate with a hosting gate; deployment and independent acceptance remain separate. Each product retains ownership of its source, data, runtime and release gates. No new private integration, commercial availability or verified outcome is implied by this narrative alignment.
<!-- /portfolio-cinematic-alignment-20261202 -->

## Independent installation and database recovery / 独立安装与恢复

This source candidate adds a platform-specific wheelhouse acquisition and integrity inventory. Acquire reviewed binary wheels for the destination Python/OS/architecture while network access is available. Keep the wheelhouse and trusted manifest on a separate private backup medium. On a clean Python environment, verify the manifest before installing explicit local wheel paths with no index or dependency downloads.

```sh
python -m pip download --only-binary=:all: --dest wheelhouse -r requirements-dev.txt
python scripts/offline_wheelhouse.py record --directory wheelhouse --manifest wheelhouse.json
python scripts/offline_wheelhouse.py verify --directory wheelhouse --manifest wheelhouse.json
python -m venv .venv-recovery
# Activate the new virtual environment first (Windows or Linux).
python -m pip --disable-pip-version-check install --no-index --no-deps wheelhouse/*.whl
python -m pip check
python -m pytest -q
python scripts/sqlite_recovery_lab.py
```

The wildcard command is for Bash; in PowerShell use `$wheels = (Get-ChildItem wheelhouse -Filter *.whl).FullName` followed by `python -m pip --disable-pip-version-check install --no-index --no-deps $wheels`. Keep wheelhouse directories outside Git. A manifest records the actual acquired bytes, not a universal reproducible version lock or publisher signature. Different operating systems and Python versions require separate acquisition. Network-disabled machine testing remains separate; CI installs only explicitly listed local wheels, but does not disable the machine network. The existing Docker build still needs its base image and dependencies during acquisition.

The SQLite exercise uses the standard-library online backup API with fictional records, including committed WAL content. A separate disposable application-schema fixture is restored and read through the original Flask scratchpad route. A corrupt backup or existing destination is rejected. This is not a utility for exporting the live coursework database. Do not run these exercises against PythonAnywhere's database, publish account hashes or copy private guestbook records into Git. The original Part B submission, deployed data and account settings are unchanged.

中文：先获取并校验适用于目标平台的依赖包，再从本地安装。数据库恢复仅使用虚构测试记录，不访问已提交作业的线上数据库。


## Technical interview and independent reproduction

[Technical assessment, reproduction exercise and reviewer criteria](TECHNICAL_ASSESSMENT.md). Independent execution and interview results are not yet certified.
