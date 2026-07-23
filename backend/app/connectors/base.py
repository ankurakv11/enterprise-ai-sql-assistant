from abc import ABC, abstractmethod


class DatabaseConnector(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def get_tables(self):
        pass

    @abstractmethod
    def get_columns(self, table_name):
        pass

    @abstractmethod
    def get_primary_keys(self, table_name):
        pass

    @abstractmethod
    def get_foreign_keys(self, table_name):
        pass

    @abstractmethod
    def execute_query(self, query):
        pass
