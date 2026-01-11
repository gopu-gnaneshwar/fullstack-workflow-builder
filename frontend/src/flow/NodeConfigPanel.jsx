function NodeConfigPanel({ selectedNode, updateNodeParams }) {
  if (!selectedNode) return <p>Select a node to configure</p>;

  const { type, params = {} } = selectedNode.data;

  const handleParamChange = (e) => {
    const { name, value } = e.target;
    updateNodeParams(selectedNode.id, { ...params, [name]: value });
  };

  return (
    <div>
      <h4>{type.toUpperCase()} Node Config</h4>
      {type === "input" && (
        <div>
          <label>Text: </label>
          <input
            name="text"
            value={params.text || ""}
            onChange={handleParamChange}
          />
        </div>
      )}
      {type === "llm" && (
        <div>
          <label>Prompt: </label>
          <textarea
            name="prompt"
            value={params.prompt || ""}
            onChange={handleParamChange}
          />
        </div>
      )}
      {type === "output" && <p>No configuration needed.</p>}
      {type === "knowledge" && <p>Uses uploaded knowledgebase.</p>}
    </div>
  );
}

export default NodeConfigPanel;
