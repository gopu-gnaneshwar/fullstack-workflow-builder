"""
Module: knowledge.py
Purpose: Handles PDF upload and vector storage.
Author: Gnaneshwar Gopu
Date: 2026-01-10
"""

from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
from pathlib import Path
from uuid import uuid4

from app.knowledge.pipeline import IngestionPipeline
from app.utils.sanitization import sanitize_filename

router = APIRouter(prefix="/knowledge", tags=["Knowledge"])


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """
    Accepts a PDF file, sanitizes filename, stores locally, and indexes with embeddings.
    """

    # Checks file is provided
    if not file or not file.filename:
        raise HTTPException(status_code=400, detail="No file uploaded.")

    try:
        safe_name = sanitize_filename(file.filename)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))

    # Saves the uploaded file
    file_path = Path("tmp") / f"{uuid4().hex}_{safe_name}"
    file_path.parent.mkdir(exist_ok=True)

    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Triggers ingestion pipeline (extract + embed)
    pipeline = IngestionPipeline()
    chunks = pipeline.ingest_pdf(str(file_path))

    return {"chunks_stored": chunks, "filename": str(file_path.name)}
