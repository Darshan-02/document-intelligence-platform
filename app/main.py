
from fastapi import FastAPI

app = FastAPI(
    title="Document Intelligence Platform",
    description="An AI-powered platform to understand and search documents.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to the Document Intelligence Platform!",
        "status": "Application is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
