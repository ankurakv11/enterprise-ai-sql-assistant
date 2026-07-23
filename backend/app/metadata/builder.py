import json
from pathlib import Path


INPUT_FILE = Path("schema/database_schema.json")
OUTPUT_FILE = Path("schema/database_documents.json")


def build_documents():

    with INPUT_FILE.open() as f:
        schema = json.load(f)

    documents = []

    for table_name, table in schema.items():

        text = []

        text.append(f"Table Name: {table_name}")

        text.append("")

        text.append("Columns:")

        for column in table["columns"]:

            text.append(
                f"- {column['name']} ({column['type']})"
            )

        text.append("")

        text.append("Primary Key:")

        pk = table["primary_key"].get("constrained_columns", [])

        if pk:
            text.append(", ".join(pk))
        else:
            text.append("None")

        text.append("")

        text.append("Foreign Keys:")

        if table["foreign_keys"]:

            for fk in table["foreign_keys"]:

                text.append(
                    f"{fk['constrained_columns']} -> "
                    f"{fk['referred_table']}"
                )

        else:

            text.append("None")

        documents.append(
            {
                "table": table_name,
                "content": "\n".join(text),
            }
        )

    with OUTPUT_FILE.open("w") as f:

        json.dump(documents, f, indent=4)

    print(f"Generated {len(documents)} metadata documents")


if __name__ == "__main__":

    build_documents()