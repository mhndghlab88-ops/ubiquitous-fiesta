
import json
import os
from urllib.request import Request, urlopen
from urllib.error import URLError

from fastapi import FastAPI, HTTPException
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
        "currency": "YER",
        "supported_currencies": ["YER", "USD", "SAR"]
    }


@app.get("/exchange-rates")
def exchange_rates():
    request = Request(
        "https://api.currencyfreaks.com/v2.0/rates/latest",
        headers={"User-Agent": "AccountingSystem/1.0"}
    )

    try:
        with urlopen(request, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))

        rates = data["rates"]
        yer = float(rates["YER"])
        sar = float(rates["SAR"])

        if yer <= 0 or sar <= 0:
            raise ValueError("Invalid rates")

        return {
            "base": "USD",
            "date": data.get("date"),
            "rates": {
                "USD": 1.0,
                "SAR": sar,
                "YER": yer,
                "SAR_to_YER": yer / sar
            },
            "source": "CurrencyFreaks",
            "rate_type": "global_reference",
            "notice": "أسعار عالمية مرجعية وليست أسعار السوق المحلي."
        }

    except (URLError, TimeoutError, KeyError, ValueError):
        raise HTTPException(
            status_code=503,
            detail="تعذر جلب أسعار الصرف حاليًا."
        )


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
