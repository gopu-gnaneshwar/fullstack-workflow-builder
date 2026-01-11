from typing import List


def chunk_text(
    texts: List[str],
    chunk_size: int = 500,
    overlap: int = 50
) -> List[str]:
    chunks = []

    for text in texts:
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunks.append(text[start:end])
            start = end - overlap

    return chunks
