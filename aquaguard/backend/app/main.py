"""BlueSense API — FastAPI application (modular monolith).

Run:  uvicorn app.main:app --reload --port 8000   (from backend/)
OpenAPI: /api/openapi.json   Docs: /api/docs
"""
from __future__ import annotations

import json
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

from . import errors
from .i18n import localize
from .routers import (
    command_center,
    copilot,
    data_api,
    explorer,
    explorer_intel,
    health,
    irrigation,
    platform_api,
    prediction_lab,
    regions,
    sources,
    water_budget,
    water_flow,
    what_if,
)
from .settings import get_settings

settings = get_settings()
log = logging.getLogger("aquaguard.startup")


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Startup: (1) bootstrap seed when the database is missing; (2) apply pending migrations to an existing
    database (verified backup first; a failed migration is rolled back and stops startup rather than serving a
    half-migrated database); (3) start the sync scheduler when enabled. Shutdown: stop the scheduler."""
    app_log = logging.getLogger("aquaguard")
    if not app_log.handlers:  # uvicorn configures only its own loggers; show sync/migration/seed messages too
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(levelname)s:     %(name)s: %(message)s"))
        app_log.addHandler(handler)
        app_log.setLevel(logging.INFO)
    stage = "bootstrap"
    try:
        if settings.bootstrap_on_startup:
            from .db import seed

            seed.bootstrap_if_missing(settings)
        stage = "migration"
        if settings.migrate_on_startup and settings.db_path.exists():
            from .db import migrate

            report = migrate.migrate(settings.db_path, backup=True, backup_dir=settings.backup_dir)
            if report.applied:
                log.info("applied SQLite migrations %s (verified backup: %s)", report.applied, bool(report.backup_path))
    except Exception as exc:
        # Startup tracebacks reach the host's logs. Report the stage and error type without paths, SQL or input data.
        log.error("SQLite %s failed (%s)", stage, type(exc).__name__)
        raise RuntimeError(f"SQLite {stage} failed. Check the configured database storage and migration history.") from None
    from .sync import scheduler

    scheduler.start(settings)
    try:
        yield
    finally:
        scheduler.stop()


app = FastAPI(
    title="BlueSense API",
    version=health.VERSION,
    description="AI-Powered Water Intelligence, Prediction & Resource Optimization Platform (prototype). "
                "Every numeric field is a Measure with provenance. Decision support only.",
    openapi_url="/api/openapi.json",
    docs_url="/api/docs",
    redoc_url=None,
    lifespan=lifespan,
)
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_methods=["GET", "POST"],
                   allow_headers=["Content-Type"], allow_credentials=False)


async def localize_response(request: Request, call_next):
    """Optional ?lang=bn: Bengali for text fields of JSON responses (app.i18n). Without it nothing changes.
    Added before GZip, so it runs inside it and sees the uncompressed body; streams (SSE) pass through."""
    lang = request.query_params.get("lang")
    response = await call_next(request)
    if lang != "bn" or not response.headers.get("content-type", "").startswith("application/json"):
        return response
    body = b"".join([chunk async for chunk in response.body_iterator])
    try:
        data = localize(json.loads(body), "bn")
    except ValueError:
        return Response(body, status_code=response.status_code, headers=dict(response.headers))
    headers = {k: v for k, v in response.headers.items() if k.lower() not in ("content-length", "etag")}
    headers["Content-Language"] = "bn"
    return Response(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode("utf-8"),
                    status_code=response.status_code, headers=headers, media_type="application/json")


app.add_middleware(BaseHTTPMiddleware, dispatch=localize_response)
app.add_middleware(GZipMiddleware, minimum_size=1000)


errors.install(app)  # {"detail", "code"} error bodies; internal details only in logs

# Per-client or fast-changing responses are not cached; live weather briefly; everything else 5 minutes.
NO_STORE = ("/api/alerts", "/api/data/", "/api/health", "/api/search")
SHORT_CACHE = ("/api/weather/current", "/api/weather/forecast", "/api/weather/points", "/api/dashboard/")


@app.middleware("http")
async def cache_headers(request: Request, call_next):
    response = await call_next(request)
    path = request.url.path
    if request.method == "GET" and response.status_code == 200 and path.startswith("/api/"):
        if path.startswith(NO_STORE):
            value = "no-store"
        elif path.startswith(SHORT_CACHE):
            value = "public, max-age=60"
        else:
            value = "public, max-age=300"
        response.headers.setdefault("Cache-Control", value)
    return response


for r in (health, regions, sources, command_center, explorer, explorer_intel, prediction_lab, water_flow, water_budget, what_if,
          irrigation, copilot, data_api, platform_api):
    app.include_router(r.router, prefix="/api")
