import { useState } from "react";
import WorkflowCanvas from "../flow/WorkflowCanvas";
import KnowledgeUploader from "../flow/KnowledgeUploader";

function Dashboard() {
  const [fileUploaded, setFileUploaded] = useState(false);

  return (
    <div style={{ padding: "16px" }}>
      <h1>Dashboard</h1>

      <KnowledgeUploader onUploadSuccess={() => setFileUploaded(true)} />

      <WorkflowCanvas />
    </div>
  );
}

export default Dashboard;
