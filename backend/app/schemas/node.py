from enum import Enum
from typing import Dict, Any, Optional
from pydantic import BaseModel


class NodeType(str, Enum):
    INPUT = "input"
    KNOWLEDGE = "knowledge"
    LLM = "llm"
    OUTPUT = "output"


class NodeConfig(BaseModel):
    """
    Generic configuration holder.
    Specific nodes interpret keys differently.
    """
    params: Dict[str, Any] = {}


class Node(BaseModel):
    id: str
    type: NodeType
    name: Optional[str] = None
    config: NodeConfig
