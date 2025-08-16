from beanie import Document, before_event, Insert, Replace
from typing import Optional
from pydantic import Field
import datetime
from enum import Enum

class UserRole(str, Enum):
    user = "user"
    admin = "admin"
    moderator = "moderator"

class UserModel(Document):
    name: Optional[str] = Field(..., example="Rahul Jain")
    email: Optional[str] = Field(default=None)
    mobile_number: Optional[str] = Field(default=None)
    password: str
    city: Optional[str] = Field(default=None)
    role: UserRole = Field(default=UserRole.user) 
    date_created: str = Field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat())
    date_modified: str = Field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat())

    @before_event(Insert)
    async def on_insert(self):
        self.date_modified = datetime.datetime.now(datetime.timezone.utc).isoformat()

    @before_event(Replace)
    async def on_replace(self):
        self.date_modified = datetime.datetime.now(datetime.timezone.utc).isoformat()


    class Settings:
        collection = "users"
        use_state_management = True
        validate_on_save = True
        validate_on_insert = True
        validate_on_update = True
        validate_on_delete = True
