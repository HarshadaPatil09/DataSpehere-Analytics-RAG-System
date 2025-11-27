from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class CreateSession(BaseModel):
    name: str  

class SessionResponse(BaseModel):
    id: UUID
    name: str
    user_id: UUID
    created_at: datetime

    model_config = {"from_attributes": True}
