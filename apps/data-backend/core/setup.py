import psycopg
from config.connection import DB_URL
from config.queries import (
    CREATE_EXTENSION_VECTOR,
    CREATE_TABLE_DOCUMENTS,
    CREATE_INDEX_DOCUMENTS,
)

def run_setup():
    conn = psycopg.connect(DB_URL)
    cur = conn.cursor()

    try:
        cur.execute(CREATE_EXTENSION_VECTOR)
        cur.execute(CREATE_TABLE_DOCUMENTS)
        cur.execute(CREATE_INDEX_DOCUMENTS)
        conn.commit()
        return "Setup completed successfully."
    except Exception as e:
        conn.rollback()
        return f"Setup failed: {e}"
    finally:
        cur.close()
        conn.close()
