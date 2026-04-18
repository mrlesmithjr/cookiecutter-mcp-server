import json
import logging
import sys

from mcp.server.fastmcp import FastMCP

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


def main() -> None:
    """Run the MCP server."""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
