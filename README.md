# cookiecutter-mcp-server

A cookiecutter template for FastMCP server projects.

## Usage

```bash
cookiecutter gh:mrlesmithjr/cookiecutter-mcp-server
```

Or from a local clone:

```bash
cookiecutter /path/to/cookiecutter-mcp-server
```

## Variables

| Variable | Default | Description |
|---|---|---|
| `project_name` | `my-mcp-server` | Repo and package name (use kebab-case) |
| `package_name` | auto-derived | Python package name (underscores) |
| `description` | | One-line description |
| `version` | `0.1.0` | Initial version |
| `github_username` | `mrlesmithjr` | GitHub username for URLs |
| `mcp_server_instructions` | | Usage hint shown to Claude |
| `has_cli` | `yes` | Generate a Typer CLI entry point |
| `has_config` | `yes` | Generate a config loader plus config.yaml.example |
| `has_database` | `yes` | Generate an auto-initializing SQLite layer (`db/`) |

## What You Get

- `pyproject.toml` with setuptools, ruff, mypy, bumpversion config
- FastMCP server scaffold with logging, error handling, and tool pattern
- Optional Typer CLI entry point
- Optional SQLite layer with schema that auto-creates on first connection (no manual `db init`), plus a `db init` command for explicit setup
- Optional config loader reading `~/.config/<package>/config.yaml`, with a `require()` helper that errors clearly (naming the path) on missing required keys
- Smoke test suite
- GitHub Actions CI (lint + test matrix on 3.10/3.11/3.12)
- GitHub Actions release workflow (PyPI publish on tag)
- Dependabot for pip and actions (monthly, grouped)
- CLAUDE.md with project guidance
