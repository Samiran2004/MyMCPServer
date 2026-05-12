import os
import sys
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters
import asyncio

# Path to the MCP Server Script
mcp_server_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "first_mcp_server_stdio.py")
print(f"Connecting to server at: {mcp_server_script}")

# Create client session
server_params = StdioServerParameters(
    command=sys.executable,  # Uses the current active Python environment
    args=[str(mcp_server_script)],
    env=None
)


async def main():
    # Unpack the read and write streams properly
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as client_session:
            # Initialize the session
            await client_session.initialize()

            # Fetch the tools
            tools = await client_session.list_tools()
            # print(f"\nAvailable tools:\n{tools}")

            result = await client_session.call_tool("process", arguments={"path": "/path/to/data"})

            print(result)


# Fixed the trailing underscores
if __name__ == "__main__":
    asyncio.run(main())