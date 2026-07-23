from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.database.base import Base


class Category(Base):

    __tablename__ = "categories"

    category_id = Column(Integer, primary_key=True)

    category_name = Column(String)