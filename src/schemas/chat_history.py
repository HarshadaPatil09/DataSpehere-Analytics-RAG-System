from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional



class CreateChatHistory(BaseModel):
    id: UUID
    session_id: UUID
    role: str        
    message: Optional[str]


class ChatHistoryResponse(BaseModel):
    id: UUID
    session_id: UUID
    role: str
    message: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
