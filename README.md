# Customer Data Cleaner

A Python application that cleans, validates, and processes customer data from CSV files. It identifies duplicate records, handles missing mandatory fields, validates email addresses, standardises text values, and generates separate CSV files for valid and invalid records.

## Features

- **CSV File Reading:** Reads customer data from user-provided CSV files.
- **Text Cleaning:** Removes unnecessary leading and trailing spaces.
- **Data Standardisation:** Converts email addresses to lowercase and standardises city names.
- **Duplicate Detection:** Identifies and removes duplicate customer records.
- **Mandatory Field Validation:** Checks whether user-specified mandatory fields contain values.
- **Email Validation:** Validates email addresses using regular expressions.
- **Invalid Record Tracking:** Records validation errors for rejected customer records.
- **CSV Report Generation:** Generates separate files for valid and invalid records.
- **Interactive User Input:** Allows users to provide the CSV path and select mandatory columns.
- **Logging:** Records application events and errors for debugging.

## Technologies Used

- Python 3.10+
- CSV
- pathlib
- Regular Expressions (re)
- Logging
- Python Standard Library

No external dependencies are required.

## Project Structure

```text
customer_data_cleaner/
│
├── main.py
│
├── data/
│   └── customers.csv
│
├── output/
│   ├── cleaned_customers.csv
│   └── invalid_records.csv
│
├── logs/
│   └── app.log
│
├── customer_cleaner/
│   ├── __init__.py
│   ├── file_reader.py
│   ├── data_cleaner.py
│   ├── duplicate_handler.py
│   ├── validator.py
│   ├── file_writer.py
│   ├── report_generator.py
│   ├── input_handler.py
│   └── logging_config.py
│
├── tests/
│
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Alinps/customer_data_cleaner
```

### 2. Navigate to the project directory

```bash
cd customer_data_cleaner
```

### 3. Run the application

```bash
python main.py
```

Python 3.10 or later is recommended.

## Input CSV Format

The application accepts CSV files containing customer information.

Example:

```csv
Name,Email,Phone,City
John,john@gmail.com,9876543210,Kochi
Mary,mary@gmail.com,,Trivandrum
John,john@gmail.com,9876543210,Kochi
Alex,alex.gmail.com,9876543211,kochi
,unknown@gmail.com,9876543212,Kozhikode
```

The application reads the available column names and allows users to specify which columns are mandatory.

## Application Workflow

1. Ask the user to provide the input CSV file path.
2. Read customer records from the CSV file.
3. Display the available column names.
4. Ask the user to specify mandatory columns.
5. Clean and standardise customer data.
6. Identify and remove duplicate records.
7. Validate mandatory fields.
8. Validate email addresses.
9. Separate valid and invalid records.
10. Generate output CSV files.
11. Display a processing summary.

## Output Files

### 1. cleaned_customers.csv

Contains customer records that successfully pass validation.

Example:

```csv
Name,Email,Phone,City
John,john@gmail.com,9876543210,Kochi
```

### 2. invalid_records.csv

Contains records that fail validation, along with the reason for rejection.

Example:

```csv
Name,Email,Phone,City,Reason
Mary,mary@gmail.com,,Trivandrum,Phone is missing
Alex,alex.gmail.com,9876543211,Kochi,Email format is invalid
```

### 3. app.log

Contains application execution events, warnings, and errors to help with troubleshooting.

## Processing Summary

After processing, the application displays a summary containing:

- Total records processed
- Duplicate records removed
- Unique records
- Valid records
- Invalid records

The following consistency conditions should hold:

```text
Unique Records = Total Records - Duplicates Removed

Unique Records = Valid Records + Invalid Records
```

## Error Handling

The application handles common errors, including:

- Input file not found
- Invalid file paths
- File permission errors
- Invalid CSV input
- Unexpected application errors

Error details are recorded in the application log.

## Design Principles

The application follows modular programming principles and separates responsibilities into dedicated modules.

- **Single Responsibility Principle:** Each module handles a specific responsibility.
- **Code Reusability:** Functions are designed to be reusable.
- **Separation of Concerns:** File reading, cleaning, validation, writing, and reporting are independent.
- **Error Handling:** Meaningful exceptions are raised and handled.
- **Maintainability:** Type hints, docstrings, and structured modules improve readability.

## Future Improvements

- Support Excel files.
- Add configurable validation rules.
- Implement phone number validation.
- Add a graphical user interface.
- Support custom duplicate detection based on selected columns.
- Add comprehensive automated unit tests.
- Generate detailed processing reports.

## License

This project is available for educational and personal use.
