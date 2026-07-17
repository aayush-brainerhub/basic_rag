from app.graph.graph import app as graph_app


class RAG:

    def ask(self, question: str):
        """
        Invokes the compiled StateGraph workflow, routing either to the 
        appropriate tool or execution of the RAG document-retrieval pipeline.
        """
        inputs = {"question": question}
        result = graph_app.invoke(inputs)
        return result.get("generation", "No answer generated.")