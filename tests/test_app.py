"""Part B regression tests. conftest sets a disposable database before import."""
import os
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest
from werkzeug.security import generate_password_hash, check_password_hash
import flask_app
from flask_app import Comment, LoginAttempt, User, app, db

TEST_PASSWORD = "fixture-only-password"

@pytest.fixture()
def client():
    app.config.update(TESTING=True, SECRET_KEY="fixture-only-key", SESSION_COOKIE_SECURE=False)
    with app.app_context():
        db.create_all()
        db.session.add(User(username="learner", password_hash=generate_password_hash(TEST_PASSWORD)))
        db.session.commit()
        with app.test_client() as c:
            yield c
        db.session.remove()
        db.drop_all()

def token(client, page="/scratchpad"):
    html = client.get(page).get_data(as_text=True)
    match = re.search(r'name="csrf_token" value="([^"]+)"', html)
    assert match
    return match.group(1)

def sign_in(client):
    response = client.post("/login", data={"csrf_token":token(client, "/login"), "username":"learner", "password":TEST_PASSWORD})
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/scratchpad")

def post(client, message="A genuine test", **fields):
    return client.post("/comments", data={"csrf_token":token(client), "message":message, **fields})

def count():
    with app.app_context():
        return db.session.query(Comment).count()

def test_home_and_separate_scratchpad(client):
    html = client.get("/").get_data(as_text=True)
    assert "VELYQUA" in html and "This Portfolio" in html
    assert 'href="/scratchpad"' in html
    assert 'action="/comments"' not in html
    html = client.get("/scratchpad").get_data(as_text=True)
    assert "Log in to post a comment" in html
    assert 'action="/comments"' not in html

def test_unknown_page(client):
    assert client.get("/does-not-exist").status_code == 404

def test_static(client):
    assert client.get("/static/css/styles.css").status_code == 200
    assert client.get("/static/js/main.js").status_code == 200

def test_direct_anonymous_post_even_with_valid_token(client):
    t = token(client, "/login")
    assert client.post("/comments", data={"message":"forged", "csrf_token":t}).status_code == 403
    assert count() == 0

def test_invalid_login(client):
    response = client.post("/login", data={"username":"learner","password":"wrong","csrf_token":token(client,"/login")})
    assert response.status_code == 401
    assert "Incorrect username or password" in response.get_data(as_text=True)
    assert client.post("/comments",data={"message":"forged"}).status_code == 403

def test_login_budget_is_atomic_and_not_bypassed_by_forwarded_headers(client, monkeypatch):
    monkeypatch.setattr(flask_app, "LOGIN_MAX_ATTEMPTS", 3)
    monkeypatch.setattr(flask_app, "time", lambda: 120.0)

    def attempt(c, username, password, address="192.0.2.1", forwarded="198.51.100.1"):
        return c.post(
            "/login",
            data={"csrf_token": token(c, "/login"), "username": username, "password": password},
            environ_overrides={"REMOTE_ADDR": address},
            headers={"X-Forwarded-For": forwarded},
        )

    assert attempt(client, "learner", "wrong").status_code == 401
    assert attempt(client, "unknown", "wrong").status_code == 401
    assert attempt(client, "learner", "wrong").status_code == 401
    with app.test_client() as fresh:
        blocked = attempt(fresh, "learner", TEST_PASSWORD, forwarded="198.51.100.2")
        assert blocked.status_code == 429
        assert blocked.headers["Retry-After"] == "60"
        assert attempt(fresh, "learner", TEST_PASSWORD, address="192.0.2.2").status_code == 302
    monkeypatch.setattr(flask_app, "time", lambda: 180.0)
    assert attempt(client, "learner", TEST_PASSWORD).status_code == 302
    with app.app_context():
        rows = LoginAttempt.query.all()
        assert len(rows) == 1 and rows[0].window == 3 and rows[0].attempts == 1
        assert len(rows[0].source) == 64 and "192.0.2.1" not in rows[0].source


def test_login_requires_csrf(client):
    assert client.post("/login", data={"username":"learner","password":TEST_PASSWORD}).status_code == 400

def test_password_hash(client):
    with app.app_context():
        user = User.query.filter_by(username="learner").one()
        assert user.password_hash != TEST_PASSWORD
        assert check_password_hash(user.password_hash, TEST_PASSWORD)

def test_login_post_and_persistence(client):
    sign_in(client)
    assert "Signed in as" in client.get("/scratchpad").get_data(as_text=True)
    assert post(client, "Wonderful project!", name="forged author").status_code == 302
    with app.app_context():
        comment = Comment.query.one()
        assert comment.author == "learner" and comment.body == "Wonderful project!"
        assert comment.user_id == User.query.filter_by(username="learner").one().id
        assert comment.created_at is not None
    assert "Wonderful project!" in client.get("/scratchpad").get_data(as_text=True)

def test_logged_in_post_requires_csrf(client):
    sign_in(client)
    assert client.post("/comments",data={"message":"no token"}).status_code == 400
    assert count() == 0

def test_logout(client):
    sign_in(client)
    assert client.post("/logout",data={"csrf_token":token(client)}).status_code == 302
    assert client.post("/comments",data={"message":"after logout"}).status_code == 403
    assert 'action="/comments"' not in client.get("/scratchpad").get_data(as_text=True)
    assert client.get("/logout").status_code == 405

def test_authenticated_session_expires_without_sliding(client, monkeypatch):
    monkeypatch.setattr(flask_app, "time", lambda: 1000)
    sign_in(client)
    t = token(client)
    monkeypatch.setattr(flask_app, "time", lambda: 1000 + flask_app.AUTH_SESSION_SECONDS - 1)
    assert "Signed in as" in client.get("/scratchpad").get_data(as_text=True)
    monkeypatch.setattr(flask_app, "time", lambda: 1000 + flask_app.AUTH_SESSION_SECONDS)
    assert client.post("/comments", data={"csrf_token": t, "message": "expired session"}).status_code == 403
    assert count() == 0
    with client.session_transaction() as state:
        assert "user_id" not in state and "authenticated_at" not in state
    sign_in(client)
    assert post(client, "fresh session").status_code == 302
    assert count() == 1


@pytest.mark.parametrize("issued", [None, True, "1000", 1001])
def test_invalid_or_future_session_timestamp_fails_closed(client, monkeypatch, issued):
    monkeypatch.setattr(flask_app, "time", lambda: 1000)
    sign_in(client)
    with client.session_transaction() as state:
        if issued is None:
            state.pop("authenticated_at")
        else:
            state["authenticated_at"] = issued
    assert client.post("/comments", data={"message": "invalid session"}).status_code == 403
    assert count() == 0


def test_sql_like_username_is_data_not_query_syntax(client):
    response = client.post("/login", data={
        "username": "learner' OR '1'='1", "password": TEST_PASSWORD,
        "csrf_token": token(client, "/login"),
    })
    assert response.status_code == 401
    assert client.post("/comments", data={"message": "not signed in"}).status_code == 403
    assert count() == 0


def test_logout_requires_csrf(client):
    sign_in(client)
    assert client.post("/logout").status_code == 400
    assert "Signed in as" in client.get("/scratchpad").get_data(as_text=True)

@pytest.mark.parametrize("message", ["", " ", "a", "x"*501])
def test_invalid_message(client,message):
    sign_in(client)
    post(client,message)
    assert count() == 0

def test_escaping(client):
    sign_in(client)
    post(client,"<img src=x onerror=alert(1)>")
    html = client.get("/scratchpad").get_data(as_text=True)
    assert "&lt;img src=x onerror=alert(1)&gt;" in html
    assert "<img src=x onerror=alert(1)>" not in html

def test_honeypot(client):
    sign_in(client)
    post(client,"Spam spam",website="bot")
    assert count() == 0

def test_deleted_user_cannot_post(client):
    sign_in(client)
    with app.app_context():
        db.session.delete(User.query.filter_by(username="learner").one())
        db.session.commit()
    assert client.post("/comments",data={"message":"stale session"}).status_code == 403

def test_security_headers(client):
    response = client.get("/login")
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert "script-src 'self'" in response.headers["Content-Security-Policy"]
    assert response.headers["Cache-Control"] == "no-store"

def test_cli_user_creation(client):
    runner = app.test_cli_runner()
    result = runner.invoke(args=["create-user","new-learner"],input="fixture-new-password\nfixture-new-password\n")
    assert result.exit_code == 0, result.output
    with app.app_context():
        assert check_password_hash(User.query.filter_by(username="new-learner").one().password_hash,"fixture-new-password")
    duplicate = runner.invoke(args=["create-user","new-learner"],input="fixture-new-password\nfixture-new-password\n")
    assert duplicate.exit_code != 0

def test_upgrade_preserves_part_a_comments(tmp_path):
    path = tmp_path / "legacy.db"
    with sqlite3.connect(path) as conn:
        conn.execute("CREATE TABLE comment (id INTEGER PRIMARY KEY, author VARCHAR(40) NOT NULL, body VARCHAR(500) NOT NULL, created_at DATETIME NOT NULL)")
        conn.execute("INSERT INTO comment VALUES (1, 'Legacy', 'Keep this', '2026-12-01 00:00:00')")
    env = dict(os.environ,APP_DATABASE_PATH=str(path))
    for _ in range(2):
        result = subprocess.run([sys.executable,"-m","flask","--app","flask_app","init-db"],env=env,cwd=Path(__file__).resolve().parents[1],capture_output=True,text=True,timeout=30)
        assert result.returncode == 0, result.stderr
    with sqlite3.connect(path) as conn:
        assert conn.execute("SELECT author,body,user_id FROM comment").fetchall()==[("Legacy","Keep this",None)]
        assert conn.execute("SELECT COUNT(*) FROM users").fetchone()==(0,)


def test_database_lab_isolated_transactions(client):
    for scenario, outcome, final in [("commit", "Transaction committed", 2), ("rollback", "Transaction rolled back", 1), ("constraint", "Duplicate key rejected", 1)]:
        response = client.get("/database-lab", query_string={"scenario": scenario})
        assert response.status_code == 200
        assert response.headers["Cache-Control"] == "no-store"
        page = response.get_data(as_text=True)
        assert outcome in page and f"After: {final} record(s)" in page
        assert count() == 0
    assert client.get("/database-lab?scenario=unknown").status_code == 400
    assert client.get("/database-lab?scenario=commit&scenario=rollback").status_code == 400
    assert client.post("/database-lab").status_code == 405
    assert client.post("/comments", data={"message": "anonymous"}).status_code == 403


def test_public_discovery_excludes_guestbook(client):
    import xml.etree.ElementTree as ET
    origin = "https://lamportfolio.pythonanywhere.com"
    robots = client.get("/robots.txt")
    assert robots.status_code == 200
    assert "Sitemap: " + origin + "/sitemap.xml" in robots.get_data(as_text=True)
    sitemap = client.get("/sitemap.xml")
    assert sitemap.status_code == 200
    tree = ET.fromstring(sitemap.get_data(as_text=True))
    assert {x.text for x in tree.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")} == {origin + "/", origin + "/database-lab"}
    guide = client.get("/llms.txt").get_data(as_text=True)
    assert "no indexing or deployment acceptance" in guide
    for path in ("/", "/database-lab?scenario=commit"):
        page = client.get(path)
        assert page.status_code == 200
        assert 'rel="canonical" href="' + origin + path.split("?")[0] + '"' in page.get_data(as_text=True)
        assert 'application/ld+json' in page.get_data(as_text=True)
    for path in ("/login", "/scratchpad", "/does-not-exist"):
        assert client.get(path).headers["X-Robots-Tag"] == "noindex, nofollow"


@pytest.mark.parametrize("path", ["/", "/database-lab?scenario=commit", "/database-lab?scenario=rollback", "/database-lab?scenario=constraint"])
def test_public_editorial_markup_has_no_disclosure_controls(client, path):
    from html.parser import HTMLParser

    class PublicMarkup(HTMLParser):
        def __init__(self):
            super().__init__()
            self.violations = []

        def handle_starttag(self, tag, attrs):
            attributes = dict(attrs)
            if tag in {"details", "summary"}:
                self.violations.append(tag)
            if tag in {"h1", "h2", "h3", "h4", "h5", "h6", "p", "article", "section", "figcaption"}:
                if "hidden" in attributes or attributes.get("aria-hidden") == "true":
                    self.violations.append(tag + ": hidden")

    response = client.get(path)
    assert response.status_code == 200
    parser = PublicMarkup()
    parser.feed(response.get_data(as_text=True))
    assert not parser.violations, parser.violations
