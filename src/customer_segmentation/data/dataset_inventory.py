
"""
Dataset inventory module.

Inspects the raw Olist dataset directory and reports
basic metadata about the available files.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class DatasetFileInfo:
    """Store metadata about a dataset file."""

    file_name: str
    file_format: str
    file_size_bytes: int

    @property
    def file_size_mb(self) -> float:
        """Return file size in megabytes."""
        return round(self.file_size_bytes / (1024 ** 2), 2)


def inspect_dataset_directory(
    data_directory: Path,
) -> list[DatasetFileInfo]:
    """
    Inspect files in the given dataset directory.

    Args:
        data_directory: Path to the raw dataset directory.

    Returns:
        A list containing metadata for each file.

    Raises:
        FileNotFoundError: If the directory does not exist.
        NotADirectoryError: If the path is not a directory.
    """
    if not data_directory.exists():
        raise FileNotFoundError(
            f"Dataset directory not found: {data_directory}"
        )

    if not data_directory.is_dir():
        raise NotADirectoryError(
            f"Expected a directory, received: {data_directory}"
        )

    inventory = []

    for file_path in sorted(data_directory.iterdir()):
        if file_path.is_file():
            inventory.append(
                DatasetFileInfo(
                    file_name=file_path.name,
                    file_format=file_path.suffix.lstrip(".").upper(),
                    file_size_bytes=file_path.stat().st_size,
                )
            )

    return inventory


def main() -> None:
    """Run the dataset inventory inspection."""
    project_root = Path(__file__).resolve().parents[3]
    data_directory = project_root / "data" / "raw" / "olist"

    inventory = inspect_dataset_directory(data_directory)

    print("\nOLIST DATASET INVENTORY")
    print("-" * 75)
    print(f"{'FILE NAME':45} {'FORMAT':10} {'SIZE (MB)':>12}")
    print("-" * 75)

    for file_info in inventory:
        print(
            f"{file_info.file_name:45} "
            f"{file_info.file_format:10} "
            f"{file_info.file_size_mb:>12.2f}"
        )

    print("-" * 75)
    print(f"Total files: {len(inventory)}")


if __name__ == "__main__":
    main()
