from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from src.database.connection import get_db
from src.models.chat_history import ChatHistory


class ChatHistoryRepository:
    def __init__(self, db: Annotated[Session, Depends(get_db)]):
        self.db = db

    def add_message(self, message_dict: dict):
        try:
            msg = ChatHistory(**message_dict)
            self.db.add(msg)
            self.db.commit()
            self.db.refresh(msg)
            return msg
        except Exception as e:
            self.db.rollback()
            raise e

    def get_by_session(self, session_id):
        return (
            self.db.query(ChatHistory)
            .filter(ChatHistory.session_id == session_id)
            .order_by(ChatHistory.created_at.asc())
            .all()
        )
