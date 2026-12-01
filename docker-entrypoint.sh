#!/bin/sh
set -eu

: "${SECRET_KEY:?Set a strong SECRET_KEY before starting the container}"

if [ "${#SECRET_KEY}" -lt 32 ] || [ "$SECRET_KEY" = "replace-with-a-long-random-string" ]; then
    echo "SECRET_KEY must be a randomly generated value of at least 32 characters." >&2
    exit 1
fi

# Railway mounts its persistent volumes as root. With RAILWAY_RUN_UID=0,
# repair ownership of the SQLite directory, then run the app as 'app'.
# Normal Docker Compose starts directly as 'app' and skips this block.
if [ "$(id -u)" -eq 0 ]; then
    chown -R app:app /app/instance
    exec gosu app sh /app/docker-entrypoint.sh
fi

# create_all() is safe on an existing database: it creates missing tables,
# but never deletes the persisted guestbook records.
python -m flask --app flask_app init-db

# Keep a single worker for this small SQLite-backed demo; threads handle readers.
exec gunicorn \
    --no-control-socket \
    --bind 0.0.0.0:8000 \
    --workers 1 \
    --threads 4 \
    --access-logfile - \
    --error-logfile - \
    flask_app:app
