
"""Unit tests for the reusable CSV data loader."""

import pandas as pd
import pytest

from customer_segmentation.data.data_loader import load_csv


def test_load_csv_successfully(tmp_path):
    """Verify that a valid CSV file loads correctly."""
    file_path = tmp_path / "customers.csv"

    expected_data = pd.DataFrame(
        {
            "customer_id": ["C001", "C002"],
            "customer_city": ["Paris", "Lyon"],
        }
    )
    expected_data.to_csv(file_path, index=False)

    actual_data = load_csv(file_path)

    pd.testing.assert_frame_equal(actual_data, expected_data)


def test_load_csv_file_not_found(tmp_path):
    """Verify that a missing CSV file raises an error."""
    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_csv(file_path)


def test_load_csv_unsupported_format(tmp_path):
    """Verify that unsupported file formats are rejected."""
    file_path = tmp_path / "customers.txt"
    file_path.write_text("customer_id\nC001", encoding="utf-8")

    with pytest.raises(ValueError):
        load_csv(file_path)
