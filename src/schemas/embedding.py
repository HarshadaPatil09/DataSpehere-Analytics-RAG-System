from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional



class CreateEmbedding(BaseModel):
    id: UUID
    text: Optional[str]
    embedding: list[float]   
    user_id: UUID
    document_id: UUID


class EmbeddingResponse(BaseModel):
    id: UUID
    text: Optional[str]
    embedding: list[float]
    user_id: UUID
    document_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True