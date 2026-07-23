import json
from pathlib import Path


class DocumentGenerator:

    def __init__(self):
        self.input_file = Path("schema/knowledge.json")
        self.output_file = Path("schema/documents.json")

    def generate(self):

        with open(self.input_file) as f:
            knowledge = json.load(f)

        docs = []

        for table in knowledge:

            text = f"""
Table Name: {table['table']}

Purpose:
{table['purpose']}

Columns:
{", ".join(table['columns'])}

Relationships:
{", ".join(table['relationships']) if table['relationships'] else "None"}

Typical Questions:
{"; ".join(table['sample_questions']) if table['sample_questions'] else "No examples available"}
"""

            docs.append(
                {
                    "id": table["table"],
                    "text": text.strip(),
                    "metadata": {
                        "table": table["table"]
                    }
                }
            )

        with open(self.output_file, "w") as f:
            json.dump(docs, f, indent=2)

        print(f"Generated {len(docs)} documents")


if __name__ == "__main__":
    DocumentGenerator().generate()