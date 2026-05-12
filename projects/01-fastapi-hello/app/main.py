import time
import uuid
from contextlib import asynccontextmanager

import structlog
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .config import settings
from .logging_setup import configure_logging
from .routers import notes


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    log = structlog.get_logger()
    log.info("app.startup", env=settings.app_env)
    yield
    log.info("app.shutdown")


app = FastAPI(title="fastapi-hello", version="0.1.0", lifespan=lifespan)
app.include_router(notes.router)


@app.middleware("http")
async def request_context(request: Request, call_next):
    """Bind request_id + log access. request_id is propagated to every structlog event in scope."""
    request_id = request.headers.get("x-request-id") or uuid.uuid4().hex
    structlog.contextvars.clear_contextvars()
    structlog.contextvars.bind_contextvars(
        request_id=request_id,
        method=request.method,
        path=request.url.path,
    )
    log = structlog.get_logger()
    start = time.perf_counter()
    try:
        response = await call_next(request)
    except Exception:
        log.exception("request.error")
        return JSONResponse(status_code=500, content={"detail": "internal server error"})
    duration_ms = (time.perf_counter() - start) * 1000
    log.info("request.complete", status=response.status_code, duration_ms=round(duration_ms, 2))
    response.headers["x-request-id"] = request_id
    return response


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}
