from app.config import settings
from app.llm.base import LLMProvider
from app.llm.ollama_provider import OllamaProvider


class LLMFactory:
    """Factory for creating LLM providers."""

    @staticmethod
    def create() -> LLMProvider:
        provider = settings.LLM_PROVIDER.lower()

        if provider == "ollama":
            return OllamaProvider()

        raise ValueError(f"Unsupported provider: {provider}")
