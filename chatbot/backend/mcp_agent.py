from pathlib import Path
import sys

from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters


class MCPAgent:
    def __init__(self):
        self.server_path = (
            Path(__file__).resolve().parents[2]
            / "server"
            / "mcp_server.py"
        )

        self.session = None
        self._stdio_context = None
        self._session_context = None

        print(f"MCP Server Path: {self.server_path}")

    async def connect(self):
        """Start the MCP server and create a client session."""

        if self.session is not None:
            return self.session

        server_params = StdioServerParameters(
            command=sys.executable,
            args=[str(self.server_path)],
        )

        self._stdio_context = stdio_client(server_params)
        reader, writer = await self._stdio_context.__aenter__()

        self._session_context = ClientSession(reader, writer)
        self.session = await self._session_context.__aenter__()

        await self.session.initialize()

        tools = await self.session.list_tools()

        print("\nConnected to MCP Server")
        print("=" * 50)

        for tool in tools.tools:
            print(f"• {tool.name}")

        print("=" * 50)

        return self.session

    async def list_tools(self):
        """Return all MCP tools."""

        if self.session is None:
            await self.connect()

        return await self.session.list_tools()

    async def call_tool(self, tool_name: str, arguments: dict):
        """Call an MCP tool."""

        if self.session is None:
            await self.connect()

        return await self.session.call_tool(tool_name, arguments)

    async def close(self):
        """Close the MCP connection."""

        if self._session_context is not None:
            await self._session_context.__aexit__(None, None, None)
            self._session_context = None

        if self._stdio_context is not None:
            await self._stdio_context.__aexit__(None, None, None)
            self._stdio_context = None

        self.session = None

        print("MCP connection closed.")