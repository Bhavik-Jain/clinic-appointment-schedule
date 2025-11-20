"""
Time-related utility functions.
Basically helping us with time calculations and formatting.
"""


def figure_out_end_time(start_time: str, duration: int) -> str:
    """Simply calculating when the appointment will end based on start time and duration."""
    hours, minutes = map(int, start_time.split(":"))
    total_minutes = hours * 60 + minutes + duration
    end_hours = total_minutes // 60
    end_minutes = total_minutes % 60
    return f"{end_hours:02d}:{end_minutes:02d}"
