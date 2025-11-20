"""
Response models for API endpoints.
"""
from pydantic import BaseModel, Field
from typing import List


class BookingConfirmation(BaseModel):
    """Response model after the booking is successfully created."""

    booking_id: str = Field(
        ...,
        description="Unique booking identifier",
        examples={"example": "APPT-2025-ABC123"},
    )
    status: str
    confirmation_code: str = Field(
        ..., description="Booking confirmation code", examples={"example": "ABC123"}
    )
    details: dict


class SlotsAvailabilityResponse(BaseModel):
    """Response model showing the available time slots."""

    date: str
    available_slots: List[dict]


class ApiErrorResponse(BaseModel):
    """Standard error response model."""

    status: str
    code: str
    message: str
