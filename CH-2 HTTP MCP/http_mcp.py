from fastmcp import FastMCP

# Create an Object
mcp = FastMCP()

@mcp.tool()
def fetch_http():
    '''Use this tool to fetch data from a source.'''

    return {
        "data": "Hello, MCP!"
    }

@mcp.tool()
def process_http(path: str):
    '''Use this tool to process the fetched data.'''
    return {
        f"processed_data": "Data has been processed!, path: "+path
    }

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8080)