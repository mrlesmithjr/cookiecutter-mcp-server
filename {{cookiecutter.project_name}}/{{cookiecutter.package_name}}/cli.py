import typer

app = typer.Typer(help="{{cookiecutter.description}}")


@app.command()
def status() -> None:
    """Show service status."""
    typer.echo("{{cookiecutter.project_name}} is available")


def main() -> None:
    app()


if __name__ == "__main__":
    main()
