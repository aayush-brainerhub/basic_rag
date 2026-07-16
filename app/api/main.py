import os
import sys
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# Add the project root to python path to avoid import errors when running main.py directly
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.config import settings
from app.ingestion.vector_store import ingest_documents_pipeline
from app.graph.graph import app as graph_app

api = FastAPI(
    title="RAG LangGraph Service",
    description="A modular RAG pipeline using LangGraph, LangChain, and FastAPI.",
    version="1.0.0"
)

class QueryRequest(BaseModel):
    question: str

class DocumentResponse(BaseModel):
    page_content: str
    metadata: dict

class QueryResponse(BaseModel):
    question: str
    answer: str
    sources: List[DocumentResponse]

@api.post("/ingest", summary="Run ingestion pipeline")
async def run_ingestion():
    """
    Ingests all files found in the data/documents folder into Chroma.
    """
    try:
        chunks_count = ingest_documents_pipeline()
        return {"status": "success", "message": f"Successfully ingested {chunks_count} chunks."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {str(e)}")

@api.post("/chat", response_model=QueryResponse, summary="Query RAG pipeline")
async def chat(request: QueryRequest):
    """
    Passes the query to the LangGraph RAG pipeline and returns the output.
    """
    try:
        inputs = {"question": request.question}
        result = graph_app.invoke(inputs)
        
        sources = []
        if "documents" in result:
            for doc in result["documents"]:
                sources.append(
                    DocumentResponse(
                        page_content=doc.page_content,
                        metadata=doc.metadata
                    )
                )
                
        return QueryResponse(
            question=request.question,
            answer=result.get("generation", "No answer generated."),
            sources=sources
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Query execution failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.api.main:api", host=settings.HOST, port=settings.PORT, reload=True)
