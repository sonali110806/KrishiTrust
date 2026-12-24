from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/price",
    tags=["Prices"]
)


# Temporary fallback prices.
# These should later be replaced or overridden by live mandi data.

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


@router.get("/{crop_name}")
def get_price(crop_name: str):

    crop_name = crop_name.strip().lower()

    if crop_name not in crop_prices:
        raise HTTPException(
            status_code=404,
            detail=f"Price data not found for crop: {crop_name}"
        )

    price_data = crop_prices[crop_name]

    return {
        "crop_name": crop_name,
        "market_price": price_data["market_price"],
        "suggested_price": price_data["suggested_price"],
        "currency": "INR",
        "unit": "kg",
        "source": "Temporary fallback data"
    }