import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader


class DocumentLoader:

    def load_pdf(self, file_path: str):
        print(file_path)
        loader = PyPDFLoader(file_path)
        return loader.load()

    def load_text(self, file_path: str):
        print(file_path)
        loader = TextLoader(file_path, encoding="utf-8")
        return loader.load()


def load_documents(file_path: str):
    loader = DocumentLoader()
    if file_path.lower().endswith(".pdf"):
        return loader.load_pdf(file_path)
    elif file_path.lower().endswith((".txt", ".md", ".json")):
        return loader.load_text(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_path}")