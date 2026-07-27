from pathlib import Path

from app.rag.embeddings.factory import EmbeddingFactory
from app.rag.indexing.loader import KnowledgeLoader
from app.rag.vectorstore.factory import VectorStoreFactory


class KnowledgeIndexer:
    """Indexes knowledge documents into the vector database."""

    def __init__(self, knowledge_path: Path):
        self.loader = KnowledgeLoader(knowledge_path)
        self.embedding_provider = EmbeddingFactory.create()
        self.vector_store = VectorStoreFactory.create()

    def index(self) -> None:
        documents = self.loader.load()

        self.vector_store.create_collection()

        texts = [document.text for document in documents]
        vectors = self.embedding_provider.embed_batch(texts)

        ids = [document.id for document in documents]
        payloads = [document.payload for document in documents]

        self.vector_store.upsert(
            ids=ids,
            vectors=vectors,
            payloads=payloads,
        )

        print(f"Indexed {len(documents)} documents.")


if __name__ == "__main__":
    indexer = KnowledgeIndexer(Path("artifacts/knowledge.json"))

    indexer.index()
