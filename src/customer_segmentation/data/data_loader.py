
"""Reusable utilities for loading raw CSV datasets."""

from pathlib import Path

import pandas as pd


def load_csv(file_path: Path) -> pd.DataFrame:
    """Load a CSV file into a pandas DataFrame.

    Args:
        file_path: Path to the CSV file.

    Returns:
        A pandas DataFrame containing the loaded data.

    Raises:
        FileNotFoundError: If the CSV file does not exist.
        ValueError: If the file is not a CSV file.
        RuntimeError: If the CSV file cannot be loaded.
    """
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset file not found: {file_path}"
        )

    if file_path.suffix.lower() != ".csv":
        raise ValueError(
            f"Unsupported file format: {file_path.suffix}"
        )

    try:
        dataframe = pd.read_csv(file_path)
    except (pd.errors.ParserError, UnicodeDecodeError, OSError) as exc:
        raise RuntimeError(
            f"Failed to load dataset: {file_path}"
        ) from exc

    return dataframe
