"""Tests for Mini Project A's pages, form validation, and persistence."""

import re

import pytest

from flask_app import Comment, app, db


@pytest.fixture()
def client():
    app.config.update(
        TESTING=True,
        SECRET_KEY="this-is-only-a-test-key",
        SESSION_COOKIE_SECURE=False,
    )
    with app.app_context():
        db.create_all()
        with app.test_client() as test_client:
            yield test_client
        db.session.remove()
        db.drop_all()


def get_form_token(client):
    html = client.get("/").get_data(as_text=True)
    match = re.search(r'name="csrf_token" value="([^"]+)"', html)
    assert match is not None
    return match.group(1)


def test_homepage_has_portfolio_sections(client):
    response = client.get("/")
    html = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "VELYQUA" in html
    assert "This Portfolio" in html
    assert 'id="guestbook"' in html
    assert "DATABASE CONNECTED" in html


def test_unknown_page_shows_custom_404(client):
    response = client.get("/does-not-exist")
    assert response.status_code == 404
    assert "Return to the portfolio" in response.get_data(as_text=True)


def test_static_files_are_served(client):
    assert client.get("/static/css/styles.css").status_code == 200
    assert client.get("/static/js/main.js").status_code == 200


def test_post_without_csrf_token_cannot_write(client):
    response = client.post("/comments", data={"name": "Visitor", "message": "Hello"})
    assert response.status_code == 302
    with app.app_context():
        assert db.session.query(Comment).count() == 0


def test_valid_comment_is_saved_and_rendered(client):
    token = get_form_token(client)
    response = client.post("/comments", data={"csrf_token": token, "name": "Jamie", "message": "Wonderful project!"})
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/#guestbook")
    with app.app_context():
        assert db.session.query(Comment).count() == 1
        assert db.session.query(Comment).first().body == "Wonderful project!"
    html = client.get("/").get_data(as_text=True)
    assert "Jamie" in html
    assert "Wonderful project!" in html


def test_visitor_html_is_escaped(client):
    token = get_form_token(client)
    client.post("/comments", data={"csrf_token": token, "name": "<script>", "message": "<img src=x onerror=alert(1)>"})
    html = client.get("/").get_data(as_text=True)
    assert "&lt;script&gt;" in html
    assert "&lt;img src=x onerror=alert(1)&gt;" in html
    assert "<img src=x onerror=alert(1)>" not in html


@pytest.mark.parametrize("message", ["", " ", "a", "x" * 501])
def test_invalid_messages_are_rejected(client, message):
    token = get_form_token(client)
    client.post("/comments", data={"csrf_token": token, "name": "Jamie", "message": message})
    with app.app_context():
        assert db.session.query(Comment).count() == 0


def test_honeypot_field_ignores_bots(client):
    token = get_form_token(client)
    client.post("/comments", data={"csrf_token": token, "name": "Bot", "message": "Spam spam", "website": "https://spam.invalid"})
    with app.app_context():
        assert db.session.query(Comment).count() == 0


def test_missing_name_becomes_guest(client):
    token = get_form_token(client)
    client.post("/comments", data={"csrf_token": token, "name": "", "message": "Hello there"})
    with app.app_context():
        assert db.session.query(Comment).first().author == "Guest"


def test_security_headers_are_present(client):
    response = client.get("/")
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert "script-src 'self'" in response.headers["Content-Security-Policy"]
