# app/models/person.py
from abc import ABC, abstractmethod
from sqlalchemy import Column, Integer, String
from ..database import Base

class Person(Base):
    __abstract__ = True  # This tells SQLAlchemy not to create a 'person' table
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, index=True)
    last_name = Column(String, index=True)

    @abstractmethod
    def get_role(self):
        pass