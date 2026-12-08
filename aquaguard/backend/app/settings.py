"""Runtime settings from backend/.env and environment variables (secrets never live in code or git).

Secrets are ``SecretStr``: they are masked in ``repr``/logs and must be read with ``.get_secret_value()`` at the
single point of use. Every variable is documented in ``aquaguard/.env.example``.
"""
from __future__ import annotations

import os
import re
from functools import lru_cache
from ipaddress import ip_network
from math import isfinite
from pathlib import Path
from urllib.parse import urlsplit

from dotenv import load_dotenv
from pydantic import BaseModel, ConfigDict, Field, SecretStr

ROOT = Path(__file__).resolve().parents[2]  # aquaguard/


def _on_render() -> bool:
    return os.getenv("RENDER", "").lower() == "true"


# Resolve from this module so local Uvicorn works from any working directory.
if not _on_render() and os.getenv("AQUAGUARD_ENV", "").strip().lower() != "production":
    load_dotenv(ROOT / "backend" / ".env", override=False, encoding="utf-8-sig")


class Settings(BaseModel):
    model_config = ConfigDict(hide_input_in_errors=True)

    # paths
    root: Path = ROOT
    data_dir: Path = ROOT / "data"
    db_path: Path = ROOT / "data" / "aquaguard.db"
    backup_dir: Path = ROOT / "data" / "backups"
    artifacts_dir: Path = ROOT / "ml" / "artifacts"
    config_dir: Path = Path(__file__).resolve().parent / "config"

    # web
    cors_origins: list[str] = ["http://localhost:3000"]
    offline: bool = False          # block all outbound HTTP (tests / demo resilience)

    # database
    preview_read_only: bool = False
    migrate_on_startup: bool = True
    bootstrap_on_startup: bool = True   # build the DB from data/processed when it is missing (original dates kept)

    # data sources (P2 adapters)
    openmeteo_forecast_url: str = "https://api.open-meteo.com/v1/forecast"
    openmeteo_archive_url: str = "https://archive-api.open-meteo.com/v1/archive"
    openmeteo_api_key: SecretStr | None = None      # optional paid plan
    aquastat_api_url: str = "https://api.data.apps.fao.org/api/v2/bigquery"
    grace_csr_url: str = ("https://download.csr.utexas.edu/outgoing/grace/RL0603_mascons/"
                          "CSR_GRACE_GRACE-FO_RL0603_Mascons_all-corrections.nc")
    earthdata_token: SecretStr | None = None        # future JPL adapter (Deviation D1)

    # scheduler (P2)
    scheduler_enabled: bool = False
    sync_forecast_minutes: int = 60
    sync_archive_hours: int = 24
    sync_aquastat_days: int = 7
    sync_grace_hours: int = 24
    sync_interval_override_s: int | None = None  # verification only: run every job at this interval (seconds)
    stale_factor: float = 2.0                    # stale when the last success is older than factor x cadence
    grace_max_download_bytes: int = 600 * 1024 * 1024

    # HTTP client
    http_connect_timeout_s: float = 10.0
    http_read_timeout_s: float = 60.0
    http_max_retries: int = 4
    http_backoff_base_s: float = 1.0
    http_backoff_max_s: float = 60.0
    http_retry_after_max_s: float = 300.0

    # security
    admin_token: SecretStr | None = None

    # copilot
    llm_api_key: SecretStr | None = None            # ANTHROPIC_API_KEY (or legacy LLM_API_KEY)
    gemini_api_key: SecretStr | None = None         # GEMINI_API_KEY (server-side only)
    llm_model: str | None = None                    # default depends on the provider
    llm_provider: str = "gemini"                    # gemini | anthropic (no automatic switching between them)
    gemini_thinking_level: str = "low"
    llm_call_timeout_s: float = Field(60.0, gt=0, allow_inf_nan=False)
    llm_max_retries: int = Field(1, ge=0, le=3)     # Gemini: retries before any answer text is delivered
    llm_retry_backoff_s: float = Field(1.0, gt=0, le=60, allow_inf_nan=False)
    llm_retry_after_max_s: float = Field(60.0, ge=0, le=120, allow_inf_nan=False)
    # Copilot usage limits (protect the provider's free quota; all counters are in memory, single worker)
    copilot_rate_per_min: int = 5                   # questions per minute per IP and per browser client
    copilot_daily_per_client: int = 30              # questions per day per IP and per browser client
    copilot_daily_model_calls: int = 200            # model calls per day for the whole site (provider day)
    copilot_max_concurrent: int = 2                 # questions answered at the same time
    copilot_max_model_calls: int = 4                # model calls per question (tool rounds + answer)
    copilot_max_output_tokens: int = 4096
    copilot_deadline_s: float = Field(240.0, gt=0, allow_inf_nan=False)  # whole question, including retries
    forecast_ttl_s: int = 3 * 3600


def _bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None or raw.strip() == "":
        return default
    value = raw.strip().lower()
    if value in ("1", "true", "yes", "on"):
        return True
    if value in ("0", "false", "no", "off"):
        return False
    raise ValueError(f"{name} must be a boolean")


def _secret(*names: str) -> SecretStr | None:
    for name in names:
        value = os.getenv(name)
        if value and value.strip():
            return SecretStr(value.strip())
    return None


def _num(name: str, default: float, cast=float):
    raw = os.getenv(name)
    if raw is None or raw.strip() == "":
        return default
    try:
        value = cast(raw)
        if isinstance(value, float) and not isfinite(value):
            raise ValueError
        return value
    except ValueError:
        raise ValueError(f"{name} must be a finite number") from None


def _production_origin(origin: str) -> str:
    try:
        url = urlsplit(origin)
        host = url.hostname or ""
        port = url.port
        if (
            not re.fullmatch(r"https://[a-z0-9.-]+(?::[0-9]+)?/?", origin, re.IGNORECASE | re.ASCII)
            or not re.fullmatch(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z](?:[a-z0-9-]{0,61}[a-z0-9])?", host)
            or host.endswith((".localhost", ".local", ".internal"))
            or port == 0
        ):
            raise ValueError
    except ValueError:
        raise ValueError("CORS_ORIGINS must contain exact HTTPS origins without credentials or paths") from None
    return f"https://{host}" if port in (None, 443) else f"https://{host}:{port}"


def _absolute_path(name: str) -> Path:
    value = Path(os.getenv(name, "").strip())
    if not value.is_absolute():
        raise ValueError(f"{name} must be explicitly set to an absolute path in production")
    return value


def _validate_production(origins: list[str]) -> tuple[list[str], Path, Path]:
    if not origins:
        raise ValueError("CORS_ORIGINS is required in production")
    approved = list(dict.fromkeys(_production_origin(origin) for origin in origins))
    db = _absolute_path("AQUAGUARD_DB_PATH")
    backup = _absolute_path("AQUAGUARD_BACKUP_DIR")
    if backup.resolve().is_relative_to(db.resolve()):
        raise ValueError("AQUAGUARD_BACKUP_DIR must be separate from the SQLite file")
    if _num("SYNC_INTERVAL_OVERRIDE_S", None, int) is not None:
        raise ValueError("SYNC_INTERVAL_OVERRIDE_S is for local verification only")
    port = _num("PORT", None, int)
    if port is not None and not 1 <= port <= 65535:
        raise ValueError("PORT must be between 1 and 65535")
    for peer in os.getenv("FORWARDED_ALLOW_IPS", "").split(","):
        if not peer.strip():
            continue
        try:
            if ip_network(peer.strip(), strict=True).prefixlen == 0:
                raise ValueError
        except ValueError:
            raise ValueError("FORWARDED_ALLOW_IPS must list verified IP addresses or CIDRs") from None
    return approved, db, backup


@lru_cache
def get_settings() -> Settings:
    mode = os.getenv("AQUAGUARD_ENV", "development").strip().lower()
    if mode not in ("development", "production"):
        raise ValueError("AQUAGUARD_ENV must be development or production")
    production = mode == "production" or _on_render()
    default_origin = "" if production else "http://localhost:3000"
    origins = [o.strip() for o in os.getenv("CORS_ORIGINS", default_origin).split(",") if o.strip()]
    db = Path(os.getenv("AQUAGUARD_DB_PATH", "").strip() or ROOT / "data" / "aquaguard.db")
    backup = Path(os.getenv("AQUAGUARD_BACKUP_DIR", "").strip() or ROOT / "data" / "backups")
    if production:
        origins, db, backup = _validate_production(origins)
    s = Settings(
        cors_origins=origins,
        db_path=db,
        backup_dir=backup,
        offline=_bool("AQUAGUARD_OFFLINE"),
        preview_read_only=_bool("BLUESENSE_PREVIEW_READ_ONLY"),
        migrate_on_startup=_bool("AQUAGUARD_MIGRATE_ON_STARTUP", True),
        bootstrap_on_startup=_bool("AQUAGUARD_BOOTSTRAP_ON_STARTUP", True),
        openmeteo_api_key=_secret("OPENMETEO_API_KEY"),
        earthdata_token=_secret("EARTHDATA_TOKEN"),
        scheduler_enabled=_bool("AQUAGUARD_SCHEDULER_ENABLED"),
        sync_forecast_minutes=_num("SYNC_FORECAST_MINUTES", 60, int),
        sync_archive_hours=_num("SYNC_ARCHIVE_HOURS", 24, int),
        sync_aquastat_days=_num("SYNC_AQUASTAT_DAYS", 7, int),
        sync_grace_hours=_num("SYNC_GRACE_HOURS", 24, int),
        sync_interval_override_s=_num("SYNC_INTERVAL_OVERRIDE_S", None, int),
        stale_factor=_num("SYNC_STALE_FACTOR", 2.0),
        grace_max_download_bytes=_num("GRACE_MAX_DOWNLOAD_BYTES", 600 * 1024 * 1024, int),
        http_connect_timeout_s=_num("HTTP_CONNECT_TIMEOUT_S", 10.0),
        http_read_timeout_s=_num("HTTP_READ_TIMEOUT_S", 60.0),
        http_max_retries=_num("HTTP_MAX_RETRIES", 4, int),
        http_backoff_base_s=_num("HTTP_BACKOFF_BASE_S", 1.0),
        http_backoff_max_s=_num("HTTP_BACKOFF_MAX_S", 60.0),
        http_retry_after_max_s=_num("HTTP_RETRY_AFTER_MAX_S", 300.0),
        admin_token=_secret("ADMIN_TOKEN"),
        llm_api_key=_secret("ANTHROPIC_API_KEY", "LLM_API_KEY"),
        gemini_api_key=_secret("GEMINI_API_KEY"),
        llm_model=os.getenv("LLM_MODEL", "").strip() or None,
        llm_provider=(os.getenv("LLM_PROVIDER") or "gemini").strip().lower(),
        gemini_thinking_level=(os.getenv("GEMINI_THINKING_LEVEL") or "low").strip().lower(),
        llm_call_timeout_s=_num("LLM_CALL_TIMEOUT_S", 60.0),
        llm_max_retries=_num("LLM_MAX_RETRIES", 1, int),
        llm_retry_backoff_s=_num("LLM_RETRY_BACKOFF_S", 1.0),
        llm_retry_after_max_s=_num("LLM_RETRY_AFTER_MAX_S", 60.0),
        copilot_rate_per_min=_num("COPILOT_RATE_PER_MIN", 5, int),
        copilot_daily_per_client=_num("COPILOT_DAILY_PER_CLIENT", 30, int),
        copilot_daily_model_calls=_num("COPILOT_DAILY_MODEL_CALLS", 200, int),
        copilot_max_concurrent=_num("COPILOT_MAX_CONCURRENT", 2, int),
        copilot_max_model_calls=_num("COPILOT_MAX_MODEL_CALLS", 4, int),
        copilot_max_output_tokens=_num("COPILOT_MAX_OUTPUT_TOKENS", 4096, int),
        copilot_deadline_s=_num("COPILOT_DEADLINE_S", 240.0),
    )
    for env, attr in (("OPENMETEO_FORECAST_URL", "openmeteo_forecast_url"),
                      ("OPENMETEO_ARCHIVE_URL", "openmeteo_archive_url"),
                      ("AQUASTAT_API_URL", "aquastat_api_url"), ("GRACE_CSR_URL", "grace_csr_url")):
        if os.getenv(env):
            setattr(s, attr, os.environ[env])
    return s
