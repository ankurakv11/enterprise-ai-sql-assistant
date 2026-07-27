from pathlib import Path


class KnowledgeEnricher:
    """Enrich database schema with semantic metadata for RAG indexing."""

    def __init__(self) -> None:
        base_dir = Path(__file__).resolve().parents[2]

        self.schema_file = base_dir / "artifacts" / "database_schema.json"

        self.output_file = base_dir / "artifacts" / "knowledge.json"
