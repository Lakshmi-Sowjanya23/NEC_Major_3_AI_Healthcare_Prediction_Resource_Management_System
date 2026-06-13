"""SQLite connection helpers for the healthcare database."""

import sqlite3

from config import DATABASE_PATH


def get_connection() -> sqlite3.Connection | None:
    """Create and return a row-enabled connection to the healthcare database."""
    try:
        connection = sqlite3.connect(DATABASE_PATH)
        connection.row_factory = sqlite3.Row
        return connection
    except sqlite3.Error as error:
        print(f"Unable to connect to the healthcare database: {error}")
        return None


def close_connection(connection: sqlite3.Connection | None) -> None:
    """Safely close an existing healthcare database connection."""
    if connection is None:
        return

    try:
        connection.close()
    except sqlite3.Error as error:
        print(f"Unable to close the healthcare database connection: {error}")
