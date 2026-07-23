import json

from sqlalchemy import inspect

from app.database.db import engine


def inspect_database():

    inspector = inspect(engine)

    schema = {}

    for table in inspector.get_table_names():

        columns = inspector.get_columns(table)

        pk = inspector.get_pk_constraint(table)

        fks = inspector.get_foreign_keys(table)

        indexes = inspector.get_indexes(table)

        schema[table] = {
            "columns": columns,
            "primary_key": pk,
            "foreign_keys": fks,
            "indexes": indexes,
        }

    return schema


if __name__ == "__main__":

    db_schema = inspect_database()

    print(json.dumps(db_schema, indent=4, default=str))