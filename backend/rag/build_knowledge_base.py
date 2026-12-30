from pathlib import Path

import faiss
import joblib
import numpy as np
from sentence_transformers import SentenceTransformer


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
KNOWLEDGE_DIR = BASE_DIR / "backend" / "rag" / "knowledge_base"
INDEX_DIR = BASE_DIR / "backend" / "rag" / "vector_store"

INDEX_DIR.mkdir(parents=True, exist_ok=True)

# Embedding model
MODEL_NAME = "all-MiniLM-L6-v2"


def load_documents():
    documents = []

    for file_path in KNOWLEDGE_DIR.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")

        # Each paragraph becomes a separate retrieval chunk
        chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

        for chunk in chunks:
            documents.append({
                "text": chunk,
                "source": file_path.name
            })

    return documents


def build_vector_store():
    documents = load_documents()

    if not documents:
        raise ValueError(f"No documents found in {KNOWLEDGE_DIR}")

    print(f"Loaded {len(documents)} knowledge chunks.")

    print("Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    texts = [doc["text"] for doc in documents]

    print("Generating embeddings...")
    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    embeddings = np.asarray(embeddings, dtype="float32")

    # Inner product on normalized vectors = cosine similarity
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    # Save vector index and corresponding text chunks
    index_path = INDEX_DIR / "support.index"
    documents_path = INDEX_DIR / "documents.joblib"

    faiss.write_index(index, str(index_path))
    joblib.dump(documents, documents_path)

    print(f"\nVector index saved: {index_path}")
    print(f"Documents saved: {documents_path}")
    print(f"Total vectors: {index.ntotal}")

    print(f"Saved {index.ntotal} chunks to {INDEX_DIR}")


if __name__ == "__main__":
    build_vector_store()