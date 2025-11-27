from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from src.database.connection import get_db
from src.models.documents import Document


class DocumentRepository:
    def __init__(self, db: Annotated[Session, Depends(get_db)]):
        self.db = db

    def create(self, data: dict):
        try:
            doc = Document(**data)
            self.db.add(doc)
            self.db.commit()
            self.db.refresh(doc)
            return doc
        except Exception as e:
            self.db.rollback()
            raise e

    def list_by_user(self, user_id):
        return self.db.query(Document).filter(Document.user_id == user_id).all()

    def get_by_id(self, document_id):
        return self.db.query(Document).filter(Document.id == document_id).first()
