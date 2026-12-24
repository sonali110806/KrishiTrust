from datetime import datetime


def normalize_crop_name(crop_name: str) -> str:

    crop_name = crop_name.strip().lower()

    aliases = {
        "tomatoes": "tomato",
        "potatoes": "potato",
        "onions": "onion",
        "brinjal": "eggplant",
        "lady finger": "okra",
        "ladyfinger": "okra",
        "bhindi": "okra",
        "carrots": "carrot",
        "broccolis": "broccoli",
        "cauliflowers": "cauliflower",
        "cabbages": "cabbage",
        "peas": "peas",
        "capsicums": "capsicum",
        "cucumbers": "cucumber",
        "radishes": "radish",
        "beetroots": "beetroot"
    }

    return aliases.get(
        crop_name,
        crop_name
    )


def calculate_suggested_price(
    market_price: float,
    quality: str
) -> float:

    quality_adjustments = {
        "Grade A": 1.10,
        "Grade B": 1.00,
        "Grade C": 0.85,
        "Unknown": 1.00
    }

    multiplier = quality_adjustments.get(
        quality,
        1.00
    )

    return round(
        market_price * multiplier,
        2
    )


def get_market_price(
    crop_name: str,
    market_name: str
) -> dict:

    normalized_crop = normalize_crop_name(
        crop_name
    )

    market_name = market_name.strip().lower()

    market_prices = {

        "pune": {
            "tomato": 35,
            "potato": 25,
            "onion": 20,
            "okra": 40,
            "eggplant": 30,
            "carrot": 45,
            "broccoli": 120,
            "cauliflower": 35,
            "cabbage": 30,
            "spinach": 25,
            "peas": 60,
            "capsicum": 70,
            "cucumber": 30,
            "radish": 25,
            "beetroot": 40
        },

        "mumbai": {
            "tomato": 40,
            "potato": 30,
            "onion": 25,
            "okra": 45,
            "eggplant": 35,
            "carrot": 50,
            "broccoli": 130,
            "cauliflower": 40,
            "cabbage": 35,
            "spinach": 30,
            "peas": 70,
            "capsicum": 80,
            "cucumber": 35,
            "radish": 30,
            "beetroot": 45
        }
    }

    market_data = market_prices.get(
        market_name,
        {}
    )

    market_price = market_data.get(
        normalized_crop,
        0
    )

    return {
        "crop_name": normalized_crop,
        "market_name": market_name.title(),
        "market_price": market_price,
        "source": "KrishiTrust Market Data",
        "price_date": datetime.now().date().isoformat()
    }
def compare_market_prices(
    crop_name: str
) -> dict:

    normalized_crop = normalize_crop_name(
        crop_name
    )

    markets = ["Pune", "Mumbai"]

    comparison = {}

    for market in markets:

        price_data = get_market_price(
            crop_name=normalized_crop,
            market_name=market
        )

        comparison[market] = price_data.get(
            "market_price",
            0
        )

    pune_price = comparison["Pune"]
    mumbai_price = comparison["Mumbai"]

    if pune_price >= mumbai_price:
        best_market = "Pune"
        price_difference = pune_price - mumbai_price
    else:
        best_market = "Mumbai"
        price_difference = mumbai_price - pune_price

    return {
        "pune_price": pune_price,
        "mumbai_price": mumbai_price,
        "best_market": best_market,
        "price_difference": price_difference
    }