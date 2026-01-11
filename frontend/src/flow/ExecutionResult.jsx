function ExecutionResult({ execution }) {
  if (!execution) return null;

  return (
    <div style={{ padding: "16px", marginTop: "16px" }}>
      <h3>Execution Results</h3>
      {execution.map((item, idx) => (
        <div
          key={idx}
          style={{
            background: "#f5f5f5",
            padding: "12px",
            marginBottom: "10px",
            borderLeft: "4px solid #222",
          }}
        >
          <strong>{item.node_id}</strong>
          <pre style={{ whiteSpace: "pre-wrap" }}>{JSON.stringify(item.output, null, 2)}</pre>
        </div>
      ))}
    </div>
  );
}

export default ExecutionResult;
