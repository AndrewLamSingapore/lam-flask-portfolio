# Technical assessment and independent reproduction

Repository: `lam-flask-portfolio` · Prepared 2026-12-09 · AI-assisted documentation, source/README inspection only; no fresh execution or independent interview certified.

## Technical description

Flask/SQLite coursework with public read-only guestbook display, authenticated writes, hashed passwords and CSRF checks. Test fixtures configure a disposable database.

## Source and architecture inspection

[Flask app](flask_app.py); [tests/test_app.py](tests/test_app.py); [requirements](requirements.txt).

Trace inputs, transformations, outputs, state ownership, dependency boundaries and error handling in the linked implementation. Review the owning README for broader architecture and deployment context.

## Clean-environment reproduction exercise

Use a fresh disposable checkout, no owner secrets or production data. Record OS, architecture, tool versions and exact commit before executing. Use the repository's documented tool versions, lockfiles and setup requirements; if unavailable, record the blocker rather than silently substituting.

```sh
git clone https://github.com/AndrewLamSingapore/lam-flask-portfolio.git
cd lam-flask-portfolio
git rev-parse HEAD
python -m venv .venv
# Activate the virtual environment using the command for your operating system
python -m pip install -r requirements.txt pytest
python -m pytest -q
```

Commands are proposed from existing documentation/manifests, not a report of commands executed by the author of this assessment. Record dependency versions, exit codes, test counts and actual outputs. Do not use live accounts or production services for destructive tests.

## Independent challenge and acceptance criteria

Run tests using disposable SQLite only. Verify anonymous POST to /comments with valid CSRF is 403 and writes no rows; wrong password returns 401; missing login CSRF returns 400; password hashes differ from plaintext. Trace one authenticated write and logout. Add an isolated malicious HTML fixture to verify escaped display, never post to the live guestbook.

Pass only the exercised scope if observations match expectations; otherwise record discrepancies and reproduce failures. Preserve sanitized logs or screenshots and link the tested revision.

## Technical interview (suggested 30–45 minutes)

1. Why is CSRF not a substitute for authorization?
2. How is a session linked to a user and why must deleted users be rejected?
3. What is the difference between hashing and encrypting passwords?
4. How does SQLite transaction isolation affect this coursework design?

Require a live source walkthrough and a small modification in a disposable checkout; rerun relevant tests and explain the result. Score each answer 0 (unsupported), 1 (partial), or 2 (accurate and evidenced). Record the live exercise separately as pass/fail/not attempted. Do not use an AI-generated answer as proof of personal competence.

## Evidence and limitations

Coursework, not production-scale authentication certification. Requirements use ranges; record exact installed versions. Grading and independent live deployment acceptance are separate.

[Public CI history](https://github.com/AndrewLamSingapore/lam-flask-portfolio/actions) is separate from this assessment. Existing CI evidence must be tied to the exact tested revision. Owner self-test, AI-assisted review, independently reproduced code and independently assessed personal competency are distinct.

## Reviewer record (not yet completed)

| Field | Result |
| --- | --- |
| Reviewer and independence | Not recorded |
| Commit / OS / dependency versions | Not recorded |
| Commands / actual outcomes / artifact links | Not executed in this assessment |
| Reproduction verdict | Not assessed |
| Interview score / live modification | Not assessed |
| Authorship and AI assistance disclosure | Confirm with candidate and commit evidence |
| Discrepancies and follow-up | Not assessed |

