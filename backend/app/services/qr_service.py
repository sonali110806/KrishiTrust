import os
from pathlib import Path

import qrcode
from dotenv import load_dotenv

load_dotenv()

# Store QR images inside backend/app/uploads/qr
QR_FOLDER = Path(__file__).resolve().parents[1] / "uploads" / "qr"
QR_FOLDER.mkdir(parents=True, exist_ok=True)

FRONTEND_URL = os.getenv(
    "KRISHITRUST_FRONTEND_URL",
    "http://localhost:5173"
).strip().rstrip("/")


def generate_analysis_qr(verification_id: str) -> str:
    if not verification_id:
        raise ValueError("Verification ID is required.")

    # Public React verification page
    qr_data = f"{FRONTEND_URL}/verify/{verification_id}"

    qr_image = qrcode.make(qr_data)

    qr_filename = f"verification_{verification_id}.png"
    qr_path = QR_FOLDER / qr_filename

    qr_image.save(qr_path)

    return str(qr_path)