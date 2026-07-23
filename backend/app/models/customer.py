from sqlalchemy import Column, Date, Integer, String

from app.database.base import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True)

    first_name = Column(String)

    last_name = Column(String)

    email = Column(String)

    phone = Column(String)

    city = Column(String)

    country = Column(String)

    registration_date = Column(Date)
