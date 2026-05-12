# Multi-stage build: uv resolves deps in the builder, slim runtime image carries only the venv + code.
FROM python:3.12-slim AS builder

# Install uv (pinned). The official image is also an option (ghcr.io/astral-sh/uv) — using pip here so the base stays slim.
RUN pip install --no-cache-dir uv==0.11.13

WORKDIR /app
COPY pyproject.toml uv.lock* ./
# --no-dev skips test/lint deps in prod; --frozen requires uv.lock if present.
RUN uv sync --no-dev

# ---

FROM python:3.12-slim AS runtime

# Run as non-root (smaller blast radius).
RUN useradd -u 10001 -m app
WORKDIR /app

COPY --from=builder /app/.venv /app/.venv
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./

USER app

# Render injects $PORT. Migrations run at startup — safe for a single-instance free tier; revisit when scaling.
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
