import sqlite3
conn= sqlite3.connect('tracker_2.db')
cursor= conn.cursor()
cursor.execute(
    "INSERT INTO applications_2 (company, role, location, status, applied_date, deadline, notes) VALUES (?,?,?,?,?,?,?)", ('Google','SWE Intern','Hyderabad','Applied','2026-01-23','2026-08-28','Keep eye out for referrals!')
)
cursor.execute(
    "INSERT INTO applications_2 (company, role, location, status, applied_date, deadline, notes) VALUES (?,?,?,?,?,?,?)", ('NVIDIA','AI Intern','Pune','Saved','2026-11-13','2026-12-15','Interested role')
)
conn.commit()
conn.close()