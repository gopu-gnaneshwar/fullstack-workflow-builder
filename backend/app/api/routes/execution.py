from fastapi import APIRouter, Depends
from app.schemas.workflow import Workflow
from app.schemas.execution import ExecutionContext
from app.api.deps import get_executor

router = APIRouter(prefix="/execute", tags=["Execution"])


@router.post("/", response_model=ExecutionContext)
def execute_workflow(
    workflow: Workflow,
    executor = Depends(get_executor)
):
    return executor.execute(workflow)
