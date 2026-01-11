"""
Module: main.py
Purpose: FastAPI app initialization and route registration.
Author: Gnaneshwar Gopu
Date: 2026-01-10
"""

from fastapi import FastAPI
from app.core.config import settings
from app.api.routes.health import router as health_router
from app.api.routes.workflow import router as workflow_router
from app.api.routes.execution import router as execution_router
from app.api.routes.knowledge import router as knowledge_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)

# Route registration
app.include_router(health_router)
app.include_router(workflow_router)
app.include_router(execution_router)
app.include_router(knowledge_router)


@app.get("/")
def root():
    return {"status": "Backend running"}
