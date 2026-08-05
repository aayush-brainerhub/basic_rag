from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    GOOGLE_API_KEY: Optional[str] = None
    GROQ_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    LLM_MODEL: str = "gpt-4o-mini"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    OLLAMA_BASE_URL: Optional[str] = "http://localhost:11434"
    CHROMA_DB_DIR: str = "./vector_db"
    DOCUMENTS_DIR: str = "./data/documents"
    PORT: int = 8000
    HOST: str = "0.0.0.0"
    API_KEY: Optional[str] = "default-secure-key"
    CORS_ORIGINS: str = "*"


settings = Settings()