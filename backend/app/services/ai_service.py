import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=API_KEY)


async def analyze_crop_image(image_bytes: bytes, mime_type: str):
    """
    Analyze crop image using Gemini AI.
    """

    prompt = """
You are an agricultural crop analysis assistant.

Analyze the provided crop image.

Return ONLY valid JSON in this exact format:

{
    "crop_name": "Tomato",
    "quality": "Grade A",
    "confidence": 95.0,
    "observations": "Healthy crop with good appearance",
    "market_price": 35.0,
    "suggested_price": 40.0
}

Rules:

1. Identify the crop visible in the image.
2. Give quality as Grade A, Grade B, or Grade C.
3. Give confidence as a number between 0 and 100.
4. Give a short observation.
5. Give an estimated market price per kg.
6. Give a suggested fair price per kg.
7. Do not return markdown.
8. Return JSON only.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=[
            prompt,
            types.Part.from_bytes(
                data=image_bytes,
                mime_type=mime_type
            )
        ]
    )

    text = response.text.strip()

    # Remove markdown if Gemini accidentally adds it
    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    try:
        result = json.loads(text)
    except json.JSONDecodeError:
        return {
            "crop_name": "Unknown",
            "quality": "Unknown",
            "confidence": 0,
            "observations": text,
            "market_price": 0,
            "suggested_price": 0
        }

    return result