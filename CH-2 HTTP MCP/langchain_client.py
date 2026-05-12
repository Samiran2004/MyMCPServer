from langchain_mcp_adapters.client import MultiServerMCPClient
from typing import Any, cast
import sys
import asyncio

async def main():
    # Create an instance of the MultiServerMCPClient
    client = MultiServerMCPClient(
        cast(Any, {
            # Give the first server a unique name
            "my_local_stdio_server": {
                "transport": "stdio",
                "command": sys.executable, # Use sys.executable instead of "python" for safety
                "args": [r"/home/samiransamanta/Projects/MyMCPServer/CH-1 Create MCP/first_mcp_server_stdio.py"]
            },
            
            # Give the second server a unique name
            "my_remote_http_server": {
                "transport": "streamable-http", # or "sse"
                "url": "http://localhost:8080/mcp",
            }
        })
    )

    # List the tools
    print("Connecting to both servers...")
    tools = await client.get_tools()
    
    print("\nAvailable tools from both servers:")
    for tool in tools:
        print(f"- {tool.name}")

if __name__ == "__main__":
    asyncio.run(main())