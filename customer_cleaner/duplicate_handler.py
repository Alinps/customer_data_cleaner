def remove_duplicates(
    records: list[dict[str, str]]
) -> tuple[list[dict[str, str]], int]:
    """
    Identify and remove duplicate customer records.

    Args:
        records: List of cleaned customer dictionaries.

    Returns:
        A tuple containing:
        - List of unique customer records.
        - Number of duplicate records removed.
    """

    unique_records = []
    seen_records = set()
    duplicates_removed = 0

    for record in records:

        # Convert dictionary into a hashable representation.
        record_key = tuple(sorted(record.items()))

        # Check whether the record already exists.
        if record_key in seen_records:
            duplicates_removed += 1

        else:
            seen_records.add(record_key)
            unique_records.append(record)

    return unique_records, duplicates_removed