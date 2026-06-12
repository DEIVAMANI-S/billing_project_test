import sqlite3

DB_NAME = "products.db"

def create_db():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT,
        price REAL
    )
    """)

    conn.commit()
    conn.close()


def add_product(name, price):

    conn = sqlite3.connect(DB_NAME)

    conn.execute(
        "INSERT INTO products(product_name, price) VALUES (?, ?)",
        (name, price)
    )

    conn.commit()
    conn.close()


def get_products():

    conn = sqlite3.connect(DB_NAME)

    rows = conn.execute(
        "SELECT * FROM products"
    ).fetchall()

    conn.close()

    return rows