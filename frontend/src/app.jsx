import React from "react";
import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000";

function App() {
  const [doctors, setDoctors] = useState([]);
  const [appointments, setAppointments] = useState([]);
  const [doctorId, setDoctorId] = useState("");
  const [patientName, setPatientName] = useState("");
  const [phone, setPhone] = useState("");
  const [slot, setSlot] = useState("");
  const [slots, setSlots] = useState([]);
  const [message, setMessage] = useState("");

  async function loadData() {
    try {
      const [doctorResponse, appointmentResponse] = await Promise.all([
        fetch(`${API}/api/doctors`),
        fetch(`${API}/api/appointments`)
      ]);

      setDoctors(await doctorResponse.json());
      setAppointments(await appointmentResponse.json());
    } catch {
      setMessage("Backend is not running. Please start the Python server.");
    }
  }

  async function loadSlots(id) {
    setDoctorId(id);
    setSlot("");

    if (!id) {
      setSlots([]);
      return;
    }

    const response = await fetch(`${API}/api/availability/${id}`);
    setSlots(await response.json());
  }

  async function bookAppointment(event) {
    event.preventDefault();

    const response = await fetch(`${API}/api/appointments`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        doctor_id: Number(doctorId),
        patient_name: patientName,
        phone_number: phone,
        slot
      })
    });

    const result = await response.json();
    setMessage(result.message);
    setPatientName("");
    setPhone("");
    setSlot("");
    await loadData();
    if (doctorId) await loadSlots(doctorId);
  }

  async function cancelAppointment(id) {
    const phoneNumber = window.prompt("Enter the phone number used for booking:");
    if (!phoneNumber) return;

    const response = await fetch(`${API}/api/appointments/cancel`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        appointment_id: id,
        phone_number: phoneNumber
      })
    });

    const result = await response.json();
    setMessage(result.message);
    await loadData();
  }

  useEffect(() => {
    loadData();
  }, []);

  return (
    <main className="dashboard">
      <header className="topbar">
        <div>
          <p className="eyebrow">HEALTHCARE • VOICE ASSISTANT</p>
          <h1>Doctor Appointment Assistant</h1>
          <p className="subheading">Manage doctors and patient appointments.</p>
        </div>
        <span className="status">● System dashboard</span>
      </header>

      {message && <div className="notice">{message}</div>}

      <section className="stats">
        <article className="stat-card">
          <span>Total doctors</span>
          <strong>{doctors.length}</strong>
        </article>
        <article className="stat-card">
          <span>Total appointments</span>
          <strong>{appointments.filter(a => a.status === "Booked").length}</strong>
        </article>
      </section>

      <section className="content-grid">
        <article className="panel">
          <h2>Book an appointment</h2>
          <form onSubmit={bookAppointment}>
            <label>Patient name</label>
            <input
              value={patientName}
              onChange={e => setPatientName(e.target.value)}
              required
              placeholder="Enter patient name"
            />

            <label>Phone number</label>
            <input
              value={phone}
              onChange={e => setPhone(e.target.value)}
              required
              minLength="10"
              maxLength="15"
              placeholder="Enter phone number"
            />

            <label>Select doctor</label>
            <select
              value={doctorId}
              onChange={e => loadSlots(e.target.value)}
              required
            >
              <option value="">Choose a doctor</option>
              {doctors.map(doctor => (
                <option key={doctor.id} value={doctor.id}>
                  {doctor.name} — {doctor.speciality}
                </option>
              ))}
            </select>

            <label>Available slot</label>
            <select
              value={slot}
              onChange={e => setSlot(e.target.value)}
              required
            >
              <option value="">Choose a time</option>
              {slots.map(item => (
                <option key={item} value={item}>{item}</option>
              ))}
            </select>

            <button type="submit">Confirm appointment</button>
          </form>
        </article>

        <article className="panel">
          <h2>Our doctors</h2>
          {doctors.map(doctor => (
            <div className="doctor-row" key={doctor.id}>
              <div className="avatar">{doctor.name.split(" ")[1]?.[0] || "D"}</div>
              <div>
                <strong>{doctor.name}</strong>
                <p>{doctor.speciality}</p>
              </div>
            </div>
          ))}
        </article>
      </section>

      <section className="panel appointments-panel">
        <h2>Appointments</h2>
        {appointments.length === 0 ? (
          <p className="empty">No appointments yet.</p>
        ) : (
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Patient</th>
                  <th>Doctor</th>
                  <th>Phone</th>
                  <th>Slot</th>
                  <th>Status</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                {appointments.map(item => (
                  <tr key={item.id}>
                    <td>{item.patient_name}</td>
                    <td>{item.doctor_name}</td>
                    <td>{item.phone_number}</td>
                    <td>{item.slot}</td>
                    <td>{item.status}</td>
                    <td>
                      {item.status === "Booked" && (
                        <button
                          className="cancel-button"
                          onClick={() => cancelAppointment(item.id)}
                        >
                          Cancel
                        </button>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </main>
  );
}

export default App;