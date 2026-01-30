import os
import faiss
import pickle
from sentence_transformers import SentenceTransformer
from typing import List, Dict


class VectorStore:
    def __init__(self, index_path: str = "data/faiss_index"):
        self.index_path = index_path
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = None
        self.documents = []

    def build_index(self, chunks: List[Dict]):
        texts = [chunk["text"] for chunk in chunks]
        self.documents = chunks

        embeddings = self.model.encode(texts, show_progress_bar=True)

        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings)

        os.makedirs(self.index_path, exist_ok=True)

        faiss.write_index(self.index, os.path.join(self.index_path, "index.faiss"))
        with open(os.path.join(self.index_path, "docs.pkl"), "wb") as f:
            pickle.dump(self.documents, f)

    def load_index(self):
        index_file = os.path.join(self.index_path, "index.faiss")
        docs_file = os.path.join(self.index_path, "docs.pkl")

        if not os.path.exists(index_file) or not os.path.exists(docs_file):
            raise FileNotFoundError("Vector store not found. Build index first.")

        self.index = faiss.read_index(index_file)
        with open(docs_file, "rb") as f:
            self.documents = pickle.load(f)

    def similarity_search(self, query: str, top_k: int = 4, min_score: float = 0.45):
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(query_embedding, top_k)

        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx == -1:
                continue

            # FAISS uses L2 distance → lower is better
            # Convert to similarity-like score
            similarity = 1 / (1 + dist)

            if similarity >= min_score:
                results.append(self.documents[idx])

        return results

