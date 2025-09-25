# app/schemas/enrollment.py
from pydantic import BaseModel

class EnrollmentBase(BaseModel):
    student_id: int
    course_id: int

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int

class Enrollment(EnrollmentBase):
    id: int
    class Config:
        from_attributes = True