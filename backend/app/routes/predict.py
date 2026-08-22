from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import CropAnalysis
from app.services.ai_service import analyze_crop_image

import os


router = APIRouter()

UPLOAD_FOLDER = "app/uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/predict")
async def predict(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    # -----------------------------------
    # 1. Save uploaded image
    # -----------------------------------

    image_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(image_path, "wb") as buffer:
        buffer.write(await file.read())


    # -----------------------------------
    # 2. Read image
    # -----------------------------------

    with open(image_path, "rb") as f:
        image_bytes = f.read()


    # -----------------------------------
    # 3. Send image to Gemini AI
    # -----------------------------------

    result = await analyze_crop_image(
        image_bytes,
        "image/jpeg"
    )


    # -----------------------------------
    # 4. Extract AI result
    # -----------------------------------

    crop_name = result["crop_name"]
    quality = result["quality"]
    confidence = result["confidence"]
    market_price = result["market_price"]
    suggested_price = result["suggested_price"]


    # -----------------------------------
    # 5. Save result to PostgreSQL
    # -----------------------------------

    analysis = CropAnalysis(
        filename=file.filename,
        crop_name=crop_name,
        quality=quality,
        confidence=confidence,
        market_price=market_price,
        suggested_price=suggested_price,
        image_path=image_path,
        qr_path=None,
        user_id=None
    )

    db.add(analysis)
    db.commit()
    db.refresh(analysis)


    # -----------------------------------
    # 6. Return result
    # -----------------------------------

    return {
        "id": analysis.id,
        "filename": analysis.filename,
        "crop": analysis.crop_name,
        "quality": analysis.quality,
        "confidence": analysis.confidence,
        "market_price": analysis.market_price,
        "suggested_price": analysis.suggested_price,
        "image_path": analysis.image_path
    }