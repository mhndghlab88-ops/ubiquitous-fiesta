
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="نظام محاسبي متكامل",
    description="نظام محاسبي متكامل - مهند غلاب، صاحب التطبيق",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "مرحباً بك في نظام محاسبي متكامل",
        "owner": "مهند غلاب، صاحب التطبيق",
        "currency": "الريال اليمني",
        "status": "يعمل بنجاح"
    }


@app.get("/health")
def health():
    return {"status": "ok"}
