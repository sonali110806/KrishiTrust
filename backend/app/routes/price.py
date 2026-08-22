from fastapi import APIRouter

router = APIRouter()

crop_prices = {
    "tomato": {
        "market_price": 35,
        "suggested_price": 40
    },

    "potato": {
        "market_price": 25,
        "suggested_price": 30
    },

    "onion": {
        "market_price": 20,
        "suggested_price": 25
    }
}


@router.get("/price/{crop_name}")
def get_price(crop_name: str):

    crop_name = crop_name.lower()

    if crop_name not in crop_prices:
        return {
            "error": "Crop not found"
        }

    return crop_prices[crop_name]