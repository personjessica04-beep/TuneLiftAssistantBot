import sqlite3
from pathlib import Path

DB_FILE = Path("database") / "tunelift.db"


def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            artist_name TEXT NOT NULL,
            song_title TEXT NOT NULL,
            spotify_link TEXT NOT NULL,
            genre TEXT NOT NULL,
            country TEXT NOT NULL,
            email TEXT NOT NULL,
            promotion_goal TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

    print("✅ Database initialized successfully.")