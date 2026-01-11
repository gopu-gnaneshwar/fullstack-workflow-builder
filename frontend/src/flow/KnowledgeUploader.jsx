import { useState } from "react";
import { uploadKnowledgePDF } from "../services/knowledgeService";

function KnowledgeUploader() {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = async () => {
    if (!file) return;

    setLoading(true);
    setStatus(null);

    try {
      const result = await uploadKnowledgePDF(file);
      setStatus(`Uploaded successfully. Chunks added: ${result.chunks_added}`);
    } catch (err) {
      setStatus("Upload failed.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ marginBottom: "16px" }}>
      <input
        type="file"
        accept="application/pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button
        onClick={handleUpload}
        disabled={!file || loading}
        style={{ marginLeft: "8px" }}
      >
        {loading ? "Uploading..." : "Upload PDF"}
      </button>

      {status && (
        <p style={{ marginTop: "8px", color: "#374151" }}>
          {status}
        </p>
      )}
    </div>
  );
}

export default KnowledgeUploader;
