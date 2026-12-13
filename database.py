import sqlite3
from datetime import datetime

DB_NAME = "users.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                telegram_id INTEGER PRIMARY KEY,
                display_name TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def get_user(telegram_id):
    with get_connection() as connection:
        return connection.execute(
            """
            SELECT telegram_id, display_name, created_at
            FROM users
            WHERE telegram_id = ?
            """,
            (telegram_id,)
        ).fetchone()


def create_user(telegram_id, display_name):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO users (
                telegram_id,
                display_name,
                created_at
            )
            VALUES (?, ?, ?)
            """,
            (
                telegram_id,
                display_name,
                datetime.now().isoformat(timespec="seconds")
            )
        )