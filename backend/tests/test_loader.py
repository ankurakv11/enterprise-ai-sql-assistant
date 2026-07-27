from pathlib import Path

from app.rag.indexing.loader import KnowledgeLoader


def test_loader():
    loader = KnowledgeLoader(Path("artifacts/knowledge.json"))

    docs = loader.load()

    assert len(docs) > 0

    assert docs[0].text.startswith("Table:")

    assert docs[0].payload["table"]

    assert docs[0].payload["type"] == "table"
