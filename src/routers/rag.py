from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from src.schemas.constant import RAGQuery
from src.services.rag import RAGService

router = APIRouter(prefix="/rag", tags=["RAG"])

@router.post("/query")
def rag_query(
    rag_request: RAGQuery,
    service: Annotated[RAGService, Depends(RAGService)]
):
    try:
        return service.query(rag_request)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"RAG query failed: {str(e)}"
        )
