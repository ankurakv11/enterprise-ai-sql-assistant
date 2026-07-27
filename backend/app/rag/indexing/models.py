from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class KnowledgeDocument:
    """Represents a document that will be indexed."""

    id: int
    text: str
    payload: dict[str, Any]
