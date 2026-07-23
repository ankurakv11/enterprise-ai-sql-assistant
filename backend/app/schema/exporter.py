import json
from pathlib import Path

from app.schema.inspector import inspect_database


def export_schema():

    schema = inspect_database()

    output_dir = Path("schema")

    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "database_schema.json"

    with output_file.open("w") as f:
        json.dump(schema, f, indent=4, default=str)

    print(f"Schema exported to {output_file}")


if __name__ == "__main__":
    export_schema()