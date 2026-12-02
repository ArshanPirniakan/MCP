
"""
Basic MCP Client
----------------
A foundational MCP client demonstrating:
- Connecting to a local MCP server
- Initializing an MCP session
- Discovering available tools
- Calling tools with arguments
- Handling responses and errors

Run from the repository root:
    python fundamentals/basic_client.py
"""

import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# Configure the local MCP server
server_params = StdioServerParameters(
    command=sys.executable,
    args=["fundamentals/basic_server.py"],
)


async def main():
    """Connect to an MCP server and interact with its tools."""

    try:
        # Establish communication with the server
        async with stdio_client(server_params) as (read, write):

            # Create an MCP client session
            async with ClientSession(read, write) as session:

                # Initialize the connection
                await session.initialize()

                print("Connected to MCP server successfully.\n")

                # Discover available tools
                tools_result = await session.list_tools()

                print("Available tools:")

                for tool in tools_result.tools:
                    print(f"- {tool.name}: {tool.description}")

                # Invoke the calculate tool
                print("\nCalling calculate tool...")

                result = await session.call_tool(
                    "calculate",
                    arguments={
                        "operation": "multiply",
                        "a": 15,
                        "b": 8
                    }
                )

                # Display the result
                if result.isError:
                    print("Tool execution failed.")

                else:
                    print("\nTool response:")

                    for content in result.content:
                        if content.type == "text":
                            print(content.text)

                    if result.structuredContent:
                        print(result.structuredContent)

    except Exception as error:
        print(f"Client error: {error}")


if __name__ == "__main__":
    asyncio.run(main())
