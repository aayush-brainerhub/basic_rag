from langchain_core.tools import tool


@tool
def get_weather(city: str) -> str:
    """Gets the current weather for a given city/location."""
    print(f"--- WEATHER TOOL CALLED FOR {city} ---")
    # Simple, clear mock weather response
    return f"The current weather in {city} is sunny and 22°C (72°F) with a light breeze."
