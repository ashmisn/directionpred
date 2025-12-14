import sqlite3
from pathlib import Path

DB_DIR = Path("/data")
DB_DIR.mkdir(exist_ok=True)

DB_PATH = DB_DIR / "data.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            location TEXT,
            latitude REAL,
            longitude REAL,
            rainfall_mm REAL,
            river_level REAL,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_reading(rec: dict):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        INSERT INTO readings (
            location, latitude, longitude,
            rainfall_mm, river_level, timestamp
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        rec.get("location"),
        rec.get("lat"),
        rec.get("lon"),
        rec.get("rainfall_mm"),
        rec.get("river_level"),
        rec.get("timestamp"),
    ))
    conn.commit()
    conn.close()
