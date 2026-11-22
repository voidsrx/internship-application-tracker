import sqlite3
conn= sqlite3.connect('tracker_2.db')
cursor=conn.cursor()





cursor.execute("SELECT * FROM applications_2")
records= cursor.fetchall()
print(records)

cursor.execute("SELECT * FROM applications_2 WHERE company =?",('Google',))
record=cursor.fetchone()
print(record)

cursor.execute("SELECT id, company from applications_2")
print(cursor.fetchall())

conn.commit()
conn.close()
