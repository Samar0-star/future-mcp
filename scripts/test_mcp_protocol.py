import subprocess
import json
import os
import sys

def test_mcp():
    env = os.environ.copy()
    env["PYTHONPATH"] = "."
    env["KUZU_DB_PATH"] = "./asi_graph_db"
    env["LLM_MODE"] = "nvidia"
    env["PYTHONUNBUFFERED"] = "1"
    env["NVIDIA_API_KEY"] = os.environ.get("NVIDIA_API_KEY", "")
    env["NVIDIA_ENDPOINT"] = "https://integrate.api.nvidia.com/v1/chat/completions"
    env["NVIDIA_MODEL"] = "moonshotai/kimi-k3"

    proc = subprocess.Popen(
        ["./.venv313/bin/python", "-u", "-m", "future.server"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
        cwd="."
    )

    def send_recv(req):
        msg = json.dumps(req) + "\n"
        proc.stdin.write(msg)
        proc.stdin.flush()
        line = proc.stdout.readline()
        return json.loads(line) if line else None

    try:
        # 1. Initialize
        init_req = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "test-client", "version": "1.0"}
            }
        }
        res = send_recv(init_req)
        print("1. Init response:", "SUCCESS" if res and "result" in res else res)

        # 2. Initialized notification
        notif = {
            "jsonrpc": "2.0",
            "method": "notifications/initialized"
        }
        proc.stdin.write(json.dumps(notif) + "\n")
        proc.stdin.flush()

        # 3. List tools
        tools_req = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list",
            "params": {}
        }
        res = send_recv(tools_req)
        tools = res.get("result", {}).get("tools", [])
        print(f"2. Tools listed: {len(tools)} tools available")

        # 4. Call graph_raw_cypher tool
        call_req = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "graph_raw_cypher",
                "arguments": {
                    "query": "MATCH (t:Technology) RETURN t.name, t.domain LIMIT 3;"
                }
            }
        }
        res = send_recv(call_req)
        print("3. graph_raw_cypher result:", res.get("result", {}).get("content", [{}])[0].get("text", "")[:100])

        # 5. Call vanguard_get_curriculum_progress
        call_vanguard = {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "vanguard_get_curriculum_progress",
                "arguments": {
                    "domain": "Engineering"
                }
            }
        }
        res = send_recv(call_vanguard)
        print("4. vanguard_get_curriculum_progress result:", res.get("result", {}).get("content", [{}])[0].get("text", "")[:100])

        # 6. Call sentinel_asi_status
        call_sentinel = {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "sentinel_asi_status",
                "arguments": {}
            }
        }
        res = send_recv(call_sentinel)
        print("5. sentinel_asi_status result:", res.get("result", {}).get("content", [{}])[0].get("text", "")[:100])

    finally:
        proc.terminate()
        stdout, stderr = proc.communicate(timeout=5)
        if stderr:
            print("STDERR log excerpt:\n", "\n".join(stderr.strip().split("\n")[:10]))

if __name__ == "__main__":
    test_mcp()
