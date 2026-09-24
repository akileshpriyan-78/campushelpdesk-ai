import os
import pickle

import faiss
from sentence_transformers import SentenceTransformer


# ==========================================
# CONFIGURATION
# ==========================================

DOCUMENT_FOLDER = "rag/documents"
INDEX_FILE = "rag/faiss.index"
CHUNKS_FILE = "rag/chunks.pkl"

EMBEDDING_MODEL = "all-MiniLM-L6-v2"

CHUNK_SIZE = 180
CHUNK_OVERLAP = 40


# ==========================================
# TEXT CHUNKING
# ==========================================

def split_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk_words = words[start:end]

        if not chunk_words:
            break

        chunk = " ".join(chunk_words)

        chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks


# ==========================================
# MAIN INGESTION
# ==========================================

def main():

    print("\n================================")
    print(" CAMPUS HELPDESK - RAG INGESTION")
    print("================================")

    # Check document folder

    if not os.path.exists(DOCUMENT_FOLDER):

        print(
            f"\nERROR: Document folder not found: "
            f"{DOCUMENT_FOLDER}"
        )

        return

    files = sorted(
        file
        for file in os.listdir(DOCUMENT_FOLDER)
        if file.lower().endswith(".txt")
    )

    print(f"\nFound {len(files)} text files.")

    if not files:

        print("\nERROR: No .txt files found.")

        return

    # --------------------------------------
    # READ DOCUMENTS
    # --------------------------------------

    all_chunks = []

    for filename in files:

        filepath = os.path.join(
            DOCUMENT_FOLDER,
            filename
        )

        print(f"\nReading: {filename}")

        try:

            with open(
                filepath,
                "r",
                encoding="utf-8"
            ) as file:

                text = file.read()

        except Exception as error:

            print(f"  ERROR reading file: {error}")

            continue

        chunks = split_text(text)

        print(f"  Created {len(chunks)} chunks")

        for chunk in chunks:

            all_chunks.append(
                {
                    "text": chunk,
                    "source": filename
                }
            )

    print("\n================================")
    print(f"Total chunks: {len(all_chunks)}")
    print("================================")

    if not all_chunks:

        print("ERROR: No chunks were created.")

        return

    # --------------------------------------
    # LOAD EMBEDDING MODEL
    # --------------------------------------

    print("\nLoading embedding model...")

    model = SentenceTransformer(
        EMBEDDING_MODEL
    )

    # --------------------------------------
    # CREATE EMBEDDINGS
    # --------------------------------------

    print("\nCreating embeddings...")

    texts = [
        item["text"]
        for item in all_chunks
    ]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    embeddings = embeddings.astype(
        "float32"
    )

    print(
        f"\nEmbedding dimension: "
        f"{embeddings.shape[1]}"
    )

    # --------------------------------------
    # CREATE FAISS INDEX
    # --------------------------------------

    print("\nCreating FAISS index...")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(embeddings)

    # --------------------------------------
    # SAVE INDEX
    # --------------------------------------

    print("\nSaving FAISS index...")

    faiss.write_index(
        index,
        INDEX_FILE
    )

    # --------------------------------------
    # SAVE CHUNKS
    # --------------------------------------

    print("Saving chunk metadata...")

    with open(
        CHUNKS_FILE,
        "wb"
    ) as file:

        pickle.dump(
            all_chunks,
            file
        )

    # --------------------------------------
    # SUMMARY
    # --------------------------------------

    print("\n================================")
    print(" RAG DATABASE CREATED")
    print("================================")

    print(f"Documents : {len(files)}")
    print(f"Chunks    : {len(all_chunks)}")
    print(f"FAISS     : {INDEX_FILE}")
    print(f"Chunks    : {CHUNKS_FILE}")

    print("\nReady for retrieval!")


# ==========================================
# START
# ==========================================

if __name__ == "__main__":
    main()