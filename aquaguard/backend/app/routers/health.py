"""Liveness information and a separate database readiness probe."""
from __future__ import annotations

import logging
import sqlite3
from contextlib import closing
from functools import lru_cache
from typing import Literal

from fastapi import APIRouter, Response
from pydantic import BaseModel

from ..db import connection, migrate, seed
from ..schemas.common import StatusResponse
from ..services import data_access as da
from ..services import ml_artifacts as mla
from ..services.copilot import config as copilot_config
from ..settings import get_settings

router = APIRouter(tags=["Platform"])
VERSION = "0.1.0"
log = logging.getLogger("aquaguard.readiness")


class ReadinessResponse(BaseModel):
    status: Literal["ready", "not_ready"]
    reason: Literal["database_unavailable", "schema_unavailable", "seed_data_unavailable"] | None = None


@lru_cache(maxsize=1)
def _required_migrations() -> dict[str, str]:
    return {migration.version: migration.checksum for migration in migrate.discover()}


@router.get("/ready", response_model=ReadinessResponse, responses={503: {"model": ReadinessResponse}})
def ready(response: Response) -> ReadinessResponse:
    """Probe SQLite directly so an application cache cannot mask a missing or incomplete database."""
    response.headers["Cache-Control"] = "no-store"
    try:
        with closing(connection.connect(get_settings().db_path, read_only=True, timeout_ms=250)) as conn:
            conn.execute("BEGIN")
            required = _required_migrations()
            recorded = dict(conn.execute("SELECT version, checksum FROM schema_migrations"))
            if not required or recorded != required:
                result = ReadinessResponse(status="not_ready", reason="schema_unavailable")
            elif not seed.has_required_seed(conn):
                result = ReadinessResponse(status="not_ready", reason="seed_data_unavailable")
            else:
                return ReadinessResponse(status="ready")
    except (OSError, sqlite3.Error, migrate.MigrationIntegrityError) as exc:
        log.debug("readiness check failed (%s)", type(exc).__name__)
        result = ReadinessResponse(status="not_ready", reason="database_unavailable")
    response.status_code = 503
    return result


@router.get("/health", response_model=StatusResponse)
def health() -> StatusResponse:
    period = da.data_period()
    freshness = {
        "weatherArchiveTo": period["to"],
        "weatherRetrievedAt": da.retrieved_at("openmeteo_archive"),
        "aquastatRetrievedAt": da.retrieved_at("fao_aquastat"),
        "graceRetrievedAt": da.retrieved_at("grace_csr"),
        "modelsTrainedAt": (mla.model_meta() or {}).get("trainedAt"),
    }
    has_data = not da.table("weather_monthly").df.empty
    return StatusResponse(status="ok" if has_data else "degraded", sampleMode=False, dataFreshness=freshness,
                          llmEnabled=copilot_config().status == "ready", version=VERSION)

