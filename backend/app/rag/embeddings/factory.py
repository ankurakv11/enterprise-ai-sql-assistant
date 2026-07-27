from app.rag.embeddings.base import EmbeddingProvider
from app.rag.embeddings.sentence_transformer import (
    SentenceTransformerProvider,
)


class EmbeddingFactory:
    """Factory for creating embedding providers."""

    @staticmethod
    def create(provider: str = "sentence-transformer") -> EmbeddingProvider:
        if provider == "sentence-transformer":
            return SentenceTransformerProvider()

        raise ValueError(f"Unsupported embedding provider: {provider}")
