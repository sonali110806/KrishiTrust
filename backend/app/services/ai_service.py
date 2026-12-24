import os
import json
import re
import asyncio

from dotenv import load_dotenv
from fastapi import HTTPException
from google import genai
from google.genai import types


# --------------------------------------------------
# Load environment variables
# --------------------------------------------------

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is missing. Add it to your .env file."
    )


# --------------------------------------------------
# Gemini client
# --------------------------------------------------

client = genai.Client(
    api_key=GEMINI_API_KEY,
    http_options=types.HttpOptions(
        timeout=120000
    )
)

MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.6-flash"
)


# --------------------------------------------------
# Analyze crop image
# --------------------------------------------------

async def analyze_crop_image(
    image_bytes: bytes,
    mime_type: str = "image/jpeg"
) -> dict:

    if not image_bytes:
        raise HTTPException(
            status_code=400,
            detail="Image data is empty."
        )

    # --------------------------------------------------
    # Gemini prompt
    # --------------------------------------------------

    prompt = """
You are an agricultural crop-quality analysis assistant.

Analyze the uploaded image and return ONLY a valid JSON object.

The JSON object must contain exactly these fields:

{
  "is_crop": true,
  "crop_name": "Name of the crop",
  "quality": "Grade A, Grade B, Grade C, or Unknown",
  "confidence": 0,
  "market_price": 0,
  "suggested_price": 0
}

Rules:

1. is_crop:

   - Return true ONLY if the image clearly contains
     agricultural produce such as a crop, vegetable,
     fruit, grain, or other farm produce.

   - Return false for people, animals, vehicles,
     buildings, documents, screenshots, scenery,
     household objects, electronic devices, or other
     unrelated images.

   - Return false if the image is too unclear to determine
     whether it contains agricultural produce.

2. crop_name:

   - If is_crop is true, identify the crop visible in the image.

   - If the crop cannot be identified confidently,
     return "Unknown".

   - If is_crop is false, return "Unknown".

3. quality:

   - Estimate visible quality using freshness, color,
     size, damage, spots, disease symptoms,
     and overall appearance.

   - Use ONLY:
     "Grade A", "Grade B", "Grade C", or "Unknown".

4. confidence:

   - Return a number between 0 and 100.

   - This represents confidence in identifying the crop.

5. market_price:

   - Return an estimated market price per kilogram
     in Indian Rupees.

   - Return only a number.

6. suggested_price:

   - Return a fair suggested selling price per kilogram
     in Indian Rupees.

   - Return only a number.

7. Do not include Markdown.

8. Do not include ```json.

9. Do not include explanations outside the JSON object.
"""

    # --------------------------------------------------
    # Call Gemini with retry logic
    # --------------------------------------------------

    max_attempts = 3
    response = None

    for attempt in range(max_attempts):

        try:

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=[
                    types.Part.from_bytes(
                        data=image_bytes,
                        mime_type=mime_type
                    ),
                    prompt
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.2
                )
            )

            break

        except Exception as error:

            error_message = str(error).upper()

            print(
                f"Gemini attempt "
                f"{attempt + 1}/{max_attempts} failed:"
            )

            print(repr(error))

            is_temporary_error = (
                "503" in error_message
                or "UNAVAILABLE" in error_message
                or "429" in error_message
                or "RESOURCE_EXHAUSTED" in error_message
            )

            if (
                is_temporary_error
                and attempt < max_attempts - 1
            ):
                await asyncio.sleep(
                    3 * (attempt + 1)
                )
                continue

            raise HTTPException(
                status_code=503,
                detail=(
                    "Gemini is temporarily unavailable. "
                    "Please try again after a short time."
                )
            )

    # --------------------------------------------------
    # Read Gemini response
    # --------------------------------------------------

    if response is None or not response.text:

        raise HTTPException(
            status_code=502,
            detail="Gemini returned an empty response."
        )

    raw_response = response.text.strip()

    # --------------------------------------------------
    # Remove Markdown code fences if present
    # --------------------------------------------------

    raw_response = re.sub(
        r"^```json\s*",
        "",
        raw_response,
        flags=re.IGNORECASE
    )

    raw_response = re.sub(
        r"^```\s*",
        "",
        raw_response
    )

    raw_response = re.sub(
        r"\s*```$",
        "",
        raw_response
    )

    raw_response = raw_response.strip()

    # --------------------------------------------------
    # Parse JSON
    # --------------------------------------------------

    try:

        result = json.loads(raw_response)

    except json.JSONDecodeError:

        print("Invalid JSON returned by Gemini:")
        print(raw_response)

        raise HTTPException(
            status_code=502,
            detail="Gemini returned an invalid response format."
        )

    # --------------------------------------------------
    # Validate and normalize values
    # --------------------------------------------------

    try:

        is_crop = bool(
            result.get("is_crop", False)
        )

        crop_name = str(
            result.get(
                "crop_name",
                "Unknown"
            )
        ).strip()

        quality = str(
            result.get(
                "quality",
                "Unknown"
            )
        ).strip()

        confidence = float(
            result.get(
                "confidence",
                0
            )
        )

        market_price = float(
            result.get(
                "market_price",
                0
            )
        )

        suggested_price = float(
            result.get(
                "suggested_price",
                0
            )
        )

    except (TypeError, ValueError) as error:

        print(
            "Invalid values returned by Gemini:",
            repr(error)
        )

        raise HTTPException(
            status_code=502,
            detail=(
                "Gemini returned invalid crop "
                "analysis values."
            )
        )

    # --------------------------------------------------
    # Normalize allowed values
    # --------------------------------------------------

    allowed_qualities = {
        "Grade A",
        "Grade B",
        "Grade C",
        "Unknown"
    }

    if quality not in allowed_qualities:
        quality = "Unknown"

    if not crop_name:
        crop_name = "Unknown"

    # --------------------------------------------------
    # Reject non-crop images
    # --------------------------------------------------

    if not is_crop:

        raise HTTPException(
            status_code=400,
            detail=(
                "The uploaded image does not appear "
                "to contain a valid crop or agricultural "
                "produce. Please upload a clear crop image."
            )
        )

    # --------------------------------------------------
    # Keep values within valid ranges
    # --------------------------------------------------

    confidence = max(
        0,
        min(100, confidence)
    )

    market_price = max(
        0,
        market_price
    )

    suggested_price = max(
        0,
        suggested_price
    )

    # --------------------------------------------------
    # Final response
    # --------------------------------------------------

    final_result = {
        "is_crop": is_crop,
        "crop_name": crop_name,
        "quality": quality,
        "confidence": confidence,
        "market_price": market_price,
        "suggested_price": suggested_price
    }

    print("AI RESULT:")
    print(
        json.dumps(
            final_result,
            indent=2
        )
    )

    return final_result