from fastapi import FastAPI
from datetime import datetime, timezone
from pydantic import BaseModel
from chat import chat


app = FastAPI(
    title="Basic FastAPI Server",
    version="1.0.0",
)


class ChatRequest(BaseModel):
    message: str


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


@app.post('/chat')
def create_message(request: ChatRequest):
    """
    1. Receives user message from req.body()
    2. Call chat() to get response 
    3. Return the response to client
    """
    bot_response = chat(request.message)
    return {
        "response": bot_response
    }
    