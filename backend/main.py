import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, text

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
) if DATABASE_URL else None

app = FastAPI(
    title="نظام محاسبي متكامل",
    description="مهند غلاب، صاحب التطبيق",
    version="1.0.0"
)

origins = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:8000"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "مرحباً بك في نظام محاسبي متكامل",
        "owner": "مهند غلاب، صاحب التطبيق",
        "currency": "الريال اليمني"
    }


@app.get("/health")
def health():
    if engine is None:
        return {"status": "database_not_configured"}

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}
    except Exception:
        return {"status": "database_error"}