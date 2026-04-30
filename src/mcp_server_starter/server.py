"""Minimal MCP server demonstrating the FastMCP pattern."""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp-server-starter")


@mcp.tool()
def echo(text: str) -> str:
    """Return the input prefixed with 'echo: '."""
    return f"echo: {text}"


@mcp.tool()
def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


def main() -> None:
    """Console-script entry point. Runs the server over stdio."""
    mcp.run()


if __name__ == "__main__":
    main()
