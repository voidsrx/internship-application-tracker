
import sqlite3
import os

folder = os.path.dirname(os.path.abspath(__file__))

source = os.path.join(folder, "tracker_2.db")
backup = os.path.join(folder, "recovered.db")

src = sqlite3.connect(source)
dst = sqlite3.connect(backup)

try:
    src.backup(dst)
    print("Database backup completed!")

except sqlite3.DatabaseError as e:
    print("Recovery failed:", e)

finally:
    dst.close()
    src.close()
