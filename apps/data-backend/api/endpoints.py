# FastAPI routes
# Query + ingestion endpoints
import io
import pandas as pd
from fastapi import APIRouter, UploadFile, File, Query, HTTPException

from core.retriever import retriever
from core.setup import run_setup

router = APIRouter(prefix="/api/v1")


@router.post("/ingest", tags=["Ingestion"])
def ingest_csv(file: UploadFile = File(...)):
    content = file.file.read().decode("utf-8")
    df = pd.read_csv(io.StringIO(content))
    if df.empty:
        raise HTTPException(status_code=400, detail="Uploaded CSV is empty or malformed.")
    try:
        retriever.ingest_csv(df)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Failed to ingest documents.") from exc
    count = len(df)
    return {"message": f"{count} documents ingested"}


@router.get("/search", tags=["Search"])
def search(query: str = Query(..., description="Your semantic query")):
    try:
        results = retriever.query(query)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Failed to run semantic search.") from exc
    return [{"content": row[0]} for row in results]


@router.post("/setup", tags=["Setup"])
def setup_db():
    message = run_setup()
    return {"message": message}
