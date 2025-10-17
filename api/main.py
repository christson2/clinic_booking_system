from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import mysql.connector
from datetime import date, time
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Clinic Booking System API")

# Database connection
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "clinic_booking_system")
    )

# Models
class PatientBase(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: date
    phone_number: str
    email: Optional[str] = None
    address: str

class Patient(PatientBase):
    patient_id: int
    created_at: str
    updated_at: str

class AppointmentBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: date
    appointment_time: time
    notes: Optional[str] = None

class Appointment(AppointmentBase):
    appointment_id: int
    status: str
    created_at: str
    updated_at: str

# Patient endpoints
@app.post("/patients/", response_model=Patient)
def create_patient(patient: PatientBase):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        sql = """INSERT INTO patients (first_name, last_name, date_of_birth, phone_number, email, address)
                 VALUES (%s, %s, %s, %s, %s, %s)"""
        values = (
            patient.first_name,
            patient.last_name,
            patient.date_of_birth,
            patient.phone_number,
            patient.email,
            patient.address
        )
        cursor.execute(sql, values)
        conn.commit()
        
        # Get the created patient
        cursor.execute("SELECT * FROM patients WHERE patient_id = %s", (cursor.lastrowid,))
        result = cursor.fetchone()
        
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        cursor.close()
        conn.close()

@app.get("/patients/", response_model=List[Patient])
def get_patients():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM patients")
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

@app.get("/patients/{patient_id}", response_model=Patient)
def get_patient(patient_id: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM patients WHERE patient_id = %s", (patient_id,))
        result = cursor.fetchone()
        if result is None:
            raise HTTPException(status_code=404, detail="Patient not found")
        return result
    finally:
        cursor.close()
        conn.close()

@app.put("/patients/{patient_id}", response_model=Patient)
def update_patient(patient_id: int, patient: PatientBase):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        sql = """UPDATE patients
                 SET first_name = %s, last_name = %s, date_of_birth = %s,
                     phone_number = %s, email = %s, address = %s
                 WHERE patient_id = %s"""
        values = (
            patient.first_name,
            patient.last_name,
            patient.date_of_birth,
            patient.phone_number,
            patient.email,
            patient.address,
            patient_id
        )
        cursor.execute(sql, values)
        conn.commit()
        
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Patient not found")
            
        cursor.execute("SELECT * FROM patients WHERE patient_id = %s", (patient_id,))
        return cursor.fetchone()
    finally:
        cursor.close()
        conn.close()

@app.delete("/patients/{patient_id}")
def delete_patient(patient_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("DELETE FROM patients WHERE patient_id = %s", (patient_id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Patient not found")
            
        return {"message": "Patient deleted successfully"}
    finally:
        cursor.close()
        conn.close()

# Appointment endpoints
@app.post("/appointments/", response_model=Appointment)
def create_appointment(appointment: AppointmentBase):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        sql = """INSERT INTO appointments (patient_id, doctor_id, appointment_date, 
                                         appointment_time, notes)
                 VALUES (%s, %s, %s, %s, %s)"""
        values = (
            appointment.patient_id,
            appointment.doctor_id,
            appointment.appointment_date,
            appointment.appointment_time,
            appointment.notes
        )
        cursor.execute(sql, values)
        conn.commit()
        
        cursor.execute("SELECT * FROM appointments WHERE appointment_id = %s", (cursor.lastrowid,))
        return cursor.fetchone()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        cursor.close()
        conn.close()

@app.get("/appointments/", response_model=List[Appointment])
def get_appointments():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM appointments")
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

@app.get("/appointments/{appointment_id}", response_model=Appointment)
def get_appointment(appointment_id: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM appointments WHERE appointment_id = %s", (appointment_id,))
        result = cursor.fetchone()
        if result is None:
            raise HTTPException(status_code=404, detail="Appointment not found")
        return result
    finally:
        cursor.close()
        conn.close()

@app.put("/appointments/{appointment_id}", response_model=Appointment)
def update_appointment(appointment_id: int, appointment: AppointmentBase):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        sql = """UPDATE appointments
                 SET patient_id = %s, doctor_id = %s, appointment_date = %s,
                     appointment_time = %s, notes = %s
                 WHERE appointment_id = %s"""
        values = (
            appointment.patient_id,
            appointment.doctor_id,
            appointment.appointment_date,
            appointment.appointment_time,
            appointment.notes,
            appointment_id
        )
        cursor.execute(sql, values)
        conn.commit()
        
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Appointment not found")
            
        cursor.execute("SELECT * FROM appointments WHERE appointment_id = %s", (appointment_id,))
        return cursor.fetchone()
    finally:
        cursor.close()
        conn.close()

@app.delete("/appointments/{appointment_id}")
def delete_appointment(appointment_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("DELETE FROM appointments WHERE appointment_id = %s", (appointment_id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Appointment not found")
            
        return {"message": "Appointment deleted successfully"}
    finally:
        cursor.close()
        conn.close()