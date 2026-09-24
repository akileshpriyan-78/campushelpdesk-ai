from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag.rag_service import ask_campus_helpdesk

app = FastAPI(
    title="Campus Helpdesk API",
    description="AI-powered college helpdesk for SIET",
    version="1.0.0"
)

# Allow the frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Campus Helpdesk API is running"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    answer, results = ask_campus_helpdesk(
        request.question
    )

    sources = []

    for result in results:
        if result["source"] not in sources:
            sources.append(result["source"])

    return {
        "question": request.question,
        "answer": answer,
        "sources": sources
    }