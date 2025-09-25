# app/schemas/__init__.py
from .student import Student, StudentCreate, StudentBase
from .teacher import Teacher, TeacherCreate, TeacherBase
from .course import Course, CourseCreate, CourseBase
from .enrollment import Enrollment, EnrollmentCreate, EnrollmentBase