import sys
from app.ingestion.loader import DocumentLoader
from app.ingestion.splitter import DocumentSplitter
from app.ingestion.vector_store import VectorStore
from app.retrieval.retriever import Retriever
# Reconfigure stdout to support UTF-8 characters on Windows consoles
sys.stdout.reconfigure(encoding='utf-8')

loader = DocumentLoader()
splitter = DocumentSplitter()
vector_store = VectorStore()
documents = loader.load_pdf("data/documents/company.pdf")


chunks = splitter.split_documents(documents)

vector_store.add_documents(chunks)

print(f"Stored {len(chunks)} chunks.")

retriever = Retriever()

results = retriever.retrieve(
    "which technology are we using for frontend?"
)

print(len(results))
# print(results)
for doc in results:
    print("=" * 50)
    print(doc.page_content)

# print(f"Total Pages: {len(documents)}")
# print("=" * 50)
# print(documents[0].page_content)
# print("=" * 50)
# print(documents[0].metadata)