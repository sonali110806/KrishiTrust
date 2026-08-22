from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database.models import CropAnalysis

from app.database import models, schemas
from app.utils.security import hash_password

# ==========================
# USER CRUD
# ==========================

def create_user(db: Session, user: schemas.UserCreate):

    hashed_password = hash_password(user.password)

    db_user = models.User(
        name=user.name,
        email=user.email,
        password=hashed_password
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(
        models.User.email == email
    ).first()


def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(
        models.User.id == user_id
    ).first()


# ==========================
# CROP CRUD
# ==========================


def create_crop_analysis(
    db: Session,
    crop_name: str,
    quality: str,
    confidence: float,
    market_price: float,
    suggested_price: float,
    filename: str,
    file_path: str,
    user_id: int | None = None,
):
    crop = CropAnalysis(
        crop_name=crop_name,
        quality=quality,
        confidence=confidence,
        market_price=market_price,
        suggested_price=suggested_price,
        filename=filename,
        file_path=file_path,
        user_id=user_id,
    )

    db.add(crop)
    db.commit()
    db.refresh(crop)

    return crop


def get_crop_by_id(db: Session, crop_id: int):
    return db.query(models.CropAnalysis).filter(
        models.CropAnalysis.id == crop_id
    ).first()


def get_all_crop_analysis(db: Session):
    return db.query(models.CropAnalysis).all()


def update_crop_quality(
    db: Session,
    crop_id: int,
    quality: str
):
    crop = get_crop_by_id(db, crop_id)

    if crop:
        crop.quality = quality
        db.commit()
        db.refresh(crop)

    return crop


def delete_crop(db: Session, crop_id: int):
    crop = get_crop_by_id(db, crop_id)

    if crop:
        db.delete(crop)
        db.commit()

    return crop


# ==========================
# DASHBOARD CRUD
# ==========================

def total_uploads(db: Session):
    return db.query(models.CropAnalysis).count()


def average_price(db: Session):
    return db.query(
        func.avg(models.CropAnalysis.suggested_price)
    ).scalar()


def top_crop(db: Session):
    return (
        db.query(
            models.CropAnalysis.crop_name,
            func.count(models.CropAnalysis.id)
        )
        .group_by(models.CropAnalysis.crop_name)
        .order_by(
            func.count(models.CropAnalysis.id).desc()
        )
        .first()
    )


def latest_uploads(db: Session):
    return (
        db.query(models.CropAnalysis)
        .order_by(models.CropAnalysis.created_at.desc())
        .limit(10)
        .all()
    )