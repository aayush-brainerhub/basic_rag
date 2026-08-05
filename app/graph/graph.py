from langgraph.graph import START, END, StateGraph
from app.graph.state import AgentState
from app.graph.nodes import (
    retrieve,
    rerank,
    generate,
    check_intent,
    execute_tool,
    guard_input,
    guard_output
)


def route_decision(state: AgentState) -> str:
    """Reads state['route'] to decide which branch to execute next."""
    if state.get("route") == "tool":
        return "execute_tool"
    return "retrieve"


def route_input(state: AgentState) -> str:
    """Decides if the input query is safe to process."""
    if state.get("is_safe") is False:
        return END
    return "check_intent"


# Define the StateGraph workflow
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("guard_input", guard_input)
workflow.add_node("check_intent", check_intent)
workflow.add_node("execute_tool", execute_tool)
workflow.add_node("retrieve", retrieve)
workflow.add_node("rerank", rerank)
workflow.add_node("generate", generate)
workflow.add_node("guard_output", guard_output)

# Construct flow / edges
workflow.add_edge(START, "guard_input")

# Add conditional edge routing based on input check
workflow.add_conditional_edges(
    "guard_input",
    route_input,
    {
        END: END,
        "check_intent": "check_intent"
    }
)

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
workflow.add_edge("generate", "guard_output")
workflow.add_edge("guard_output", END)

# Compile the workflow
app = workflow.compile()

