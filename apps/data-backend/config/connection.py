import os

# Read connection/model settings from env so Docker, local, and cloud deploys reuse the same code.
DB_URL = os.getenv("DB_URL", "postgresql://langchain:langchain@postgres:5432/langchain")
MODEL_NAME = os.getenv("MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")
