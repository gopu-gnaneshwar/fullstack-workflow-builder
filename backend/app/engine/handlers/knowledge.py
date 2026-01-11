"""
Knowledge Node Handler
Injects context from vector store (stub for now).
Author: Gnaneshwar Gopu
"""

from app.schemas.node import Node
from app.schemas.execution import ExecutionContext
from app.engine.registry import register_node_handler


@register_node_handler("knowledge")
def handle_knowledge_node(node: Node, context: ExecutionContext) -> ExecutionContext:
    query = node.config.params.get("prompt") or node.config.params.get("query")
    if not query:
        raise ValueError("Knowledge node missing prompt")

    context.data[node.id] = [f"Relevant context for query: {query}"]
    return context
