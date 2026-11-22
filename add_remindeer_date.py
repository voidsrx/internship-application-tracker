import sqlite3
import os

BASE_DIR= os.path.dirname(os.path.abspath(__file__))
DATABASE= os.path.join(BASE_DIR, 'tracker.db')

conn= sqlite3.connect(DATABASE)

columns= [
    row[1] for row in conn.execute(
        "PRAGMA table_info(applications)"
    ).fetchall()
]

if "reminder_date" not in columns:
    conn.execute(
        "ALTER TABLE applications ADD COLUMN reminder_date TEXT"
    )
    conn.commit()
    print("Reminder date column added!")

else:
    print("Reminder date column already exists")
conn.close()
