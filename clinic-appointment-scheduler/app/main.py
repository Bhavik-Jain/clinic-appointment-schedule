import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

# Loading the environment variables from the system
from dotenv import load_dotenv

load_dotenv()

# Setting up the logging to keep track of errors and info
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Clinic Appointment Scheduler API",
    description="A modern appointment scheduling system for medical clinics",
    version="1.0.0",
)

# Setting up the CORS middleware for allowing requests from everywhere
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Importing and including the appointments router
from app.routes import appointments_router

app.include_router(appointments_router)


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("BACKEND_PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
