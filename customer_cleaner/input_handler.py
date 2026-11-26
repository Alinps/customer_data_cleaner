def get_file_path() -> str:
    """
    Ask the user to provide the input CSV file path.

    Returns:
        The provided file path.
    """

    file_path = input(
        "\nEnter the CSV file path: "
    ).strip()

    if not file_path:
        raise ValueError("File path cannot be empty.")

    return file_path


def get_mandatory_fields(
    available_columns: list[str]
) -> list[str]:
    """
    Ask the user to specify mandatory CSV columns.

    Args:
        available_columns: Column names available in the CSV.

    Returns:
        A list of validated mandatory column names.
    """

    print("\nAvailable columns:")

    for index, column in enumerate(
        available_columns,
        start=1
    ):
        print(f"{index}. {column}")

    while True:

        user_input = input(
            "\nEnter mandatory columns "
            "(comma-separated): "
        )

        mandatory_fields = [
            field.strip()
            for field in user_input.split(",")
            if field.strip()
        ]

        # Remove duplicate column selections.
        mandatory_fields = list(
            dict.fromkeys(mandatory_fields)
        )

        if not mandatory_fields:
            print("Please specify at least one column.")
            continue

        # Identify invalid column names.
        invalid_fields = [
            field
            for field in mandatory_fields
            if field not in available_columns
        ]

        if invalid_fields:
            print(
                f"Invalid columns: {invalid_fields}"
            )
            print("Please enter valid column names.")
            continue

        return mandatory_fields