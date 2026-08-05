from calc.node import calculate
from calc.state import CalculatorState

from langgraph.graph import StateGraph,START, END

builder = StateGraph(CalculatorState)

builder.add_node("calculate",calculate)

builder.add_edge(START,"calculate")

builder.add_edge("calculate",END)

app = builder.compile()

response = app.invoke({"expression": "2+2"})

print(response)
