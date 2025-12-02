from sqlalchemy import Column, Integer, String, Float
from database import Base 

class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255))
    price = Column(Float)
    quantity = Column(Integer)
    description = Column(String(255))
    