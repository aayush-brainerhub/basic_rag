from app.graph.state import AgentState
from app.retrieval.retriever import Retriever
from app.retrieval.reranker import rerank_documents
from app.retrieval.prompt import get_prompt
from app.llm.model import get_llm

def retrieve(state: AgentState) -> dict:
    """
    Retrieve documents based on the question.
    """
    print("---RETRIEVE---")
    question = state["question"]
    retriever = Retriever()
    documents = retriever.retrieve(question)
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
    prompt = get_prompt()
    chain = prompt | llm
    
    generation = chain.invoke({"context": context, "question": question})
    
    # LangChain LLMs return an AIMessage object. Extract the content.
    if hasattr(generation, "content"):
        generation_text = generation.content
    else:
        generation_text = str(generation)
        
    return {"generation": generation_text}


def check_intent(state: AgentState) -> dict:
    """
    Analyzes the query using the LLM with bound tools to decide whether
    to route to a tool execution or standard RAG pipeline.
    """
    print("---CHECK INTENT---")
    question = state["question"]
    
    # Initialize the model and bind all available tools
    llm = get_llm()
    from app.tools import get_weather, get_current_time, calculator
    llm_with_tools = llm.bind_tools([get_weather, get_current_time, calculator])
    
    response = llm_with_tools.invoke(question)
    
    if response.tool_calls:
        print(f"[Intent] Tool call detected: {response.tool_calls}")
        return {
            "route": "tool",
            "tool_calls": response.tool_calls
        }
    else:
        print("[Intent] No tool calls, routing to RAG workflow.")
        return {
            "route": "rag",
            "tool_calls": []
        }


def execute_tool(state: AgentState) -> dict:
    """
    Executes the detected tool calls and writes the result to the generation state.
    """
    print("---EXECUTE TOOL---")
    tool_calls = state.get("tool_calls", [])
    if not tool_calls:
        return {"generation": "No tool was called."}
        
    from app.tools import get_weather, get_current_time, calculator
    
    tools_map = {
        "get_weather": get_weather,
        "get_current_time": get_current_time,
        "calculator": calculator
    }
    
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]
        if tool_name in tools_map:
            result = tools_map[tool_name].invoke(tool_args)
            results.append(str(result))
        else:
            results.append(f"Tool {tool_name} is not supported.")
            
    generation = "\n\n".join(results)
    return {"generation": generation}

