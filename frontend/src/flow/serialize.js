import { Workflow } from "../types/workflow";

export function serializeWorkflow({ nodes, edges }) {
  return new Workflow({
    id: crypto.randomUUID(),
    metadata: { name: "UI Workflow" },
    nodes: nodes.map((n) => ({
      id: n.id,
      type: n.type,
      config: { params: n.data || {} },
    })),
    edges: edges.map((e) => ({
      source: e.source,
      target: e.target,
    })),
  });
}
