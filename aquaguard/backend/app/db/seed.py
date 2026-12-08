"""Bootstrap seed: build the database from the committed, verified historical files when it is missing.

Used at API startup (``AQUAGUARD_BOOTSTRAP_ON_STARTUP=1``, default) for hosts whose disk starts empty. It runs the
same idempotent importer as ``python ml/build_db.py`` (migrations + ``data/processed``). Seeded rows keep their
original observation and retrieval dates, so their sources report ``stale`` until the first successful sync.
It never touches an existing database.
"""
from __future__ import annotations

import importlib
import logging
import sqlite3
import sys
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

from . import connection
from .snapshots import SnapshotError, publish_database

log = logging.getLogger("aquaguard.seed")


def bootstrap_if_missing(settings) -> dict | None:
    if settings.db_path.exists():
        return None
    ml_dir = settings.root / "ml"
    if not (ml_dir / "build_db.py").exists() or not (settings.data_dir / "processed").is_dir():
        log.warning("database is missing and the bootstrap inputs (ml/, data/processed/) are unavailable")
        return None
    if str(ml_dir) not in sys.path:
        sys.path.insert(0, str(ml_dir))
    build_db = importlib.import_module("build_db")
    settings.db_path.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".bluesense-seed-", dir=settings.db_path.parent) as directory:
        staged = Path(directory) / "seed.db"
        result = build_db.build(staged, backup=False, backup_dir=settings.backup_dir)
        with closing(connection.connect(staged, create=False)) as conn:
            if not has_required_seed(conn):
                raise SnapshotError("The staged SQLite bootstrap is missing required seed data.")
            busy, _, _ = conn.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
            if busy:
                raise SnapshotError("The staged SQLite bootstrap could not be checkpointed.")
        try:
            publish_database(staged, settings.db_path)
        except FileExistsError:
            if settings.db_path.is_file():
                return None  # Another startup published its complete database first.
            raise
    log.info("bootstrap seed: database built from data/processed (%d tables)", len(result.get("after", {})))
    return result


def has_required_seed(conn: sqlite3.Connection) -> bool:
    """Check bootstrap inputs for the dashboard and water balance. Live data can arrive later."""
    national_seed = conn.execute("""
        SELECT EXISTS (
            SELECT 1 FROM locations l JOIN regions r USING (id)
            WHERE l.id = 'bd' AND l.level = 'country' AND l.is_selectable = 1
              AND r.level = 'country' AND r.is_sample = 0
        )
        AND (
            SELECT COUNT(*) = 12 AND COALESCE(SUM(share), 0) > 0
            FROM inflow_shape WHERE month BETWEEN 1 AND 12 AND share >= 0 AND is_sample = 0
        )
        AND (
            SELECT COUNT(DISTINCT indicator_code) = 3 FROM water_statistics
            WHERE source_id = 'fao_aquastat' AND iso3 = 'BGD' AND superseded_at IS NULL
              AND indicator_code IN ('4188', '4253', '4550')
        )
        AND EXISTS (SELECT 1 FROM population_projection WHERE population > 0 AND is_sample = 0)
        AND EXISTS (SELECT 1 FROM water_storage WHERE location_id = 'bd' AND scope = 'national')
    """).fetchone()[0]
    if not national_seed:
        return False

    points, usable_points = conn.execute("""
        SELECT COUNT(*), SUM(CASE WHEN
            l.level = 'division' AND l.parent_id = 'bd' AND l.is_selectable = 1 AND l.area_km2 > 0
            AND r.level = 'division' AND r.is_sample = 0 AND r.area_km2 > 0 AND r.population > 0
            AND EXISTS (
                SELECT 1 FROM weather_monthly
                WHERE division = l.id AND is_sample = 0
                  AND precip_mm IS NOT NULL AND et0_mm IS NOT NULL AND d_mm IS NOT NULL
            )
            AND EXISTS (
                SELECT 1 FROM weather_values
                WHERE location_id = l.id AND variable = 'precipitation_sum'
                  AND data_kind = 'reanalysis' AND time_step = 'daily'
            )
            AND (
                SELECT COUNT(*) = 12 FROM climatology
                WHERE division = l.id AND month BETWEEN 1 AND 12 AND is_sample = 0
                  AND precip_mm IS NOT NULL AND et0_mm IS NOT NULL AND tmean_c IS NOT NULL
            )
            THEN 1 ELSE 0 END)
        FROM locations l LEFT JOIN regions r USING (id)
        WHERE l.is_weather_point = 1
    """).fetchone()
    return points == usable_points == 8
