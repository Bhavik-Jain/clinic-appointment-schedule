"""
Availability checking service.
This module handles checking which slots are available for booking.
"""
from typing import Dict
from datetime import datetime
from app.config import ALL_APPOINTMENT_OPTIONS
from app.core import get_taken_slots
from app.services.slot_generator import create_all_time_slots
from app.utils import figure_out_end_time


def fetch_available_slots(date: str, appointment_type: str) -> Dict:
    """GET /api/calendly/availability - Kindly return the available slots for the user."""

    # First, we are checking if the inputs are correct or not
    if not date or not appointment_type:
        return {
            "status": "error",
            "message": "Missing required parameters: date, appointment_type",
            "code": "INVALID_REQUEST",
        }

    if appointment_type not in ALL_APPOINTMENT_OPTIONS:
        return {
            "status": "error",
            "message": f"Invalid appointment type. Supported: {', '.join(ALL_APPOINTMENT_OPTIONS.keys())}",
            "code": "INVALID_APPOINTMENT_TYPE",
        }

    # Checking if the date format is proper (YYYY-MM-DD)
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return {
            "status": "error",
            "message": "Invalid date format. Use YYYY-MM-DD",
            "code": "INVALID_DATE_FORMAT",
        }

    # Now we are generating all the possible slots for every appointment type
    all_slots_dict = create_all_time_slots()

    # Getting the slots specifically for the requested appointment type
    all_slots = all_slots_dict.get(appointment_type, [])

    if not all_slots:
        return {
            "status": "error",
            "message": "No slots available for this date",
            "code": "NO_SLOTS",
        }

    # Checking which slots are already booked for this date and type
    taken_slots = get_taken_slots(date, appointment_type)

    # Separating the slots into available ones and booked ones
    available_slots = []
    booked_slots_list = []

    duration = ALL_APPOINTMENT_OPTIONS[appointment_type]["duration_minutes"]

    for slot in all_slots:
        slot_info = {
            "start_time": slot,
            "end_time": figure_out_end_time(slot, duration),
            "available": slot not in taken_slots,
        }

        if slot in taken_slots:
            booked_slots_list.append(slot_info)
            available_slots.append(slot_info)
        else:
            available_slots.append(slot_info)

    return {
        "date": date,
        "available_slots": available_slots,
    }
