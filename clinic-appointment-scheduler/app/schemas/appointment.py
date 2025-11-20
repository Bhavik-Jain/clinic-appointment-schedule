"""
Appointment-related request models.
"""
from pydantic import BaseModel, Field
from typing import Optional
from app.schemas.patient import PatientDetails


class CheckAvailabilityRequest(BaseModel):
    """Request model for checking availability."""

    date: str = Field(..., description="Date in YYYY-MM-DD format")
    appointment_type: str = Field(
        ..., description="Type: consultation, followup, physical, special"
    )


class NewBookingRequest(BaseModel):
    """Request model for booking the appointment."""

    appointment_type: str = Field(
        ..., description="Type: consultation, followup, physical, special"
    )
    date: str = Field(..., description="Date in YYYY-MM-DD format")
    start_time: str = Field(..., description="Time in HH:MM format")
    patient: PatientDetails
    reason: Optional[str] = Field(None, max_length=500, description="Reason for visit")
