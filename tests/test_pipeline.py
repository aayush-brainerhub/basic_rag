import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_imports():
    print("Testing imports...")
    try:
        from app.config import settings
        from app.llm.model import get_llm
        from app.ingestion.loader import load_documents
        from app.ingestion.splitter import split_documents
        from app.ingestion.embedder import get_embedding_model
        from app.ingestion.vector_store import get_vector_store
        from app.retrieval.retriever import get_retriever
        from app.graph.graph import app as graph_app
        print("✓ All modules imported successfully!")
    except Exception as e:
        print(f"✗ Import check failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_imports()
