"""Lam's Flask portfolio and SQLite-backed guestbook (Mini Project A)."""

from __future__ import annotations

import hmac
import os
import secrets
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy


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


class Comment(db.Model):
    """One visitor's public message on the portfolio's guestbook."""

    id = db.Column(db.Integer, primary_key=True)
    author = db.Column(db.String(40), nullable=False)
    body = db.Column(db.String(500), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))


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
    }


@app.get("/")
def home():
    comments = Comment.query.order_by(Comment.created_at.desc(), Comment.id.desc()).limit(8).all()
    return render_template("index.html", comments=comments, csrf_token=csrf_token())


@app.post("/comments")
def add_comment():
    expected = session.get("csrf_token")
    provided = request.form.get("csrf_token", "")
    if not expected or not hmac.compare_digest(expected, provided):
        flash("Your session expired. Please refresh the page and try again.", "error")
        return redirect(url_for("home", _anchor="guestbook"))

    # Hidden honeypot: genuine visitors leave this field empty.
    if request.form.get("website", ""):
        return redirect(url_for("home", _anchor="guestbook"))

    author = (request.form.get("name") or "").strip() or "Guest"
    message = (request.form.get("message") or "").strip()

    if not 1 <= len(author) <= 40:
        flash("Please use a name of 40 characters or fewer.", "error")
    elif not 2 <= len(message) <= 500:
        flash("Please write a message between 2 and 500 characters.", "error")
    else:
        db.session.add(Comment(author=author, body=message))
        db.session.commit()
        flash("Your message has been added. Thank you!", "success")
        # Rotate the token after a successful submission.
        session.pop("csrf_token", None)

    return redirect(url_for("home", _anchor="guestbook"))


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


@app.errorhandler(413)
def too_large(_error):
    flash("That submission is too large. Please shorten your message.", "error")
    return redirect(url_for("home", _anchor="guestbook"))


@app.after_request
def secure_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; img-src 'self' data:; style-src 'self'; "
        "script-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'"
    )
    return response


@app.cli.command("init-db")
def init_db():
    """Create the database tables (run once locally or on PythonAnywhere)."""

    db.create_all()
    print(f"Database ready: {database_path}")


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
