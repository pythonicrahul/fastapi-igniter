from fastapi import APIRouter, HTTPException, Depends
from config import settings
import pymongo
from fastapi.security import HTTPBearer
from interfaces.user import User, UserResponse, Login
from models.user import UserModel
from utils.auth import create_access_token, hash_password, verify_password
from middleware.auth_middleware import verify_token

client = pymongo.MongoClient(settings.MONGO_URI)
db = client[settings.DATABASE_NAME]
user_collection = db["user"]

security = HTTPBearer()
user_router = APIRouter()


@user_router.post("/register", response_model=UserResponse)
async def create_user(payload: User):

    existing_user = await UserModel.find_one({"email": payload.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    hashed_pwd = hash_password(payload.password)


    user = UserModel(**{**payload.model_dump(), "password": hashed_pwd})
    
    await user.insert()

    return UserResponse(
        message="User created successfully",
        staus=True,
        data={
            "id": str(user.id),
            "access_token": create_access_token(data={ "sub": str(user.id) })
        }
    )


@user_router.post("/login", response_model=UserResponse)
async def login(payload: Login):
    user = await UserModel.find_one({"email": payload.email})
    
    if not user or verify_password(payload.password, user.password) is False:
        raise HTTPException(status_code=400, detail="Invalid username or password")

    return UserResponse(
        status=True,
        message="Login successful",
        data={
            "access_token": create_access_token(data={ "sub": str(user.id) })
        }
    )


@user_router.get("/check-auth")
async def check_auth(user_data: dict = Depends(verify_token)):
    return {
        "message": "You are authorized",
        "user_data": user_data
    }
