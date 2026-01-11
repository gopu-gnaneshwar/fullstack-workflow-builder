from fastapi import APIRouter
from app.schemas.workflow import Workflow

router = APIRouter(prefix="/workflows", tags=["Workflows"])


@router.post("/")
def submit_workflow(workflow: Workflow):
    """
    Accepts and validates a workflow definition.
    Persistence is optional and handled elsewhere.
    """
    return {
        "status": "accepted",
        "workflow_id": workflow.id
    }
