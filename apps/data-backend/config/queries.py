# queries.py

# Setup scripts
CREATE_EXTENSION_VECTOR = """
    CREATE EXTENSION IF NOT EXISTS vector;
"""

CREATE_TABLE_DOCUMENTS = """
    CREATE TABLE IF NOT EXISTS documents (
        id SERIAL PRIMARY KEY,
        content TEXT NOT NULL,
        embedding VECTOR(384)
    );
"""

CREATE_INDEX_DOCUMENTS = """
    CREATE INDEX IF NOT EXISTS documents_embedding_idx
    ON documents USING ivfflat (embedding vector_cosine_ops)
    WITH (lists = 100);
"""

# Document insertion and semantic search
INSERT_DOCUMENT = """
    INSERT INTO documents (content, embedding) VALUES (%s, %s)
"""

QUERY_DOCUMENTS = """
    SELECT content FROM documents ORDER BY embedding <-> %s::vector LIMIT %s
"""
