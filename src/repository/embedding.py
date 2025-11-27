from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from src.database.connection import get_db
from src.models.embeddings import Embedding
from src.services.embedding import EmbeddingService


class EmbeddingRepository:

    def __init__(self, db: Annotated[Session, Depends(get_db)]):
        self.db = db

    def create(self, data: dict):
        try:
            emb = Embedding(**data)
            self.db.add(emb)
            self.db.commit()
            self.db.refresh(emb)
            return emb
        except Exception as e:
            self.db.rollback()
            raise e

    def get_by_doc(self, document_id):
        return (
            self.db.query(Embedding)
            .filter(Embedding.document_id == document_id)
            .all()
        )

    def search_similar(self, query_text: str, top_k: int, threshold: float, user_id: str = None):

        query_vector = EmbeddingService.generate(query_text)
        max_distance = 1 - threshold

        q = self.db.query(Embedding)

        if user_id:
            q = q.filter(Embedding.user_id == user_id)

        results = (
            q.filter(Embedding.embedding.cosine_distance(query_vector) <= max_distance)
            .order_by(Embedding.embedding.cosine_distance(query_vector))
            .limit(top_k)
            .all()
        )

        return results
