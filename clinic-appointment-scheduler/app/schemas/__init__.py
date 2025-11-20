"""Schemas package initialization."""
from app.schemas.patient import PatientDetails
from app.schemas.appointment import CheckAvailabilityRequest, NewBookingRequest
from app.schemas.responses import (
    BookingConfirmation,
    SlotsAvailabilityResponse,
    ApiErrorResponse,
)

__all__ = [
    "PatientDetails",
    "CheckAvailabilityRequest",
    "NewBookingRequest",
    "BookingConfirmation",
    "SlotsAvailabilityResponse",
    "ApiErrorResponse",
]
