"""
Appointment-related API routes.
This module contains all the endpoints for checking availability and booking appointments.
"""
import logging
from fastapi import APIRouter, Query, HTTPException
from app.schemas import NewBookingRequest
from app.services import fetch_available_slots, process_booking_request


logger = logging.getLogger(__name__)

# Creating the router for appointment endpoints
router = APIRouter(prefix="/api/calendly", tags=["appointments"])


@router.get("/availability")
async def availability_check_route(
    date: str = Query(..., description="Date in YYYY-MM-DD format"),
    appointment_type: str = Query(
        ..., description="Type: consultation, followup, physical, specialist"
    ),
):
    """
    GET /api/calendly/availability
    Basically returning the available slots for a given date and appointment type.

    Query Parameters:
    - date: Date in YYYY-MM-DD format (e.g., "2025-11-13")
    - appointment_type: Type of appointment (consultation, followup, physical, specialist)

    Response:
    - date: Date requested
    - available_slots: List of available time slots
    """
    try:
        logger.info(
            f"GET /api/calendly/availability - date={date}, type={appointment_type}"
        )
        response = fetch_available_slots(date, appointment_type)

        if response.get("status") == "error":
            raise HTTPException(status_code=400, detail=response.get("message"))

        return response
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting availability: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Server error: {str(e)}")


@router.post("/book")
async def booking_creation_route(request: NewBookingRequest):
    """
    POST /api/calendly/book
    Confirming the booking with the patient data provided.

    Request Body:
    {
        "appointment_type": "consultation",
        "date": "2025-11-13",
        "start_time": "10:00",
        "patient": {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "+1-555-0100"
        },
        "reason": "Annual checkup"
    }

    Response:
    {
        "booking_id": "APPT-2025-ABC123",
        "status": "confirmed",
        "confirmation_code": "ABC123",
        "details": {...}
    }
    """
    try:
        logger.info(f"POST /api/calendly/book - patient={request.patient.email}")
        response = process_booking_request(
            appointment_type=request.appointment_type,
            date=request.date,
            start_time=request.start_time,
            patient_name=request.patient.name,
            patient_email=request.patient.email,
            patient_phone=request.patient.phone,
            reason=request.reason,
        )

        if response.get("status") == "error":
            raise HTTPException(status_code=400, detail=response.get("message"))

        return response
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error booking appointment: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Server error: {str(e)}")
