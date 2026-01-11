import random
from openai import OpenAI
from app.core.config import settings


class EmbeddingClient:
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)

    def embed(self, texts: list[str]) -> list[list[float]]:
        try:
            response = self.client.embeddings.create(
                model="text-embedding-3-small",
                input=texts
            )
            return [item.embedding for item in response.data]

        except Exception as e:
            # Fallback: deterministic fake embeddings
            print(" OpenAI embedding failed, using fallback:", str(e))

            embeddings = []
            for text in texts:
                random.seed(len(text))
                embeddings.append([random.random() for _ in range(384)])

            return embeddings
