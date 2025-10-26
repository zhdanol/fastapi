from sqlalchemy import Column, String, Integer, Text, DateTime, Float
from sqlalchemy.sql import func
from .database import Base

class Advert(Base):
    __tablename__ = "advertisements"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=False)
    price = Column(Float, nullable=False)
    author = Column(String(100), nullable=False)
    created_dt = Column(DateTime(timezone=True), server_default=func.now())
    