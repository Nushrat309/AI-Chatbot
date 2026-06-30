from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="Basic FastAPI Server",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to the FastAPI server!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }