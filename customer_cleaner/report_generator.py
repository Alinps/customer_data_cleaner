def generate_report(
    total_records: int,
    duplicates_removed: int,
    valid_records: int,
    invalid_records: int
) -> None:
    """
    Display a summary of the customer data cleaning process.

    Args:
        total_records: Total records read from the CSV.
        duplicates_removed: Number of duplicate records removed.
        valid_records: Number of valid records.
        invalid_records: Number of invalid records.

    Returns:
        None
    """

    unique_records = total_records - duplicates_removed

    print("\n")
    print("=" * 45)
    print("       CUSTOMER DATA CLEANING REPORT")
    print("=" * 45)

    print(f"{'Total records processed':<30}: {total_records}")
    print(f"{'Duplicates removed':<30}: {duplicates_removed}")
    print(f"{'Unique records':<30}: {unique_records}")
    print(f"{'Valid records':<30}: {valid_records}")
    print(f"{'Invalid records':<30}: {invalid_records}")

    print("=" * 45)