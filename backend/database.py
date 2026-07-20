import sqlite3
from contextlib import contextmanager
from pathlib import Path


BACKEND_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BACKEND_DIR / "products.db"
SCHEMA_PATH = BACKEND_DIR / "schema.sql"


@contextmanager
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    try:
        with connection:
            yield connection
    finally:
        connection.close()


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


def fetch_product(product_id):
    with get_connection() as connection:
        return connection.execute(
            "SELECT id, name, price, quantity FROM products WHERE id = ?",
            (product_id,),
        ).fetchone()


def create_product(product_id, name, price, quantity):
    with get_connection() as connection:
        connection.execute(
            "INSERT INTO products (id, name, price, quantity) VALUES (?, ?, ?, ?)",
            (product_id, name, price, quantity),
        )


def update_product(product_id, name, price, quantity):
    with get_connection() as connection:
        connection.execute(
            "UPDATE products SET name = ?, price = ?, quantity = ? WHERE id = ?",
            (name, price, quantity, product_id),
        )


def delete_product(product_id):
    with get_connection() as connection:
        connection.execute("DELETE FROM products WHERE id = ?", (product_id,))


def fetch_dashboard_summary():
    with get_connection() as connection:
        return connection.execute(
            """
            SELECT
                COUNT(*) AS product_count,
                COALESCE(SUM(quantity), 0) AS total_quantity,
                COALESCE(SUM(price * quantity), 0) AS inventory_value
            FROM products
            """
        ).fetchone()
