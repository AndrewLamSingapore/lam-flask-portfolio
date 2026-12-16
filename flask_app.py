"""Lam's Flask portfolio and SQLite-backed scratchpad (Mini Project B)."""

from __future__ import annotations

import hmac
import os
import secrets
from datetime import datetime, timezone
from pathlib import Path
from time import time

import click
from sqlalchemy import inspect, text
from sqlalchemy.dialects.sqlite import insert
from werkzeug.security import generate_password_hash, check_password_hash
from flask import Flask, abort, flash, g, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlite_lab import SCENARIOS, run_lab


BASE_DIR = Path(__file__).resolve().parent
INSTANCE_DIR = BASE_DIR / "instance"
INSTANCE_DIR.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
database_path = Path(os.environ.get("APP_DATABASE_PATH", INSTANCE_DIR / "comments.db")).expanduser().resolve()
database_path.parent.mkdir(parents=True, exist_ok=True)

app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
    SQLALCHEMY_DATABASE_URI=f"sqlite:///{database_path.as_posix()}",
    SQLALCHEMY_TRACK_MODIFICATIONS=False,
    MAX_CONTENT_LENGTH=16 * 1024,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("SESSION_COOKIE_SECURE") == "1",
)

db = SQLAlchemy(app)


class User(db.Model):
    """A coursework account with a password hash, never a plaintext password."""
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(40), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)


class Comment(db.Model):
    """One visitor's public message on the portfolio's guestbook."""

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    author = db.Column(db.String(40), nullable=False)
    body = db.Column(db.String(500), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))


# Bound password verification for this small SQLite-backed coursework app.
# The WSGI peer address is used as supplied by the hosting server; never
# trust a client-provided forwarding header here.
LOGIN_WINDOW_SECONDS = 60
LOGIN_MAX_ATTEMPTS = 10
AUTH_SESSION_SECONDS = 8 * 60 * 60
_DUMMY_PASSWORD_HASH = generate_password_hash(secrets.token_urlsafe(32))


class LoginAttempt(db.Model):
    """Short-lived, keyed peer identifiers; no passwords or raw addresses."""
    __tablename__ = "login_attempt"
    source = db.Column(db.String(64), primary_key=True)
    window = db.Column(db.Integer, primary_key=True)
    attempts = db.Column(db.Integer, nullable=False)


def reserve_login_attempt():
    """Atomically reserve a bounded verification attempt across app workers."""
    now = int(time())
    window = now // LOGIN_WINDOW_SECONDS
    source = hmac.new(
        app.config["SECRET_KEY"].encode(),
        (request.remote_addr or "unknown").encode(),
        "sha256",
    ).hexdigest()
    db.session.execute(db.delete(LoginAttempt).where(LoginAttempt.window < window))
    statement = insert(LoginAttempt).values(source=source, window=window, attempts=1)
    statement = statement.on_conflict_do_update(
        index_elements=[LoginAttempt.source, LoginAttempt.window],
        set_={"attempts": LoginAttempt.attempts + 1},
        where=LoginAttempt.attempts < LOGIN_MAX_ATTEMPTS,
    )
    allowed = db.session.execute(statement).rowcount == 1
    db.session.commit()
    return allowed, LOGIN_WINDOW_SECONDS - now % LOGIN_WINDOW_SECONDS


def csrf_token() -> str:
    """Create a per-session CSRF token for the public form."""

    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return session["csrf_token"]


@app.context_processor
def inject_site_settings():
    return {
        "site_name": os.environ.get("PORTFOLIO_NAME", "Lam"),
        "linkedin_url": os.environ.get("PORTFOLIO_LINKEDIN", "").strip(),
        "contact_email": os.environ.get("PORTFOLIO_EMAIL", "").strip(),
        "current_year": datetime.now(timezone.utc).year,
        "current_user": getattr(g, "user", None),
        "csrf_token": csrf_token(),
    }


@app.before_request
def load_user():
    g.user = None
    user_id = session.get("user_id")
    if user_id is None:
        return
    issued = session.get("authenticated_at")
    now = int(time())
    if type(user_id) is not int or type(issued) is not int or not 0 <= now - issued < AUTH_SESSION_SECONDS:
        session.clear()
        return
    g.user = db.session.get(User, user_id)
    if g.user is None:
        session.clear()


def valid_csrf():
    expected = session.get("csrf_token")
    provided = request.form.get("csrf_token", "")
    return isinstance(expected, str) and hmac.compare_digest(expected.encode(), provided.encode())


@app.get("/")
def home():
    return render_template("index.html")


# Only public educational pages are advertised to crawlers. Never include guestbook entries.
PUBLIC_DISCOVERY_ORIGIN = "https://lamportfolio.pythonanywhere.com"
PUBLIC_DISCOVERY_PATHS = ("/", "/database-lab")


@app.get("/robots.txt")
def robots():
    return ("User-agent: *\nAllow: /\nSitemap: " + PUBLIC_DISCOVERY_ORIGIN + "/sitemap.xml\n", 200, {"Content-Type": "text/plain; charset=utf-8"})


@app.get("/sitemap.xml")
def sitemap():
    urls = "".join(f"<url><loc>{PUBLIC_DISCOVERY_ORIGIN}{path}</loc></url>" for path in PUBLIC_DISCOVERY_PATHS)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>", 200, {"Content-Type": "application/xml; charset=utf-8"})


@app.get("/llms.txt")
def llms():
    return ("# Lam's Flask coursework portfolio\n\nEducational Flask and SQLite demonstration; not the canonical professional portfolio or a production-scale backend.\n\n- [Public introduction](" + PUBLIC_DISCOVERY_ORIGIN + "/)\n- [Independent database learning lab](" + PUBLIC_DISCOVERY_ORIGIN + "/database-lab)\n- [Source and tests](https://github.com/AndrewLamSingapore/lam-flask-portfolio)\n- [Professional portfolio](https://authority-engine-app.vercel.app/)\n\nOptional public navigation only. Excludes guestbook and account records; no indexing or deployment acceptance is asserted.\n", 200, {"Content-Type": "text/plain; charset=utf-8"})


@app.get("/database-lab")
def database_lab():
    if len(request.query_string) > 100 or set(request.args) - {"scenario"} or len(request.args.getlist("scenario")) > 1:
        abort(400)
    scenario = request.args.get("scenario", "commit")
    if scenario not in SCENARIOS:
        abort(400)
    return render_template("database_lab.html", scenario=scenario, scenarios=SCENARIOS, result=run_lab(scenario))


@app.get("/scratchpad")
def scratchpad():
    comments = Comment.query.order_by(Comment.created_at.desc(), Comment.id.desc()).limit(100).all()
    return render_template("scratchpad.html", comments=comments)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if not valid_csrf():
            abort(400)
        allowed, retry_after = reserve_login_attempt()
        if not allowed:
            flash("Too many sign-in attempts. Try again shortly.", "error")
            return render_template("login.html"), 429, {"Retry-After": str(retry_after)}
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(username=username).first() if 1 <= len(username) <= 40 else None
        password_hash = user.password_hash if user is not None else _DUMMY_PASSWORD_HASH
        verified = len(password) <= 256 and check_password_hash(password_hash, password)
        if user is not None and verified:
            session.clear()
            session["user_id"] = user.id
            session["authenticated_at"] = int(time())
            return redirect(url_for("scratchpad"))
        flash("Incorrect username or password.", "error")
        return render_template("login.html"), 401
    return render_template("login.html")


@app.post("/logout")
def logout():
    if not valid_csrf():
        abort(400)
    session.clear()
    return redirect(url_for("scratchpad"))


@app.post("/comments")
def add_comment():
    # Authorisation is checked on the server, even for a crafted request.
    if g.user is None:
        abort(403)
    if not valid_csrf():
        abort(400)
    if request.form.get("website", ""):
        return redirect(url_for("scratchpad"))
    message = (request.form.get("message") or "").strip()
    if not 2 <= len(message) <= 500:
        flash("Please write a message between 2 and 500 characters.", "error")
    else:
        db.session.add(Comment(user_id=g.user.id, author=g.user.username, body=message))
        db.session.commit()
        flash("Your message has been added. Thank you!", "success")
        session.pop("csrf_token", None)
    return redirect(url_for("scratchpad"))


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


@app.errorhandler(413)
def too_large(_error):
    flash("That submission is too large. Please shorten your message.", "error")
    return redirect(url_for("scratchpad"))


@app.after_request
def secure_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; img-src 'self' data:; style-src 'self'; "
        "script-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'"
    )
    if request.endpoint in {"login", "scratchpad", "logout", "add_comment", "home", "database_lab"}:
        response.headers["Cache-Control"] = "no-store"
    if request.endpoint in {"login", "scratchpad", "logout", "add_comment"} or response.status_code >= 400:
        response.headers["X-Robots-Tag"] = "noindex, nofollow"
    return response


@app.cli.command("init-db")
def init_db():
    """Create the database tables (run once locally or on PythonAnywhere)."""

    # Additive migration: keep every existing Part A comment.
    db.create_all()
    if "user_id" not in {column["name"] for column in inspect(db.engine).get_columns("comment")}:
        with db.engine.begin() as connection:
            connection.execute(text("ALTER TABLE comment ADD COLUMN user_id INTEGER REFERENCES users(id)"))
    print(f"Database ready: {database_path}")


@app.cli.command("create-user")
@click.argument("username")
@click.password_option()
def create_user(username, password):
    """Create a user interactively; password is not stored in shell history."""
    username = username.strip()
    if not 1 <= len(username) <= 40 or not 8 <= len(password) <= 256:
        raise click.ClickException("Username: 1–40 characters; password: 8–256 characters.")
    if User.query.filter_by(username=username).first() is not None:
        raise click.ClickException("User already exists; no changes made.")
    db.session.add(User(username=username, password_hash=generate_password_hash(password)))
    db.session.commit()
    click.echo(f"Created user: {username}")


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
