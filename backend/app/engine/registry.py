"""
Node Handler Registry
Registers and retrieves node execution handlers by type.
Author: Gnaneshwar Gopu
"""

from typing import Callable, Dict
from app.schemas.node import NodeType

_registry: Dict[NodeType, Callable] = {}


def register_node_handler(node_type: NodeType):
    """
    Decorator to register a handler function for a given node type.
    """
    def decorator(func: Callable):
        _registry[node_type] = func
        return func
    return decorator


def get_node_handler(node_type: NodeType) -> Callable:
    if node_type not in _registry:
        raise ValueError(f"No handler registered for node type: {node_type}")
    return _registry[node_type]
