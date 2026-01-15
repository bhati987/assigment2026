import sqlite3
from config import DATABASE_URL

db_path = DATABASE_URL.replace("sqlite:///", "")

def get_connection():
    return sqlite3.connect(db_path)

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        message_id TEXT PRIMARY KEY,
        from_msisdn TEXT NOT NULL,
        to_msisdn TEXT NOT NULL,
        ts TEXT NOT NULL,
        text TEXT,
        created_at TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()
