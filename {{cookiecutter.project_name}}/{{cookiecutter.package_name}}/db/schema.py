"""Database schema for {{cookiecutter.project_name}}."""

import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS schema_info (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS items (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    name       TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
"""


def init_db(conn: sqlite3.Connection) -> None:
    """Execute the schema against an open connection (idempotent via CREATE IF NOT EXISTS)."""
    # executescript issues an implicit COMMIT before running; call only from connect()
    # before any open transaction.
    conn.executescript(SCHEMA)
    conn.execute(
        "INSERT OR REPLACE INTO schema_info (key, value) VALUES (?, ?)",
        ("schema_version", "1"),
    )
    conn.commit()
