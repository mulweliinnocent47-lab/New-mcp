from mcp.server.fastmcp import FastMCP

mcp = FastMCP("test")

@mcp.tool()
def ping() -> str:
    return "pong"

if __name__ == "__main__":
    mcp.run(transport="sse")
