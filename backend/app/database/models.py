import uuid

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.db import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    email = Column(String, unique=True, nullable=False)

    password = Column(String, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    crops = relationship(
        "CropAnalysis",
        back_populates="user"
    )

class CropAnalysis(Base):
    __tablename__ = "crop_analysis"

    id = Column(Integer, primary_key=True, index=True)
    verification_id = Column(
    String,
    unique=True,
    nullable=False,
    index=True,
    default=lambda: str(uuid.uuid4())
)

    crop_name = Column(String, nullable=False)
    quality = Column(String)
    confidence = Column(Float)
    market_price = Column(Float)
    suggested_price = Column(Float)

    image_path = Column(String, nullable=True)
    qr_path = Column(String, nullable=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    user = relationship("User", back_populates="crops")
    market_name = Column(String, nullable=True)
    price_source = Column(String, nullable=True)
    price_date = Column(String, nullable=True)