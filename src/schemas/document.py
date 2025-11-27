from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
 



class CreateDocument(BaseModel):
    id: UUID
    name: str
    user_id: UUID


class DocumentResponse(BaseModel):
    id: UUID
    name: str
    user_id: UUID
    summary: str
    created_at: datetime

    class Config:
        from_attributes = True
