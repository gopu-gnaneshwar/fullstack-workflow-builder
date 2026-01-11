export async function uploadKnowledgePDF(file) {
  const formData = new FormData();
  formData.append("file", file);  

  try {
    const response = await fetch("http://127.0.0.1:8000/knowledge/upload", {
      method: "POST",
      body: formData,
      headers: {
        accept: "application/json",
        
      },
    });

    if (!response.ok) {
      throw new Error("Upload failed");
    }

    return await response.json(); // { message, file_id }
  } catch (err) {
    console.error("Upload error:", err);
    return null;
  }
}
