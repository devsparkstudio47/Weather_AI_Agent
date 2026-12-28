from fastapi import FastAPI
from pydantic import BaseModel

from agent import get_agent_response

# Initialize FastAPI
app = FastAPI(
    title="Weather AI Agent API",
    description="AI-powered weather assistant using LangChain and DeepSeek",
    version="1.0.0"
)


# Request Model
class ChatRequest(BaseModel):
    question: str


# Home Route
@app.get("/")
def home():
    return {
        "message": "what is the weather in New York?"
    }


# Chat Endpoint
@app.post("/chat")
def chat(request: ChatRequest):

    try:

        answer = get_agent_response(request.question)

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception as e:

        return {
            "error": str(e)
        }