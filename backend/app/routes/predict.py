from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends,
    HTTPException
)
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import CropAnalysis, User
from app.utils.security import get_current_user

from app.services.ai_service import analyze_crop_image

from app.services.price_service import (
    normalize_crop_name,
    get_market_price,
    calculate_suggested_price,
    compare_market_prices
)

from app.services.qr_service import generate_analysis_qr

import os
import uuid


router = APIRouter(
    tags=["Prediction"]
)


UPLOAD_FOLDER = "app/uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/predict")
async def predict_crop(
    file: UploadFile = File(...),
    market_name: str = "Pune",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # --------------------------------------------------
    # 1. Validate uploaded file
    # --------------------------------------------------

    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid image file."
        )

    image_bytes = await file.read()

    if not image_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded image is empty."
        )

    # --------------------------------------------------
    # 2. Save uploaded image
    # --------------------------------------------------

    original_filename = file.filename or "uploaded_image.jpg"

    file_extension = os.path.splitext(
        original_filename
    )[1].lower()

    if not file_extension:
        file_extension = ".jpg"

    unique_filename = (
        f"{uuid.uuid4().hex}{file_extension}"
    )

    image_path = os.path.join(
        UPLOAD_FOLDER,
        unique_filename
    )

    with open(image_path, "wb") as buffer:
        buffer.write(image_bytes)

    # --------------------------------------------------
    # 3. Analyze image using Gemini
    # --------------------------------------------------

    result = await analyze_crop_image(
        image_bytes=image_bytes,
        mime_type=file.content_type
    )

    # --------------------------------------------------
    # 4. Extract AI result
    # --------------------------------------------------

    crop_name = result.get(
        "crop_name",
        "Unknown"
    )

    quality = result.get(
        "quality",
        "Unknown"
    )

    confidence = result.get(
        "confidence",
        0
    )

    # --------------------------------------------------
    # 5. Validate crop identification
    # --------------------------------------------------

    if not crop_name or crop_name.lower() == "unknown":
        raise HTTPException(
            status_code=422,
            detail=(
                "Crop could not be identified. "
                "Please upload a clearer crop image."
            )
        )

    # --------------------------------------------------
    # 6. Normalize crop name
    # --------------------------------------------------

    crop_name = normalize_crop_name(
        crop_name
    )

    # --------------------------------------------------
    # 7. Get temporary fallback market price
    # --------------------------------------------------

    price_data = get_market_price(
    crop_name=crop_name,
    market_name=market_name
    )

    market_price = price_data.get(
        "market_price",
        0
    )

    # --------------------------------------------------
    # 8. Check whether price is available
    # --------------------------------------------------

    if market_price <= 0:
     raise HTTPException(
        status_code=422,
        detail=(
            f"Price data is not available for "
            f"{crop_name} in {market_name}."
        )
    )

    # --------------------------------------------------
    # 9. Calculate suggested price from quality
    # --------------------------------------------------

    suggested_price = calculate_suggested_price(
        market_price=market_price,
        quality=quality
    )

    market_comparison = compare_market_prices(
    crop_name=crop_name
)

    # --------------------------------------------------
    # 10. Save result to PostgreSQL
    # --------------------------------------------------

    analysis = CropAnalysis(
    crop_name=crop_name,
    created_at=datetime.now(timezone.utc),
    quality=quality,
    confidence=confidence,
    market_price=market_price,
    suggested_price=suggested_price,

    market_name=price_data.get(
        "market_name"
    ),

    price_source=price_data.get(
        "source"
    ),

    price_date=price_data.get(
        "price_date"
    ),

    image_path=image_path,
    qr_path=None,
    user_id=current_user.id
)
    try:

        # Save analysis first so PostgreSQL
        # generates the analysis ID and
        # SQLAlchemy generates verification_id
        db.add(analysis)

        db.commit()

        db.refresh(analysis)

        # Generate QR using secure verification ID
        qr_path = generate_analysis_qr(
            analysis.verification_id
        )

        # Store QR path
        analysis.qr_path = qr_path

        db.commit()

        db.refresh(analysis)

    except Exception as error:

        db.rollback()

        print(
            "Database save or QR generation error:",
            repr(error)
        )

        raise HTTPException(
            status_code=500,
            detail=(
                "Failed to save crop analysis "
                "or generate QR code."
            )
        )

    # --------------------------------------------------
    # 11. Return final result
    # --------------------------------------------------

    return {
        "id": analysis.id,
        "verification_id": analysis.verification_id,
        "crop_name": crop_name,
        "quality": quality,
        "confidence": confidence,
        "market_price": market_price,
        "suggested_price": suggested_price,
        "market_name": price_data.get(
              "market_name"
        ),
        "price_source": price_data.get(
            "source",
            "Fallback data"
        ),
        "price_date": price_data.get(
            "price_date"
        ),
        "pune_price": market_comparison["pune_price"],
        "mumbai_price": market_comparison["mumbai_price"],
        "best_market": market_comparison["best_market"],
        "price_difference": market_comparison["price_difference"],

        "image_path": image_path,
        "qr_path": analysis.qr_path,
        "qr_url": f"/uploads/qr/{os.path.basename(analysis.qr_path)}",
        "user_id": current_user.id,

    }