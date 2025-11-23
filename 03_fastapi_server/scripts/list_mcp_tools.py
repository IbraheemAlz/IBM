import asyncio
import os
from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

server_params = StdioServerParameters(
    command="npx",
    args=["-y", "@makeplane/plane-mcp-server"],
    env={
        "PLANE_API_KEY": os.getenv("PLANE_API_KEY"),
        "PLANE_API_HOST_URL": os.getenv("PLANE_API_HOST_URL"),
        "PLANE_WORKSPACE_SLUG": os.getenv("PLANE_WORKSPACE_SLUG"),
        **os.environ
    }
)

async def list_tools():
    print("Connecting to MCP Server...")
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("\nAvailable Tools:")
            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description}")

if __name__ == "__main__":
    asyncio.run(list_tools())
