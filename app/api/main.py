import os
import sys
import logging
from fastapi import FastAPI, HTTPException, Security, Depends
from fastapi.security.api_key import APIKeyHeader
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from starlette.status import HTTP_401_UNAUTHORIZED

# Add the project root to python path to avoid import errors when running main.py directly
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.config import settings
from app.ingestion.vector_store import ingest_documents_pipeline
from app.graph.graph import app as graph_app

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

api = FastAPI(
    title="RAG LangGraph Service",
    description="A secure modular RAG pipeline using LangGraph, LangChain, and FastAPI.",
    version="1.0.0"
)

# CORS Middleware
origins = [o.strip() for o in settings.CORS_ORIGINS.split(",") if o.strip()]
api.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY_NAME = "X-API-Key"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

async def get_api_key(header_key: str = Depends(api_key_header)):
    if not settings.API_KEY or header_key != settings.API_KEY:
        raise HTTPException(
            status_code=HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API Key"
        )
    return header_key

class QueryRequest(BaseModel):
    question: str

class DocumentResponse(BaseModel):
    page_content: str
    metadata: dict

class QueryResponse(BaseModel):
    question: str
    answer: str
    sources: List[DocumentResponse]

@api.post("/ingest", summary="Run ingestion pipeline", dependencies=[Depends(get_api_key)])
async def run_ingestion():
    """
    Ingests all files found in the data/documents folder into Chroma.
    """
    try:
        chunks_count = ingest_documents_pipeline()
        return {"status": "success", "message": f"Successfully ingested {chunks_count} chunks."}
    except Exception as e:
        logger.exception("Ingestion execution failed")
        raise HTTPException(status_code=500, detail="Internal server error during ingestion.")

@api.post("/chat", response_model=QueryResponse, summary="Query RAG pipeline", dependencies=[Depends(get_api_key)])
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
        logger.exception("Query execution failed")
        raise HTTPException(status_code=500, detail="Internal server error during query execution.")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.api.main:api", host=settings.HOST, port=settings.PORT, reload=True)
