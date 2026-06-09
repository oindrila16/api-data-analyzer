import sqlite3
import contextlib

DB_PATH = "data.db"

@contextlib.contextmanager
def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS crypto (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            price REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)
        conn.commit()

# Ensure the database tables exist at start
init_db()

def save_crypto(name, price):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO crypto (name, price) VALUES (?, ?)",
            (name, price)
        )
        conn.commit()

def get_crypto_history():
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM crypto ORDER BY timestamp DESC")
        return cursor.fetchall()