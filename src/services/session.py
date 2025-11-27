from typing import Annotated
from fastapi import Depends
from src.repository.session import SessionRepository
from src.schemas.session import CreateSession, SessionResponse


class SessionService:
    def __init__(self, repo: Annotated[SessionRepository, Depends(SessionRepository)]):
        self.repo = repo

    def create_session(self, data: dict):
        session = self.repo.create(data)
        return SessionResponse(
            id=session.id,
            name=session.name,
            user_id=session.user_id,
            created_at=session.created_at
        )
