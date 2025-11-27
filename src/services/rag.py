from typing import Annotated
from fastapi import Depends
from uuid import uuid4
from src.services.llm_selector import LLMSelector
from src.utils.prompts.rag import rag_prompt
from src.services.embedding import EmbeddingService
from src.services.llm_selector import LLMSelector
from src.repository.embedding import EmbeddingRepository
from src.schemas.constant import RAGQuery , LLMModelSelection
from src.repository.chat_history import ChatHistoryRepository


class RAGService:
    def __init__(
        self,
        emb_repo: Annotated[EmbeddingRepository, Depends(EmbeddingRepository)],
        history_repo: Annotated[ChatHistoryRepository, Depends(ChatHistoryRepository)]
    ):
        self.emb_repo = emb_repo
        self.history_repo = history_repo

    def query(self, rag_request):
        session_id = rag_request.session_id
        query = rag_request.query

        self.history_repo.add_message({
            "id": uuid4(),
            "session_id": session_id,
            "role": "user",
            "message": query
        })

        chunks = self.emb_repo.search_similar(query, rag_request.top_k)
        context = "\n".join([c.text for c in chunks])

        prompt = rag_prompt.format(context=context, query=query)

        llm = LLMSelector.get_llm(rag_request.llm)
        final_answer = llm.generate(prompt)
        self.history_repo.add_message({
            "id": uuid4(),
            "session_id": session_id,
            "role": "assistant",
            "message": final_answer
        })

        return {"answer": final_answer}
