# app/schemas/teacher.py
from pydantic import BaseModel, EmailStr

class TeacherBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr

class TeacherCreate(TeacherBase):
    pass

class Teacher(TeacherBase):
    id: int
    class Config:
        from_attributes = True