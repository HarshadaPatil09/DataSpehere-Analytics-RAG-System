import httpx
from src.config.settings import settings


class GroqLLM:

    def __init__(self, config):
        self.model = config.model_name
        self.temperature = config.temperature
        self.top_p = config.top_p
        self.max_tokens = config.max_tokens

    def generate(self, prompt: str):
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": self.temperature,
            "top_p": self.top_p,
            "max_tokens": self.max_tokens
        }

        headers = {
            "Authorization": f"Bearer {settings.GROQ_API_KEY}",
            "Content-Type": "application/json",
        }

        try:
            response = httpx.post(
                settings.GROQ_API_URL,
                json=payload,
                headers=headers,
                timeout=settings.GROQ_TIMEOUT_SECONDS
            )
            response.raise_for_status()
        except Exception as e:
            raise Exception(f"Groq API error: {str(e)}")

        data = response.json()
        return data["choices"][0]["message"]["content"]
