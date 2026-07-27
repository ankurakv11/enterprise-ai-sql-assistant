from app.rag.vectorstore.base import VectorStore
from app.rag.vectorstore.qdrant_store import QdrantStore


class VectorStoreFactory:
    """Factory for vector stores."""

    @staticmethod
    def create() -> VectorStore:
        return QdrantStore()
