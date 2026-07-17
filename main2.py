from app.ingestion.ingest import IngestionPipeline
from app.ingestion.schemas import IngestionRequest

pipeline = IngestionPipeline()

request = IngestionRequest(
    file_path="data/documents/company.pdf"
)

count = pipeline.ingest(request)

print(f"Indexed {count} chunks")