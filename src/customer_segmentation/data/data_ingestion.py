
"""Orchestrate ingestion of the Olist e-commerce datasets."""

import logging
from pathlib import Path

import pandas as pd

from customer_segmentation.common.config_loader import load_config
from customer_segmentation.data.data_loader import load_csv

logger = logging.getLogger(__name__)


def ingest_datasets(
    data_directory: Path,
    dataset_mapping: dict[str, str],
) -> dict[str, pd.DataFrame]:
    """Load configured Olist datasets from the raw data directory.

    Args:
        data_directory: Directory containing the raw CSV files.
        dataset_mapping: Mapping of dataset names to CSV filenames.

    Returns:
        Dictionary mapping dataset names to pandas DataFrames.

    Raises:
        FileNotFoundError: If the data directory or a required dataset
            is missing.
        ValueError: If the data directory is not a directory.
        RuntimeError: If a dataset cannot be loaded.
    """
    if not data_directory.exists():
        raise FileNotFoundError(
            f"Data directory not found: {data_directory}"
        )

    if not data_directory.is_dir():
        raise ValueError(
            f"Expected a directory, received: {data_directory}"
        )

    datasets: dict[str, pd.DataFrame] = {}

    for dataset_name, file_name in dataset_mapping.items():
        file_path = data_directory / file_name

        logger.info("Loading dataset: %s", dataset_name)

        datasets[dataset_name] = load_csv(file_path)

        logger.info(
            "Loaded %s: %d rows, %d columns",
            dataset_name,
            len(datasets[dataset_name]),
            len(datasets[dataset_name].columns),
        )

    logger.info(
        "Successfully ingested %d datasets.",
        len(datasets),
    )

    return datasets


def main() -> None:
    """Run the Olist dataset ingestion process."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    project_root = Path(__file__).resolve().parents[3]

    config_path = project_root / "configs" / "data_config.yaml"
    config = load_config(config_path)

    data_directory = (
        project_root / config["data"]["raw_directory"]
    )

    datasets = ingest_datasets(
        data_directory=data_directory,
        dataset_mapping=config["datasets"],
    )

    print("\nOLIST DATA INGESTION SUMMARY")
    print("-" * 55)

    for dataset_name, dataframe in datasets.items():
        print(
            f"{dataset_name:<20} "
            f"Rows: {len(dataframe):>10,} | "
            f"Columns: {len(dataframe.columns):>3}"
        )


if __name__ == "__main__":
    main()
