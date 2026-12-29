import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("market.db")


def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    db.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, price REAL NOT NULL CHECK(price >= 0), stock INTEGER NOT NULL CHECK(stock >= 0))")
    db.execute("CREATE TABLE IF NOT EXISTS sales (id INTEGER PRIMARY KEY, product_id INTEGER NOT NULL, quantity INTEGER NOT NULL, total REAL NOT NULL, created TEXT DEFAULT CURRENT_TIMESTAMP)")
    return db


def seed():
    with connect() as db:
        db.executemany("INSERT OR IGNORE INTO products(name,price,stock) VALUES(?,?,?)",
                       [("Süt", 38, 24), ("Ekmek", 12, 35), ("Yumurta", 95, 8), ("Pirinç", 72, 18)])


def products():
    with connect() as db:
        return [dict(row) for row in db.execute("SELECT * FROM products ORDER BY name")]


def add_product(name, price, stock):
    if not name.strip() or price < 0 or stock < 0:
        raise ValueError("Ürün bilgileri geçersiz.")
    try:
        with connect() as db:
            db.execute("INSERT INTO products(name,price,stock) VALUES(?,?,?)", (name.strip(), price, stock))
    except sqlite3.IntegrityError as exc:
        raise ValueError("Bu ürün zaten mevcut.") from exc


def sell(product_id, quantity):
    if quantity < 1:
        raise ValueError("Miktar en az 1 olmalı.")
    with connect() as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT price,stock FROM products WHERE id=?", (product_id,)).fetchone()
        if row is None or row["stock"] < quantity:
            raise ValueError("Ürün bulunamadı veya stok yetersiz.")
        total = round(row["price"] * quantity, 2)
        db.execute("UPDATE products SET stock=stock-? WHERE id=?", (quantity, product_id))
        db.execute("INSERT INTO sales(product_id,quantity,total) VALUES(?,?,?)", (product_id, quantity, total))
        return total


def sales():
    with connect() as db:
        return [dict(row) for row in db.execute("SELECT s.id,p.name,s.quantity,s.total,s.created FROM sales s JOIN products p ON p.id=s.product_id ORDER BY s.id DESC")]
