from abc import ABC, abstractmethod
from typing import Any


class VectorStore(ABC):
    """Abstract interface for vector databases."""

    @abstractmethod
    def collection_exists(self) -> bool:
        """Return True if the collection exists."""
        raise NotImplementedError

    @abstractmethod
    def create_collection(self) -> None:
        """Create the collection."""
        raise NotImplementedError

    @abstractmethod
    def delete_collection(self) -> None:
        """Delete the collection."""
        raise NotImplementedError

    @abstractmethod
    def upsert(
        self,
        ids: list[int],
        vectors: list[list[float]],
        payloads: list[dict[str, Any]],
    ) -> None:
        """Insert or update vectors."""
        raise NotImplementedError

    @abstractmethod
    def search(
        self,
        vector: list[float],
        limit: int = 5,
    ) -> list[dict[str, Any]]:
        """Search similar vectors."""
        raise NotImplementedError
