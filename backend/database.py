import os
from contextlib import contextmanager
from pathlib import Path

import pymysql
from dotenv import load_dotenv


BACKEND_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BACKEND_DIR.parent
SCHEMA_PATH = BACKEND_DIR / "schema.sql"

load_dotenv(PROJECT_DIR / ".env")


def get_database_config():
    required_names = (
        "MYSQL_HOST",
        "MYSQL_PORT",
        "MYSQL_USER",
        "MYSQL_PASSWORD",
        "MYSQL_DATABASE",
    )
    missing = [name for name in required_names if not os.environ.get(name)]
    if missing:
        raise RuntimeError(f"Missing MySQL settings: {', '.join(missing)}")

    return {
        "host": os.environ["MYSQL_HOST"],
        "port": int(os.environ["MYSQL_PORT"]),
        "user": os.environ["MYSQL_USER"],
        "password": os.environ["MYSQL_PASSWORD"],
        "database": os.environ["MYSQL_DATABASE"],
        "connect_timeout": 10,
        "ssl": {"check_hostname": False},
    }


@contextmanager
def get_connection():
    connection = pymysql.connect(**get_database_config())
    try:
        yield connection
    finally:
        connection.close()


def test_connection():
    with get_connection() as connection:
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT DATABASE()")
            return cursor.fetchone()[0]
        finally:
            cursor.close()


def initialize_database():
    starter_products = [
        ("001", "Fanta", 100, 10),
        ("002", "Coca", 200, 20),
        ("003", "Idol", 300, 30),
        ("004", "Sting", 400, 40),
        ("005", "Yoes", 500, 50),
        ("006", "Milk", 600, 60),
    ]
    with get_connection() as connection:
        cursor = connection.cursor()
        try:
            cursor.execute(SCHEMA_PATH.read_text(encoding="utf-8-sig"))
            cursor.executemany(
                """
                INSERT IGNORE INTO products (id, name, price, quantity)
                VALUES (%s, %s, %s, %s)
                """,
                starter_products,
            )
            connection.commit()
        finally:
            cursor.close()


def fetch_products():
    with get_connection() as connection:
        cursor = connection.cursor(pymysql.cursors.DictCursor)
        try:
            cursor.execute(
                """
                SELECT id, name, price, quantity, price * quantity AS amount
                FROM products
                ORDER BY id
                """
            )
            return cursor.fetchall()
        finally:
            cursor.close()


def fetch_product(product_id):
    with get_connection() as connection:
        cursor = connection.cursor(pymysql.cursors.DictCursor)
        try:
            cursor.execute(
                "SELECT id, name, price, quantity FROM products WHERE id = %s",
                (product_id,),
            )
            return cursor.fetchone()
        finally:
            cursor.close()


def create_product(product_id, name, price, quantity):
    with get_connection() as connection:
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO products (id, name, price, quantity) VALUES (%s, %s, %s, %s)",
                (product_id, name, price, quantity),
            )
            connection.commit()
        finally:
            cursor.close()


def update_product(product_id, name, price, quantity):
    with get_connection() as connection:
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE products SET name = %s, price = %s, quantity = %s WHERE id = %s",
                (name, price, quantity, product_id),
            )
            connection.commit()
        finally:
            cursor.close()


def delete_product(product_id):
    with get_connection() as connection:
        cursor = connection.cursor()
        try:
            cursor.execute("DELETE FROM products WHERE id = %s", (product_id,))
            connection.commit()
        finally:
            cursor.close()


def fetch_dashboard_summary():
    with get_connection() as connection:
        cursor = connection.cursor(pymysql.cursors.DictCursor)
        try:
            cursor.execute(
                """
                SELECT
                    COUNT(*) AS product_count,
                    COALESCE(SUM(quantity), 0) AS total_quantity,
                    COALESCE(SUM(price * quantity), 0) AS inventory_value
                FROM products
                """
            )
            return cursor.fetchone()
        finally:
            cursor.close()
