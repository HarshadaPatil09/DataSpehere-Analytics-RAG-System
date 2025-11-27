from pydantic import BaseModel
from uuid import UUID
from typing import Optional

class LLMModelSelection(BaseModel):
    provider: str           
    model_name: str
    temperature: float = 0.0
    top_p: float = 1.0
    max_tokens: int = 1024

class RAGQuery(BaseModel):
    query: str
    session_id: UUID
    top_k: int = 5
    similarity_threshold: float = 0.70
    rerank: bool = True
    llm: Optional[LLMModelSelection] = None
