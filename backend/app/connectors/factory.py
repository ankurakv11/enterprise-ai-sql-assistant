from app.connectors.postgres import PostgreSQLConnector


class ConnectorFactory:
    @staticmethod
    def create(database_type: str):
        database_type = database_type.lower()

        if database_type == "postgresql":
            return PostgreSQLConnector()

        raise ValueError(f"Unsupported database: {database_type}")
