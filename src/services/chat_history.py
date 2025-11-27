from typing import Annotated, List
from fastapi import Depends
from src.repository.chat_history import ChatHistoryRepository
from src.schemas.chat_history import CreateChatHistory, ChatHistoryResponse


class ChatHistoryService:
    def __init__(self, repo: Annotated[ChatHistoryRepository, Depends(ChatHistoryRepository)]):
        self.repo = repo

    def add_message(self, data: CreateChatHistory) -> ChatHistoryResponse:
        msg = self.repo.add_message(data.dict())
        return ChatHistoryResponse(
            id=msg.id,
            session_id=msg.session_id,
            role=msg.role,
            message=msg.message,
            created_at=msg.created_at
        )

    def get_messages(self, session_id) -> List[ChatHistoryResponse]:
        history = self.repo.get_by_session(session_id)
        return [
            ChatHistoryResponse(
                id=h.id,
                session_id=h.session_id,
                role=h.role,
                message=h.message,
                created_at=h.created_at
            )
            for h in history
        ]
