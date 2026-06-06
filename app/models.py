from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, DECIMAL

Base = declarative_base()

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    price = Column(DECIMAL(10, 2))
    stock = Column(Integer)