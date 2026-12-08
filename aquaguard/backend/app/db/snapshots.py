"""Publish complete SQLite snapshots and restore only to a new database file."""
from __future__ import annotations

import argparse
import os
import re
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic

from . import connection


class SnapshotError(RuntimeError):
    """A database snapshot could not be verified or published."""


def table_counts(conn: sqlite3.Connection) -> dict[str, int]:
    names = [row[0] for row in conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT GLOB 'sqlite_*' ORDER BY name")]
    counts = {}
    for name in names:
        identifier = name.replace('"', '""')
        counts[name] = conn.execute(f'SELECT COUNT(*) FROM "{identifier}"').fetchone()[0]
    return counts


def _sidecars(path: Path) -> list[Path]:
    return [path.with_name(path.name + suffix) for suffix in ("-wal", "-shm", "-journal")]


def _require_unused(path: Path) -> None:
    if any(os.path.lexists(candidate) for candidate in (path, *_sidecars(path))):
        raise FileExistsError("The SQLite destination or a journal sidecar already exists.")


def publish_database(staged: Path, destination: Path) -> None:
    """Publish a closed, self-contained database on the same volume without replacing a file."""
    if any(os.path.lexists(path) for path in _sidecars(staged)):
        raise SnapshotError("The staged database still has journal sidecars.")
    _require_unused(destination)
    staged.chmod(0o600)
    with staged.open("rb+") as file:
        os.fsync(file.fileno())
    os.link(staged, destination)  # Atomic publication, including when another process creates the destination.
    if os.name == "posix":
        fd = os.open(destination.parent, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def _snapshot(source: Path, destination: Path) -> Path:
    _require_unused(destination)
    with closing(connection.connect(source, read_only=True)) as src:
        destination.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix=".bluesense-snapshot-", dir=destination.parent) as directory:
            staged = Path(directory) / "snapshot.db"
            with closing(connection.connect(staged)) as dst:
                src.execute("BEGIN")
                expected = table_counts(src)  # The comparison and copy share one SQLite read snapshot.
                if not expected:
                    raise SnapshotError("The source SQLite database has no application tables.")
                deadline = monotonic() + connection.BUSY_TIMEOUT_MS / 1000

                def check_contention(status: int, _remaining: int, _pages: int) -> None:
                    if status in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED) and monotonic() >= deadline:
                        raise SnapshotError("The SQLite snapshot timed out waiting for a lock.")

                src.backup(dst, pages=256, sleep=0.05, progress=check_contention)
                src.execute("ROLLBACK")  # Release the WAL snapshot before checking the copy.
                if dst.execute("PRAGMA journal_mode = DELETE").fetchone()[0] != "delete":
                    raise SnapshotError("The SQLite copy could not be made self-contained.")
                if dst.execute("PRAGMA integrity_check").fetchall() != [("ok",)] or table_counts(dst) != expected:
                    raise SnapshotError("SQLite snapshot integrity or record-count verification failed.")
            publish_database(staged, destination)
    return destination


def backup_database(db_path: Path, backup_dir: Path, label: str = "pre-migration") -> Path:
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", label):
        raise ValueError("The backup label must contain only letters, digits, hyphens or underscores.")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    return _snapshot(db_path, backup_dir / f"{db_path.stem}-{label}-{stamp}.db")


def restore_database(backup: Path, destination: Path, *, live_database: Path) -> Path:
    if destination.resolve() == live_database.resolve():
        raise SnapshotError("Restore requires a separate destination from the configured live database.")
    return _snapshot(backup, destination)


def main(argv: list[str] | None = None) -> int:
    from ..settings import get_settings

    parser = argparse.ArgumentParser(description="Create or restore a verified BlueSense SQLite snapshot.")
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("backup", help="snapshot the configured database into the configured backup directory")
    restore = actions.add_parser("restore", help="verify and copy a backup into a new, separate file")
    restore.add_argument("backup", type=Path)
    restore.add_argument("destination", type=Path)
    args = parser.parse_args(argv)
    settings = get_settings()
    try:
        if args.action == "backup":
            path = backup_database(settings.db_path, settings.backup_dir, label="manual")
        else:
            path = restore_database(args.backup, args.destination, live_database=settings.db_path)
    except (OSError, sqlite3.Error, SnapshotError) as exc:
        parser.exit(1, f"SQLite {args.action} failed ({type(exc).__name__}). Check the database path, access and disk space.\n")
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
