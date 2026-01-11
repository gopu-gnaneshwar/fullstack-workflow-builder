from pathlib import Path
from typing import List
import fitz  # PyMuPDF


def load_pdf_text(file_path: str) -> List[str]:
    doc = fitz.open(file_path)
    pages = []

    for page in doc:
        text = page.get_text().strip()
        if text:
            pages.append(text)

    return pages
