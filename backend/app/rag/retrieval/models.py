from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class RetrievalResult:
    """Represents one semantic search result."""

    id: int
    score: float
    payload: dict[str, Any]
