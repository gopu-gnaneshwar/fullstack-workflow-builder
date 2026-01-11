# 🧠 Backend – Workflow Builder API

This is the backend API server for the Full-Stack Workflow Builder. It supports executing user-defined workflows using LLMs, PDFs, and vector search.

---

## 🚀 Features

- ✅ FastAPI backend with auto-generated Swagger docs
- ✅ Workflow execution using DAG (topological sort)
- ✅ Input / LLM / Knowledge / Output / Delay node support
- ✅ Embedding and retrieval from ChromaDB
- ✅ PDF ingestion (via PyMuPDF), chunking, and vector storage
- ✅ Execution metadata, LLM transparency, error logging
- ✅ Modular service-based architecture
- ✅ PostgreSQL support for workflows & logs
- ✅ Custom node handler registry (add your own types)
- ✅ Built-in sanitization & fallback logic

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **FastAPI** (API server)
- **SQLAlchemy** (PostgreSQL ORM)
- **ChromaDB** (vector store)
- **OpenAI** (LLM & embeddings)
- **PyMuPDF** (PDF text extraction)
- **Uvicorn** (dev server)
- **dotenv** (env config)

---

## 🏗️ Project Structure




---

## 🧪 Running Locally

### 1. Setup Environment

```bash
git clone https://github.com/your-repo/workflow-backend.git
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt


Run the Server
uvicorn app.main:app --reload


Then open:

Swagger UI → http://localhost:8000/docs

Test JSON payloads directly via /execute