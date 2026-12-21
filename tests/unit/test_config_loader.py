
"""Unit tests for configuration loading functionality."""

from pathlib import Path

import pytest

from customer_segmentation.common.config_loader import load_config


def test_load_config_successfully(tmp_path: Path) -> None:
    """Verify that a valid YAML configuration loads correctly."""
    config_path = tmp_path / "data_config.yaml"

    config_content = """
project:
  name: customer-segmentation

data:
  raw_directory: data/raw/olist

datasets:
  customers: olist_customers_dataset.csv
"""

    config_path.write_text(config_content, encoding="utf-8")

    config = load_config(config_path)

    assert config["project"]["name"] == "customer-segmentation"
    assert config["data"]["raw_directory"] == "data/raw/olist"
    assert (
        config["datasets"]["customers"]
        == "olist_customers_dataset.csv"
    )


def test_load_config_missing_file(tmp_path: Path) -> None:
    """Verify that a missing configuration raises FileNotFoundError."""
    config_path = tmp_path / "missing.yaml"

    with pytest.raises(FileNotFoundError):
        load_config(config_path)


def test_load_config_invalid_yaml(tmp_path: Path) -> None:
    """Verify that invalid YAML raises ValueError."""
    config_path = tmp_path / "invalid.yaml"
    config_path.write_text(
        "project:\n  name: [invalid",
        encoding="utf-8",
    )

    with pytest.raises(
        ValueError,
        match="Invalid YAML configuration",
    ):
        load_config(config_path)


def test_load_config_empty_file(tmp_path: Path) -> None:
    """Verify that an empty YAML file raises TypeError."""
    config_path = tmp_path / "empty.yaml"
    config_path.write_text("", encoding="utf-8")

    with pytest.raises(TypeError, match="YAML mapping"):
        load_config(config_path)


def test_load_config_returns_dictionary(tmp_path: Path) -> None:
    """Verify that the loaded configuration is a dictionary."""
    config_path = tmp_path / "config.yaml"
    config_path.write_text(
        "project:\n  name: test-project\n",
        encoding="utf-8",
    )

    config = load_config(config_path)

    assert isinstance(config, dict)
