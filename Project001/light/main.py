from mcp.server.fastmcp import FastMCP


app = FastMCP("lights")

@app.tool()
def light_on() -> str:
    """Turn the light on."""
    return "Light is ON"

@app.tool()
def light_off() -> str:
    """Turn the light off."""
    return "Light is OFF"

@app.tool()
def light_status() -> str:
    """Get the current status of the light."""
    return "Light is OFF"

if __name__ == "__main__":
    app.run(transport="stdio")