# 🎓 Campus Helpdesk AI

An AI-powered college helpdesk chatbot built for
Sri Shakthi Institute of Engineering and Technology (SIET).

The system uses Retrieval-Augmented Generation (RAG) to answer
college-related questions from a local knowledge base.

---

## 🚀 Features

- AI-powered college helpdesk
- RAG-based question answering
- Local document knowledge base
- Sentence Transformers for embeddings
- FAISS for similarity search
- Gemini API for answer generation
- FastAPI backend
- HTML/CSS/JavaScript frontend
- Source document display
- Relevance filtering
- Fallback response for unavailable information
- No hallucination policy for college information

---

## 🏗️ System Architecture

```text
                College Documents
                       │
                       ▼
                Document Loading
                       │
                       ▼
                    Chunking
                       │
                       ▼
              Sentence Transformers
                       │
                       ▼
                  FAISS Index
                       │
                       │
User Question ────────►│
                       ▼
                Similarity Search
                       │
                       ▼
             Relevant Knowledge Chunks
                       │
                       ▼
                  Gemini API
                       │
                       ▼
                Generated Answer
                       │
                       ▼
                Campus Helpdesk UI