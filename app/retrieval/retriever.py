from app.ingestion.vector_store import VectorStore


class Retriever:

    def __init__(self):
        vector_store = VectorStore()

        self.retriever = vector_store.get_vector_store().as_retriever(
            search_type="similarity",
            search_kwargs={
                "k": 3
            }
        )

    def retrieve(self, query: str):
        return self.retriever.invoke(query)


def get_retriever():
    return Retriever().retriever