from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.rag_service import get_answer

app = FastAPI(
    title="Campus Helpdesk API",
    description="Backend API for Campus Helpdesk AI",
    version="1.0.0"
)


# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request model
class QuestionRequest(BaseModel):
    question: str


# Response model
class AnswerResponse(BaseModel):
    answer: str


# Home / health-check endpoint
@app.get("/")
def home():
    return {
        "message": "Campus Helpdesk API is running"
    }


# Ask endpoint
@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        return {
            "answer": "Please enter a question."
        }

    answer = get_answer(question)

    return {
        "answer": answer
    }