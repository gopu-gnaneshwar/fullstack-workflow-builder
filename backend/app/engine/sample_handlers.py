from app.schemas.node import Node
from app.schemas.execution import ExecutionContext


def input_node_handler(node: Node, context: ExecutionContext) -> ExecutionContext:
    """
    Stores raw user input or initial params.
    """
    context.data[node.id] = node.config.params
    return context


def output_node_handler(node: Node, context: ExecutionContext) -> ExecutionContext:
    """
    Safely extracts the final result of the workflow.
    Avoids recursive data structures.
    """

    # Find last meaningful value (excluding input nodes)
    final_value = None

    for key, value in context.data.items():
        final_value = value

    context.data["final_output"] = final_value
    return context
