
import sqlite3

conn = sqlite3.connect("recovered.db")

print("Integrity:", conn.execute(
    "PRAGMA integrity_check"
).fetchall())

print("Tables:", conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall())

conn.close()
