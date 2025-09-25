# create_tables.py
from app.database import Base, engine
from app.models import student, teacher, course, enrollment, scraped_resource

print("Creating database tables...")
try:
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully.")
except Exception as e:
    print(f"Error creating tables: {e}")