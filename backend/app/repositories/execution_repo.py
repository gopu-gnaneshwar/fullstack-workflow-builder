import uuid
from sqlalchemy.orm import Session
from app.db.models.execution import ExecutionModel
from app.schemas.execution import ExecutionContext


class ExecutionRepository:
    def __init__(self, db: Session):
        self.db = db

    def save(self, context: ExecutionContext) -> str:
        exec_id = str(uuid.uuid4())

        model = ExecutionModel(
            id=exec_id,
            workflow_id=context.workflow_id,
            result=context.dict()
        )

        self.db.add(model)
        self.db.commit()
        return exec_id
