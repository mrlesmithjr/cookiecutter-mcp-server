"""Smoke tests for {{cookiecutter.project_name}} MCP server."""

import json

import pytest

from {{cookiecutter.package_name}}.mcp_server import example_tool


def test_example_tool_returns_json():
    result = example_tool("hello")
    parsed = json.loads(result)
    assert "result" in parsed or "error" in parsed


def test_example_tool_error_shape():
    """Error responses must be JSON with an 'error' key."""
    # Trigger an error by passing something unexpected if applicable.
    # Replace with a real error path once you add your tools.
    pass
