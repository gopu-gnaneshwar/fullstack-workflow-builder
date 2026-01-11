from sqlalchemy.orm import Session
from app.db.models.workflow import WorkflowModel
from app.schemas.workflow import Workflow


class WorkflowRepository:
    def __init__(self, db: Session):
        self.db = db

    def save(self, workflow: Workflow):
        model = WorkflowModel(
            id=workflow.id,
            workflow_metadata=workflow.metadata.dict(),
            nodes=[node.dict() for node in workflow.nodes],
            edges=[edge.dict() for edge in workflow.edges],
        )
        self.db.merge(model)
        self.db.commit()

    def get(self, workflow_id: str) -> Workflow | None:
        model = self.db.get(WorkflowModel, workflow_id)
        if not model:
            return None

        return Workflow(
            id=model.id,
            metadata=model.workflow_metadata,
            nodes=model.nodes,
            edges=model.edges
        )
