import sqlite3
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
database= os.path.join(base_dir, 'tracker.db')


conn= sqlite3.connect(database)
cursor= conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS applications (
id INTEGER PRIMARY KEY AUTOINCREMENT, 
company TEXT, 
role TEXT,
location TEXT, 
status TEXT, 
applied_date TEXT, 
deadline TEXT, 
notes TEXT,
reminder_date TEXT
)"""
)

conn.commit()
conn.close()

print("Database and table created.")