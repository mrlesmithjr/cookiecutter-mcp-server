import json
import logging
import sys

from mcp.server.fastmcp import FastMCP
{%- if cookiecutter.has_database == "yes" and cookiecutter.has_config == "yes" %}

from {{cookiecutter.package_name}}.config import load_config
from {{cookiecutter.package_name}}.db import add_item, list_items
{%- elif cookiecutter.has_database == "yes" %}

from {{cookiecutter.package_name}}.db import add_item, list_items
{%- endif %}

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s", stream=sys.stderr)
logger = logging.getLogger(__name__)

mcp = FastMCP(
    "{{cookiecutter.project_name}}",
    instructions=("{{cookiecutter.mcp_server_instructions}}"),
)


# ── Example Tools ──


@mcp.tool()
def example_tool(query: str) -> str:
    """Example tool - replace with your actual tools."""
    try:
        return json.dumps({"result": f"Processed: {query}"})
    except Exception as e:
        return json.dumps({"error": str(e)})
{%- if cookiecutter.has_database == "yes" %}


@mcp.tool()
def list_items_tool() -> str:
    """List all items. Returns an empty list when the database has no items yet."""
    try:
{%- if cookiecutter.has_config == "yes" %}
        config = load_config()
        items = list_items(config)
{%- else %}
        items = list_items()
{%- endif %}
        return json.dumps({"items": items, "count": len(items)})
    except Exception as e:
        return json.dumps({"error": str(e)})


@mcp.tool()
def add_item_tool(name: str) -> str:
    """Add a new item to the database."""
    try:
{%- if cookiecutter.has_config == "yes" %}
        config = load_config()
        item = add_item(name, config)
{%- else %}
        item = add_item(name)
{%- endif %}
        return json.dumps({"status": "ok", "item": item})
    except Exception as e:
        return json.dumps({"error": str(e)})
{%- endif %}


def main() -> None:
    """Run the MCP server."""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
