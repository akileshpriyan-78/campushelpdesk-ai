from pathlib import Path

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException
)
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


# =========================
# REQUEST / RESPONSE MODELS
# =========================

class QuestionRequest(BaseModel):
    question: str


class AnswerResponse(BaseModel):
    answer: str


# =========================
# HOME / HEALTH CHECK
# =========================

@app.get("/")
def home():
    return {
        "message": "Campus Helpdesk API is running"
    }


# =========================
# ASK QUESTION
# =========================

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


# =========================
# ADMIN DOCUMENT MANAGEMENT
# =========================

DOCUMENT_DIR = Path(__file__).parent / "documents"

# Create documents folder automatically if it doesn't exist
DOCUMENT_DIR.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt"
}


# Upload document
@app.post("/admin/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file selected."
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are allowed."
        )

    # Keep only the filename, not any path supplied by the client
    filename = Path(file.filename).name

    file_path = DOCUMENT_DIR / filename

    content = await file.read()

    with open(file_path, "wb") as f:
        f.write(content)

    return {
        "message": "Document uploaded successfully.",
        "filename": filename
    }


# List uploaded documents
@app.get("/admin/documents")
def list_documents():

    documents = [
        file.name
        for file in DOCUMENT_DIR.iterdir()
        if file.is_file()
    ]

    return {
        "documents": documents
    }


# Delete document
@app.delete("/admin/documents/{filename}")
def delete_document(filename: str):

    safe_filename = Path(filename).name

    file_path = DOCUMENT_DIR / safe_filename

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    file_path.unlink()

    return {
        "message": "Document deleted successfully.",
        "filename": safe_filename
    }