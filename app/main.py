# app/main.py
from fastapi import FastAPI
from .api.api import api_router

app = FastAPI(title="School Management System")

app.include_router(api_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the School Management System API"}