from fastapi import APIRouter

router = APIRouter()


@router.get("/dashboard")
def dashboard():

    return {
        "total_uploads": 150,
        "average_price": 36,
        "top_crop": "Tomato"
    }