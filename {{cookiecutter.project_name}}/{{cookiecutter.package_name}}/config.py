"""Configuration loader for {{cookiecutter.project_name}}."""

from pathlib import Path

import yaml

CONFIG_PATH = Path.home() / ".config" / "{{cookiecutter.package_name}}" / "config.yaml"


def load_config() -> dict:
    """Load configuration from CONFIG_PATH; returns {} when the file is absent."""
    if not CONFIG_PATH.exists():
        return {}
    with CONFIG_PATH.open() as fh:
        return yaml.safe_load(fh) or {}


def require(config: dict, *keys: str) -> None:
    """Raise RuntimeError naming missing keys and the expected config path."""
    missing = [k for k in keys if k not in config or config[k] is None]
    if missing:
        raise RuntimeError(
            f"Missing required config: {', '.join(missing)}. Set them in {CONFIG_PATH}"
        )
