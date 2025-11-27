from sentence_transformers import SentenceTransformer
from src.config.settings import settings


class EmbeddingService:
    model = SentenceTransformer(settings.SENTENCE_TRANSFORMER_MODEL)

    @staticmethod
    def generate(text: str) -> list[float]:
        vector = EmbeddingService.model.encode([text])[0]
        return vector.tolist()
