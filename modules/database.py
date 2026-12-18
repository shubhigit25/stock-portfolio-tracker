import pandas as pd
import sqlite3
from pathlib import Path

# Project root = the folder above "modules/"
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "portfolio.db"
def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)   # make sure the data/ folder exists
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS trades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT NOT NULL,
            quantity REAL NOT NULL,
            buy_price REAL NOT NULL,
            trade_date TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
def add_trade(symbol, quantity, buy_price, trade_date):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO trades (symbol, quantity, buy_price, trade_date) VALUES (?, ?, ?, ?)",
        (symbol, quantity, buy_price, trade_date),
    )
    conn.commit()
    conn.close()
def get_trades():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(
        "SELECT * FROM trades ORDER BY trade_date DESC, id DESC", conn
    )
    conn.close()
    return df
def delete_trade(trade_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM trades WHERE id = ?", (trade_id,))
    conn.commit()
    conn.close()