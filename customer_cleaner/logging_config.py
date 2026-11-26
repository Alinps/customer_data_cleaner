import logging
from pathlib import Path


def setup_logging() -> logging.Logger:
    """
    Configure application logging.

    Returns:
        Configured application logger.
    """

    log_directory = Path("logs")
    log_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    log_file = log_directory / "app.log"

    logger = logging.getLogger("customer_cleaner")
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers.
    if not logger.handlers:

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | "
            "%(name)s | %(message)s"
        )

        # Log messages to a file.
        file_handler = logging.FileHandler(
            log_file,
            encoding="utf-8"
        )
        file_handler.setFormatter(formatter)

        # Display log messages in the terminal.
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    logger.propagate = False

    return logger