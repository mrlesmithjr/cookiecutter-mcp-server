"""Data-access helpers for the items table."""

from .connection import connect


def list_items(config: dict | None = None) -> list[dict]:
    """Return all items as a list of dicts. Returns [] when the table is empty."""
    conn = connect(config)
    try:
        rows = conn.execute("SELECT id, name, created_at FROM items ORDER BY id").fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def add_item(name: str, config: dict | None = None) -> dict:
    """Insert a new item and return it."""
    conn = connect(config)
    try:
        cursor = conn.execute("INSERT INTO items (name) VALUES (?)", (name,))
        conn.commit()
        row = conn.execute(
            "SELECT id, name, created_at FROM items WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
        return dict(row)
    finally:
        conn.close()
