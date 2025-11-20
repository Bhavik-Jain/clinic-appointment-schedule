"""
Configuration settings for the medical clinic appointment system.
Here we are keeping all the appointment types and business hours.
"""

# All the different types of appointments we support
ALL_APPOINTMENT_OPTIONS = {
    "consultation": {"name": "General Consultation", "duration_minutes": 30},
    "followup": {"name": "Follow-up", "duration_minutes": 15},
    "physical": {"name": "Physical Exam", "duration_minutes": 45},
    "special": {
        "name": "Specialist Consultation",
        "duration_minutes": 60,
    },
}

# Business hours configuration
CLINIC_OPEN_HOUR = 9  # 9 AM
CLINIC_CLOSE_HOUR = 20  # 8 PM
