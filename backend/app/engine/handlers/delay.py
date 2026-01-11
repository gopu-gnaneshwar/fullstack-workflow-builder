"""
Delay Node Handler
Pauses execution for a specified number of seconds.
Author: Gnaneshwar Gopu
"""

import time
from app.engine.registry import register_node_handler
from app.schemas.node import Node
from app.schemas.execution import ExecutionContext


@register_node_handler("delay")
def handle_delay_node(node: Node, context: ExecutionContext) -> ExecutionContext:
    seconds = int(node.config.params.get("seconds", 1))
    time.sleep(seconds)
    context.data[node.id] = {"delayed": f"{seconds}s pause"}
    return context
