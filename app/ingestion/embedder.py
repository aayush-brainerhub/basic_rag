from langchain_google_genai import GoogleGenerativeAIEmbeddings
from app.config import settings


class EmbeddingService:

    def __init__(self):
        self.embedding_model = GoogleGenerativeAIEmbeddings(
            model="models/gemini-embedding-2",
            google_api_key=settings.GOOGLE_API_KEY,
        )

    def get_embedding_model(self):
        return self.embedding_model


def get_embedding_model():
    return EmbeddingService().get_embedding_model()