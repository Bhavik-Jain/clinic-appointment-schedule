"""
Slot generation service.
This module is responsible for generating time slots for appointments.
"""
from typing import Dict, List
from app.config import ALL_APPOINTMENT_OPTIONS, CLINIC_OPEN_HOUR, CLINIC_CLOSE_HOUR


def create_all_time_slots() -> Dict[str, List[str]]:
    """
    Basically, this function is for generating all the available time slots for all appointment types based on their duration.
    Each appointment type generates slots at intervals matching its duration, isn't it?

    Business hours are strictly: 9 AM to 5 PM (17:00)
    - consultation (30 min): Slots are coming every 30 minutes
    - followup (15 min): Slots are coming every 15 minutes
    - physical (45 min): Slots are coming every 45 minutes
    - special (60 min): Slots are coming every 60 minutes
    """
    all_slots = {}

    # Business hours: 9 AM to 8 PM (20:00) - kindly note the extended hours
    clinic_open_hour = CLINIC_OPEN_HOUR
    clinic_close_hour = CLINIC_CLOSE_HOUR

    # Now we are generating slots for each appointment type based on its duration
    for kind_of_appointment, appt_info in ALL_APPOINTMENT_OPTIONS.items():
        slots = []
        duration = appt_info["duration_minutes"]

        time_counter = clinic_open_hour * 60  # Convert to minutes
        end_time = clinic_close_hour * 60

        while time_counter + duration <= end_time:
            hours = time_counter // 60
            minutes = time_counter % 60
            slot_time = f"{hours:02d}:{minutes:02d}"
            slots.append(slot_time)
            time_counter += duration  # Generating slots at interval matching duration, step by step

        all_slots[kind_of_appointment] = slots

    return all_slots
