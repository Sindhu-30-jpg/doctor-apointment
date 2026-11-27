from pydantic import BaseModel, Field


class AppointmentRequest(BaseModel):
    doctor_id: int
    patient_name: str
    phone_number: str = Field(min_length=10, max_length=15)
    slot: str


class CancelRequest(BaseModel):
    appointment_id: int
    phone_number: str = Field(min_length=10, max_length=15)