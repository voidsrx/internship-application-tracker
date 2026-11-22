
import sqlite3
import os

db_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "tracker_2.db"
)

print("Database path:", db_path)
print("Database exists:", os.path.exists(db_path))
print("Database size:", os.path.getsize(db_path))

try:
    conn = sqlite3.connect(db_path)
    result = conn.execute("PRAGMA integrity_check").fetchall()
    print("Integrity check:", result)

    tables = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()

    print("Tables:", tables)
    conn.close()

except sqlite3.DatabaseError as e:
    print("Database error:", e)
