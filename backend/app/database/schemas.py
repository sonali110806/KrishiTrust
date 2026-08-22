from pydantic import BaseModel , EmailStr
from datetime import datetime
from typing import Optional
from datetime import datetime


# ---------------- USER ---------------- #

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    password: str
    created_at: datetime

    class Config:
        from_attributes = True


# ---------------- CROP ---------------- #

class CropCreate(BaseModel):
    crop_name: str
    quality: str
    confidence: float
    market_price: float
    suggested_price: float
    image_path: str
    qr_path: Optional[str] = None


class CropResponse(BaseModel):
    id: int
    crop_name: str
    quality: str
    confidence: float
    market_price: float
    suggested_price: float
    image_path: str
    qr_path: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True