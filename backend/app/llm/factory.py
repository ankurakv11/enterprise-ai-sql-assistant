from app.config import settings
from app.llm.gemini_provider import GeminiProvider


class LLMFactory:
    @staticmethod
    def create():
        provider = settings.LLM_PROVIDER.lower()

        if provider == "gemini":
            return GeminiProvider()

        raise ValueError(f"Unsupported provider: {provider}")
