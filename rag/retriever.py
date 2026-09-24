import pickle

import faiss
from sentence_transformers import SentenceTransformer


# ==========================================
# CONFIGURATION
# ==========================================

INDEX_FILE = "rag/faiss.index"
CHUNKS_FILE = "rag/chunks.pkl"

EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Lower L2 distance = more similar
# This threshold can be adjusted after testing.
MAX_DISTANCE = 1.20


# ==========================================
# LOAD EMBEDDING MODEL
# ==========================================

print("Loading embedding model...")

model = SentenceTransformer(
    EMBEDDING_MODEL
)


# ==========================================
# LOAD FAISS INDEX
# ==========================================

print("Loading FAISS index...")

index = faiss.read_index(
    INDEX_FILE
)


# ==========================================
# LOAD CHUNK DATA
# ==========================================

with open(
    CHUNKS_FILE,
    "rb"
) as file:

    chunks = pickle.load(file)


# ==========================================
# RETRIEVE RELEVANT INFORMATION
# ==========================================

def retrieve(question, top_k=3):

    # Create question embedding
    question_embedding = model.encode(
        [question],
        convert_to_numpy=True
    )

    question_embedding = question_embedding.astype(
        "float32"
    )

    # Search FAISS
    distances, indices = index.search(
        question_embedding,
        top_k
    )

    results = []

    for distance, index_number in zip(
        distances[0],
        indices[0]
    ):

        # Ignore invalid index
        if index_number == -1:
            continue

        # Ignore weak matches
        if float(distance) > MAX_DISTANCE:
            continue

        item = chunks[index_number]

        results.append(
            {
                "text": item["text"],
                "source": item["source"],
                "distance": float(distance)
            }
        )

    return results


# ==========================================
# TERMINAL TEST
# ==========================================

def main():

    print("\n================================")
    print(" CAMPUS HELPDESK RETRIEVER")
    print("================================")

    question = input(
        "\nAsk a college question: "
    )

    results = retrieve(
        question,
        top_k=3
    )

    print(
        "\n========== RESULTS ==========\n"
    )

    if not results:

        print(
            "No sufficiently relevant information "
            "was found in the knowledge base."
        )

        return

    for number, result in enumerate(
        results,
        start=1
    ):

        print(
            f"RESULT {number}"
        )

        print(
            f"Source: {result['source']}"
        )

        print(
            f"Distance: "
            f"{result['distance']:.4f}"
        )

        print("\nText:")

        print(
            result["text"]
        )

        print(
            "\n" + "-" * 70
        )


# ==========================================
# START
# ==========================================

if __name__ == "__main__":
    main()