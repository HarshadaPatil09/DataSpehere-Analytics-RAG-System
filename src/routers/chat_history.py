from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated, List
from src.schemas.chat_history import CreateChatHistory, ChatHistoryResponse
from src.services.chat_history import ChatHistoryService

router = APIRouter(prefix="/chat", tags=["Chat History"])


@router.get("/{session_id}", response_model=List[ChatHistoryResponse])
def get_chat_history(
    session_id: str,
    service: Annotated[ChatHistoryService, Depends(ChatHistoryService)]
):
    try:
        return service.get_messages(session_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, f"Failed to fetch chat history: {str(e)}")
