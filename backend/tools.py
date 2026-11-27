from database import get_connection


def check_doctor_availability(doctor_id: int):
    slots = [
        "2026-11-27 10:00 AM",
        "2026-11-27 11:30 AM",
        "2026-11-27 02:00 PM",
        "2026-11-28 10:30 AM"
    ]

    conn = get_connection()

    booked = conn.execute(
        "SELECT slot FROM appointments WHERE doctor_id=? AND status='Booked'",
        (doctor_id,)
    ).fetchall()

    conn.close()

    booked_slots = [row["slot"] for row in booked]
    return [slot for slot in slots if slot not in booked_slots]


def book_appointment(doctor_id, patient_name, phone_number, slot):
    conn = get_connection()

    available = check_doctor_availability(doctor_id)

    if slot not in available:
        conn.close()
        return {"success": False, "message": "Slot is not available"}

    conn.execute(
        """INSERT INTO appointments
        (doctor_id, patient_name, phone_number, slot, status)
        VALUES (?, ?, ?, ?, 'Booked')""",
        (doctor_id, patient_name, phone_number, slot)
    )

    conn.commit()
    conn.close()

    return {"success": True, "message": "Appointment booked successfully"}


def cancel_appointment(appointment_id, phone_number):
    conn = get_connection()

    result = conn.execute(
        """UPDATE appointments
        SET status='Cancelled'
        WHERE id=? AND phone_number=? AND status='Booked'""",
        (appointment_id, phone_number)
    )

    conn.commit()
    success = result.rowcount > 0
    conn.close()

    return {
        "success": success,
        "message": "Appointment cancelled" if success else "Appointment not found"
    }