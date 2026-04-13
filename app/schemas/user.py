 
from pydantic import BaseModel, EmailStr

# Base
class UserBase(BaseModel):
    name: str
    email: EmailStr

# Create
class UserCreate(UserBase):
    password: str

# Response
class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True