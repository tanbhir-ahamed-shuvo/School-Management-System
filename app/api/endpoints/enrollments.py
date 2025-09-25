# app/api/endpoints/enrollments.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ... import crud, schemas
from ...database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.Enrollment)
def enroll_student_in_course(enrollment: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    # Business Rule: Prevent duplicate enrollment
    existing = crud.crud_enrollment.get_enrollment(db, student_id=enrollment.student_id, course_id=enrollment.course_id)
    if existing:
        raise HTTPException(status_code=409, detail="Student is already enrolled in this course")

    # Business Rule: Enforce course capacity
    course = crud.crud_course.get_course(db, course_id=enrollment.course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    count = crud.crud_enrollment.get_enrollment_count_for_course(db, course_id=enrollment.course_id)
    if count >= course.capacity:
        raise HTTPException(status_code=409, detail="Course has reached its maximum capacity")

    return crud.crud_enrollment.create_enrollment(db=db, student_id=enrollment.student_id, course_id=enrollment.course_id)