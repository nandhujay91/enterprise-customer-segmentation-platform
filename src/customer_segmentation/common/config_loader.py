
"""Utilities for loading project configuration files."""

from pathlib import Path
from typing import Any

import yaml


def load_config(config_path: Path) -> dict[str, Any]:
    """Load and validate a YAML configuration file.

    Args:
        config_path: Path to the YAML configuration file.

    Returns:
        Configuration data as a Python dictionary.

    Raises:
        FileNotFoundError: If the configuration file does not exist.
        ValueError: If the YAML content is invalid.
        TypeError: If the YAML content is not a mapping.
    """
    if not config_path.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {config_path}"
        )

    try:
        with config_path.open("r", encoding="utf-8") as file:
            config = yaml.safe_load(file)

    except yaml.YAMLError as exc:
        raise ValueError(
            f"Invalid YAML configuration: {config_path}"
        ) from exc

    if not isinstance(config, dict):
        raise TypeError(
            f"Configuration must contain a YAML mapping: {config_path}"
        )

    return config
