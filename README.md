# School Management System + Web Scraper

A FastAPI backend application demonstrating Object-Oriented Programming principles with SQLAlchemy ORM and web scraping functionality.

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## 🚀 Setup & Installation

### 1. Clone and Navigate
```bash
cd d:\Code\assignment1
```

### 2. Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize Database
```bash
# Create database tables and schema
python create_tables.py
```

### 5. Start the Application
```bash
# Start FastAPI development server
python -m uvicorn app.main:app --reload
```

## 🌐 Access Points

- **Main API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🕷️ Web Scraper Usage

The web scraper can extract book data from online sources:

```bash
# Scrape books and save to database (recommended)
python -m scraper.scrape --pages 3 --db

# Scrape without saving to database (for testing)
python -m scraper.scrape --pages 2

# Scrape single page
python -m scraper.scrape --pages 1 --db
```

**Scraper Options:**
- `--pages N`: Number of pages to scrape (default: 1)
- `--db`: Save scraped data to database
- Output files saved to `samples/` directory

## 📋 API Endpoints

| Method | Endpoint | Description | Example |
|--------|----------|-------------|---------|
| GET | `/students` | List all students | Get student roster |
| POST | `/students` | Create new student | Add new student |
| GET | `/students/{id}` | Get student by ID | Student details |
| GET | `/teachers` | List all teachers | Get teacher roster |
| POST | `/teachers` | Create new teacher | Add new teacher |
| GET | `/courses` | List all courses | Get course catalog |
| POST | `/courses` | Create new course | Add new course |
| POST | `/enrollments` | Enroll student in course | Create enrollment |
| GET | `/enrollments` | List enrollments | View all enrollments |

## 🏗️ Project Architecture

```
assignment1/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # Database configuration
│   ├── models/              # OOP model classes
│   │   ├── __init__.py
│   │   ├── person.py        # Base Person class
│   │   ├── student.py       # Student class (inherits Person)
│   │   ├── teacher.py       # Teacher class (inherits Person)
│   │   └── course.py        # Course class
│   ├── schemas/             # Pydantic data validation schemas
│   │   ├── __init__.py
│   │   ├── student.py
│   │   ├── teacher.py
│   │   └── course.py
│   ├── crud/                # Business logic & database operations
│   │   ├── __init__.py
│   │   ├── student.py
│   │   ├── teacher.py
│   │   └── course.py
│   └── api/                 # API route handlers
│       ├── __init__.py
│       ├── students.py
│       ├── teachers.py
│       └── courses.py
├── scraper/                 # Web scraping module
│   ├── __init__.py
│   ├── scrape.py           # Main scraper script
│   └── models.py           # Scraper data models
├── tests/                   # Unit tests
│   ├── __init__.py
│   └── test_api.py
├── samples/                 # Scraper output files
├── create_tables.py         # Database initialization
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── DESIGN.md              # OOP design documentation
```

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_api.py

# Run with coverage report
pytest --cov=app tests/
```

## 💼 Business Rules & Validation

- ✅ **Enrollment Limits**: Course capacity constraints enforced
- ✅ **Duplicate Prevention**: No duplicate student enrollments
- ✅ **Email Validation**: Proper email format required
- ✅ **Data Integrity**: Foreign key relationships maintained
- ✅ **Input Validation**: Pydantic schema validation
- ✅ **Error Handling**: Comprehensive error responses

## 🛠️ Technology Stack

- **Backend**: FastAPI (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Web Scraping**: BeautifulSoup4, Requests
- **Testing**: Pytest
- **Validation**: Pydantic
- **Documentation**: Auto-generated with FastAPI

## 🚨 Troubleshooting

**Common Issues:**

1. **Module not found**: Ensure virtual environment is activated
2. **Database errors**: Run `python create_tables.py` to initialize
3. **Port already in use**: Change port with `--port 8001`
4. **Permission errors**: Check file/directory permissions

**Getting Help:**
- Check the interactive docs at `/docs` for API usage
- Review the `DESIGN.md` file for architecture details
- Run tests to verify installation: `pytest`