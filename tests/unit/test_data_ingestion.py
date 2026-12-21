
"""Unit tests for dataset ingestion functionality."""

from pathlib import Path

import pandas as pd
import pytest

from customer_segmentation.data.data_ingestion import ingest_datasets


def test_ingest_all_configured_datasets(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify that all configured datasets are loaded."""
    dataset_mapping = {
        "customers": "customers.csv",
        "orders": "orders.csv",
        "payments": "payments.csv",
    }

    def mock_load_csv(file_path: Path) -> pd.DataFrame:
        """Return a sample DataFrame for each requested file."""
        return pd.DataFrame({"id": [1, 2, 3]})

    monkeypatch.setattr(
        "customer_segmentation.data.data_ingestion.load_csv",
        mock_load_csv,
    )

    datasets = ingest_datasets(
        data_directory=tmp_path,
        dataset_mapping=dataset_mapping,
    )

    assert len(datasets) == 3
    assert set(datasets.keys()) == set(dataset_mapping.keys())

    assert all(
        isinstance(dataframe, pd.DataFrame)
        for dataframe in datasets.values()
    )


def test_ingest_missing_directory(tmp_path: Path) -> None:
    """Verify that a missing directory raises FileNotFoundError."""
    missing_directory = tmp_path / "missing"

    with pytest.raises(FileNotFoundError):
        ingest_datasets(
            data_directory=missing_directory,
            dataset_mapping={"customers": "customers.csv"},
        )


def test_ingest_path_is_not_directory(tmp_path: Path) -> None:
    """Verify that a file path raises ValueError."""
    file_path = tmp_path / "customers.csv"
    file_path.write_text("customer_id\nC001\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Expected a directory"):
        ingest_datasets(
            data_directory=file_path,
            dataset_mapping={"customers": "customers.csv"},
        )
