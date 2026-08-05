
from langchain_core.tools import tool
from datetime import datetime
import math

@tool
def get_weather(city: str) -> str:
    """Gets the current weather for a given city/location."""
    print(f"--- WEATHER TOOL CALLED FOR {city} ---")
    # Simple, clear mock weather response
    return f"The current weather in {city} is sunny and 22°C (72°F) with a light breeze."

@tool
def get_current_time(timezone: str) -> str:
    """Gets the current Time."""
    print(f"--- Current time TOOL CALLED FOR {timezone} ---")
    now = datetime.now()
    print("Current date and time:", now)
    # Simple, clear mock weather response
    return now

import ast
import operator

def safe_eval(node):
    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }
    
    if isinstance(node, ast.Num):  # Python < 3.8
        return node.n
    elif isinstance(node, ast.Constant):  # Python >= 3.8
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError(f"Unsupported constant type: {type(node.value)}")
    elif isinstance(node, ast.BinOp):
        op_type = type(node.op)
        if op_type not in operators:
            raise ValueError(f"Unsupported binary operator: {op_type.__name__}")
        left = safe_eval(node.left)
        right = safe_eval(node.right)
        return operators[op_type](left, right)
    elif isinstance(node, ast.UnaryOp):
        op_type = type(node.op)
        if op_type not in operators:
            raise ValueError(f"Unsupported unary operator: {op_type.__name__}")
        operand = safe_eval(node.operand)
        return operators[op_type](operand)
    else:
        raise ValueError(f"Unsupported expression node: {type(node).__name__}")

@tool
def calculator(expression: str) -> str:
    """
    Evaluate a mathematical expression. The input must be a pure numeric expression 
    containing only numbers and operators (e.g. '2 + 2', '100 / 5'). Do not call this tool 
    for text queries, business metrics, variables, or names (e.g. 'company_revenue').
    """
    try:
        expr_clean = expression.strip()
        node = ast.parse(expr_clean, mode="eval")
        result = safe_eval(node.body)
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"

    
