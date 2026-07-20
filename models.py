from sqlalchemy import Column, Integer, String, Float
from database import Base

class MerchItem(Base):
    __tablename__ = "merchandise"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    group_name = Column(String, index=True)
    price = Column(Float)
    stock = Column(Integer, default=0)
