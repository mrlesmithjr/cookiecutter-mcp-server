# CLAUDE.md

## Project Overview

{{cookiecutter.description}}

MCP server built with FastMCP. Entry point: `{{cookiecutter.project_name}}-mcp`.

## Key Commands

```bash
# Install for development
uv tool install --editable .

# Register with Claude Code
claude mcp add -s user {{cookiecutter.project_name}}-mcp {{cookiecutter.project_name}}-mcp

# Lint and format
ruff check .
ruff format .

# Type check
mypy {{cookiecutter.package_name}}/

# Run tests
pytest
```

## Architecture

- `{{cookiecutter.package_name}}/mcp_server.py` - FastMCP server and all tool definitions
{%- if cookiecutter.has_cli == "yes" %}
- `{{cookiecutter.package_name}}/cli.py` - Typer CLI entry point
{%- endif %}
{%- if cookiecutter.has_config == "yes" %}
- `{{cookiecutter.package_name}}/config.py` - Config loader; reads from `~/.config/{{cookiecutter.package_name}}/config.yaml`
- `config.yaml.example` - Copy to `~/.config/{{cookiecutter.package_name}}/config.yaml`
{%- endif %}
{%- if cookiecutter.has_database == "yes" %}
- `{{cookiecutter.package_name}}/db/` - SQLite layer (schema, connection, data-access helpers)
{%- endif %}
{%- if cookiecutter.has_database == "yes" %}

## Database

The database lives at `~/.local/share/{{cookiecutter.package_name}}/{{cookiecutter.package_name}}.db` by default.
The schema is auto-created on first connection -- no manual `db init` needed before first use.
{%- if cookiecutter.has_cli == "yes" %}
Run `{{cookiecutter.project_name}} db init` to initialize (or verify) the schema explicitly.
{%- endif %}
{%- endif %}

## Adding Tools

Add `@mcp.tool()` decorated functions to `mcp_server.py`. All tools must:
- Return `str` (JSON via `json.dumps`)
- Wrap body in `try/except Exception as e` returning `json.dumps({"error": str(e)})`
- Use `X | None` union syntax (not `Optional[X]`)
