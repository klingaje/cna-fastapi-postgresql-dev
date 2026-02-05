import os, psycopg
from fastapi import FastAPI
from psycopg.rows import dict_row
from app.migration import migration

migration()

app = FastAPI()

DATABASE_URL = os.getenv("DATABASE_URL")

def get_conn():
    return psycopg.connect(DATABASE_URL, 
    autocommit=True, 
    row_factory=dict_row)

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

@app.get("/")
def read_root():
    return { "msg": "Hello!", "v": "0.1" }

@app.get("messages")
def get_messages():
    with get_conn() as conn, conn.cursor() as cur:
         cur.execute("""
        SELECT *
        FROM messages
        ORDER BY id desc
    """)
    return cur.fetchall()


@app.get("/items/{id}")
def read_item(item_id: int):
    with get_conn() as conn, conn.cursor() as cur:
         cur.execute("""
        SELECT *
        FROM messages
        where id = %s
    """, (id,))
    return cur.fetchone()
