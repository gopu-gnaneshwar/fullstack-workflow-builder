import { NodeType } from "../types/node";

export function isValidConnection({ source, target, nodes }) {
  if (!source || !target) return false;
  if (source === target) return false;

  const sourceNode = nodes.find((n) => n.id === source);
  const targetNode = nodes.find((n) => n.id === target);

  if (!sourceNode || !targetNode) return false;

  const invalidPairs = [
    [NodeType.OUTPUT, NodeType.INPUT],
    [NodeType.OUTPUT, NodeType.LLM],
    [NodeType.LLM, NodeType.INPUT],
    [NodeType.OUTPUT, NodeType.OUTPUT],
    [NodeType.INPUT, NodeType.INPUT]
  ];

  const pair = [sourceNode.type, targetNode.type];

  return !invalidPairs.some(
    ([invalidSource, invalidTarget]) =>
      pair[0] === invalidSource && pair[1] === invalidTarget
  );
}
