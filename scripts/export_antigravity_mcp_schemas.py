"""Export future_mcp schemas to ~/.gemini/antigravity/mcp/future_mcp/."""

import asyncio
import json
from pathlib import Path
import sys
import os

sys.path.append(".")

from future.server import list_tools

async def main():
    target_dirs = [
        Path("~/.gemini/antigravity/mcp/future"),
        Path("~/.gemini/antigravity/mcp/future_mcp")
    ]
    for d in target_dirs:
        d.mkdir(parents=True, exist_ok=True)

    tools = await list_tools()
    print(f"Exporting {len(tools)} tools...")

    for t in tools:
        tool_data = {
            "name": t.name,
            "description": t.description,
            "parameters": t.inputSchema
        }
        for d in target_dirs:
            out_file = d / f"{t.name}.json"
            with open(out_file, "w", encoding="utf-8") as f:
                json.dump(tool_data, f, indent=2)
        print(f"  -> {t.name}.json")

    print("Export complete!")

if __name__ == "__main__":
    asyncio.run(main())
