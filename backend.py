# backend.py
# This is the backend of our application, built with FastAPI.

# Import the necessary modules from FastAPI
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Create an instance of the FastAPI class
app = FastAPI()

# Configure CORS (Cross-Origin Resource Sharing)
# This allows our Streamlit frontend (running on a different port)
# to communicate with this FastAPI backend.
origins = [
    "http://localhost",
    "http://localhost:8501",  # Default port for Streamlit
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define a root endpoint for the API
@app.get("/")
def read_root():
    """
    A simple root endpoint to confirm the API is running.
    """
    return {"message": "Backend is running!"}

# Define the main endpoint for our application
@app.get("/api/greet")
def greet_user(name: str = "Guest"):
    """
    This endpoint takes a 'name' as a query parameter
    and returns a personalized greeting.
    - If a name is provided (e.g., /api/greet?name=Alice),
      it returns "Hello, Alice!".
    - If no name is provided, it defaults to "Guest" and
      returns "Hello, Guest!".
    """
    return {"greeting": f"Hello, {name}!"}

# To run this file:
# 1. Open your terminal.
# 2. Make sure you have fastapi and uvicorn installed:
#    pip install fastapi "uvicorn[standard]"
# 3. Run the server with:
#    uvicorn backend:app --reload
