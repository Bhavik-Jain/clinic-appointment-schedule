"""
Patient-related data models.
"""
from pydantic import BaseModel, EmailStr, Field


class PatientDetails(BaseModel):
    """This class is basically for storing the patient's information."""

    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=20)
