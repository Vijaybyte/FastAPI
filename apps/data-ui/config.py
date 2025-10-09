"""Shared configuration for the Streamlit UI."""
import os

from dotenv import load_dotenv

# Pull values from a .env file when developing locally.
load_dotenv()

# Allow overriding the backend URL when running Streamlit outside Docker.
API_URL = os.getenv("DATA_BACKEND_URL", "http://data-backend:8000/api/v1")

# The URL of our FastAPI backend
# When running locally, the default is http://127.0.0.1:8000
#BACKEND_URL = "http://127.0.0.1:8000/api/greet"