from app.ingestion.loader import DocumentLoader
from app.ingestion.splitter import DocumentSplitter
from app.ingestion.vector_store import VectorStore
from app.ingestion.schemas import IngestionRequest


class IngestionPipeline:

    def __init__(self):

        self.loader = DocumentLoader()

        self.splitter = DocumentSplitter()

        self.vector_store = VectorStore()

    def ingest(self, request: IngestionRequest):

        documents = self.loader.load_pdf(request.file_path)

        chunks = self.splitter.split_documents(documents)

        self.vector_store.add_documents(chunks)

        return len(chunks)