import asyncio
from app.services.ai_service import analyze_crop_image


async def main():

    image_path = "app/uploads/rice.jpg"

    with open(image_path, "rb") as f:
        image_bytes = f.read()

    result = await analyze_crop_image(
        image_bytes,
        "image/jpeg"
    )

    print("\n========== AI RESULT ==========")
    print(result)
    print("================================")


if __name__ == "__main__":
    asyncio.run(main())