from customer_cleaner.file_reader import read_csv_file
from customer_cleaner.data_cleaner import clean_customer_record
from customer_cleaner.duplicate_handler import remove_duplicates
from customer_cleaner.validator import validate_customer_record
from customer_cleaner.file_writer import write_csv_file
from customer_cleaner.report_generator import generate_report
from customer_cleaner.input_handler import (
    get_file_path,
    get_mandatory_fields
)
import logging
from customer_cleaner.logging_config import setup_logging



def main() -> None:
    """
    Execute the customer data cleaning pipeline.

    """
    try:

        logger = logging.getLogger("customer_cleaner")

        # Step 1: Get input CSV file path.
        file_path = get_file_path()

        # Step 2: Read CSV records.
        records = read_csv_file(file_path)

        if not records:
            raise ValueError(
                "The CSV file contains no customer records."
            )
        logger.info("Successfully read %d records.",len(records))

        # Step 3: Get available column names.
        available_columns = list(records[0].keys())

        # Step 4: Ask the user to specify mandatory columns.
        mandatory_fields = get_mandatory_fields(available_columns)       
        records = read_csv_file(file_path)

        print(f"Total records read: {len(records)}")

        # Step 2: Clean customer records.
        cleaned_records = []

        for record in records:
            cleaned_record = clean_customer_record(record)
            cleaned_records.append(cleaned_record)

        # Step 3: Remove duplicate records.
        unique_records, duplicates_removed = remove_duplicates(
            cleaned_records
        )

        logger.info("Duplicate removal completed. ""Duplicates removed: %d",duplicates_removed)

        # Step 4: Validate records.
        valid_records = []
        invalid_records = []

        for record in unique_records:

            errors = validate_customer_record(
                record,
                mandatory_fields
            )

            if errors:
                invalid_record = record.copy()
                invalid_record["Reason"] = "; ".join(errors)

                invalid_records.append(invalid_record)

            else:
                valid_records.append(record)

        logger.info(
        "Validation completed. Valid: %d, Invalid: %d",
        len(valid_records),
        len(invalid_records)
    )

        # Step 5: Display processing results.
        print("\n========== Processing Results ==========")

        print("\nValid Records:")
        for record in valid_records:
            print(record)

        print("\nInvalid Records:")
        for record in invalid_records:
            print(record)

            # Step 5: Write valid records.
        fieldnames = list(records[0].keys())

        write_csv_file(
            records=valid_records,
            output_path="output/cleaned_customers.csv",
            fieldnames=fieldnames
        )

        # Step 6: Write invalid records.
        invalid_fieldnames = fieldnames + ["Reason"]

        write_csv_file(
            records=invalid_records,
            output_path="output/invalid_records.csv",
            fieldnames=invalid_fieldnames
        )

        
        logger.info("Output CSV files generated successfully.")

        generate_report(
        total_records=len(records),
        duplicates_removed=duplicates_removed,
        valid_records=len(valid_records),
        invalid_records=len(invalid_records))

    except FileNotFoundError as error:

        logger.error("Input file not found: %s", error)
        print(f"\nError: {error}")

    except PermissionError as error:

        logger.error("Permission denied: %s", error)
        print("\nError: Permission denied while accessing a file.")

    except (ValueError, csv.Error) as error:

        logger.error("Invalid input or CSV data: %s", error)
        print(f"\nError: {error}")

    except OSError as error:

        logger.error("File system operation failed: %s", error)
        print("\nError: Unable to complete a file operation.")

    except Exception:

        logger.exception("Unexpected application error.")
        print(
            "\nAn unexpected error occurred. "
            "Check logs/app.log for details.")


if __name__ == "__main__":
    setup_logging()
    main()