
from fastapi import FastAPI

app = FastAPI(
    title="Mindspace API",
    description="Your personal AI-powered second brain",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Mindspace!",
        "status": "Backend is running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
