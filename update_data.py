import sqlite3
conn=sqlite3.connect('tracker_2.db')
cursor= conn.cursor()
cursor.execute(
    "UPDATE applications_2 SET status= ? WHERE company=?",('Applied','NVIDIA')
)
print(cursor.rowcount)
conn.commit()
conn.close()
