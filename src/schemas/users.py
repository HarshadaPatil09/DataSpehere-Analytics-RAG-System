from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime
from typing import Optional


from pydantic import BaseModel, EmailStr

class CreateUser(BaseModel):
    name: str
    email: EmailStr
    password: str



class UserResponse(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    created_at: Optional[datetime]

    class Config:
        from_attributes = True
