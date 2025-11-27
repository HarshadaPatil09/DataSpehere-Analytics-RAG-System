import google.generativeai as genai
from src.config.settings import settings


class GeminiLLM:

    def __init__(self, config):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model_name = config.model_name
        self.temperature = config.temperature
        self.top_p = config.top_p
        self.max_tokens = config.max_tokens
        self.model = genai.GenerativeModel(self.model_name)

    def generate(self, prompt: str):
        response = self.model.generate_content(
            prompt,
            generation_config={
                "temperature": self.temperature,
                "top_p": self.top_p,
                "max_output_tokens": self.max_tokens,
            }
        )
        return response.text
