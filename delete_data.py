import sqlite3
conn= sqlite3.connect('tracker_2.db')
cursor= conn.cursor()
cursor.execute(
    "DELETE FROM applications_2  WHERE id= ?",(1,)
)
print(cursor.rowcount)
conn.commit()
conn.close()
