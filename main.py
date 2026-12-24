from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI(title="NOVA AI")

OLLAMA_URL = "http://127.0.0.1:11434"
MODEL_NAME = "qwen2.5:3b"


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "name": "NOVA AI",
        "status": "online",
        "version": "0.1.0"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    response = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": MODEL_NAME,
            "messages": [
                {"role": "user", "content": request.message}
            ],
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()
    return response.json()
