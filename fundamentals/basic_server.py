
"""
Basic MCP Server
----------------
A foundational MCP server demonstrating:
- FastMCP server initialization
- Custom tool registration
- Input validation
- Structured tool outputs
- Error handling

Run:
    python basic_server.py
"""

import math
from mcp.server.fastmcp import FastMCP


# Initialize MCP server
mcp = FastMCP(
    name="Basic MCP Server"
)


# Tool 1: Basic arithmetic
@mcp.tool()
def calculate(operation: str, a: float, b: float) -> dict:
    """
    Perform basic arithmetic operations.

    Args:
        operation: add, subtract, multiply, or divide.
        a: First operand.
        b: Second operand.

    Returns:
        A dictionary containing the operation and result.
    """

    operations = {
        "add": lambda: a + b,
        "subtract": lambda: a - b,
        "multiply": lambda: a * b,
        "divide": lambda: a / b,
    }

    operation = operation.lower().strip()

    if operation not in operations:
        raise ValueError(
            f"Unsupported operation: {operation}"
        )

    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Inputs must be finite numbers.")

    if operation == "divide" and b == 0:
        raise ValueError("Division by zero is not allowed.")

    result = operations[operation]()

    return {
        "operation": operation,
        "operands": [a, b],
        "result": result
    }


# Tool 2: Text analysis
@mcp.tool()
def analyze_text(text: str) -> dict:
    """
    Analyze a text string and return basic statistics.

    Args:
        text: Input text to analyze.

    Returns:
        Character count, word count, and sentence count.
    """

    if not text.strip():
        raise ValueError("Text cannot be empty.")

    words = text.split()

    sentences = sum(
        text.count(punctuation)
        for punctuation in [".", "!", "?"]
    )

    return {
        "character_count": len(text),
        "word_count": len(words),
        "sentence_count": sentences,
        "average_word_length": (
            round(
                sum(len(word) for word in words) / len(words),
                2
            )
            if words else 0
        )
    }


# Tool 3: Server information
@mcp.tool()
def get_server_info() -> dict:
    """
    Return basic information about this MCP server.
    """

    return {
        "server_name": "Basic MCP Server",
        "version": "1.0.0",
        "status": "running",
        "available_tools": [
            "calculate",
            "analyze_text",
            "get_server_info"
        ]
    }


# Start MCP server
if __name__ == "__main__":
    mcp.run(transport="stdio")
