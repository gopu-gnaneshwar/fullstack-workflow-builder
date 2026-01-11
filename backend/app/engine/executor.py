"""
Workflow Executor
Executes workflow using topological ordering and registry-based handlers.
Author: Gnaneshwar Gopu
"""

from app.schemas.workflow import Workflow
from app.schemas.execution import ExecutionContext
from app.engine.dag import WorkflowDAG
from app.engine.registry import get_node_handler


class WorkflowExecutor:
    def __init__(self, workflow: Workflow):
        self.workflow = workflow
        self.context = ExecutionContext(workflow_id=workflow.id, data=[])

    def execute(self) -> ExecutionContext:
        dag = WorkflowDAG(self.workflow)
        order = dag.topological_sort()
        node_map = {node.id: node for node in self.workflow.nodes}

        for node_id in order:
            node = node_map[node_id]
            handler = get_node_handler(node.type)

            try:
                self.context = handler(node, self.context)
            except Exception as e:
                self.context.errors.append(f"{node.id}: {str(e)}")

        return self.context
