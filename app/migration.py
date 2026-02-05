import os, psycopg
from psycopg.rows import dict_row

app = FastAPI()

DATABASE_URL = os.getenv("DATABASE_URL")

def get_conn():
    return psycopg.connect(DATABASE_URL, 
    autocommit=True, 
    row_factory=dict_row)

def migration():
with get_conn() as conn, conn.cursor() as cur:
    cur.execute("""
        -- DROP TABLE IS EXISTS messages;

        CREATE TABLE IF NOT EXISTS messages (
            id SERIAL PRIMARY KEY,
            message VARCHAR
        );

        ALTER TABEL messages ADD COLUMN IF NOT EXISTS author INT 
        ALTER TABEL messages ADD COLUMN IF NOT EXISTS created_at TIMESTAMP DEFAULT now 

    """)
