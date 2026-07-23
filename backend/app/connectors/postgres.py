from sqlalchemy import create_engine, inspect, text

from app.config import settings
from app.connectors.base import DatabaseConnector


class PostgreSQLConnector(DatabaseConnector):
    def __init__(self):
        connection_string = (
            f"postgresql://{settings.DB_USER}:"
            f"{settings.DB_PASSWORD}@"
            f"{settings.DB_HOST}:"
            f"{settings.DB_PORT}/"
            f"{settings.DB_NAME}"
        )

        self.engine = create_engine(connection_string)
        self.inspector = inspect(self.engine)

    def connect(self):
        return self.engine.connect()

    def get_tables(self):
        return self.inspector.get_table_names()

    def get_columns(self, table_name):
        return self.inspector.get_columns(table_name)

    def get_primary_keys(self, table_name):
        return self.inspector.get_pk_constraint(table_name)

    def get_foreign_keys(self, table_name):
        return self.inspector.get_foreign_keys(table_name)

    def execute_query(self, query):
        with self.engine.connect() as conn:
            return conn.execute(text(query)).fetchall()
