"""
LLM Node Handler
Uses LLM service and attaches metadata.
Author: Gnaneshwar Gopu
"""

from app.schemas.node import Node
from app.schemas.execution import ExecutionContext
from app.services.llm_service import run_llm_node
from app.engine.registry import register_node_handler


@register_node_handler("llm")
def handle_llm_node(node: Node, context: ExecutionContext) -> ExecutionContext:
    return run_llm_node(node, context)
