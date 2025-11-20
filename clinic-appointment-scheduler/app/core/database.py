"""
Mock database for storing bookings and slot information.
This is basically our in-memory storage system.
"""
from typing import Dict, List

# This is a mock database for booked slots, basically simulating appointments that are already booked
SLOTS_THAT_ARE_TAKEN: Dict[str, Dict[str, List[str]]] = {}

# This is the mock database where we are storing the confirmed bookings
LIST_OF_ALL_BOOKINGS: List[Dict] = []


def get_taken_slots(date: str, appointment_type: str) -> List[str]:
    """Getting the list of slots that are already taken for a specific date and type."""
    return SLOTS_THAT_ARE_TAKEN.get(date, {}).get(appointment_type, [])


def add_booking_to_slots(date: str, appointment_type: str, start_time: str) -> None:
    """Adding a new booking to our taken slots database."""
    if date not in SLOTS_THAT_ARE_TAKEN:
        SLOTS_THAT_ARE_TAKEN[date] = {}
    if appointment_type not in SLOTS_THAT_ARE_TAKEN[date]:
        SLOTS_THAT_ARE_TAKEN[date][appointment_type] = []
    
    SLOTS_THAT_ARE_TAKEN[date][appointment_type].append(start_time)


def save_booking(booking: Dict) -> None:
    """Saving the booking details to our database."""
    LIST_OF_ALL_BOOKINGS.append(booking)
