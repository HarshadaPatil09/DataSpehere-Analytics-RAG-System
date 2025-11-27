from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from src.database.connection import get_db
from src.models.session import Session as SessionModel


class SessionRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create(self, data: dict):
        try:
            session = SessionModel(**data)
            self.db.add(session)
            self.db.commit()
            self.db.refresh(session)
            return session
        except Exception as e:
            self.db.rollback()
            raise e
