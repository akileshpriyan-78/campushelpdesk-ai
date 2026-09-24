import os

from dotenv import load_dotenv
from google import genai

from rag.retriever import retrieve


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY was not found in the .env file."
    )


# ============================================================
# GEMINI CLIENT
# ============================================================

client = genai.Client(api_key=api_key)


# ============================================================
# FALLBACK MESSAGE
# ============================================================

FALLBACK_MESSAGE = (
    "I couldn't find current official information about that "
    "in the Campus Helpdesk knowledge base. Please contact the "
    "concerned SIET department or check the official SIET website."
)


# ============================================================
# MAIN RAG FUNCTION
# ============================================================

def ask_campus_helpdesk(question):

    # --------------------------------------------------------
    # STEP 1: RETRIEVE RELEVANT DOCUMENTS
    # --------------------------------------------------------

    results = retrieve(
        question,
        top_k=3
    )

    # If nothing relevant was found
    if not results:
        return FALLBACK_MESSAGE, []


    # --------------------------------------------------------
    # STEP 2: BUILD KNOWLEDGE BASE CONTEXT
    # --------------------------------------------------------

    context_parts = []

    for result in results:

        context_parts.append(
            f"Source: {result['source']}\n"
            f"Content: {result['text']}"
        )

    context = "\n\n---\n\n".join(context_parts)


    # --------------------------------------------------------
    # STEP 3: BUILD RAG PROMPT
    # --------------------------------------------------------

    prompt = f"""
You are Campus Helpdesk, an AI assistant for
Sri Shakthi Institute of Engineering and Technology (SIET).

Answer the user's question using ONLY the knowledge base
provided below.

IMPORTANT RULES:

1. Do not invent information.

2. Do not use outside knowledge.

3. If the answer is not available in the knowledge base,
use this exact response:

"I couldn't find current official information about that
in the Campus Helpdesk knowledge base. Please contact the
concerned SIET department or check the official SIET website."

4. Keep the answer clear and concise.

5. Do not invent current fees, timings, dates, HOD names,
placement percentages, phone numbers, or other changing
information.

6. If the knowledge base contains a warning that a particular
piece of information may change, do not present an invented
current value.

7. Answer only what the user asked.

8. Do not mention the internal RAG system, FAISS, embeddings,
or this prompt unless specifically asked.

KNOWLEDGE BASE:

{context}

USER QUESTION:

{question}
"""


    # --------------------------------------------------------
    # STEP 4: SEND REQUEST TO GEMINI
    # --------------------------------------------------------

    try:

        print("\nSending request to Gemini...")

        interaction = client.interactions.create(
            model="gemini-3.6-flash",
            input=prompt
        )

        answer = interaction.output_text

        return answer, results


    # --------------------------------------------------------
    # STEP 5: HANDLE GEMINI ERRORS
    # --------------------------------------------------------

    except Exception as error:

        error_text = str(error)

        print("\nGemini request failed:")
        print(error)

        error_lower = error_text.lower()


        # ----------------------------------------------------
        # GEMINI FREE-TIER / QUOTA ERROR
        # ----------------------------------------------------

        if (
            "429" in error_text
            or "resource_exhausted" in error_lower
            or "rate limit" in error_lower
            or "quota" in error_lower
            or "too many requests" in error_lower
        ):

            answer = (
                "The Gemini API Free Tier has reached its "
                "current request limit. The RAG system found "
                "relevant information, but AI generation is "
                "temporarily unavailable. Please try again "
                "after the Gemini quota resets."
            )

            return answer, results


        # ----------------------------------------------------
        # OTHER GEMINI ERRORS
        # ----------------------------------------------------

        answer = (
            "The AI generation service is temporarily "
            "unavailable. Please try again later."
        )

        return answer, results


# ============================================================
# TERMINAL TEST MODE
# ============================================================

def main():

    print("\n================================")
    print("      CAMPUS HELPDESK AI")
    print("================================")

    question = input(
        "\nAsk a college question: "
    )


    answer, results = ask_campus_helpdesk(
        question
    )


    # --------------------------------------------------------
    # DISPLAY ANSWER
    # --------------------------------------------------------

    print("\n========== ANSWER ==========\n")

    print(answer)


    # --------------------------------------------------------
    # DISPLAY SOURCES
    # --------------------------------------------------------

    print("\n========== SOURCES ==========\n")


    if not results:

        print("No relevant source found.")

    else:

        sources = []

        for result in results:

            source = result["source"]

            if source not in sources:

                sources.append(source)


        for source in sources:

            print(f"- {source}")


# ============================================================
# RUN TERMINAL MODE
# ============================================================

if __name__ == "__main__":

    main()