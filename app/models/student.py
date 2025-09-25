# app/models/student.py
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from .person import Person

class Student(Person):
    __tablename__ = "students"
    email = Column(String, unique=True, index=True, nullable=False)
    enrollments = relationship("Enrollment", back_populates="student")

    def get_role(self):
        return "Student"