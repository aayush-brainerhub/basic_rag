from app.graph.state import AgentState
from app.retrieval.retriever import retrieve_documents
from app.retrieval.reranker import rerank_documents
from app.retrieval.prompt import RAG_PROMPT
from app.llm.model import get_llm

def retrieve(state: AgentState) -> dict:
    """
    Retrieve documents based on the question.
    """
    print("---RETRIEVE---")
    question = state["question"]
    documents = retrieve_documents(question)
    return {"documents": documents, "question": question}

def rerank(state: AgentState) -> dict:
    """
    Rerank retrieved documents.
    """
    print("---RERANK---")
    question = state["question"]
    documents = state["documents"]
    reranked_docs = rerank_documents(question, documents)
    return {"documents": reranked_docs, "question": question}

def generate(state: AgentState) -> dict:
    """
    Generate answer based on question and documents.
    """
    print("---GENERATE---")
    question = state["question"]
    documents = state["documents"]
    
    # Format documents into a single string for context
    context = "\n\n".join([doc.page_content for doc in documents])
    
    llm = get_llm()
    chain = RAG_PROMPT | llm
    
    generation = chain.invoke({"context": context, "question": question})
    
    # LangChain LLMs return an AIMessage object. Extract the content.
    if hasattr(generation, "content"):
        generation_text = generation.content
    else:
        generation_text = str(generation)
        
    return {"generation": generation_text}
