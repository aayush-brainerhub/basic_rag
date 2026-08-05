import os
from langchain_chroma import Chroma

from app.config import settings
from app.ingestion.embedder import EmbeddingService
from app.ingestion.loader import load_documents
from app.ingestion.splitter import split_documents


class VectorStore:

    def __init__(self):
        self.embedding = EmbeddingService().get_embedding_model()

        self.db = Chroma(
            collection_name="company_docs",
            embedding_function=self.embedding,
            persist_directory=settings.CHROMA_DB_DIR,
        )

    def add_documents(self, documents):
        self.db.add_documents(documents)

    def get_vector_store(self):
        return self.db


def get_vector_store():
    return VectorStore().get_vector_store()


def ingest_documents_pipeline() -> int:
    """
    Ingests all files found in settings.DOCUMENTS_DIR (default: ./data/documents)
    into Chroma DB after splitting them into chunks.
    """
    docs_dir = settings.DOCUMENTS_DIR
    if not os.path.exists(docs_dir):
        os.makedirs(docs_dir)
        print(f"Created documents directory at: {docs_dir}")
        return 0

    vector_store = VectorStore()
    total_chunks = 0

    for filename in os.listdir(docs_dir):
        file_path = os.path.join(docs_dir, filename)
        if os.path.isdir(file_path):
            continue

        try:
            if filename.lower().endswith((".pdf", ".txt", ".md", ".json")):
                print(f"Loading and processing document: {filename}")
                documents = load_documents(file_path)
                if not documents:
                    print(f"No content found in {filename}")
                    continue
                chunks = split_documents(documents)
                vector_store.add_documents(chunks)
                total_chunks += len(chunks)
                print(f"Indexed {len(chunks)} chunks from {filename}")
        except Exception as e:
            print(f"Failed to ingest file {filename}: {e}")

    return total_chunks