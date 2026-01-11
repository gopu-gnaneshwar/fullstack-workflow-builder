export class WorkflowMetadata {
  constructor({ name, description = null, version = "1.0" }) {
    this.name = name;
    this.description = description;
    this.version = version;
  }
}

export class Edge {
  constructor({ source, target }) {
    this.source = source;
    this.target = target;
  }
}

export class Workflow {
  constructor({ id, metadata, nodes, edges }) {
    this.id = id;
    this.metadata = metadata;
    this.nodes = nodes;
    this.edges = edges;
  }
}
