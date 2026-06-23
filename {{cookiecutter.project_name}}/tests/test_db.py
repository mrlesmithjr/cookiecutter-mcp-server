"""Tests for the database layer.

These tests are generated unconditionally but skip gracefully when the db
package is absent (i.e., when the project was generated with has_database=no).
"""

import pytest

try:
    from {{cookiecutter.package_name}}.db import connect, list_items

    _DB_AVAILABLE = True
except ImportError:
    _DB_AVAILABLE = False

pytestmark = pytest.mark.skipif(not _DB_AVAILABLE, reason="db package not present (has_database=no)")


def test_connect_fresh_db_creates_schema(tmp_path):
    """A fresh connection must auto-create the schema without any manual init step."""
    db_file = tmp_path / "test.db"
    config = {"db_path": str(db_file)}

    conn = connect(config)
    try:
        tables = {
            row[0]
            for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        }
    finally:
        conn.close()

    assert "items" in tables, "items table must be created on first connect"
    assert "schema_info" in tables, "schema_info table must be created on first connect"


def test_list_items_returns_empty_on_fresh_db(tmp_path):
    """list_items() must return [] on an empty database -- never raise."""
    db_file = tmp_path / "test.db"
    config = {"db_path": str(db_file)}

    result = list_items(config)
    assert result == [], f"Expected [], got {result!r}"


def test_list_items_returns_inserted_data(tmp_path):
    """list_items() must return items after insertion."""
    from {{cookiecutter.package_name}}.db import add_item

    db_file = tmp_path / "test.db"
    config = {"db_path": str(db_file)}

    add_item("alpha", config)
    add_item("beta", config)
    items = list_items(config)

    assert len(items) == 2
    names = {i["name"] for i in items}
    assert names == {"alpha", "beta"}


def test_connect_is_idempotent(tmp_path):
    """Calling connect() multiple times on the same DB must not raise or corrupt."""
    db_file = tmp_path / "test.db"
    config = {"db_path": str(db_file)}

    for _ in range(3):
        conn = connect(config)
        conn.close()

    result = list_items(config)
    assert result == []
