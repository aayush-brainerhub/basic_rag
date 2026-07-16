from langgraph.graph import START, END, StateGraph
from app.graph.state import AgentState
from app.graph.nodes import retrieve, rerank, generate

# Define the StateGraph workflow
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("retrieve", retrieve)
workflow.add_node("rerank", rerank)
workflow.add_node("generate", generate)

# Construct flow / edges
workflow.add_edge(START, "retrieve")
workflow.add_edge("retrieve", "rerank")
workflow.add_edge("rerank", "generate")
workflow.add_edge("generate", END)

# Compile the workflow
app = workflow.compile()
