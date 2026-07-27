import json
from pathlib import Path

from app.rag.indexing.models import KnowledgeDocument


class KnowledgeLoader:
    """Loads and prepares knowledge documents for indexing."""

    def __init__(self, path: Path):
        self.path = path

    def load(self) -> list[KnowledgeDocument]:
        with self.path.open("r", encoding="utf-8") as f:
            data = json.load(f)

        documents: list[KnowledgeDocument] = []

        for idx, item in enumerate(data, start=1):
            text = self._build_document(item)

            payload = {
                "table": item["table"],
                "purpose": item.get("purpose", ""),
                "columns": item.get("columns", []),
                "relationships": item.get("relationships", []),
                "aliases": item.get("aliases", []),
                "text": text,  # Store the generated document text
                "type": "table",
                "source": "knowledge",
            }

            documents.append(
                KnowledgeDocument(
                    id=idx,
                    text=text,
                    payload=payload,
                )
            )

        return documents

    @staticmethod
    def _build_document(item: dict) -> str:
        """Convert structured metadata into natural language."""

        sections = [
            f"Table: {item['table']}",
            f"Purpose: {item.get('purpose', 'No description available.')}",
        ]

        columns = item.get("columns", [])
        if columns:
            sections.append("Columns: " + ", ".join(columns))

        relationships = item.get("relationships", [])
        if relationships:
            sections.append("Relationships: " + ", ".join(relationships))

        aliases = item.get("aliases", [])
        if aliases:
            sections.append("Aliases: " + ", ".join(aliases))

        questions = item.get("sample_questions", [])
        if questions:
            sections.append("Sample Questions: " + " | ".join(questions))

        return "\n\n".join(sections)
