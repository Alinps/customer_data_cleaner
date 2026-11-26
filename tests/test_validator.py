
from customer_cleaner.validator import (
    validate_mandatory_fields,
    validate_email
)


def main():

    # Test 1: Mandatory field validation

    customer = {
        "Name": "Mary",
        "Email": "mary@gmail.com",
        "Phone": "",
        "City": "Trivandrum"
    }

    mandatory_fields = [
        "Name",
        "Email",
        "Phone",
        "City"
    ]

    errors = validate_mandatory_fields(
        customer,
        mandatory_fields
    )

    print("Mandatory Field Validation:")
    print(errors)

    # Test 2: Multiple missing fields

    customer_2 = {
        "Name": "",
        "Email": "john@gmail.com"
    }

    errors = validate_mandatory_fields(
        customer_2,
        mandatory_fields
    )

    print("\nMultiple Missing Fields:")
    print(errors)

    # Test 3: Email validation

    emails = [
        "john@gmail.com",
        "mary@yahoo.com",
        "john.gmail.com",
        "john@",
        "@gmail.com",
        "john@@gmail.com",
        ""
    ]

    print("\nEmail Validation:")

    for email in emails:
        result = validate_email(email)

        print(f"{email:<25} {result}")


if __name__ == "__main__":
    main()
