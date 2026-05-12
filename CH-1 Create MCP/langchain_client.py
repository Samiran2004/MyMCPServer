from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

async def main():
    # Create an instance of the MultiServerMCPClient
    client = MultiServerMCPClient(
        {
            "data_fetch_mcp_stdio": {
                "transport": "stdio",
                "command": "python",
                "args": [r"/home/samiransamanta/Projects/MyMCPServer/CH-1 Create MCP/first_mcp_server_stdio.py"]
            }
        }
    )

    # List the tools
    tools = await client.get_tools()
    print(f"Available tools: {tools}")

if __name__ == "__main__":
    asyncio.run(main())