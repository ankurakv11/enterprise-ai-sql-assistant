from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.database.base import Base


class Supplier(Base):

    __tablename__ = "suppliers"

    supplier_id = Column(Integer, primary_key=True)

    supplier_name = Column(String)

    country = Column(String)

    email = Column(String)