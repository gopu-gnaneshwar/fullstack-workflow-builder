from typing import Dict, Any, Optional
from pydantic import BaseModel


class ExecutionContext(BaseModel):
    """
    Runtime state passed between nodes during execution.
    """
    workflow_id: str
    current_node_id: Optional[str] = None
    data: Dict[str, Any] = {}
    errors: Optional[str] = None
