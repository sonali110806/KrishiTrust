import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://localhost/krishitrust"
)

engine = create_engine(DATABASE_URL)

print("DATABASE URL:", DATABASE_URL)

with engine.connect() as conn:
    print("DATABASE CONNECTION SUCCESSFUL")


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()