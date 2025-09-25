# app/schemas/course.py
from pydantic import BaseModel
from typing import Optional

class CourseBase(BaseModel):
    name: str
    description: Optional[str] = None
    capacity: int
    teacher_id: int

class CourseCreate(CourseBase):
    pass

class Course(CourseBase):
    id: int
    class Config:
        from_attributes = True