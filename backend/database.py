
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "appointments.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS doctors (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            speciality TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doctor_id INTEGER NOT NULL,
            patient_name TEXT NOT NULL,
            phone_number TEXT NOT NULL,
            slot TEXT NOT NULL,
            status TEXT DEFAULT 'Booked',
            FOREIGN KEY (doctor_id) REFERENCES doctors(id)
        )
    """)

    doctor_count = conn.execute(
        "SELECT COUNT(*) FROM doctors"
    ).fetchone()[0]

    if doctor_count == 0:
        doctors = [
            (1, "Dr. Ananya Rao", "Cardiologist"),
            (2, "Dr. Rahul Varma", "Dermatologist"),
            (3, "Dr. Meera Shah", "General Physician")
        ]

        conn.executemany(
            "INSERT INTO doctors VALUES (?, ?, ?)",
            doctors
        )

    conn.commit()
    conn.close()
