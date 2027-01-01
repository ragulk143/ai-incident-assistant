
from pathlib import Path
from typing import Any

import faiss
import numpy as np
from fastembed import TextEmbedding

RUNBOOK_DIR = Path("data/runbooks")
MODEL_NAME = "BAAI/bge-small-en-v1.5"

CHUNK_SIZE = 180
CHUNK_OVERLAP = 30
TOP_K = 3
MIN_SCORE = 0.35


class RAGEngine:
    def __init__(self):
        self.embedding_model = TextEmbedding(model_name=MODEL_NAME)
        self.index = None
        self.chunks: list[dict[str, Any]] = []

    def load_runbooks(self):
        if not RUNBOOK_DIR.exists():
            raise FileNotFoundError(
                f"Runbook directory not found: {RUNBOOK_DIR}"
            )

        documents = []

        for file_path in sorted(RUNBOOK_DIR.glob("*.md")):
            content = file_path.read_text(encoding="utf-8")

            if not content.strip():
                continue

            words = content.split()
            start = 0

            while start < len(words):
                end = start + CHUNK_SIZE
                chunk_text = " ".join(words[start:end])

                documents.append({
                    "text": chunk_text,
                    "source": file_path.name
                })

                if end >= len(words):
                    break

                start = end - CHUNK_OVERLAP

        if not documents:
            raise ValueError("No runbook content found.")

        return documents

    def build_index(self):
        print("Loading runbooks...")

        self.chunks = self.load_runbooks()

        print(f"Loaded {len(self.chunks)} chunks.")

        print("Generating embeddings...")

        texts = [chunk["text"] for chunk in self.chunks]

        embeddings = np.asarray(
            list(self.embedding_model.embed(texts)),
            dtype=np.float32
        )

        if embeddings.ndim != 2 or len(embeddings) == 0:
            raise ValueError("Embedding generation failed.")

        faiss.normalize_L2(embeddings)

        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatIP(dimension)
        self.index.add(embeddings)

        print("FAISS index created successfully.")
        print(f"Vector dimension: {dimension}")
        print(f"Indexed chunks: {self.index.ntotal}")

    def search(self, query, top_k=TOP_K, min_score=MIN_SCORE):
        if self.index is None:
            raise RuntimeError("Build the index before searching.")

        if not query.strip():
            return []

        if not 0 <= min_score <= 1:
            raise ValueError("min_score must be between 0 and 1.")

        query_embedding = np.asarray(
            list(self.embedding_model.embed([query])),
            dtype=np.float32
        )

        faiss.normalize_L2(query_embedding)

        k = min(top_k, self.index.ntotal)

        scores, indices = self.index.search(query_embedding, k)

        results = []

        for score, idx in zip(scores[0], indices[0]):
            if idx < 0:
                continue

            score = float(score)

            if score < min_score:
                continue

            chunk = self.chunks[int(idx)]

            results.append({
                "text": chunk["text"],
                "source": chunk["source"],
                "score": score
            })

        return results


if __name__ == "__main__":
    rag = RAGEngine()
    rag.build_index()

    question = "Why is my Kubernetes container being killed because of memory?"
    results = rag.search(question)

    print("\nSearch results:")

    if not results:
        print("No relevant runbook found.")
    else:
        for position, result in enumerate(results, start=1):
            print(f"\nResult {position}")
            print(f"File: {result['source']}")
            print(f"Score: {result['score']:.4f}")
            print(f"Content: {result['text'][:250]}...")
