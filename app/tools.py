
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

@tool
def calculator(expression: str):
    """
    Evaluate a mathematical expression safely using eval().
    """

    # Allowed functions and constants
    allowed_names = {
        "abs": abs,
        "round": round,
        "min": min,
        "max": max,
        "pow": pow,
        "sum": sum,
        "math": math,
    }

    try:
        result = eval(
            expression,
            {"__builtins__": {}},  # Disable built-in functions
            allowed_names,
        )
        return result
    except Exception as e:
        return f"Error: {e}"

    
