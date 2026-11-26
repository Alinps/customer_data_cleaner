def clean_text(value: str | None) -> str:
    """
    Clean a text value.

    Args:
        value: Input text or None.

    Returns:
        Cleaned text.
    """
    if value is None:
        return ""

    return value.strip()


def clean_customer_record(
    data: dict[str, str]
) -> dict[str, str]:
    """
    Clean all fields in a customer record.

    Args:
        data: Dictionary containing customer information.

    Returns:
        A new dictionary containing cleaned information.
    """

    cleaned_data = {}

    # Clean all fields.
    for key, value in data.items():
        cleaned_data[key] = clean_text(value)

    # Standardise specific fields.
    if "Email" in cleaned_data:
        cleaned_data["Email"] = cleaned_data["Email"].lower()

    if "City" in cleaned_data:
        cleaned_data["City"] = cleaned_data["City"].title()

    return cleaned_data