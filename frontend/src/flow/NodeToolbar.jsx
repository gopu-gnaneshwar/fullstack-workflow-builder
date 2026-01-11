import { NodeType } from "../types/node";

function NodeToolbar({ setNodes }) {
  const addNode = (type) => {
    const id = `${Date.now()}`;
    const node = {
      id,
      type,
      position: { x: Math.random() * 300, y: Math.random() * 300 },
      data: { label: `${type} node`, type },
    };
    setNodes((nds) => [...nds, node]);
  };

  return (
    <div style={{ marginBottom: "8px" }}>
      <button onClick={() => addNode(NodeType.INPUT)}>Add Input</button>
      <button onClick={() => addNode(NodeType.KNOWLEDGE)}>Add Knowledge</button>
      <button onClick={() => addNode(NodeType.LLM)}>Add LLM</button>
      <button onClick={() => addNode(NodeType.OUTPUT)}>Add Output</button>
    </div>
  );
}

export default NodeToolbar;
