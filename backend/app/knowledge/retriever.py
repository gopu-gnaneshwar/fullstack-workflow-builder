from app.knowledge.vector_store import VectorStore
from app.knowledge.embeddings import EmbeddingClient


class KnowledgeRetriever:
    def __init__(self):
        self.store = VectorStore()
        self.embedder = EmbeddingClient()

    def retrieve(self, query: str, top_k: int = 5) -> list[str]:
        query_embedding = self.embedder.embed([query])[0]

        results = self.store.query(query_embedding, top_k=top_k)
        return results.get("documents", [[]])[0]
