from typing import List, Optional
from pydantic import BaseModel

from app.schemas.node import Node
from app.schemas.edge import Edge


class WorkflowMetadata(BaseModel):
    name: str
    description: Optional[str] = None
    version: str = "1.0"


class Workflow(BaseModel):
    id: str
    metadata: WorkflowMetadata
    nodes: List[Node]
    edges: List[Edge]
