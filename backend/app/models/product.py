from sqlalchemy import Column, ForeignKey, Integer, Numeric, String

from app.database.base import Base


class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True)

    product_name = Column(String)

    category_id = Column(Integer, ForeignKey("categories.category_id"))

    supplier_id = Column(Integer, ForeignKey("suppliers.supplier_id"))

    price = Column(Numeric)

    stock_quantity = Column(Integer)
