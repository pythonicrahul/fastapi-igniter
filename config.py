import os
from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from models.user import UserModel 

class Settings:
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "fastapi_db")
    HOST: str = os.getenv("HOST", "127.0.0.1")
    PORT: int = int(os.getenv("PORT", 8000))
    AWS_ACCESS_KEY: str = os.getenv("AWS_ACCESS_KEY","")
    AWS_SECRET_KEY: str = os.getenv("AWS_SECRET_KEY","")
    AWS_REGION: str = os.getenv("AWS_REGION","ap-south-1")
    AWS_S3_BUCKET: str = os.getenv("AWS_S3_BUCKET","")
    SECRET_KEY = os.getenv("SECRET_KEY", "very_secretkey")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 60


settings = Settings()

async def init_db():
    client = AsyncIOMotorClient(settings.MONGO_URI)
    db = client[settings.DATABASE_NAME]
    await init_beanie(database=db, document_models=[UserModel])

print("Loaded MONGO_URI:", os.getenv("MONGO_URI", "mongodb://localhost:27017"))

