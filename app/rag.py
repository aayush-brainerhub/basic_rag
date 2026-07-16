from app.llm.model import get_llm
from app.retrieval.prompt import get_prompt
from app.retrieval.retriever import Retriever


class RAG:

    def __init__(self):

        self.llm = get_llm()

        self.retriever = Retriever()

        self.prompt = get_prompt()

    def ask(self, question: str):

        docs = self.retriever.retrieve(question)

        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        prompt = self.prompt.invoke(
            {
                "context": context,
                "question": question,
            }
        )

        response = self.llm.invoke(prompt)

        return response.content