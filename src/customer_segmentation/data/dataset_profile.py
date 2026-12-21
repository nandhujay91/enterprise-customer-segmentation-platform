
"""
Dataset profiling module.

Provides structural and basic data-quality information
for the raw Olist CSV datasets.
"""

from dataclasses import dataclass
from pathlib import Path

import pandas as pd


@dataclass
class DatasetProfile:
    """Store structural and quality information about a dataset."""

    file_name: str
    row_count: int
    column_count: int
    column_names: list[str]
    data_types: dict[str, str]
    missing_values: dict[str, int]
    duplicate_rows: int


def profile_csv_file(file_path: Path) -> DatasetProfile:
    """
    Read a CSV file and generate its dataset profile.

    Args:
        file_path: Path to the CSV file.

    Returns:
        DatasetProfile containing dataset metadata.

    Raises:
        FileNotFoundError: If the CSV file does not exist.
        ValueError: If the file is not a CSV file.
    """
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset file not found: {file_path}"
        )

    if file_path.suffix.lower() != ".csv":
        raise ValueError(
            f"Expected a CSV file, received: {file_path.name}"
        )

    dataframe = pd.read_csv(file_path)

    return DatasetProfile(
        file_name=file_path.name,
        row_count=len(dataframe),
        column_count=len(dataframe.columns),
        column_names=dataframe.columns.tolist(),
        data_types={
            column: str(data_type)
            for column, data_type in dataframe.dtypes.items()
        },
        missing_values={
            column: int(missing_count)
            for column, missing_count
            in dataframe.isnull().sum().items()
        },
        duplicate_rows=int(dataframe.duplicated().sum()),
    )


def main() -> None:
    """Generate and display profiles for all raw Olist CSV files."""

    project_root = Path(__file__).resolve().parents[3]
    data_directory = project_root / "data" / "raw" / "olist"

    if not data_directory.exists():
        raise FileNotFoundError(
            f"Dataset directory not found: {data_directory}"
        )

    csv_files = sorted(data_directory.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in: {data_directory}"
        )

    for file_path in csv_files:
        profile = profile_csv_file(file_path)

        print("\n" + "=" * 70)
        print(f"DATASET PROFILE: {profile.file_name}")
        print("=" * 70)

        print(f"Rows: {profile.row_count:,}")
        print(f"Columns: {profile.column_count}")
        print(f"Duplicate rows: {profile.duplicate_rows:,}")

        print("\nCOLUMN DETAILS")
        print("-" * 70)

        for column in profile.column_names:
            data_type = profile.data_types[column]
            missing_count = profile.missing_values[column]

            print(
                f"{column:40} "
                f"{data_type:12} "
                f"Missing: {missing_count:,}"
            )


if __name__ == "__main__":
    main()
