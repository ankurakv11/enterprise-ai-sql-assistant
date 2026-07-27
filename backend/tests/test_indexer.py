from pathlib import Path

from app.rag.indexing.indexer import KnowledgeIndexer
from app.rag.vectorstore.factory import VectorStoreFactory


def test_indexer():
    store = VectorStoreFactory.create()

    store.delete_collection()

    indexer = KnowledgeIndexer(Path("artifacts/knowledge.json"))

    indexer.index()

    assert store.collection_exists()

    results = store.search(
        vector=[0.0] * 384,
        limit=1,
    )

    assert isinstance(results, list)
