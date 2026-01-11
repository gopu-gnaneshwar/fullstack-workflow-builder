"""
Workflow Service
Validates and executes full workflow using DAG.
Author: Gnaneshwar Gopu
"""

from app.schemas.workflow import Workflow
from app.schemas.execution import ExecutionContext
from app.engine.dag import WorkflowDAG
from app.engine.registry import get_node_handler


def execute_workflow(workflow: Workflow) -> dict:
    dag = WorkflowDAG(workflow)
    ordered_node_ids = dag.topological_sort()
    context = ExecutionContext(workflow_id=workflow.id, data={})

    node_map = {node.id: node for node in workflow.nodes}

    for node_id in ordered_node_ids:
        node = node_map[node_id]
        handler = get_node_handler(node.type)
        context = handler(node, context)

    return {
        "workflow_id": workflow.id,
        "data": context.data,
        "errors": context.errors
    }
