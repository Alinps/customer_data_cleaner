import csv
from pathlib import Path


def read_csv_file(file_path):
    """
    Read customer records from a CSV file.

    Args:
        file_path: Path to the input CSV file.

    Returns:
        A list of dictionaries containing customer records.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Input file not found: {path}"
        )

    if not path.is_file():
        raise ValueError(
            f"The provided path is not a file: {path}"
        )

    with path.open(
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no header.")

        records = list(reader)

    return records