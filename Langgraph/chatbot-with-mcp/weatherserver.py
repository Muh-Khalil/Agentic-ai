from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

@mcp.tool()
def get_weather(location: str) -> str:
    """
    Getting the weather 
    """
    return "Today is raining"


# Transport streaming-http arguments to server
# It make the porting runabe on the localhost/ip.

if __name__ == "__main__":
    mcp.run(transport="streamable-http")