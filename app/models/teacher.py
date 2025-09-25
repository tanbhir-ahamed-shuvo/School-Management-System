# app/models/teacher.py
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from .person import Person

class Teacher(Person):
    __tablename__ = "teachers"
    email = Column(String, unique=True, index=True, nullable=False)
    courses = relationship("Course", back_populates="teacher")

    def get_role(self):
        return "Teacher"