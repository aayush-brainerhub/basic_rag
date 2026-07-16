# RAG LangGraph Pipeline

A modular, extensible Retrieval-Augmented Generation (RAG) system built with **LangGraph**, **LangChain**, **FastAPI**, **Chroma DB**, and model providers like **Google GenAI** and **Groq**.

This repository contains a full pipeline to load documents (PDFs), split them into chunks, embed them using Google GenAI's embedding models, store them in a persistent Chroma vector database, and query them using state-of-the-art LLMs (e.g., Llama-3.3-70b via Groq).

---

## 📂 Project Structure

```text
├── app/
│   ├── api/
│   │   └── main.py          # FastAPI application exposing ingestion and query endpoints
│   ├── graph/
│   │   ├── graph.py         # LangGraph workflow definition (State Graph)
│   │   ├── nodes.py         # Execution nodes for RAG retrieval and generation
│   │   └── state.py         # Graph State definition
│   ├── ingestion/
│   │   ├── embedder.py      # Google GenAI embedding service configurations
│   │   ├── loader.py        # PDF document loader wrapping PyPDF
│   │   ├── splitter.py      # Text splitter using RecursiveCharacterTextSplitter
│   │   └── vector_store.py  # Persistent Chroma vector store interface
│   ├── llm/
│   │   └── model.py         # Groq Chat LLM configurations
│   ├── retrieval/
│   │   ├── prompt.py        # System and Human prompts templates
│   │   └── retriever.py     # Similarity search retrieval implementation
│   ├── config.py            # Global configuration loading and parsing (Pydantic Settings)
│   └── rag.py               # Orchestrator class for standalone RAG queries
├── data/
│   └── documents/           # Target directory for source PDFs
├── run_loader.py            # CLI script to load, chunk, and embed documents to Chroma
├── run_rag.py               # Interactive CLI script for querying the RAG pipeline
├── requirements.txt         # Pip dependency requirements
├── .env                     # Environment variables configuration (ignored by git)
└── .gitignore               # Git ignored file rules
```

---

## ⚡ Quick Start

### 1. Prerequisites
Ensure you have Python 3.10 or higher installed.

### 2. Installation
Clone the repository and set up a virtual environment:

```powershell
# Create a virtual environment
python -m venv venv

# Activate the virtual environment (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Install requirements
pip install -r requirements.txt
```

### 3. Environment Setup
Create a `.env` file in the root directory:

```env
# API Keys
GOOGLE_API_KEY=your_google_api_key_here
GROQ_API_KEY=your_groq_api_key_here

# Directory configs
CHROMA_DB_DIR=./vector_db
DOCUMENTS_DIR=./data/documents

# API host and port
PORT=8000
HOST=0.0.0.0
```

---

## 🚀 Running the Project

### A. standalone CLI Ingestion & Query

#### 1. Ingest Documents
Place your `.pdf` documents inside `data/documents/` (e.g. `company.pdf`). Then run the loader script to parse, split, embed, and store them:
```powershell
.\venv\Scripts\python.exe run_loader.py
```

#### 2. Run the Interactive RAG Session
Once the documents are ingested, you can query your pipeline interactively from the command line:
```powershell
.\venv\Scripts\python.exe run_rag.py
```

---

### B. running the FastAPI Web Server

You can expose the RAG pipeline as a REST API:
```powershell
.\venv\Scripts\python.exe -m app.api.main
```
FastAPI runs by default at `http://localhost:8000`.

#### Available Endpoints
* **`POST /ingest`**: Re-runs the ingestion pipeline dynamically on the current documents in the `documents` folder.
* **`POST /chat`**: Queries the LangGraph RAG pipeline.
  * **Payload**:
    ```json
    {
      "question": "Which technology are we using for frontend?"
    }
    ```
  * **Response**: Includes the generated answer alongside the list of source documents and pages referenced.
