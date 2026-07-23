from sqlalchemy import Column
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import Numeric
from sqlalchemy import String

from app.database.base import Base


class Product(Base):

    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True)

    product_name = Column(String)

    category_id = Column(Integer, ForeignKey("categories.category_id"))

    supplier_id = Column(Integer, ForeignKey("suppliers.supplier_id"))

    price = Column(Numeric)

    stock_quantity = Column(Integer)