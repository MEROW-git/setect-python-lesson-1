import sqlite3
from pathlib import Path


BACKEND_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BACKEND_DIR / "products.db"
SCHEMA_PATH = BACKEND_DIR / "schema.sql"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))


def fetch_products():
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT id, name, price, quantity, price * quantity AS amount
            FROM products
            ORDER BY id
            """
        ).fetchall()
    return rows
