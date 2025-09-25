# Design Document: School Management System

## 🎯 Overview

This document explains the Object-Oriented Programming (OOP) design principles and architectural patterns used in the School Management System. The system demonstrates core OOP concepts including inheritance, encapsulation, polymorphism, and abstraction.

## 🏛️ Object-Oriented Design Principles

### 1. Inheritance

**Base Class: Person**
```python
class Person:
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email
    
    def get_info(self) -> str:
        return f"{self.name} ({self.email})"
```

**Derived Classes:**
- `Student` inherits from `Person`
- `Teacher` inherits from `Person`

**Benefits:**
- Code reusability (common attributes in base class)
- Consistent interface for all person types
- Easy to extend with new person types

### 2. Encapsulation

**Data Hiding:**
- Private attributes using naming conventions
- Controlled access through methods
- Validation in setters

**Example:**
```python
class Student(Person):
    def __init__(self, name: str, email: str, student_id: str):
        super().__init__(name, email)
        self._student_id = student_id  # Protected attribute
        self._enrollments = []         # Private data
    
    @property
    def student_id(self) -> str:
        return self._student_id
    
    def enroll_in_course(self, course: 'Course'):
        # Validation logic encapsulated
        if self._can_enroll(course):
            self._enrollments.append(course)
```

### 3. Polymorphism

**Method Overriding:**
```python
class Student(Person):
    def get_info(self) -> str:
        return f"Student: {super().get_info()}, ID: {self.student_id}"

class Teacher(Person):
    def get_info(self) -> str:
        return f"Teacher: {super().get_info()}, Dept: {self.department}"
```

**Interface Consistency:**
- Both `Student` and `Teacher` can be treated as `Person`
- Polymorphic behavior through method overriding
- Duck typing for flexible interactions

### 4. Abstraction

**Abstract Concepts:**
- `Person` provides abstract template for human entities
- `Course` abstracts real-world course concept
- Database operations abstracted through ORM

**Benefits:**
- Hide complex implementation details
- Focus on essential characteristics
- Easier to understand and maintain

## 🏗️ Architectural Patterns

### 1. Repository Pattern

**CRUD Operations:**
```
crud/
├── student.py      # Student database operations
├── teacher.py      # Teacher database operations
└── course.py       # Course database operations
```

**Benefits:**
- Separation of business logic from data access
- Testable data layer
- Consistent database operations

### 2. Data Transfer Object (DTO) Pattern

**Pydantic Schemas:**
```
schemas/
├── student.py      # StudentCreate, StudentResponse
├── teacher.py      # TeacherCreate, TeacherResponse
└── course.py       # CourseCreate, CourseResponse
```

**Benefits:**
- Input validation
- API documentation
- Type safety

### 3. Layered Architecture

```
┌─────────────────┐
│   API Layer     │  ← FastAPI routes, request handling
├─────────────────┤
│ Business Logic  │  ← CRUD operations, validation
├─────────────────┤
│   Data Models   │  ← OOP classes, relationships
├─────────────────┤
│   Database      │  ← SQLAlchemy ORM, SQLite
└─────────────────┘
```

## 🔗 Relationships & Associations

### 1. One-to-Many Relationships

**Teacher → Courses:**
```python
class Teacher(Person):
    courses = relationship("Course", back_populates="teacher")

class Course:
    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    teacher = relationship("Teacher", back_populates="courses")
```

### 2. Many-to-Many Relationships

**Students ↔ Courses (via Enrollments):**
```python
class Enrollment:
    student_id = Column(Integer, ForeignKey("students.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    
    student = relationship("Student")
    course = relationship("Course")
```

## 🎨 Design Patterns Used

### 1. Factory Pattern (Implicit)
- SQLAlchemy session factory
- Pydantic model creation

### 2. Observer Pattern (Implicit)
- SQLAlchemy event system
- FastAPI dependency injection

### 3. Strategy Pattern
- Different validation strategies for different models
- Flexible database operations

## 📊 Class Diagram

```
┌─────────────┐
│   Person    │
│ (Abstract)  │
├─────────────┤
│ + name      │
│ + email     │
│ + get_info()│
└─────┬───────┘
      │
      ├─────────────────┬─────────────────
      │                 │
┌─────▼─────┐     ┌─────▼─────┐
│  Student  │     │  Teacher  │
├───────────┤     ├───────────┤
│+student_id│     │+department│
│+enroll()  │     │+assign()  │
└─────┬─────┘     └─────┬─────┘
      │                 │
      │    ┌─────────┐  │
      └────┤ Course  ├──┘
           ├─────────┤
           │+ name   │
           │+capacity│
           │+enroll()│
           └─────────┘
```

## 🔒 SOLID Principles Applied

### S - Single Responsibility Principle
- Each class has one reason to change
- `Person` handles person data only
- `Course` handles course logic only

### O - Open/Closed Principle
- Easy to extend with new person types
- Add new courses without modifying existing code

### L - Liskov Substitution Principle
- `Student` and `Teacher` can substitute `Person`
- Derived classes maintain base class behavior

### I - Interface Segregation Principle
- Focused interfaces in CRUD operations
- API endpoints serve specific purposes

### D - Dependency Inversion Principle
- High-level modules don't depend on low-level modules
- Both depend on abstractions (SQLAlchemy models)

## 📋 Database Schema Design

### Entity Relationship Diagram
```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐
│   Students  │    │  Enrollments │    │   Courses   │
├─────────────┤    ├──────────────┤    ├─────────────┤
│ id (PK)     │◄──►│ student_id   │◄──►│ id (PK)     │
│ name        │    │ course_id    │    │ name        │
│ email       │    │ enrolled_at  │    │ description │
│ student_id  │    └──────────────┘    │ capacity    │
└─────────────┘                        │ teacher_id  │
                                       └──────┬──────┘
                                              │
                                       ┌─────▼──────┐
                                       │  Teachers  │
                                       ├────────────┤
                                       │ id (PK)    │
                                       │ name       │
                                       │ email      │
                                       │ department │
                                       └────────────┘
```

## 🧠 Business Logic Implementation

### Enrollment Rules
```python
class EnrollmentService:
    @staticmethod
    def can_enroll(student: Student, course: Course) -> bool:
        # Check capacity
        if course.current_enrollment >= course.capacity:
            return False
        
        # Check duplicates
        if student.is_enrolled_in(course):
            return False
        
        # Check prerequisites (future enhancement)
        return True
```

### Validation Strategies
```python
class PersonValidator:
    @staticmethod
    def validate_email(email: str) -> bool:
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
```

## 🔄 Data Flow Architecture

```
Client Request
     │
     ▼
FastAPI Router
     │
     ▼
Pydantic Schema (Validation)
     │
     ▼
CRUD Operations
     │
     ▼
SQLAlchemy ORM
     │
     ▼
SQLite Database
     │
     ▼
Response Model
     │
     ▼
JSON Response
```

## 🧪 Testing Strategy

### Unit Testing Approach
```python
# Test OOP principles
def test_inheritance():
    student = Student("John", "john@email.com", "S001")
    assert isinstance(student, Person)
    
def test_polymorphism():
    people = [Student(...), Teacher(...)]
    for person in people:
        assert hasattr(person, 'get_info')
```

### Integration Testing
- API endpoint testing
- Database operations testing
- End-to-end workflow testing

## 🚀 Future Enhancements

### Additional OOP Features
1. **Abstract Base Classes**: More formal abstraction
2. **Multiple Inheritance**: Mix-in classes for common behaviors
3. **Composition over Inheritance**: Flexible object relationships
4. **Design Patterns**: Observer, Command, State patterns

### Scalability Considerations
1. **Database**: Migration to PostgreSQL
2. **Caching**: Redis integration
3. **Authentication**: JWT token system
4. **Microservices**: Service decomposition

## 📝 Code Quality Standards

### Naming Conventions
- Classes: `PascalCase`
- Methods/Functions: `snake_case`
- Constants: `UPPER_SNAKE_CASE`
- Private attributes: `_leading_underscore`

### Documentation Standards
- Docstrings for all classes and methods
- Type hints for all parameters and return values
- Inline comments for complex logic

### Error Handling
```python
class BusinessLogicError(Exception):
    """Custom exception for business rule violations"""
    pass

class EnrollmentError(BusinessLogicError):
    """Specific enrollment-related errors"""
    pass
```

This design document serves as a comprehensive guide to understanding the OOP principles and architectural decisions made in the School Management System project.