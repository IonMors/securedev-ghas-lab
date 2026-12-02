
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent.parent / "securedev.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def search_users_by_name(name: str):
    """Return users whose names contain the supplied search text safely."""
    query = """
        SELECT id, name, email
        FROM users
        WHERE name LIKE ?
    """

    search_pattern = f"%{name}%"

    with get_connection() as connection:
        return connection.execute(query, (search_pattern,)).fetchall()


def search_users_unsafe(name: str):
    """Intentionally vulnerable query for the CodeQL training lab.

    Do not copy this pattern into production code. The input is interpolated
    directly into the SQL statement instead of being passed as a parameter.
    """
    query = f"""
        SELECT id, name, email
        FROM users
        WHERE name LIKE '%{name}%'
    """

    with get_connection() as connection:
        return connection.execute(query).fetchall()


def get_user_by_email_unsafe(email: str):
    """Second intentionally vulnerable query for CodeQL training."""
    query = f"""
        SELECT id, name, email
        FROM users
        WHERE email = '{email}'
    """

    with get_connection() as connection:
        return connection.execute(query).fetchone()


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
