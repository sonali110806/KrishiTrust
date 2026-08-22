from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.predict import router
from app.routes.dashboard import router as dashboard_router
from app.routes.upload import router as upload_router
from app.routes.price import router as price_router
from app.routes.history import router as history_router
from app.routes.auth import router as auth_router
from app.database.db import engine , Base
from app.database.models import Base
from app.routes.user import router as test_router
from app.database import models

app = FastAPI(
    title="Krishi Trust API"
)
models.Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.01:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(router)
app.include_router(upload_router)
app.include_router(price_router)
app.include_router(history_router)
app.include_router(dashboard_router)
app.include_router(auth_router)
app.include_router(test_router)



@app.get("/")
def root():
    return {
        "message": "KrishiTrust API Running"
    }