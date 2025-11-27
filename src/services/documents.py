from typing import Annotated
from fastapi import Depends
from uuid import uuid4
from src.repository.document import DocumentRepository
from src.repository.embedding import EmbeddingRepository
from src.schemas.document import CreateDocument, DocumentResponse
from src.services.chunking import ChunkingService
from src.services.embedding import EmbeddingService


class DocumentService:
    def __init__(
        self,
        doc_repo: Annotated[DocumentRepository, Depends(DocumentRepository)],
        emb_repo: Annotated[EmbeddingRepository, Depends(EmbeddingRepository)],
    ):
        self.doc_repo = doc_repo
        self.emb_repo = emb_repo

    @staticmethod
    def generate_summary(file_name: str) -> str:
        base = file_name.rsplit(".", 1)[0]
        cleaned = base.replace("_", " ").replace("-", " ").strip()
        return cleaned.title()

    def process_document(self, data: CreateDocument, raw_text: str, file_name: str) -> DocumentResponse:
        summary = self.generate_summary(file_name)

        payload = data.model_dump()
        payload["summary"] = summary
        doc = self.doc_repo.create(payload)

        chunks = ChunkingService.sentencewise_chunks(raw_text)

        for chunk in chunks:
            vector = EmbeddingService.generate(chunk["text"])
            self.emb_repo.create({
                "id": uuid4(),
                "text": chunk["text"],
                "embedding": vector,
                "user_id": doc.user_id,
                "document_id": doc.id
            })

        return DocumentResponse.from_orm(doc)
