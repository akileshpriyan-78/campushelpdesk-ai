from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag.rag_service import ask_campus_helpdesk


app = FastAPI(
    title="Campus Helpdesk API",
    description="AI-powered college helpdesk for SIET",
    version="1.0.0"
)


# ============================================================
# CORS CONFIGURATION
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# REQUEST MODEL
# ============================================================

class QuestionRequest(BaseModel):
    question: str


# ============================================================
# HOME ENDPOINT
# ============================================================

@app.get("/")
def home():

    return {
        "message": "Campus Helpdesk API is running"
    }


# ============================================================
# ASK ENDPOINT
# ============================================================

@app.post("/ask")
def ask_question(request: QuestionRequest):

    answer, results = ask_campus_helpdesk(
        request.question
    )

    sources = []

    for result in results:

        source = result["source"]

        if source not in sources:

            sources.append(source)


    return {
        "question": request.question,
        "answer": answer,
        "sources": sources
    }