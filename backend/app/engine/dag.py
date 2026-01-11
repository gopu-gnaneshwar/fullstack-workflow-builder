"""
Module: dag.py
Purpose: DAG construction and validation for workflow execution.
Author: Gnaneshwar Gopu
Date: 2026-01-10
"""

from typing import List, Dict, Set
from app.schemas.workflow import Workflow
from app.schemas.node import Node
from app.schemas.edge import Edge


class WorkflowDAG:
    """
    Converts a workflow into a directed graph and provides validation
    including cycle detection, orphan node check, and execution ordering.
    """

    def __init__(self, workflow: Workflow):
        self.workflow = workflow
        self.adj_list: Dict[str, List[str]] = {}
        self.incoming: Dict[str, int] = {}

        self.node_ids = {node.id for node in self.workflow.nodes}
        self.build()

    def build(self):
        """
        Builds adjacency list and incoming edge map.
        Validates node and edge integrity.
        """
        for node in self.workflow.nodes:
            self.adj_list[node.id] = []
            self.incoming[node.id] = 0

        for edge in self.workflow.edges:
            src = edge.source
            tgt = edge.target

            # Validate edge endpoints
            if src not in self.node_ids or tgt not in self.node_ids:
                raise ValueError(f"Invalid edge: {src} → {tgt} uses undefined node(s).")

            # Prevent self-loops
            if src == tgt:
                raise ValueError(f"Invalid edge: {src} cannot point to itself.")

            self.adj_list[src].append(tgt)
            self.incoming[tgt] += 1

    def topological_sort(self) -> List[str]:
        """
        Performs Kahn's algorithm for topological sorting.
        Raises error if cycle is detected.
        Returns ordered list of node IDs.
        """
        order = []
        zero_in = [nid for nid, deg in self.incoming.items() if deg == 0]

        while zero_in:
            current = zero_in.pop(0)
            order.append(current)

            for neighbor in self.adj_list[current]:
                self.incoming[neighbor] -= 1
                if self.incoming[neighbor] == 0:
                    zero_in.append(neighbor)

        if len(order) != len(self.workflow.nodes):
            raise ValueError("Workflow contains a cycle or unreachable nodes.")

        return order
