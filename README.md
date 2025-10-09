# FastAPI

## Running with Docker
1. Copy `.env.example` to `.env` and adjust values when deploying to a different database or embedding model.
2. Build and start the stack:
   ```bash
   docker compose up --build
   ```
3. The API is available on `http://localhost:8000`. Test the health by hitting `GET /api/v1/search?query=hello`.
4. After the database container boots, initialise the schema once with `POST /api/v1/setup`.

## Local Development Notes
- The backend container uses `uvicorn main:app --host 0.0.0.0 --port 8000`.
- Hot reload is not enabled inside the container. For iterative development, run the app directly on your host using `uvicorn apps.data-backend.main:app --reload` after installing requirements in a virtual environment.

## Deploying to Cloud
1. Build and push the backend image to a registry:
   ```bash
   docker build -t <registry>/performance-iq-backend:latest .
   docker push <registry>/performance-iq-backend:latest
   ```
2. Provision a managed Postgres instance with the `pgvector` extension (e.g. Supabase, Neon, Render, CrunchyData) and update `DB_URL` accordingly.
3. Deploy the container to a service that supports Docker images (Render, Fly.io, Railway, AWS ECS/Fargate, etc.) and supply the same environment variables from `.env` as secrets.
4. Expose port `8000` (or remap as needed) and configure HTTPS via the hosting provider.

## Useful Endpoints
- `POST /api/v1/setup` – create extension, table, and index.
- `POST /api/v1/ingest` – upload a CSV with a `content` column to ingest documents.
- `GET /api/v1/search?query=...` – retrieve the top semantic matches.
