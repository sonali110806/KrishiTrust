from fastapi import APIRouter, UploadFile, File , HTTPException
from pathlib import Path
import os
import shutil
import uuid

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]    #created upload route 
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

UPLOAD_FOLDER = "app/uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/")
async def upload_crop(file: UploadFile = File(...)):

    # 1. Check file type
    allowed_types = {
        "image/jpeg",
        "image/png",
        "image/webp"                # here we prevent arbitry files   
    }

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, PNG and WEBP images are allowed."
        )

    # 2. Generate unique filename
    extension = Path(file.filename).suffix

    filename = f"{uuid.uuid4()}{extension}"          # uuid.uuid4() it generates unique id 

    file_path = UPLOAD_DIR / filename

    # 3. Save file
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)          #wrtie uploaded image to disk 

    return {
        "message": "Crop image uploaded successfully",
        "filename": filename,
        "file_path": str(file_path)
    }

@router.post("/upload")
async def upload_image(file: UploadFile = File(...)):

    file_extension = file.filename.split(".")[-1]

    unique_filename = f"{uuid.uuid4()}.{file_extension}"

    file_path = os.path.join(UPLOAD_FOLDER, unique_filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "Image uploaded successfully",
        "filename": unique_filename,
        "path": file_path
    }