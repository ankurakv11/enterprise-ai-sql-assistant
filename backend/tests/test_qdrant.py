from app.rag.vectorstore.factory import VectorStoreFactory


def test_qdrant_connection():
    store = VectorStoreFactory.create()

    store.create_collection()

    assert store.collection_exists()
