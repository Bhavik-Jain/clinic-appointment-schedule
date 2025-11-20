"""
Booking processing service.
This module handles the creation and processing of appointment bookings.
"""
import uuid
import logging
from typing import Optional, Dict
from datetime import datetime
from app.config import ALL_APPOINTMENT_OPTIONS
from app.core import get_taken_slots, add_booking_to_slots, save_booking
from app.utils import figure_out_end_time


logger = logging.getLogger(__name__)


def process_booking_request(
    appointment_type: str,
    date: str,
    start_time: str,
    patient_name: str,
    patient_email: str,
    patient_phone: str,
    reason: Optional[str] = None,
) -> Dict:
    """POST /api/calendly/book - Kindly confirm the booking for the patient."""

    # We must check if all the required fields are present
    required_fields = {
        "appointment_type": appointment_type,
        "date": date,
        "start_time": start_time,
        "patient_name": patient_name,
        "patient_email": patient_email,
        "patient_phone": patient_phone,
    }

    missing_fields = [k for k, v in required_fields.items() if not v]
    if missing_fields:
        return {
            "status": "error",
            "message": f"Missing required fields: {', '.join(missing_fields)}",
            "code": "MISSING_FIELDS",
        }

    # Checking if the appointment type is valid
    if appointment_type not in ALL_APPOINTMENT_OPTIONS:
        return {
            "status": "error",
            "message": f"Invalid appointment type. Supported: {', '.join(ALL_APPOINTMENT_OPTIONS.keys())}",
            "code": "INVALID_APPOINTMENT_TYPE",
        }

    # Verifying the date format again
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return {
            "status": "error",
            "message": "Invalid date format. Use YYYY-MM-DD",
            "code": "INVALID_DATE_FORMAT",
        }

    # Verifying the time format (HH:MM)
    try:
        datetime.strptime(start_time, "%H:%M")
    except ValueError:
        return {
            "status": "error",
            "message": "Invalid time format. Use HH:MM",
            "code": "INVALID_TIME_FORMAT",
        }

    # Checking if the requested slot is actually available or not
    taken_slots = get_taken_slots(date, appointment_type)
    if start_time in taken_slots:
        return {
            "status": "error",
            "message": f"Time slot {start_time} on {date} is already booked",
            "code": "SLOT_NOT_AVAILABLE",
        }

    # Checking if the email address looks correct
    if "@" not in patient_email or "." not in patient_email:
        return {
            "status": "error",
            "message": "Invalid email format",
            "code": "INVALID_EMAIL",
        }

    # Doing a basic check on the phone number format
    if len(patient_phone.replace("-", "").replace(" ", "").replace("+", "")) < 10:
        return {
            "status": "error",
            "message": "Invalid phone format",
            "code": "INVALID_PHONE",
        }

    # Now we are creating the booking record
    duration = ALL_APPOINTMENT_OPTIONS[appointment_type]["duration_minutes"]
    end_time = figure_out_end_time(start_time, duration)
    booking_id = f"APPT-{datetime.now().strftime('%Y')}-{str(uuid.uuid4())[:8].upper()}"
    confirmation_code = str(uuid.uuid4())[:6].upper()

    booking = {
        "booking_id": booking_id,
        "status": "confirmed",
        "confirmation_code": confirmation_code,
        "details": {
            "appointment": {
                "type": appointment_type,
                "name": ALL_APPOINTMENT_OPTIONS[appointment_type]["name"],
                "duration": duration,
                "date": date,
                "start_time": start_time,
                "end_time": end_time,
            },
            "patient": {
                "name": patient_name,
                "email": patient_email,
                "phone": patient_phone,
            },
            "reason": reason or "General appointment",
            "booking_timestamp": datetime.now().isoformat(),
            "confirmation_sent": True,
            "confirmation_email": patient_email,
        },
    }

    # Adding this new booking to our list of booked slots
    add_booking_to_slots(date, appointment_type, start_time)
    save_booking(booking)

    logger.info(f"Booking created: {booking_id}")

    return booking
