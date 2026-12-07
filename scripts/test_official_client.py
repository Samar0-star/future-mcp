import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    server_params = StdioServerParameters(
        command="./.venv313/bin/python",
        args=["-u", "-m", "future.server"],
        env={
            "PYTHONPATH": ".",
            "KUZU_DB_PATH": "./asi_graph_db",
            "LLM_MODE": "nvidia",
            "NVIDIA_API_KEY": os.environ.get("NVIDIA_API_KEY", ""),
            "NVIDIA_ENDPOINT": "https://integrate.api.nvidia.com/v1/chat/completions",
            "NVIDIA_MODEL": "moonshotai/kimi-k3",
            "PYTHONUNBUFFERED": "1"
        }
    )

    print("Connecting to future.server via stdio_client...")
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            print("Initializing session...")
            init_res = await session.initialize()
            print("Session initialized successfully! Server info:", init_res.serverInfo)

            print("Listing tools...")
            tools = await session.list_tools()
            print(f"Total tools returned: {len(tools.tools)}")
            for t in tools.tools[:5]:
                print(f"  - {t.name}: {t.description}")

            print("Testing tool call: graph_raw_cypher...")
            res = await session.call_tool("graph_raw_cypher", {"query": "MATCH (t:Technology) RETURN t.name LIMIT 3;"})
            print("Result:", res.content[0].text[:100])

            print("Testing tool call: vanguard_get_curriculum_progress...")
            res2 = await session.call_tool("vanguard_get_curriculum_progress", {"domain": "Engineering"})
            print("Result:", res2.content[0].text[:100])

    print("ALL TESTS PASSED CLEANLY!")

if __name__ == "__main__":
    asyncio.run(main())
