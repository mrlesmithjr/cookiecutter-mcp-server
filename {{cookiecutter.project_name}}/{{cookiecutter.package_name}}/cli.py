import typer
{%- if cookiecutter.has_database == "yes" %}

from {{cookiecutter.package_name}}.db import connect, get_db_path
{%- endif %}

app = typer.Typer(help="{{cookiecutter.description}}")
{%- if cookiecutter.has_database == "yes" %}
db_app = typer.Typer(help="Database management commands.")
app.add_typer(db_app, name="db")


@db_app.command("init")
def db_init() -> None:
    """Initialize (or verify) the database schema; auto-runs on first MCP call too."""
    db_path = get_db_path()
    conn = connect()
    conn.close()
    typer.echo(f"Database initialized at: {db_path}")
{%- endif %}


@app.command()
def status() -> None:
    """Show service status."""
    typer.echo("{{cookiecutter.project_name}} is available")


def main() -> None:
    app()


if __name__ == "__main__":
    main()
