from pydantic import BaseModel, Field


class BaseResponse(BaseModel):
    status: bool = True
    message: str = "Success"
    data: dict = Field(default_factory=dict)