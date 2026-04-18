# {{cookiecutter.project_name}}

{{cookiecutter.description}}

## Setup
{% if cookiecutter.has_config == "yes" %}
1. Copy `config.yaml.example` to `config.yaml` and fill in your values.
2. Install the tool:
{% else %}
1. Install the tool:
{% endif %}

```bash
uv tool install --editable .
```

## MCP Server

Register with Claude Code:

```bash
claude mcp add -s user {{cookiecutter.project_name}}-mcp {{cookiecutter.project_name}}-mcp
```

Or add to Claude Desktop (`~/.claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "{{cookiecutter.project_name}}": {
      "command": "{{cookiecutter.project_name}}-mcp"
    }
  }
}
```
{% if cookiecutter.has_cli == "yes" %}
## CLI

```bash
{{cookiecutter.project_name}} --help
```
{% endif %}

## License

MIT
