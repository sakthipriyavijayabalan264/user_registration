from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "your_secret_key"

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="hospitaldb"
    )

# ---------------- LOGIN ----------------
@app.route('/')
def login_page():
    return render_template("hospital_dashboard.html")

@app.route('/login', methods=['POST'])
def login():
    email = request.form['email']
    password = request.form['password']

    db = get_db()
    cur = db.cursor(dictionary=True)

    cur.execute("SELECT * FROM doctors WHERE email=%s AND password=%s", (email, password))
    doctor = cur.fetchone()

    cur.execute("SELECT * FROM patients WHERE email=%s AND password=%s", (email, password))
    patient = cur.fetchone()

    cur.close()
    db.close()

    if doctor:
        session['role'] = 'doctor'
        return redirect(url_for('doctors'))
    elif patient:
        session['role'] = 'patient'
        return redirect(url_for('patients'))
    else:
        return "Invalid credentials"
    

# ---------------- PATIENT CRUD ----------------
@app.route('/patients')
def patients():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM patients")
    patients = cur.fetchall()
    cur.close()
    db.close()
    return render_template("hospital_dashboard.html", patients=patients)

@app.route('/add_patient', methods=['POST'])
def add_patient():
    pname = request.form['pname']
    page = request.form['page']
    pgender = request.form['pgender']
    pcontact = request.form['pcontact']
    paddress = request.form['paddress']
    disease = request.form['disease']

    db = get_db()
    cur = db.cursor()

    # Insert patient
    cur.execute("INSERT INTO patients (name, age, gender, contact, address, disease) VALUES (%s,%s,%s,%s,%s,%s)",
                (pname, page, pgender, pcontact, paddress, disease))
    db.commit()

    # Now check for doctor availability by speciality
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM doctors WHERE speciality LIKE %s", (disease,))
    available_doctors = cur.fetchall()

    cur.close()
    db.close()

    # Pass both patients and doctor availability to frontend
    return render_template("hospital_dashboard.html", 
                           message="Patient registered successfully!",
                           doctor_results=available_doctors)

# ---------------- DOCTOR CRUD ----------------
@app.route('/doctors')
def doctors():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM doctors")
    doctors = cur.fetchall()
    cur.close()
    db.close()
    return render_template("hospital_dashboard.html", doctors=doctors)

@app.route('/add_doctor', methods=['POST'])
def add_doctor():
    dname = request.form['dname']
    dspeciality = request.form['dspeciality']
    dcontact = request.form['dcontact']
    demail = request.form['demail']
    dpassword = "doctor123"

    db = get_db()
    cur = db.cursor()
    cur.execute("INSERT INTO doctors (name, speciality, contact, email, password) VALUES (%s,%s,%s,%s,%s)",
                (dname, dspeciality, dcontact, demail, dpassword))
    db.commit()
    cur.close()
    db.close()
    return redirect(url_for('doctors'))

# ---------------- OVERVIEW ----------------
@app.route('/overview')
def overview():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT COUNT(*) FROM patients")
    patient_count = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM doctors")
    doctor_count = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM patients WHERE disease='Critical'")
    critical_count = cur.fetchone()[0]
    cur.execute("SELECT COUNT(DISTINCT speciality) FROM doctors")
    specialty_count = cur.fetchone()[0]
    cur.close()
    db.close()
    return render_template("hospital_dashboard.html",
                           patient_count=patient_count,
                           doctor_count=doctor_count,
                           critical_count=critical_count,
                           specialty_count=specialty_count)

if __name__ == "__main__":
    app.run(debug=True)






