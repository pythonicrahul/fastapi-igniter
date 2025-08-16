from pydantic import BaseModel, EmailStr, Field
from .common import BaseResponse

class User(BaseModel):
    name: str = Field(..., example="Rahul Jain")
    email: EmailStr 
    password: str = Field(..., min_length=6, example="password123")
    mobile_number: str
    city: str

class UserResponse(BaseResponse):
    data: dict = Field(default_factory=dict)


class Login(BaseModel):
    email: str  
    password: str

