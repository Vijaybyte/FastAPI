# backend.py
# This is the backend of our application, built with FastAPI.

# Import the necessary modules from FastAPI
from fastapi import FastAPI

from api.endpoints import router
from core.retriever import retriever

# Create an instance of the FastAPI class
app = FastAPI(title="Performance IQ API")
app.include_router(router)


@app.on_event("startup")
async def preload_models():
    # Ensure embeddings model is initialised before the first request.
    retriever.preload()
