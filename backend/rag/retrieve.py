from pathlib import Path

import faiss
import joblib
from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parents[2]
INDEX_DIR = BASE_DIR / "backend" / "rag" / "vector_store"

MODEL_NAME = "all-MiniLM-L6-v2"


class KnowledgeRetriever:
    def __init__(self):
        self.model = SentenceTransformer(MODEL_NAME)

        self.index = faiss.read_index(
            str(INDEX_DIR / "support.index")
        )

        self.documents = joblib.load(
            INDEX_DIR / "documents.joblib"
        )

    def search(self, query, top_k=3):
        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        scores, indices = self.index.search(
            query_embedding.astype("float32"),
            min(top_k, len(self.documents))
        )

        results = []

        for score, idx in zip(scores[0], indices[0]):
            if idx == -1:
                continue

            results.append({
                "text": self.documents[idx]["text"],
                "source": self.documents[idx]["source"],
                "similarity": float(score)
            })

        return results