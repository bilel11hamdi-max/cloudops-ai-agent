import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.agent.agent import run_agent

app = FastAPI(
    title="CloudOps AI Agent",
    description="An AI-powered assistant for Docker troubleshooting",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "Welcome to CloudOps AI Agent",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    try:
        answer = run_agent(request.message)

        return {
            "question": request.message,
            "answer": answer
        }

    except requests.RequestException:
        raise HTTPException(
            status_code=503,
            detail="Unable to communicate with the AI service."
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

