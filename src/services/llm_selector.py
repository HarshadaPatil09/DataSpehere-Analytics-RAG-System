from src.schemas.constant import LLMModelSelection
from src.utils.llm.groq_client import GroqLLM
from src.utils.llm.gemini_client import GeminiLLM


class LLMSelector:

    @staticmethod
    def get_llm(config: LLMModelSelection):
        provider = config.provider.lower()

        if provider == "groq":
            return GroqLLM(config)

        if provider == "gemini":
            return GeminiLLM(config)

        raise Exception(f"Unsupported model provider: {config.provider}")
