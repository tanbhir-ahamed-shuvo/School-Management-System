# app/crud/crud_enrollment.py
from sqlalchemy.orm import Session
from .. import models

def get_enrollment(db: Session, student_id: int, course_id: int):
    return db.query(models.Enrollment).filter(
        models.Enrollment.student_id == student_id,
        models.Enrollment.course_id == course_id
    ).first()

def get_enrollment_count_for_course(db: Session, course_id: int):
    return db.query(models.Enrollment).filter(models.Enrollment.course_id == course_id).count()

def create_enrollment(db: Session, student_id: int, course_id: int):
    db_enrollment = models.Enrollment(student_id=student_id, course_id=course_id)
    db.add(db_enrollment)
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment