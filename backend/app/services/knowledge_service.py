"""
Knowledge Service
Handles upload, empty-PDF check, and ingestion fallback.
Author: Gnaneshwar Gopu
"""

from pathlib import Path
from uuid import uuid4
import shutil

from fastapi import UploadFile
from app.utils.sanitization import sanitize_filename
from app.knowledge.pipeline import IngestionPipeline
from app.core.exception import UploadValidationError, VectorStoreError


def process_pdf_upload(file: UploadFile) -> dict:
    if not file or not file.filename:
        raise UploadValidationError("No file uploaded.")

    safe_name = sanitize_filename(file.filename)
    file_path = Path("tmp") / f"{uuid4().hex}_{safe_name}"
    file_path.parent.mkdir(exist_ok=True)

    with file_path.open("wb") as f:
        shutil.copyfileobj(file.file, f)

    pipeline = IngestionPipeline()
    try:
        chunks = pipeline.ingest_pdf(str(file_path))
        if not chunks:
            raise UploadValidationError("Uploaded PDF is empty or unreadable.")
    except Exception as e:
        raise VectorStoreError(f"Ingestion failed: {str(e)}")

    return {"filename": file_path.name, "chunks_stored": len(chunks)}
