from langchain_core.tools import tool


@tool
def add(a: int, b: int) -> int:
    """Add two integers and return the sum."""
    return a + b


@tool
def subtract(a: int, b: int) -> int:
    """Subtract b from a and return the result."""
    return a - b


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers and return the product."""
    return a * b


@tool
def calculate_tip(total_bill: float, tip_percent: float) -> float:
    """Calculate the tip amount for a bill and percentage."""
    return total_bill * tip_percent * 0.01


ARITHMETIC_TOOLS = [add, subtract, multiply]
ALL_TOOLS = [add, subtract, multiply, calculate_tip]
TOOL_MAP = {tool.name: tool for tool in ALL_TOOLS}
