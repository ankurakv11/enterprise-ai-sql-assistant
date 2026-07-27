from app.rag.retrieval.retriever import Retriever


def test_retrieve():
    retriever = Retriever()

    results = retriever.retrieve(
        "customer information",
        limit=3,
    )

    assert len(results) > 0
    assert results[0].score > 0
