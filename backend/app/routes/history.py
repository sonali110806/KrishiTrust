from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import CropAnalysis, User
from app.utils.security import get_current_user

from app.services.price_service import get_market_price


router = APIRouter(
    tags=["History"]
)


# ============================================================
# GET ALL USER HISTORY
# ============================================================

@router.get("/history")
def get_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    analyses = (
        db.query(CropAnalysis)
        .filter(
            CropAnalysis.user_id == current_user.id
        )
        .order_by(
            CropAnalysis.created_at.desc()
        )
        .all()
    )

    return [
        {
            "id": analysis.id,
            "verification_id": analysis.verification_id,
            "crop_name": analysis.crop_name,
            "quality": analysis.quality,
            "confidence": analysis.confidence,
            "market_name": analysis.market_name,
            "market_price": analysis.market_price,
            "suggested_price": analysis.suggested_price,
            "price_source": analysis.price_source,
            "price_date": analysis.price_date,
            "image_path": analysis.image_path,
            "qr_path": analysis.qr_path,
            "created_at": analysis.created_at
        }
        for analysis in analyses
    ]


# ============================================================
# GET SINGLE USER ANALYSIS
# ============================================================

@router.get("/history/{analysis_id}")
def get_single_analysis(
    analysis_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    analysis = (
        db.query(CropAnalysis)
        .filter(
            CropAnalysis.id == analysis_id,
            CropAnalysis.user_id == current_user.id
        )
        .first()
    )

    if not analysis:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found."
        )

    return {
        "id": analysis.id,
        "verification_id": analysis.verification_id,
        "crop_name": analysis.crop_name,
        "quality": analysis.quality,
        "confidence": analysis.confidence,
        "market_name": analysis.market_name,
        "market_price": analysis.market_price,
        "suggested_price": analysis.suggested_price,
        "price_source": analysis.price_source,
        "price_date": analysis.price_date,
        "image_path": analysis.image_path,
        "qr_path": analysis.qr_path,
        "created_at": analysis.created_at,
        "user_id": analysis.user_id
    }


# ============================================================
# PUBLIC PRODUCE VERIFICATION
# ============================================================
# This endpoint does NOT require login.
# It is used by the QR code.
# ============================================================

@router.get("/verify/{verification_id}")
def verify_analysis(
    verification_id: str,
    db: Session = Depends(get_db)
):
    analysis = (
        db.query(CropAnalysis)
        .filter(
            CropAnalysis.verification_id == verification_id
        )
        .first()
    )

    if not analysis:
        raise HTTPException(
            status_code=404,
            detail="Crop analysis not found."
        )

    # --------------------------------------------------------
    # Get current reference prices for both markets
    # --------------------------------------------------------

    pune_price = get_market_price(
        analysis.crop_name,
        "Pune"
    ).get(
        "market_price",
        0
    )

    mumbai_price = get_market_price(
        analysis.crop_name,
        "Mumbai"
    ).get(
        "market_price",
        0
    )

    # --------------------------------------------------------
    # Determine the better market
    # --------------------------------------------------------

    if pune_price >= mumbai_price:
        best_market = "Pune"
        price_difference = pune_price - mumbai_price
    else:
        best_market = "Mumbai"
        price_difference = mumbai_price - pune_price

    # --------------------------------------------------------
    # Return verified produce information
    # --------------------------------------------------------

    return {
        "verified": True,

        "id": analysis.id,

        "verification_id": analysis.verification_id,

        "crop_name": analysis.crop_name,

        "quality": analysis.quality,

        "confidence": analysis.confidence,

        "market_name": analysis.market_name,

        "market_price": analysis.market_price,

        "suggested_price": analysis.suggested_price,

        "price_source": analysis.price_source,

        "price_date": analysis.price_date,

        # Market comparison
        "pune_price": pune_price,

        "mumbai_price": mumbai_price,

        "best_market": best_market,

        "price_difference": price_difference,

        "created_at": analysis.created_at
    }