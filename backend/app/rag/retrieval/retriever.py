from app.rag.embeddings.factory import EmbeddingFactory
from app.rag.retrieval.models import RetrievalResult
from app.rag.vectorstore.factory import VectorStoreFactory


class Retriever:
    """Semantic retriever for indexed knowledge."""

    def __init__(self) -> None:
        self.embedding_provider = EmbeddingFactory.create()
        self.vector_store = VectorStoreFactory.create()

    def retrieve(
        self,
        question: str,
        limit: int = 5,
    ) -> list[RetrievalResult]:
        embedding = self.embedding_provider.embed(question)

        return self.vector_store.search(
            vector=embedding,
            limit=limit,
        )
