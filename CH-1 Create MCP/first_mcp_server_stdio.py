from fastmcp import FastMCP

# Create an Object
mcp = FastMCP()

@mcp.tool()
def fetch():
    '''Use this tool to fetch data from a source.'''

    return {
        "data": "Hello, MCP!"
    }

@mcp.tool()
def process(path: str):
    '''Use this tool to process the fetched data.'''
    return {
        f"processed_data": "Data has been processed!, path: "+path
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")