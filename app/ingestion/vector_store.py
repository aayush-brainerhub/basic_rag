from langchain_chroma import Chroma

from app.ingestion.embedder import EmbeddingService


class VectorStore:

    def __init__(self):
        self.embedding = EmbeddingService().get_embedding_model()

        self.db = Chroma(
            collection_name="company_docs",
            embedding_function=self.embedding,
            persist_directory="./vector_db",
        )

    def add_documents(self, documents):
        self.db.add_documents(documents)

    def get_vector_store(self):
        return self.db