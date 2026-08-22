from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import CropAnalysis

router = APIRouter()


@router.get("/history")
def get_history(db: Session = Depends(get_db)):

    analyses = (
        db.query(CropAnalysis)
        .order_by(CropAnalysis.created_at.desc())
        .all()
    )

    return [
        {
            "id": analysis.id,
            "crop": analysis.crop_name,
            "quality": analysis.quality,
            "confidence": analysis.confidence,
            "market_price": analysis.market_price,
            "suggested_price": analysis.suggested_price,
            "image_path": analysis.image_path,
            "qr_path": analysis.qr_path,
            "created_at": analysis.created_at,
        }
        for analysis in analyses
    ]