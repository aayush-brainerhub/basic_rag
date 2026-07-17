from langgraph.graph import START, END, StateGraph
from app.graph.state import AgentState
from app.graph.nodes import (
    retrieve,
    rerank,
    generate,
    check_intent,
    execute_tool
)


def route_decision(state: AgentState) -> str:
    """Reads state['route'] to decide which branch to execute next."""
    if state.get("route") == "tool":
        return "execute_tool"
    return "retrieve"


# Define the StateGraph workflow
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("check_intent", check_intent)
workflow.add_node("execute_tool", execute_tool)
workflow.add_node("retrieve", retrieve)
workflow.add_node("rerank", rerank)
workflow.add_node("generate", generate)

# Construct flow / edges
workflow.add_edge(START, "check_intent")

# Add conditional edge routing based on check_intent node output
workflow.add_conditional_edges(
    "check_intent",
    route_decision,
    {
        "execute_tool": "execute_tool",
        "retrieve": "retrieve"
    }
)

# Tool flow ends after execution
workflow.add_edge("execute_tool", END)

# RAG flow edges
workflow.add_edge("retrieve", "rerank")
workflow.add_edge("rerank", "generate")
workflow.add_edge("generate", END)

# Compile the workflow
app = workflow.compile()

