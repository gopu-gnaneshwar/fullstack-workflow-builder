import chromadb
from chromadb.config import Settings


class VectorStore:
    def __init__(self, persist_dir: str = "./chroma"):
        self.client = chromadb.Client(
            Settings(persist_directory=persist_dir)
        )
        self.collection = self.client.get_or_create_collection(
            name="documents"
        )

    def add(self, ids, embeddings, documents, metadatas=None):
        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

    def query(self, embedding, top_k: int = 5):
        return self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k
        )
