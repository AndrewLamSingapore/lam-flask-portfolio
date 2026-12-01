# Deploy the Flask portfolio to Railway Free

This creates a second public instance of the site. It does **not** change the
existing PythonAnywhere deployment or copy its guestbook database. The Railway
guestbook starts empty and persists in a separate Railway volume.

## 1. Connect GitHub

1. Open <https://railway.com/new> and sign in to Railway using GitHub.
2. Authorize Railway to access the repository
   `AndrewLamSingapore/lam-flask-portfolio` (prefer access to only this repo).
3. Create a project using **Deploy from GitHub repo**, and select the repo.
4. Confirm Railway detected the root `Dockerfile` as its build source.

The first build can fail until the secret and volume are configured. Do not
generate a public domain until the service is configured and healthy.

## 2. Configure environment variables

Open the service's **Variables** tab and add:

| Variable | Value |
| --- | --- |
| `SECRET_KEY` | A new random secret of at least 32 characters; generate privately with `python -c "import secrets; print(secrets.token_hex(32))"` |
| `APP_DATABASE_PATH` | `/app/instance/comments.db` |
| `SESSION_COOKIE_SECURE` | `1` |
| `PORT` | `8000` |
| `RAILWAY_RUN_UID` | `0` |
| `PORTFOLIO_NAME` | `Lam` |

Never paste `SECRET_KEY` into chat or commit it to GitHub. Railway stores it as
a service variable. Setting `RAILWAY_RUN_UID=0` allows startup to fix Railway's
root-owned volume; `docker-entrypoint.sh` immediately drops privileges to the
unprivileged `app` user before starting the Flask CLI and Gunicorn server.

The optional `PORTFOLIO_LINKEDIN` and `PORTFOLIO_EMAIL` variables can be added
later. The app listens on TCP port 8000.

## 3. Attach a persistent volume

1. In the Railway project canvas, create a **Volume** and attach it to the
   portfolio service.
2. Set the volume's exact **mount path** to `/app/instance`.
3. Keep one service replica; the SQLite database must not be shared by multiple
   replicas or hosts.
4. Review and deploy the staged variable/volume changes.

Without this volume, every redeploy loses the guestbook. The Railway Free plan
has a limited volume capacity; inspect usage and keep backups of important data.

## 4. Enable a public HTTPS address

1. Wait for a successful build and deployment. Inspect service logs; startup
   should print `Database ready: /app/instance/comments.db`.
2. Open **Settings → Networking → Public Networking**.
3. Select **Generate Domain**, targeting port **8000** if asked.
4. Open the generated `https://...up.railway.app` URL. Railway supplies HTTPS.

## 5. Test before sharing

1. Visit the homepage and `/#guestbook` over HTTPS.
2. Submit a harmless test guestbook message.
3. Restart/redeploy the service and confirm the message is still visible.
4. Confirm no errors in the service logs and that the volume is attached.
5. Keep the new URL separate from `https://lamportfolio.pythonanywhere.com`.

Railway's Free service may sleep when idle and wake on request, so the first
visit after a quiet period may be slower. The free allowance is limited; check
Railway's current pricing and usage dashboard. Public guestbooks can attract
spam, so add moderation before promoting this beyond a classroom demo.
