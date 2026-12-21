
"""Unit tests for dataset profiling functionality."""

from pathlib import Path

import pandas as pd
import pytest

from customer_segmentation.data.dataset_profile import (
    DatasetProfile,
    profile_csv_file,
)


def test_profile_csv_file_successfully(tmp_path: Path) -> None:
    """Verify that a CSV file is profiled correctly."""
    file_path = tmp_path / "customers.csv"

    dataframe = pd.DataFrame(
        {
            "customer_id": ["C001", "C002", "C003"],
            "customer_city": ["Paris", "Lyon", None],
            "customer_state": ["SP", "RJ", "SP"],
        }
    )

    dataframe.to_csv(file_path, index=False)

    profile = profile_csv_file(file_path)

    assert isinstance(profile, DatasetProfile)
    assert profile.file_name == "customers.csv"
    assert profile.row_count == 3
    assert profile.column_count == 3

    assert profile.column_names == [
        "customer_id",
        "customer_city",
        "customer_state",
    ]

    assert profile.missing_values["customer_city"] == 1
    assert profile.missing_values["customer_id"] == 0
    assert profile.duplicate_rows == 0


def test_profile_csv_file_with_duplicates(tmp_path: Path) -> None:
    """Verify that duplicate rows are counted correctly."""
    file_path = tmp_path / "customers.csv"

    dataframe = pd.DataFrame(
        {
            "customer_id": ["C001", "C002", "C001"],
            "customer_city": ["Paris", "Lyon", "Paris"],
        }
    )

    dataframe.to_csv(file_path, index=False)

    profile = profile_csv_file(file_path)

    assert profile.row_count == 3
    assert profile.duplicate_rows == 1


def test_profile_missing_file(tmp_path: Path) -> None:
    """Verify that a missing CSV file raises FileNotFoundError."""
    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        profile_csv_file(file_path)


def test_profile_unsupported_file_format(tmp_path: Path) -> None:
    """Verify that non-CSV files are rejected."""
    file_path = tmp_path / "customers.txt"
    file_path.write_text("customer_id\nC001", encoding="utf-8")

    with pytest.raises(ValueError):
        profile_csv_file(file_path)


def test_profile_data_types(tmp_path: Path) -> None:
    """Verify that column data types are captured."""
    file_path = tmp_path / "customers.csv"

    dataframe = pd.DataFrame(
        {
            "customer_id": ["C001", "C002"],
            "customer_zip_code_prefix": [75001, 69001],
        }
    )

    dataframe.to_csv(file_path, index=False)

    profile = profile_csv_file(file_path)

    assert profile.data_types["customer_id"] == "str"
    assert profile.data_types["customer_zip_code_prefix"] == "int64"
