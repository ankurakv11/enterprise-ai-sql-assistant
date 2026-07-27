from typing import Any

from qdrant_client import QdrantClient
from qdrant_client.http.models import (
    Distance,
    PointStruct,
    VectorParams,
)

from app.config import settings
from app.rag.retrieval.models import RetrievalResult
from app.rag.vectorstore.base import VectorStore


class QdrantStore(VectorStore):
    """Qdrant implementation of the VectorStore interface."""

    def __init__(self) -> None:
        self.client = QdrantClient(
            host=settings.QDRANT_HOST,
            port=settings.QDRANT_PORT,
        )
        self.collection_name = settings.QDRANT_COLLECTION

    def collection_exists(self) -> bool:
        collections = self.client.get_collections()
        return any(
            collection.name == self.collection_name for collection in collections.collections
        )

    def create_collection(self) -> None:
        if self.collection_exists():
            return

        self.client.create_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(
                size=settings.EMBEDDING_DIMENSION,
                distance=Distance.COSINE,
            ),
        )

    def delete_collection(self) -> None:
        if self.collection_exists():
            self.client.delete_collection(self.collection_name)

    def upsert(
        self,
        ids: list[int],
        vectors: list[list[float]],
        payloads: list[dict[str, Any]],
    ) -> None:
        points = [
            PointStruct(
                id=idx,
                vector=vector,
                payload=payload,
            )
            for idx, vector, payload in zip(ids, vectors, payloads, strict=True)
        ]

        self.client.upsert(
            collection_name=self.collection_name,
            points=points,
        )

    def search(
        self,
        vector: list[float],
        limit: int = 5,
    ) -> list[RetrievalResult]:
        results = self.client.query_points(
            collection_name=self.collection_name,
            query=vector,
            limit=limit,
        )

        return [
            RetrievalResult(
                id=point.id,
                score=point.score,
                payload=point.payload,
            )
            for point in results.points
        ]
