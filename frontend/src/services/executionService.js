export async function runWorkflow(workflow) {
  const response = await fetch("http://127.0.0.1:8000/workflow/execute", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(workflow),
  });

  if (!response.ok) {
    throw new Error("Execution failed");
  }

  return await response.json(); // [{ node_id, output }]
}
