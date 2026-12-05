FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

COPY requirements.txt requirements-container.txt ./
RUN python -m pip install --disable-pip-version-check -r requirements-container.txt

# Railway mounts persistent volumes as root. gosu lets the startup script
# adjust a newly mounted volume and then drop privileges before running Flask.
RUN apt-get update && \
    apt-get install -y --no-install-recommends gosu && \
    rm -rf /var/lib/apt/lists/*

RUN groupadd --system app && \
    useradd --system --gid app --home-dir /app --shell /usr/sbin/nologin app && \
    mkdir -p /app/instance && \
    chown app:app /app/instance

COPY flask_app.py sqlite_lab.py docker-entrypoint.sh ./
COPY templates/ ./templates/
COPY static/ ./static/

USER app
EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD python -c "from urllib.request import urlopen; urlopen('http://127.0.0.1:8000/', timeout=3).close()" || exit 1

ENTRYPOINT ["sh", "/app/docker-entrypoint.sh"]
