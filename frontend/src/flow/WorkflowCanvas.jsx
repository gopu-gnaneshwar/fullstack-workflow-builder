import React, { useCallback, useState } from "react";
import ReactFlow, {
  addEdge,
  Background,
  Controls,
  MiniMap,
  useNodesState,
  useEdgesState,
} from "reactflow";

import "reactflow/dist/style.css";
import NodeConfigPanel from "./NodeConfigPanel";
import { NodeType } from "../types/node";

const initialNodes = [];
const initialEdges = [];

let nodeId = 1;

function WorkflowCanvas() {
  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges);
  const [selected, setSelected] = useState(null);

  const onConnect = useCallback(
    (params) => setEdges((eds) => addEdge(params, eds)),
    [setEdges]
  );

  const addNode = (type) => {
    const newNode = {
      id: `${nodeId++}`,
      type: "default",
      position: { x: Math.random() * 250, y: Math.random() * 250 },
      data: {
        label: type.charAt(0).toUpperCase() + type.slice(1),
        type,
        params: {},
      },
    };
    setNodes((nds) => [...nds, newNode]);
  };

  const updateNodeParams = (id, newParams) => {
    setNodes((nds) =>
      nds.map((n) =>
        n.id === id ? { ...n, data: { ...n.data, params: newParams } } : n
      )
    );
  };

  return (
    <div style={{ display: "flex", height: "600px" }}>
      <div style={{ flex: 1 }}>
        <div style={{ marginBottom: "10px" }}>
          <button onClick={() => addNode(NodeType.INPUT)}>Add Input</button>
          <button onClick={() => addNode(NodeType.KNOWLEDGE)}>
            Add Knowledge
          </button>
          <button onClick={() => addNode(NodeType.LLM)}>Add LLM</button>
          <button onClick={() => addNode(NodeType.OUTPUT)}>Add Output</button>
        </div>

        <ReactFlow
          nodes={nodes}
          edges={edges}
          onNodesChange={onNodesChange}
          onEdgesChange={onEdgesChange}
          onConnect={onConnect}
          onNodeClick={(e, node) => setSelected(node)}
          fitView
        >
          <Background />
          <Controls />
          <MiniMap />
        </ReactFlow>
      </div>

      <div style={{ width: "300px", padding: "16px", borderLeft: "1px solid #ccc" }}>
        <NodeConfigPanel
          selectedNode={selected}
          updateNodeParams={updateNodeParams}
        />
      </div>
    </div>
  );
}

export default WorkflowCanvas;
