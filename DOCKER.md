# Run Lam's Flask portfolio with Docker

This is a **separate, local container deployment** of the Flask portfolio and
SQLite guestbook. It does not replace or update the live PythonAnywhere site.

## Prerequisites

- Docker Desktop (with Linux containers and Docker Compose) or Docker Engine with Compose.
- Python 3 for generating a private session secret (or another secure random-key generator).

## First run

1. Make a local, private environment file from `.env.docker.example`:
   - Windows PowerShell: `Copy-Item .env.docker.example .env`
   - macOS/Linux: `cp .env.docker.example .env`
2. Generate a secret using `python -c "import secrets; print(secrets.token_hex(32))"`.
3. Open your private `.env` file and paste the result after `SECRET_KEY=`.
   Never commit or share `.env`; `.gitignore` excludes it.
4. In this repository directory, run:

   ```bash
   docker compose up --build -d
   docker compose ps
   ```

5. Open **http://localhost:8000**. You should see the portfolio and guestbook.
   The container health check should eventually show `healthy` in `docker compose ps`.

On the first start, the container automatically creates the SQLite tables.
On later starts, existing guestbook messages remain in the named Docker volume
`comments_data`.

## Verify persistence

1. Post a test message to the guestbook at **http://localhost:8000/#guestbook**.
2. Run `docker compose down` and then `docker compose up -d`.
3. Refresh the page: the test message should still be present.

`docker compose down` preserves named volumes. **Do not run
`docker compose down --volumes`** unless you intentionally want to erase the
container's guestbook database.

## Useful commands

```bash
docker compose logs --follow portfolio   # Read startup and request logs
docker compose ps                        # Show container and health status
docker compose up --build -d            # Rebuild and restart
docker compose down                     # Stop, preserving SQLite data
```

## Production and security notes

- The Compose port is bound to **127.0.0.1** so this demo is accessible only
  from the computer running Docker. A public deployment needs a separate,
  reviewed HTTPS reverse proxy or hosting setup.
- The container runs Gunicorn as an unprivileged user, not Flask's debug server.
- Provide a strong, stable `SECRET_KEY` externally. Set `SESSION_COOKIE_SECURE=1`
  **only when visitors connect over HTTPS**.
- The database lives at `/app/instance/comments.db` on a named volume. Back up
  that volume before changing storage or deploying a new host.
- SQLite and the one-worker configuration are suitable for this learning demo,
  not a high-traffic or multi-host production service. Use a proper database,
  migrations and public-comment moderation before expanding its scope.
- `.dockerignore` explicitly limits the image build context to runtime code,
  HTML/CSS/JS and dependency manifests; it excludes `.env`, the SQLite
  database, Git history and local virtual environments.
