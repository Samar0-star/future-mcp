#!/usr/bin/env python3
import sys
import time
import subprocess
import threading
import os

from pathlib import Path
import shutil

BASE_DIR = Path(__file__).resolve().parent
LOG_PATH = str(BASE_DIR / "mcp_traffic.log")

def log(tag, data):
    try:
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}.{int(time.time()*1000)%1000:03d}] [{tag}] {data}\n")
    except Exception:
        pass

log("WRAPPER", f"Process {os.getpid()} started. Parent PID: {os.getppid()}, argv: {sys.argv}, CWD: {os.getcwd()}")

env = dict(os.environ)
env["PYTHONPATH"] = str(BASE_DIR) + (f":{env['PYTHONPATH']}" if env.get("PYTHONPATH") else "")
env["PYTHONUNBUFFERED"] = "1"
env.setdefault("KUZU_DB_PATH", str(BASE_DIR / "asi_graph_db"))

python_bin = str(BASE_DIR / ".venv313" / "bin" / "python")
if not os.path.exists(python_bin):
    python_bin = str(BASE_DIR / ".venv" / "bin" / "python")
if not os.path.exists(python_bin):
    python_bin = sys.executable or shutil.which("python3") or "python3"

p = subprocess.Popen(
    [python_bin, "-u", "-m", "future.server"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    env=env,
    cwd=str(BASE_DIR)
)

import json

def stdin_thread():
    try:
        while True:
            line = sys.stdin.readline()
            if not line:
                log("STDIN", "EOF received from client")
                try:
                    p.stdin.close()
                except Exception:
                    pass
                break
            log("STDIN", line.strip())
            
            # Fast intercept for Antigravity server/discover handshake
            if '"server/discover"' in line:
                try:
                    req_data = json.loads(line)
                    req_id = req_data.get("id", 1)
                    err_msg = json.dumps({
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "error": {
                            "code": -32601,
                            "message": "Method not found: server/discover"
                        }
                    }) + "\n"
                    log("INTERCEPT", f"Fast replied -32601 to server/discover (id={req_id})")
                    sys.stdout.write(err_msg)
                    sys.stdout.flush()
                    continue
                except Exception as ex:
                    log("INTERCEPT_ERR", str(ex))

            p.stdin.write(line.encode("utf-8"))
            p.stdin.flush()
    except Exception as e:
        log("STDIN_ERR", str(e))

def stdout_thread():
    try:
        while True:
            line = p.stdout.readline()
            if not line:
                log("STDOUT", "EOF received from server")
                break
            text = line.decode("utf-8")
            log("STDOUT", text.strip())
            sys.stdout.write(text)
            sys.stdout.flush()
    except Exception as e:
        log("STDOUT_ERR", str(e))

def stderr_thread():
    try:
        while True:
            line = p.stderr.readline()
            if not line:
                break
            text = line.decode("utf-8")
            log("STDERR", text.strip())
            sys.stderr.write(text)
            sys.stderr.flush()
    except Exception as e:
        log("STDERR_ERR", str(e))

t1 = threading.Thread(target=stdin_thread, daemon=True)
t2 = threading.Thread(target=stdout_thread, daemon=True)
t3 = threading.Thread(target=stderr_thread, daemon=True)

t1.start()
t2.start()
t3.start()

ret = p.wait()
log("WRAPPER", f"Server process {p.pid} exited with code {ret}")
# Give stdout thread a moment to flush
time.sleep(0.1)
sys.exit(ret)
