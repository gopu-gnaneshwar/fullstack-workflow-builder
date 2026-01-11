import React from "react";
import { NodeType } from "../types/node";

export default function NodeConfigPanel({ selectedNode, onChange }) {
  if (!selectedNode) return null;

  const config = selectedNode.data.config || {};
  const params = config.params || {};

  const updateParam = (key: string, value: any) => {
    onChange({
      ...selectedNode,
      data: {
        ...selectedNode.data,
        config: {
          ...config,
          params: {
            ...params,
            [key]: value
          }
        }
      }
    });
  };

  return (
    <div style={{ padding: "1rem", borderTop: "1px solid #ddd" }}>
      <h3>Configure Node: {selectedNode.type}</h3>

      {selectedNode.type === NodeType.INPUT && (
        <div>
          <label>Input Text</label>
          <input
            value={params.text || ""}
            onChange={(e) => updateParam("text", e.target.value)}
          />
        </div>
      )}

      {selectedNode.type === NodeType.LLM && (
        <div>
          <label>Prompt</label>
          <input
            value={params.prompt || ""}
            onChange={(e) => updateParam("prompt", e.target.value)}
          />
        </div>
      )}

      {selectedNode.type === NodeType.DELAY && (
        <div>
          <label>Delay (seconds)</label>
          <input
            type="number"
            min={0}
            value={params.seconds || 0}
            onChange={(e) =>
              updateParam("seconds", parseInt(e.target.value, 10))
            }
          />
        </div>
      )}
    </div>
  );
}
