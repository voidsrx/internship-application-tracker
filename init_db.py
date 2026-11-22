
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "tracker.db")

conn = sqlite3.connect(DATABASE)

conn.execute("""
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company TEXT NOT NULL,
    role TEXT NOT NULL,
    location TEXT,
    status TEXT DEFAULT 'Applied',
    applied_date TEXT,
    deadline TEXT,
    notes TEXT
)
""")

conn.commit()

print("New database created successfully!")

print(conn.execute(
    "PRAGMA integrity_check"
).fetchall())

conn.close()
