def get_answer(question: str) -> str:
    """
    Get an answer for a user's question.

    The actual RAG retrieval and LLM logic will be
    connected here later.
    """

    if not question.strip():
        return "Please enter a valid question."

    return "RAG service is ready. Waiting for the RAG integration."