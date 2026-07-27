from ollama import Client

from app.config import settings
from app.llm.base import LLMProvider


class OllamaProvider(LLMProvider):
    """Ollama LLM provider."""

    def __init__(self) -> None:
        self.client = Client(host=settings.OLLAMA_HOST)

    def generate(self, prompt: str) -> str:
        response = self.client.generate(
            model=settings.OLLAMA_MODEL,
            prompt=prompt,
        )
        return response["response"]
