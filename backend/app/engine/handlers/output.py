"""
Output Node Handler
Captures final output from upstream node.
Author: Gnaneshwar Gopu
"""

from app.schemas.node import Node
from app.schemas.execution import ExecutionContext
from app.engine.registry import register_node_handler


@register_node_handler("output")
def handle_output_node(node: Node, context: ExecutionContext) -> ExecutionContext:
    previous = list(context.data.values())[-1]
    context.data["output"] = previous
    return context
