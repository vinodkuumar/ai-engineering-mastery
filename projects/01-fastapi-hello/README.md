# 01 — fastapi-hello

Async FastAPI CRUD service. First project of Month 1. The goal isn't the domain (notes) — it's the **production-shaped Python backend stack**:

- FastAPI async endpoints + Pydantic v2 schemas
- SQLAlchemy 2.0 async (`asyncpg` driver) with a declarative base
- Alembic migrations driven through the **async** URL
- `structlog` structured logging with a per-request `request_id` bound via `contextvars`
- `uv` for deps + Python 3.12
- Docker Compose for local Postgres
- Pytest with httpx ASGI client and in-memory SQLite (so tests don't need Postgres)

## Run locally

```bash
cp .env.example .env
make db-up           # Postgres in Docker
make install         # uv sync
make migrate         # alembic upgrade head
make dev             # uvicorn with reload on :8000
```

Smoke test:

```bash
curl -s http://localhost:8000/healthz
curl -sX POST http://localhost:8000/notes \
  -H 'content-type: application/json' \
  -d '{"title":"first","body":"hello"}' | jq
curl -s http://localhost:8000/notes | jq
```

## Tests

```bash
make test
```

Tests use an in-memory SQLite engine with `StaticPool` so the same connection is reused across the request lifecycle — keeps the DB alive between session opens within one test.

## Endpoints

| Method | Path | Notes |
|---|---|---|
| GET    | `/healthz`       | liveness probe |
| POST   | `/notes`         | create (201) |
| GET    | `/notes`         | list, supports `limit`/`offset` |
| GET    | `/notes/{id}`    | 404 if missing |
| PATCH  | `/notes/{id}`    | partial update via `exclude_unset` |
| DELETE | `/notes/{id}`    | 204 |

## Why these choices

- **`pydantic-settings` over `os.environ`** — typed config, `.env` loaded automatically, easy to override in tests.
- **`async_engine_from_config` in Alembic** — same async URL as the app, no separate sync driver to install or keep in sync.
- **`StaticPool` for SQLite in tests** — `:memory:` is per-connection by default; without `StaticPool` the schema you create on one connection disappears when the request opens its own session.
- **`from_attributes=True` in `NoteOut`** — Pydantic v2's replacement for v1's `orm_mode`; lets FastAPI serialize SQLAlchemy ORM instances directly.
- **`expire_on_commit=False`** — without it, accessing attributes on a model after `commit()` triggers a refresh and explodes outside the session.
- **request_id via `structlog.contextvars`** — every log line in a request scope gets `request_id` automatically. Cheaper and cleaner than threading it through every function call. Critical pattern for later when traces span LLM calls.

## Things I learned (gotchas)

- SQLAlchemy 2.0 async + `expire_on_commit=False` is the default-ish pattern; the old `expire_on_commit=True` will hand you back detached objects in async code.
- `asyncpg` URL prefix is `postgresql+asyncpg://`, not `postgres://`. Both alembic and the app must use it (since this project wires alembic through `async_engine_from_config`).
- `model_dump(exclude_unset=True)` is the right PATCH pattern — `exclude_none=True` would wipe values the user explicitly set to `null`.

## Deploy — free path (Render + Supabase, no credit card)

We're using free tiers because Fly.io requires a card on signup. This path needs zero $ to start; you can switch later.

### One-time setup

1. **Push this repo to GitHub.** Render deploys from a GitHub repo.
2. **Create a Supabase project** at https://supabase.com (free tier, no card). Wait for it to provision (~1 min). Go to *Project Settings → Database → Connection string* and copy the **Transaction pooler** URL (port 6543 — it scales better than the direct 5432 connection on the free tier). It looks like `postgresql://postgres.xxxx:PASSWORD@aws-0-region.pooler.supabase.com:6543/postgres`.
3. **Convert the URL for our async driver.** Replace the scheme prefix: `postgresql://` → `postgresql+asyncpg://`. Keep the rest identical. Save this — it's your `DATABASE_URL` secret.

### Render deploy

1. Create a Render account at https://render.com (no card required for the free tier).
2. *New → Web Service → Build and deploy from a Git repository*. Point at this repo.
3. Settings:
   - **Root directory:** `projects/01-fastapi-hello`
   - **Runtime:** Docker (Render auto-detects the `Dockerfile`)
   - **Plan:** Free
   - **Environment variables:**
     - `DATABASE_URL` = the `postgresql+asyncpg://...` Supabase URL from step 3 above
     - `LOG_JSON` = `true` (so the Render log viewer can render structured logs nicely)
     - `LOG_LEVEL` = `INFO`
4. Deploy. Render builds the Docker image, runs `alembic upgrade head` at container start, then `uvicorn`. First boot takes ~2 min.
5. Smoke test:
   ```bash
   curl -s https://<your-service>.onrender.com/healthz
   curl -sX POST https://<your-service>.onrender.com/notes \
     -H 'content-type: application/json' \
     -d '{"title":"first cloud note","body":"hello render"}' | jq
   ```
6. Open Render's *Logs* tab — confirm you can see the `request.complete` JSON lines with `request_id`/`method`/`path`/`status`/`duration_ms`. That's the milestone bar.

### Free-tier gotchas (know these)

- **Render free web services sleep after 15 min of inactivity.** The first request after sleep takes ~30 s while the container cold-boots. Fine for learning, not for prod.
- **Supabase free tier pauses the project after 1 week of inactivity.** Hit it once a week or it'll suspend.
- **Supabase pooler vs direct:** use the pooler URL (port 6543) on Render, not the direct (5432). The direct connection limit on free tier is small and your app will exhaust it. The pooler URL works because we use SQLAlchemy with `pool_pre_ping=True`.

### Switching to Fly.io later

When you're ready to add a card (~$5/mo for everything), run from inside `projects/01-fastapi-hello/`:

```bash
fly launch --no-deploy             # generates fly.toml
fly postgres create                # provision managed postgres
fly postgres attach <pg-app-name>  # auto-sets DATABASE_URL
fly secrets set LOG_JSON=true
fly deploy
```

You'll need to add `postgresql+asyncpg://` to the URL Fly sets, or wrap `DATABASE_URL` translation in `config.py`. We'll handle that when we get there.

## Stretch exercises

These are your between-session homework. Try them before our next session. **Don't ask the agent for help on the first attempt** — that's the whole point. Bring questions next time.

1. **Load test the local server.** `brew install hey`, then `hey -n 1000 -c 20 -m POST -T application/json -d '{"title":"x"}' http://127.0.0.1:8000/notes`. Read the p50/p95 from the output. Why is p95 ≫ p50? Write a 3-line answer.
2. **Index a column.** Add an index on `notes.title` via a new Alembic revision. Then connect with `psql` and `EXPLAIN ANALYZE SELECT * FROM notes WHERE title = 'foo';` before and after the index. Note the row count and the plan difference.
3. **Break Postgres mid-request.** While running `curl` in a loop, `docker compose stop db`. Read the error. Decide: should that surface as a 500 or a 503? Implement whichever you decide in `app/main.py`. (Hint: SQLAlchemy raises `OperationalError` / `DBAPIError`.)
4. **Add `/notes/search?q=...`** using `ILIKE '%q%'`. Then convert it to Postgres full-text search using `tsvector`. Compare query time on 10k synthetic rows (write a small script that inserts them).
5. **JSON logs end-to-end.** Set `LOG_JSON=true` in `.env`, run the server, pipe stdout through `jq 'select(.status >= 400)'`. That's the real production debug loop. Now imagine the same logs in Langfuse with `tokens` and `cost` fields — that's where we're heading in Month 4.

If you can do all 5 without help, this project is owned. If any felt hard, that's the area to drill on with `DRILLS.md`.

## What's next

- You: the 5 stretch exercises above.
- Then: deploy to Render + Supabase (free, no card).
- Then: project `02-streaming-endpoint`.
