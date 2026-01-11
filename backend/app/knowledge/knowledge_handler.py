"""
Module: knowledge_handler.py
Purpose: Handles Knowledge node execution. Retrieves context using vector DB.
Author: Gnaneshwar Gopu
Date: 2026-01-10
"""

from app.schemas.node import Node
from app.schemas.execution import ExecutionContext
from app.knowledge.retriever import KnowledgeRetriever


def knowledge_node_handler(node: Node, context: ExecutionContext) -> ExecutionContext:
    """
    Processes a KnowledgeBase node.
    Retrieves relevant chunks from vector DB using current query as embedding.
    """

    params = node.config.params or {}
    query = params.get("query") or params.get("prompt")

    if not query:
        raise ValueError(
            f"Knowledge node {node.id} is missing 'query' or 'prompt' in config.params"
        )

    retriever = KnowledgeRetriever()
    retrieved_context = retriever.retrieve(query)

    context.data[node.id] = retrieved_context
    return context
