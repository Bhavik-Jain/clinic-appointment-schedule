# Clinic Appointment Scheduler API

A comprehensive FastAPI-based appointment scheduling system designed for medical clinics. This RESTful API provides robust functionality for managing appointment availability, booking appointments, and handling patient information with an in-memory data storage system.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Architecture](#project-architecture)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [API Endpoints](#api-endpoints)
- [Appointment Types](#appointment-types)
- [Usage Examples](#usage-examples)
- [Project Structure](#project-structure)
- [Development](#development)
- [License](#license)

## Overview

The Clinic Appointment Scheduler API is a modern, scalable solution for managing medical clinic appointments. Built with FastAPI, it offers high performance, automatic API documentation, and type-safe request/response handling. The system supports multiple appointment types with configurable durations and provides real-time availability checking.

## Features

- **Availability Management**: Query available appointment slots by date and appointment type
- **Appointment Booking**: Book appointments with comprehensive patient information
- **Multiple Appointment Types**: Support for consultation, follow-up, physical examination, and specialist appointments
- **Configurable Business Hours**: Customizable clinic operating hours
- **In-Memory Data Storage**: Fast, lightweight mock database for development and testing
- **Automatic API Documentation**: Interactive Swagger UI and ReDoc documentation
- **CORS Support**: Cross-Origin Resource Sharing enabled for frontend integration
- **Type Safety**: Pydantic models for request/response validation
- **Modular Architecture**: Clean separation of concerns with organized code structure
- **Logging**: Comprehensive logging for debugging and monitoring
- **Environment Configuration**: Support for environment-based configuration

## Technology Stack

- **Framework**: FastAPI 0.104.1
- **Server**: Uvicorn 0.24.0
- **Data Validation**: Pydantic 2.5.0
- **Date/Time Handling**: python-dateutil 2.8.2
- **Email Validation**: email-validator 2.1.0
- **HTTP Client**: requests 2.31.0
- **Environment Management**: python-dotenv 1.0.0
- **Language**: Python 3.8+

## Project Architecture

The application follows a layered architecture pattern with clear separation of concerns:

```
app/
├── config/              # Application configuration and settings
│   ├── __init__.py
│   └── settings.py      # Appointment types and business hours
├── core/                # Core business logic and data layer
│   ├── __init__.py
│   └── database.py      # In-memory database operations
├── routes/              # API endpoint definitions
│   ├── __init__.py
│   └── appointments.py  # Appointment-related routes
├── schemas/             # Pydantic models for data validation
│   ├── __init__.py
│   ├── appointment.py   # Appointment schemas
│   ├── patient.py       # Patient information schemas
│   └── responses.py     # API response schemas
├── services/            # Business logic layer
│   ├── __init__.py
│   ├── availability_service.py  # Availability checking logic
│   ├── booking_service.py       # Booking processing logic
│   └── slot_generator.py        # Time slot generation
├── utils/               # Utility functions and helpers
│   ├── __init__.py
│   └── time_helpers.py  # Date and time manipulation utilities
└── main.py              # Application entry point
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment tool (venv)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/clinic-appointment-scheduler.git
cd clinic-appointment-scheduler
```

### Step 2: Create and Activate Virtual Environment

**On macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**On Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

### Environment Variables

Create a `.env` file in the project root directory based on `.env`:

```bash
cp .env
```

Available configuration options:

| Variable | Description | Default |
|----------|-------------|---------|
| BACKEND_PORT | Port number for the API server | 8000 |
| DEBUG | Enable debug mode | true |

### Application Settings

The application settings are defined in `app/config/settings.py`:

- **Appointment Types**: Configurable appointment types with custom durations
- **Business Hours**: Clinic opening and closing hours (default: 9 AM - 8 PM)

## Running the Application

### Method 1: Using Python Module

```bash
python -m app.main
```

### Method 2: Using Uvicorn Directly

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

The `--reload` flag enables auto-reload during development when code changes are detected.

### Verify Installation

Once the server is running, visit:
- Application: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Documentation

The API provides two types of interactive documentation:

- **Swagger UI**: http://localhost:8000/docs
  - Interactive API testing interface
  - Try out endpoints directly from the browser
  - View request/response schemas

- **ReDoc**: http://localhost:8000/redoc
  - Clean, three-panel documentation
  - Detailed schema information
  - Better for reading and understanding the API

## API Endpoints

### GET /api/calendly/availability

Retrieves available appointment slots for a specified date and appointment type.

#### Query Parameters

| Parameter | Type | Required | Description | Example |
|-----------|------|----------|-------------|---------|
| date | string | Yes | Date in YYYY-MM-DD format | 2025-11-13 |
| appointment_type | string | Yes | Type of appointment | consultation |

#### Response Schema

```json
{
  "date": "string",
  "available_slots": [
    {
      "start_time": "string",
      "end_time": "string",
      "available": "boolean"
    }
  ]
}
```

#### Example Response

```json
{
  "date": "2025-11-13",
  "available_slots": [
    {
      "start_time": "09:00",
      "end_time": "09:30",
      "available": true
    },
    {
      "start_time": "09:30",
      "end_time": "10:00",
      "available": false
    },
    {
      "start_time": "10:00",
      "end_time": "10:30",
      "available": true
    }
  ]
}
```

### POST /api/calendly/book

Creates a new appointment booking with patient information.

#### Request Body Schema

```json
{
  "appointment_type": "string",
  "date": "string",
  "start_time": "string",
  "patient": {
    "name": "string",
    "email": "string",
    "phone": "string"
  },
  "reason": "string"
}
```

#### Request Body Example

```json
{
  "appointment_type": "consultation",
  "date": "2025-11-13",
  "start_time": "10:00",
  "patient": {
    "name": "Bhavik",
    "email": "Bhavik@gmail.com",
    "phone": "+1-555-0100"
  },
  "reason": "Annual checkup and general health assessment"
}
```

#### Response Schema

```json
{
  "booking_id": "string",
  "status": "string",
  "confirmation_code": "string",
  "details": {
    "appointment": {
      "type": "string",
      "name": "string",
      "duration": "integer",
      "date": "string",
      "start_time": "string",
      "end_time": "string"
    },
    "patient": {
      "name": "string",
      "email": "string",
      "phone": "string"
    },
    "reason": "string",
    "booking_timestamp": "string",
    "confirmation_sent": "boolean",
    "confirmation_email": "string"
  }
}
```

#### Response Example

```json
{
  "booking_id": "APPT-2025-ABC123",
  "status": "confirmed",
  "confirmation_code": "ABC123",
  "details": {
    "appointment": {
      "type": "consultation",
      "name": "General Consultation",
      "duration": 30,
      "date": "2025-11-13",
      "start_time": "10:00",
      "end_time": "10:30"
    },
    "patient": {
      "name": "Bhavik",
      "email": "Bhavik@gmail.com",
      "phone": "+1-555-0100"
    },
    "reason": "Annual checkup and general health assessment",
    "booking_timestamp": "2025-11-13T09:30:00Z",
    "confirmation_sent": true,
    "confirmation_email": "Bhavik@gmail.com"
  }
}
```

## Appointment Types

The system supports four types of appointments with different durations:

| Type | Name | Duration | Description |
|------|------|----------|-------------|
| consultation | General Consultation | 30 minutes | Standard medical consultation |
| followup | Follow-up | 15 minutes | Follow-up visit for existing patients |
| physical | Physical Exam | 45 minutes | Comprehensive physical examination |
| special | Specialist Consultation | 60 minutes | Consultation with a medical specialist |

## Usage Examples

### Using cURL

#### Check Availability

```bash
curl -X GET "http://localhost:8000/api/calendly/availability?date=2025-11-13&appointment_type=consultation" \
  -H "accept: application/json"
```

#### Book an Appointment

```bash
curl -X POST "http://localhost:8000/api/calendly/book" \
  -H "Content-Type: application/json" \
  -H "accept: application/json" \
  -d '{
    "appointment_type": "consultation",
    "date": "2025-11-13",
    "start_time": "10:00",
    "patient": {
      "name": "Bhavik",
      "email": "Bhavik@gmail.com",
      "phone": "+1-555-0100"
    },
    "reason": "Annual checkup"
  }'
```

### Using Python Requests

```python
import requests

# Check availability
response = requests.get(
    "http://localhost:8000/api/calendly/availability",
    params={
        "date": "2025-11-13",
        "appointment_type": "consultation"
    }
)
print(response.json())

# Book appointment
booking_data = {
    "appointment_type": "consultation",
    "date": "2025-11-13",
    "start_time": "10:00",
    "patient": {
        "name": "Bhavik",
        "email": "Bhavik@gmail.com",
        "phone": "+1-555-0100"
    },
    "reason": "Annual checkup"
}

response = requests.post(
    "http://localhost:8000/api/calendly/book",
    json=booking_data
)
print(response.json())
```

## Project Structure

### Configuration Layer (`app/config/`)

Contains application-wide configuration settings including appointment types, durations, and business hours.

### Core Layer (`app/core/`)

Implements the data access layer with in-memory database operations for managing bookings and slot availability.

### Routes Layer (`app/routes/`)

Defines API endpoints and handles HTTP request/response processing. Includes input validation and error handling.

### Schemas Layer (`app/schemas/`)

Contains Pydantic models for data validation, serialization, and API documentation generation.

### Services Layer (`app/services/`)

Implements business logic for availability checking, booking processing, and time slot generation.

### Utils Layer (`app/utils/`)

Provides utility functions for common operations such as date/time manipulation and formatting.

## Development

### Code Style

The project follows Python best practices:
- Descriptive variable and function names
- Comprehensive docstrings
- Type hints for function parameters and return values
- Modular code organization

### Adding New Appointment Types

To add a new appointment type, update `app/config/settings.py`:

```python
ALL_APPOINTMENT_OPTIONS = {
    "new_type": {
        "name": "New Appointment Type",
        "duration_minutes": 45
    },
    # ... existing types
}
```

### Modifying Business Hours

Update the clinic hours in `app/config/settings.py`:

```python
CLINIC_OPEN_HOUR = 9   # Opening hour (24-hour format)
CLINIC_CLOSE_HOUR = 20 # Closing hour (24-hour format)
```

### Error Handling

The API implements comprehensive error handling:
- 400 Bad Request: Invalid input parameters or booking conflicts
- 500 Internal Server Error: Unexpected server errors

All errors include descriptive messages to help with debugging.

### Logging

The application uses Python's built-in logging module. Logs include:
- API request information
- Booking confirmations
- Error details and stack traces

