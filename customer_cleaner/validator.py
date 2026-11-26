
import re


def validate_mandatory_fields(
    record: dict[str, str],
    mandatory_fields: list[str]
) -> list[str]:
    """
    Validate mandatory fields in a customer record.

    Args:
        record: Dictionary containing customer information.
        mandatory_fields: List of required column names.

    Returns:
        A list of validation error messages.
        Returns an empty list if all mandatory fields are valid.
    """

    errors = []

    for field in mandatory_fields:

        value = record.get(field)

        if value is None or not value.strip():
            errors.append(f"{field} is missing")

    return errors


def validate_email(email: str) -> bool:
    """
    Validate the basic formatting of an email address.

    Args:
        email: Email address to validate.

    Returns:
        True if the email format is valid, otherwise False.
    """

    if not email:
        return False

    email_pattern = (
        r"^[A-Za-z0-9._%+-]+"
        r"@[A-Za-z0-9.-]+"
        r"\.[A-Za-z]{2,}$"
    )

    return bool(re.fullmatch(email_pattern, email))





def validate_customer_record(
    record: dict[str, str],
    mandatory_fields: list[str]
) -> list[str]:
    """
    Validate a complete customer record.

    Args:
        record: Customer record to validate.
        mandatory_fields: Required column names.

    Returns:
        A list of validation errors.
    """
    errors = validate_mandatory_fields(
        record,
        mandatory_fields
    )

    email = record.get("Email", "").strip()

    # Validate email only when it is not empty.
    # Missing mandatory emails are already reported above.
    if email and not validate_email(email):
        errors.append("Email format is invalid")

    return errors
