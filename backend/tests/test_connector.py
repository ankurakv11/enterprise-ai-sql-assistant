from app.connectors.factory import ConnectorFactory


def test_get_tables():
    connector = ConnectorFactory.create("postgresql")

    tables = connector.get_tables()

    assert "customers" in tables
    assert "orders" in tables
