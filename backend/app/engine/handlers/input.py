"""
Input Node Handler
Receives initial user prompt.
Author: Gnaneshwar Gopu
"""

from app.schemas.node import Node
from app.schemas.execution import ExecutionContext
from app.engine.registry import register_node_handler


@register_node_handler("input")
def handle_input_node(node: Node, context: ExecutionContext) -> ExecutionContext:
    text = node.config.params.get("text", "").strip()
    if not text:
        raise ValueError("Input node missing text")

    context.data[node.id] = {"text": text}
    return context
