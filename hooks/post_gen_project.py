"""Post-generation hook: remove files not needed based on user choices."""

import os
import shutil
import sys

PROJECT_DIR = os.path.realpath(os.path.curdir)
HAS_CLI = "{{ cookiecutter.has_cli }}" == "yes"
HAS_CONFIG = "{{ cookiecutter.has_config }}" == "yes"
HAS_DATABASE = "{{ cookiecutter.has_database }}" == "yes"
PACKAGE = "{{ cookiecutter.package_name }}"


def remove(path: str) -> None:
    """Remove a file (no-op when absent)."""
    full = os.path.join(PROJECT_DIR, path)
    if os.path.isfile(full):
        os.remove(full)


def remove_dir(path: str) -> None:
    """Recursively remove a directory (no-op when absent)."""
    full = os.path.join(PROJECT_DIR, path)
    if os.path.isdir(full):
        shutil.rmtree(full)


if not HAS_CLI:
    remove(f"{PACKAGE}/cli.py")

if not HAS_CONFIG:
    remove("config.yaml.example")
    remove(f"{PACKAGE}/config.py")

if not HAS_DATABASE:
    remove_dir(f"{PACKAGE}/db")

print(f"Project '{{cookiecutter.project_name}}' created successfully.")
if HAS_CLI:
    print(f"  CLI entry point: {{cookiecutter.project_name}}")
print(f"  MCP entry point: {{cookiecutter.project_name}}-mcp")
print()
print("Next steps:")
print("  1. cd {{cookiecutter.project_name}}")
print("  2. uv tool install --editable .")
print("  3. claude mcp add -s user {{cookiecutter.project_name}}-mcp {{cookiecutter.project_name}}-mcp")
if HAS_DATABASE:
    print()
    print("Database:")
    print("  The database schema is auto-created on first use -- no setup required.")
    if HAS_CLI:
        print("  To initialize explicitly: {{cookiecutter.project_name}} db init")
