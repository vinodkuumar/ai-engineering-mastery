.PHONY: install run dev test eval migrate revision db-up db-down lint format deploy

install:
	uv sync

db-up:
	docker compose up -d db
	@echo "waiting for postgres..."
	@until docker compose exec -T db pg_isready -U app -d app >/dev/null 2>&1; do sleep 0.5; done
	@echo "postgres ready."

db-down:
	docker compose down

migrate:
	uv run alembic upgrade head

revision:
	@if [ -z "$(m)" ]; then echo "usage: make revision m=\"message\""; exit 1; fi
	uv run alembic revision --autogenerate -m "$(m)"

run:
	uv run uvicorn app.main:app --host 0.0.0.0 --port 8000

dev:
	uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
	uv run pytest -q

eval:
	@echo "no evals in this project (Month 4)"

lint:
	uv run ruff check .

format:
	uv run ruff format .

deploy:
	@echo "Deploy: see README.md (Fly.io or Railway path)."
