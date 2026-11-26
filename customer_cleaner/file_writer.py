import csv
from pathlib import Path


def write_csv_file(
    records: list[dict[str, str]],
    output_path: str,
    fieldnames: list[str]
) -> None:
    """
    Write a list of dictionaries to a CSV file.

    Args:
        records: Records to write.
        output_path: Destination CSV file path.
        fieldnames: CSV column names.

    Returns:
        None
    """

    path = Path(output_path)

    # Create the output directory if it does not exist.
    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Open the output file.
    with path.open(
        mode="w",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        # Write CSV column headers.
        writer.writeheader()

        # Write customer records.
        writer.writerows(records)