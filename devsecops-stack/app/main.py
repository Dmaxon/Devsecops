import os
from fastapi import FastAPI, HTTPException
import psycopg

app = FastAPI(title="DevSecOps Demo API")
DATABASE_URL = os.getenv("DATABASE_URL")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/db-check")
def db_check():
    if not DATABASE_URL:
        raise HTTPException(status_code=500, detail="DATABASE_URL not configured")
    try:
        with psycopg.connect(DATABASE_URL, connect_timeout=3) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT version();")
                version = cur.fetchone()[0]
        return {"db": "connected", "version": version}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc))
