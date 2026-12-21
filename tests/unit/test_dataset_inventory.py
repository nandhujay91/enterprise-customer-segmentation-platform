
"""Unit tests for dataset inventory functionality."""

from pathlib import Path

import pytest

from customer_segmentation.data.dataset_inventory import (
    DatasetFileInfo,
    inspect_dataset_directory,
)


def test_inspect_dataset_directory(tmp_path: Path) -> None:
    """Verify that files are correctly identified."""
    customers_file = tmp_path / "customers.csv"
    orders_file = tmp_path / "orders.csv"

    customers_file.write_text("customer_id\nC001\n", encoding="utf-8")
    orders_file.write_text("order_id\nO001\n", encoding="utf-8")

    inventory = inspect_dataset_directory(tmp_path)

    assert len(inventory) == 2
    assert all(
        isinstance(file_info, DatasetFileInfo)
        for file_info in inventory
    )

    file_names = {file_info.file_name for file_info in inventory}

    assert file_names == {"customers.csv", "orders.csv"}


def test_inspect_empty_directory(tmp_path: Path) -> None:
    """Verify that an empty directory returns an empty list."""
    inventory = inspect_dataset_directory(tmp_path)

    assert inventory == []


def test_inspect_missing_directory(tmp_path: Path) -> None:
    """Verify that a missing directory raises FileNotFoundError."""
    missing_directory = tmp_path / "missing"

    with pytest.raises(FileNotFoundError):
        inspect_dataset_directory(missing_directory)


def test_inspect_path_that_is_a_file(tmp_path: Path) -> None:
    """Verify that a file path raises NotADirectoryError."""
    file_path = tmp_path / "customers.csv"
    file_path.write_text("customer_id\nC001\n", encoding="utf-8")

    with pytest.raises(NotADirectoryError):
        inspect_dataset_directory(file_path)


def test_file_metadata_is_correct(tmp_path: Path) -> None:
    """Verify file format, size and megabyte conversion."""
    file_path = tmp_path / "customers.csv"
    file_content = "customer_id\nC001\n"
    file_path.write_text(file_content, encoding="utf-8")

    inventory = inspect_dataset_directory(tmp_path)

    file_info = inventory[0]

    assert file_info.file_name == "customers.csv"
    assert file_info.file_format == "CSV"
    assert file_info.file_size_bytes == len(file_path.read_bytes())
    assert file_info.file_size_mb == 0.0
