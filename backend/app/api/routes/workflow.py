"""
Workflow Route
Exposes workflow execution API.
Author: Gnaneshwar Gopu
"""

from fastapi import APIRouter
from app.schemas.workflow import Workflow
from app.services.workflow_service import execute_workflow

router = APIRouter()


@router.post("/execute")
def run_workflow(workflow: Workflow):
    return execute_workflow(workflow)
