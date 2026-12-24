
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.database.db import engine
from app.database import models

from app.routes.predict import router as predict_router
from app.routes.dashboard import router as dashboard_router
from app.routes.upload import router as upload_router
from app.routes.price import router as price_router
from app.routes.history import router as history_router
from app.routes.auth import router as auth_router
from app.routes.user import router as test_router


app = FastAPI(
    title="Krishi Trust API"
)


# Create database tables
models.Base.metadata.create_all(bind=engine)


# Serve uploaded files and QR images
app.mount(
    "/uploads",
    StaticFiles(directory="app/uploads"),
    name="uploads"
)


# ----------------------------------
# CORS CONFIGURATION
# ----------------------------------

FRONTEND_URL = os.getenv(
    "KRISHITRUST_FRONTEND_URL",
    "http://localhost:5173"
).strip().rstrip("/")

ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    FRONTEND_URL,
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(set(ALLOWED_ORIGINS)),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ----------------------------------
# REGISTER ALL ROUTERS
# ----------------------------------

app.include_router(predict_router)
app.include_router(upload_router)
app.include_router(price_router)
app.include_router(history_router)
app.include_router(dashboard_router)
app.include_router(auth_router)
app.include_router(test_router)


# ----------------------------------
# ROOT API ROUTE
# ----------------------------------

@app.get("/")
def root():
    return {
        "message": "KrishiTrust API Running"
    }
