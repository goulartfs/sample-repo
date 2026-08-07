FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PORT=8000

WORKDIR /app

COPY requirements.txt .
# Install deps. If a CA bundle is provided as a build secret (id=cacert) it is
# used for TLS verification (needed behind TLS-terminating egress proxies);
# otherwise a normal install is performed.
RUN --mount=type=secret,id=cacert \
    if [ -f /run/secrets/cacert ]; then \
        PIP_CERT=/run/secrets/cacert pip install --no-cache-dir -r requirements.txt; \
    else \
        pip install --no-cache-dir -r requirements.txt; \
    fi

COPY app/ ./app/

EXPOSE 8000

# Serve the Flask app with gunicorn in production.
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app.app:app"]
