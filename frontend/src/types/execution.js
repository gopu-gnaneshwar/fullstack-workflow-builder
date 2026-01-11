export class ExecutionContext {
  constructor({ workflow_id, current_node_id, data, errors }) {
    this.workflow_id = workflow_id;
    this.current_node_id = current_node_id;
    this.data = data;
    this.errors = errors;
  }
}
