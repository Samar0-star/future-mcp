"""Test MCP client connection to future.server via stdio."""

import asyncio
import os
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    from future.config import settings
    server_params = StdioServerParameters(
        command="./.venv313/bin/python",
        args=["-m", "future.server"],
        cwd=".",
        env={
            "NVIDIA_API_KEY": os.environ.get("NVIDIA_API_KEY", settings.NVIDIA_API_KEY),
            "NVIDIA_MODEL": "z-ai/glm-5.1",
            "NVIDIA_ENDPOINT": "https://integrate.api.nvidia.com/v1/chat/completions",
            "PATH": os.environ.get("PATH", "")
        }
    )

    print("Connecting to FUTURE OS MCP server via stdio...")
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("Session initialized successfully!")

            # 1. List tools
            tools = await session.list_tools()
            print(f"Discovered {len(tools.tools)} tools from server.")
            tool_names = [t.name for t in tools.tools]
            print(f"Sample tools: {tool_names[:5]} ... {tool_names[-4:]}")

            # 2. Call vanguard_get_curriculum_progress
            print("\nCalling 'vanguard_get_curriculum_progress'...")
            res = await session.call_tool("vanguard_get_curriculum_progress", {"domain": "all"})
            print(f"Result: {res.content[0].text}")

            # 3. Call vanguard_get_daily_briefing
            print("\nCalling 'vanguard_get_daily_briefing'...")
            b_res = await session.call_tool("vanguard_get_daily_briefing", {"domain": "Engineering"})
            print(f"Result: {b_res.content[0].text[:300]}...")

    print("\nALL MCP CLIENT CHECKS PASSED!")

if __name__ == "__main__":
    asyncio.run(main())
