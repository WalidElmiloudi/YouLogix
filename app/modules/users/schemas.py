from datetime import datetime

from pydantic import BaseModel , ConfigDict , EmailStr , Field

class UserBase(BaseModel):
    email: EmailStr
    role: str = Field(min_length=3,max_length=30)

class UserCreate(UserBase):
    password: str = Field(min_length = 8 , max_length = 128)

class UserUpdate(BaseModel):
    email: EmailStr | None = None

    # role and is_active have their own endpoints, so they are rejected here.
    model_config = ConfigDict(extra = "forbid")

class UserResponse(UserBase):
    id : int
    is_active : bool
    created_at : datetime

    model_config = ConfigDict(from_attributes = True)