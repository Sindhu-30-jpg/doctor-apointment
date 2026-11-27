from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from voice_agent import voice_agent_status

from database import init_db, get_connection
from models import AppointmentRequest, CancelRequest
from tools import (
    check_doctor_availability,
    book_appointment,
    cancel_appointment
)

app = FastAPI(title="Doctor AI Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def home():
    return {"message": "Doctor AI Assistant API is running"}


@app.get("/api/doctors")
def get_doctors():
    conn = get_connection()
    doctors = conn.execute("SELECT * FROM doctors").fetchall()
    conn.close()
    return [dict(doctor) for doctor in doctors]


@app.get("/api/appointments")
def get_appointments():
    conn = get_connection()

    rows = conn.execute("""
        SELECT appointments.*, doctors.name AS doctor_name,
        doctors.speciality
        FROM appointments
        JOIN doctors ON appointments.doctor_id = doctors.id
        ORDER BY appointments.id DESC
    """).fetchall()

    conn.close()
    return [dict(row) for row in rows]


@app.get("/api/availability/{doctor_id}")
def availability(doctor_id: int):
    return check_doctor_availability(doctor_id)


@app.post("/api/appointments")
def create_appointment(data: AppointmentRequest):
    return book_appointment(
        data.doctor_id,
        data.patient_name,
        data.phone_number,
        data.slot
    )


@app.post("/api/appointments/cancel")
def cancel(data: CancelRequest):
    return cancel_appointment(
        data.appointment_id,
        data.phone_number
    )
@app.get("/api/voice/status")
def get_voice_status():
    return voice_agent_status()