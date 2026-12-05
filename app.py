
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
        date_applied=request.form["date_applied"]
        deadline=request.form["deadline"]
        notes=request.form["notes"]
        reminder_date=request.form["reminder_date"]

        conn= get_db_connection()
        conn.execute(
            "INSERT INTO applications (company,role,location,status,date_applied,deadline,notes,reminder_date) VALUES(?,?,?,?,?,?,?,?)", (company,role,location,status,date_applied,deadline,notes,reminder_date))
        conn.commit()
        conn.close()

        flash("Application added successfully!")
        return redirect(url_for("add_application"))
    return render_template("add.html")

@app.route("/applications")
def view_applications():
    search= request.args.get("search",)
    status= request.args.get("status",)
    sort= request.args.get("sort",)



    conn=get_db_connection()

    query= "SELECT * FROM applications WHERE 1=1 "
    params=[]



    if search:
        query += " AND (company LIKE ? OR role LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])

    if status:
        query += " AND status = ?"
        params.append(status)


    sort_options= {
        "newest":"date_applied DESC",
        "oldest":"date_applied ASC",
        "company_asc":"company ASC",
        "company_desc":"company DESC"
    }

    order_by= sort_options.get(sort, "date_applied DESC")
    query += f"ORDER BY {order_by}"



    applications =conn.execute(
        query,params
    ).fetchall()

    conn.close()

    return render_template(
        "applications.html", applications=applications
    )

@app.route("/edit/<int:id>", methods=["GET","POST"])
def edit_application(id):
    conn= get_db_connection()
    application= conn.execute(
        "SELECT * FROM applications WHERE id=?",(id,)).fetchone()
    if request.method=="POST":
        company= request.form['company']
        role= request.form['role']
        location=request.form['location']
        status=request.form['status']
        date_applied=request.form['date_applied']
        deadline=request.form['deadline']
        notes=request.form['notes']
        reminder_date=request.form['reminder_date']

        conn.execute("""
            UPDATE applications
            SET company=?,role=?,location=?,status=?,date_applied=?,deadline=?,notes=?,reminder_date=?
            WHERE id=?""", (company,role,location,status,date_applied,deadline,notes,reminder_date,id))
        conn.commit()
        conn.close()

        return redirect(url_for("view_applications"))
    conn.close()
    return render_template("edit.html",application=application)
        
@app.route("/delete/<int:id>", methods=["POST"])
def delete_application(id):
    conn=get_db_connection()
    conn.execute("""
    DELETE FROM applications WHERE id=?""",(id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('view_applications'))

    
 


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



