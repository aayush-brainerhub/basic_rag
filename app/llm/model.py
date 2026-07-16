from langchain_groq import ChatGroq

from app.config import settings


def get_llm():

    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        api_key=settings.GROQ_API_KEY,
    )