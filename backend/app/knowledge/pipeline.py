"""
PDF Ingestion Pipeline
Loads, chunks, embeds, and stores documents into ChromaDB.
Author: Gnaneshwar Gopu
"""

import uuid
from app.knowledge.loader import load_pdf_text
from app.knowledge.chunker import chunk_text
from app.knowledge.vector_store import VectorStore
from app.knowledge.embeddings import EmbeddingClient


class IngestionPipeline:
    def __init__(self):
        self.store = VectorStore()
        self.embedder = EmbeddingClient()

    def ingest_pdf(self, file_path: str) -> int:
        texts = load_pdf_text(file_path)
        if not texts:
            raise ValueError("No text extracted from PDF")

        chunks = chunk_text(texts)
        if not chunks:
            raise ValueError("PDF could not be chunked")

        embeddings = self.embedder.embed(chunks)
        if not embeddings:
            raise RuntimeError("Embedding failed")

        ids = [str(uuid.uuid4()) for _ in chunks]

        self.store.add(
            ids=ids,
            embeddings=embeddings,
            documents=chunks
        )

        return len(chunks)
