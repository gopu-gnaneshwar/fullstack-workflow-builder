"""
Module: deps.py
Purpose: Dependency injector that builds the workflow executor with handlers.
Author: Gnaneshwar Gopu
Date: 2026-01-08
"""

from app.engine.executor import WorkflowExecutor
from app.engine.sample_handlers import input_node_handler, output_node_handler
from app.llm.llm_handler import llm_node_handler
from app.knowledge.knowledge_handler import knowledge_node_handler


def get_executor() -> WorkflowExecutor:
    """
    Builds and returns a WorkflowExecutor instance with registered handlers.
    """
    registry = NodeRegistry()

    # Register all supported node types
    registry.register("input", input_node_handler)
    registry.register("knowledge", knowledge_node_handler)
    registry.register("llm", llm_node_handler)
    registry.register("output", output_node_handler)

    return WorkflowExecutor(registry)
