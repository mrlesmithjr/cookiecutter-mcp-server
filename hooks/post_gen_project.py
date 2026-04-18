"""Post-generation hook: remove files not needed based on user choices."""

import os
import sys

PROJECT_DIR = os.path.realpath(os.path.curdir)
HAS_CLI = "{{ cookiecutter.has_cli }}" == "yes"
HAS_CONFIG = "{{ cookiecutter.has_config }}" == "yes"
PACKAGE = "{{ cookiecutter.package_name }}"


def remove(path: str) -> None:
    full = os.path.join(PROJECT_DIR, path)
    if os.path.isfile(full):
        os.remove(full)


if not HAS_CLI:
    remove(f"{PACKAGE}/cli.py")

if not HAS_CONFIG:
    remove("config.yaml.example")

print(f"Project '{{cookiecutter.project_name}}' created successfully.")
if HAS_CLI:
    print(f"  CLI entry point: {{cookiecutter.project_name}}")
print(f"  MCP entry point: {{cookiecutter.project_name}}-mcp")
print()
print("Next steps:")
print("  1. cd {{cookiecutter.project_name}}")
print("  2. uv tool install --editable .")
print("  3. claude mcp add -s user {{cookiecutter.project_name}}-mcp {{cookiecutter.project_name}}-mcp")
