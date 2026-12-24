from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import CropAnalysis, User
from app.utils.security import get_current_user


router = APIRouter(
    tags=["Dashboard"]
)


@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    total_uploads = (
        db.query(CropAnalysis)
        .filter(CropAnalysis.user_id == current_user.id)
        .count()
    )

    average_price = (
        db.query(func.avg(CropAnalysis.suggested_price))
        .filter(CropAnalysis.user_id == current_user.id)
        .scalar()
    )

    top_crop = (
        db.query(
            CropAnalysis.crop_name,
            func.count(CropAnalysis.id).label("crop_count")
        )
        .filter(CropAnalysis.user_id == current_user.id)
        .group_by(CropAnalysis.crop_name)
        .order_by(func.count(CropAnalysis.id).desc())
        .first()
    )

    total_farmers = db.query(User).count()

    return {
        "message": "Dashboard access granted",
        "user_id": current_user.id,
        "user_name": current_user.name,
        "total_uploads": total_uploads,
        "average_price": round(float(average_price or 0), 2),
        "top_crop": top_crop[0] if top_crop else "N/A",
        "total_farmers": total_farmers
    }