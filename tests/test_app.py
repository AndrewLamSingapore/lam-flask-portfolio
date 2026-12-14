"""Part B regression tests. conftest sets a disposable database before import."""
import os
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest
from werkzeug.security import generate_password_hash, check_password_hash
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

def test_login_throttle_shared_across_sessions_and_expires(client, monkeypatch):
    monkeypatch.setitem(app.config, "LOGIN_ATTEMPTS_PER_MINUTE", 3)
    monkeypatch.setattr("flask_app.time", lambda: 1205)

    def attempt(browser, address, username="learner", password="wrong", forwarded=None):
        headers = {"X-Forwarded-For": forwarded} if forwarded else {}
        return browser.post("/login", data={"username": username, "password": password,
            "csrf_token": token(browser, "/login")}, headers=headers,
            environ_overrides={"REMOTE_ADDR": address})

    address = "192.0.2.10"
    other = app.test_client()
    assert attempt(client, address).status_code == 401
    assert attempt(other, address, username="unknown").status_code == 401
    assert attempt(other, address, forwarded="192.0.2.99").status_code == 401
    blocked = attempt(client, address, password=TEST_PASSWORD)
    assert blocked.status_code == 429
    assert blocked.headers["Retry-After"] == "55"
    assert attempt(other, "192.0.2.11").status_code == 401
    with app.app_context():
        rows = LoginAttempt.query.all()
        assert len(rows) == 2
        assert sorted(row.attempts for row in rows) == [1, 3]
        assert all(len(row.source) == 64 and address not in row.source for row in rows)
    monkeypatch.setattr("flask_app.time", lambda: 1260)
    assert attempt(client, address, password=TEST_PASSWORD).status_code == 302
    with app.app_context():
        assert LoginAttempt.query.count() == 1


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
