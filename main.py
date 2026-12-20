
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
import sqlite3

app = FastAPI()


@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse(url="/docs")


# Patient data structure
class Patient(BaseModel):
    patient_id: int
    patient_name: str
    age: int
    gender: str
    blood_group: str
    city: str
    admission_date: str
    department: str
    diagnosis: str
    admission_type: str
    length_of_stay_days: int
    bill_amount_npr: float
    status: str


# GET: Retrieve all patients
@app.get("/patients")
def get_patients():

    conn = sqlite3.connect("patients.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients")

    patients = cursor.fetchall()

    conn.close()

    return [dict(patient) for patient in patients]


@app.get("/patients/{patient_id}")
def get_patient_by_id(patient_id: int):

    conn = sqlite3.connect("patients.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE patient_id = ?",
        (patient_id,)
    )

    patient = cursor.fetchone()
    conn.close()

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return dict(patient)



# POST: Add a new patient
@app.post("/patients", status_code=status.HTTP_201_CREATED)
def add_patient(patient: Patient):

    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
        INSERT INTO patients VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )
        """, (
            patient.patient_id,
            patient.patient_name,
            patient.age,
            patient.gender,
            patient.blood_group,
            patient.city,
            patient.admission_date,
            patient.department,
            patient.diagnosis,
            patient.admission_type,
            patient.length_of_stay_days,
            patient.bill_amount_npr,
            patient.status
        ))

        conn.commit()

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Patient ID already exists"
        )

    finally:
        conn.close()

    return {
        "message": "Patient added successfully",
        "patient_id": patient.patient_id
    }
