# HuggingFace + pgvector logic class for embedding, ingestion, and querying
from __future__ import annotations

from contextlib import contextmanager
from typing import Iterable, List

import pandas as pd
import psycopg
from langchain_huggingface import HuggingFaceEmbeddings
from pgvector.psycopg import register_vector

from config.connection import DB_URL, MODEL_NAME
from config.queries import INSERT_DOCUMENT, QUERY_DOCUMENTS


class Retriever:
    def __init__(self) -> None:
        self._embedder: HuggingFaceEmbeddings | None = None

    @property
    def embedder(self) -> HuggingFaceEmbeddings:
        if self._embedder is None:
            self._embedder = HuggingFaceEmbeddings(
                model_name=MODEL_NAME,
                model_kwargs={"device": "cpu"},
            )
        return self._embedder

    def preload(self) -> None:
        # Ensure model weights are loaded during startup so the first request is fast.
        _ = self.embedder

    @contextmanager
    def _connection(self):
        conn = psycopg.connect(DB_URL)
        try:
            register_vector(conn)
            yield conn
        finally:
            conn.close()

    @staticmethod
    def _load_dataframe(source) -> pd.DataFrame:
        if isinstance(source, str):
            return pd.read_csv(source)
        if isinstance(source, pd.DataFrame):
            return source
        raise ValueError("ingest_csv expects a file path or a pandas DataFrame")

    @staticmethod
    def _validate_contents(df: pd.DataFrame) -> List[str]:
        if "content" not in df.columns:
            raise ValueError("CSV must contain a 'content' column")

        texts = df["content"].dropna().tolist()
        if not texts:
            raise ValueError("No valid content found for ingestion")
        return texts

    def ingest_csv(self, source) -> None:
        df = self._load_dataframe(source)
        texts = self._validate_contents(df)
        embeddings = self.embedder.embed_documents(texts)

        with self._connection() as conn:
            try:
                with conn.cursor() as cur:
                    for text, embedding in zip(texts, embeddings, strict=True):
                        cur.execute(INSERT_DOCUMENT, (text, embedding))
                conn.commit()
            except Exception:
                conn.rollback()
                raise

    def query(self, text: str, k: int = 3) -> Iterable[tuple]:
        if not text:
            raise ValueError("Query text must not be empty")

        query_embedding = self.embedder.embed_query(text)
        with self._connection() as conn:
            with conn.cursor() as cur:
                cur.execute(QUERY_DOCUMENTS, (query_embedding, k))
                return cur.fetchall()


retriever = Retriever()
