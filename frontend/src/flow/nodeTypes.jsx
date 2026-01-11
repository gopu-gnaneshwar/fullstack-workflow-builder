import { NodeType } from "../types/node";

export const FLOW_NODE_TYPES = {
  [NodeType.INPUT]: ({ data }) => (
    <div>
      <strong>Input</strong>
      <p>{data?.label}</p>
    </div>
  ),

  [NodeType.LLM]: ({ data }) => (
    <div>
      <strong>LLM</strong>
      <p>{data?.label}</p>
    </div>
  ),

  [NodeType.OUTPUT]: ({ data }) => (
    <div>
      <strong>Output</strong>
      <p>{data?.label}</p>
    </div>
  ),

  [NodeType.KNOWLEDGE]: ({ data }) => (
    <div>
      <strong>Knowledge</strong>
      <p>{data?.label}</p>
    </div>
  ),

  [NodeType.DELAY]: ({ data }) => (
    <div>
      <strong>Delay</strong>
      <p>{data?.label}</p>
    </div>
  )
};
