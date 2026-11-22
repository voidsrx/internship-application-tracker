
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key="srushtis-secret-key"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "tracker.db")

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/add",methods=["GET","POST"])
def add_application():
    if request.method == "POST":
        company= request.form["company"]
        role= request.form["role"]
        location=request.form["location"]
        status=request.form["status"]
        applied_date=request.form["applied_date"]
        deadline=request.form["deadline"]
        notes=request.form["notes"]
        reminder_date=request.form["reminder_date"]

        conn= get_db_connection()
        conn.execute(
            "INSERT INTO applications (company,role,location,status,applied_date,deadline,notes,reminder_date) VALUES(?,?,?,?,?,?,?,?)", (company,role,location,status,applied_date,deadline,notes,reminder_date))
        conn.commit()
        conn.close()

        flash("Application added successfully!")
        return redirect(url_for("add_application"))
    return render_template("add.html")
    



@app.route("/")
def home():
    conn = get_db_connection()


    applications = conn.execute(
        "SELECT * FROM applications"
    ).fetchall()

    conn.close()

    return str([dict(row) for row in applications])

if __name__ == "__main__":
    app.run(debug=True)



