# app/models/scraped_resource.py
from sqlalchemy import Column, Integer, String
from ..database import Base

class ScrapedResource(Base):
    __tablename__ = "scrapedresources"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    url = Column(String, unique=True, index=True)
    category = Column(String)
    price = Column(String)