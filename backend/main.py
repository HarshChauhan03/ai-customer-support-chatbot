from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ChatRequest(BaseModel):
    question: str

@app.post("/chat")

def chat(request: ChatRequest):

    return {
        "question": request.question,
        "answer": "This is a placeholder AI response."
    }