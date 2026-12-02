
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent.parent / "securedev.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL
            )
            """
        )

        connection.executemany(
            """
            INSERT OR IGNORE INTO users (id, name, email)
            VALUES (?, ?, ?)
            """,
            [
                (1, "Alice", "alice@example.test"),
                (2, "Bob", "bob@example.test"),
                (3, "Charlie", "charlie@example.test"),
            ],
        )
