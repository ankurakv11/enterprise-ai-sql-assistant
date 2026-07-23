import json
from pathlib import Path


class KnowledgeEnricher:
    def __init__(self):
        self.schema_file = Path("schema/database_schema.json")
        self.output_file = Path("schema/knowledge.json")

    def infer_purpose(self, table_name: str) -> str:
        """Generate a basic purpose statement."""
        return f"Stores information related to {table_name.replace('_', ' ')}."

    def enrich(self):
        with open(self.schema_file, "r") as f:
            schema = json.load(f)

        knowledge = []

        for table_name, table_info in schema.items():
            relationships = []

            for fk in table_info.get("foreign_keys", []):
                if "referred_table" in fk:
                    relationships.append(fk["referred_table"])

            knowledge.append(
                {
                    "table": table_name,
                    "purpose": self.infer_purpose(table_name),
                    "columns": [
                        col["name"] for col in table_info.get("columns", [])
                    ],
                    "primary_key": table_info.get("primary_key", {}),
                    "relationships": relationships,
                    "sample_questions": [],
                    "aliases": [],
                }
            )

        with open(self.output_file, "w") as f:
            json.dump(knowledge, f, indent=2)

        print(f"Generated {len(knowledge)} knowledge documents")


if __name__ == "__main__":
    KnowledgeEnricher().enrich()