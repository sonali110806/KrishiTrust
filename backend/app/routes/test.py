from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database import schemas
from app.crud import crud


router = APIRouter(
    prefix="/test",
    tags=["Testing"]
)


@router.post("/user")
def create_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):

    # Check whether email already exists
    existing_user = crud.get_user_by_email(
        db,
        user.email
    )

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Create user
    return crud.create_user(
        db,
        user
    )