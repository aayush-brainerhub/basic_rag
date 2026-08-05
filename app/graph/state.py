from typing import List, TypedDict, Optional
from langchain_core.documents import Document

class AgentState(TypedDict):
    """
    Represents the state of our LangGraph agent.
    
    Attributes:
        question: The input query/question.
        documents: A list of retrieved document chunks.
        generation: The final answer produced by the LLM.
        route: The next node route decision ('tool' or 'rag').
    """
    question: str
    documents: List[Document]
    generation: str
    route: Optional[str]
    tool_calls: Optional[List[dict]]
    is_safe: Optional[bool]
    is_grounded: Optional[bool]

