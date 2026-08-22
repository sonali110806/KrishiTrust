from app.database.db import Base, engine
from app.database.models import User, CropAnalysis

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")