from pydantic import BaseModel, Field
from typing import Optional

class AppointmentExtractionOutput(BaseModel):
    patient_name: Optional[str] = Field(None, description="The name of the patient")
    doctor_name: Optional[str] = Field(None, description="The doctor chosen for the appointment")
    appointment_date: Optional[str] = Field(None, description="ISO date of the appointment")