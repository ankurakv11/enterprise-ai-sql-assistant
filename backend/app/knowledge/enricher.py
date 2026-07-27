import json
from pathlib import Path


class KnowledgeEnricher:
    """Enrich database schema with semantic metadata for RAG indexing."""

    def __init__(self) -> None:
        # backend/
        base_dir = Path(__file__).resolve().parents[2]

        self.schema_file = base_dir / "artifacts" / "database_schema.json"
        self.output_file = base_dir / "artifacts" / "knowledge.json"

    def infer_purpose(self, table_name: str) -> str:
        """Generate a human-readable purpose for a table."""
        return f"Stores information related to {table_name.replace('_', ' ')}."

    def infer_aliases(self, table_name: str) -> list[str]:
        """Generate common aliases for a table."""

        aliases = {
            table_name,
            table_name.replace("_", " "),
        }

        # Add singular version
        if table_name.endswith("s"):
            aliases.add(table_name[:-1])

        # Add individual words
        aliases.update(table_name.replace("_", " ").split())

        return sorted(aliases)

    def infer_sample_questions(
        self,
        table_name: str,
        columns: list[str],
    ) -> list[str]:
        """Generate representative natural language questions."""

        entity = table_name.replace("_", " ")
        singular = entity[:-1] if entity.endswith("s") else entity

        questions = {
            f"Show all {entity}",
            f"Count all {entity}",
            f"Show recently added {entity}",
            f"Show details for a {singular}",
        }

        searchable_keywords = {
            "name",
            "email",
            "phone",
            "city",
            "country",
            "status",
            "date",
            "type",
            "id",
        }

        for column in columns:
            column_lower = column.lower()

            for keyword in searchable_keywords:
                if keyword in column_lower:
                    questions.add(f"Find {entity} by {column.replace('_', ' ')}")

        return sorted(questions)

    def enrich(self) -> None:
        """Generate enriched knowledge documents from the schema."""

        print(f"Reading schema from: {self.schema_file}")
        print(f"Writing knowledge to: {self.output_file}")

        with self.schema_file.open(
            "r",
            encoding="utf-8",
        ) as f:
            schema = json.load(f)

        knowledge = []

        for table_name, table_info in schema.items():
            columns = [column["name"] for column in table_info.get("columns", [])]

            relationships = [
                fk["referred_table"]
                for fk in table_info.get("foreign_keys", [])
                if "referred_table" in fk
            ]

            knowledge.append(
                {
                    "table": table_name,
                    "purpose": self.infer_purpose(table_name),
                    "columns": columns,
                    "primary_key": table_info.get("primary_key", {}),
                    "relationships": relationships,
                    "aliases": self.infer_aliases(table_name),
                    "sample_questions": self.infer_sample_questions(
                        table_name,
                        columns,
                    ),
                }
            )

        with self.output_file.open(
            "w",
            encoding="utf-8",
        ) as f:
            json.dump(
                knowledge,
                f,
                indent=2,
            )

        print(f"\nGenerated {len(knowledge)} knowledge documents")


if __name__ == "__main__":
    KnowledgeEnricher().enrich()
