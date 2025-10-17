# Clinic Booking System

This is a comprehensive Clinic Booking System with a MySQL database and FastAPI backend. The system allows for managing patients, doctors, appointments, and medical records.

## Database Schema

The database schema includes the following tables:
- Patients
- Doctors
- Departments
- Doctor-Departments (Many-to-Many relationship)
- Appointments
- Medical Records

## Project Structure

```
clinic_booking_system/
├── database/
│   └── schema.sql
└── api/
    ├── main.py
    ├── requirements.txt
    └── .env.example
```

## Setup Instructions

### 1. Database Setup

1. Make sure you have MySQL installed on your system
2. Log in to MySQL and run the following commands:
   ```sql
   source path/to/schema.sql
   ```

### 2. API Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   cd api
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   ```bash
   cp .env.example .env
   ```
   Edit the `.env` file with your MySQL credentials.

4. Run the API:
   ```bash
   uvicorn main:app --reload
   ```

## API Endpoints

### Patients

- `POST /patients/` - Create a new patient
- `GET /patients/` - Get all patients
- `GET /patients/{patient_id}` - Get a specific patient
- `PUT /patients/{patient_id}` - Update a patient
- `DELETE /patients/{patient_id}` - Delete a patient

### Appointments

- `POST /appointments/` - Create a new appointment
- `GET /appointments/` - Get all appointments
- `GET /appointments/{appointment_id}` - Get a specific appointment
- `PUT /appointments/{appointment_id}` - Update an appointment
- `DELETE /appointments/{appointment_id}` - Delete an appointment

## API Documentation

Once the API is running, you can access the interactive API documentation at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Database Relationships

- One-to-Many: Patient to Medical Records
- Many-to-Many: Doctors to Departments
- One-to-Many: Patient to Appointments
- One-to-Many: Doctor to Appointments