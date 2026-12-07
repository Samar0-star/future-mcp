"""Run Space Travel & Quantum Computing stepwise with live output."""

import asyncio
import json
import sys
import time

sys.path.append(".")

from future.graph.engine import GraphEngine
from future.systems.atlas import AtlasSystem
from future.systems.oracle import OracleSystem
from future.systems.vector import VectorSystem
from future.systems.sentinel import SentinelSystem

async def main():
    engine = GraphEngine()
    atlas = AtlasSystem(engine)
    oracle = OracleSystem(engine)
    vector = VectorSystem(engine)
    sentinel = SentinelSystem(engine)

    results = {}

    print("=== [1/4] ATLAS: Space Travel x Quantum Computing Intersection ===", flush=True)
    t0 = time.time()
    results["atlas"] = await atlas.find_intersection(["Space", "Quantum Computing", "Energy"])
    print(f"✓ ATLAS Completed ({time.time() - t0:.2f}s)\n", flush=True)

    print("=== [2/4] ORACLE: First-Principles Physics & Cryogenics ===", flush=True)
    t0 = time.time()
    q = "What is the true physics limit of operating superconducting quantum computers in space vs. quantum sensing/PNT?"
    ctx = "Thermal radiation limits, cosmic ray decoherence, and positioning/navigation."
    results["oracle"] = await oracle.advise(q, ctx)
    print(f"✓ ORACLE Completed ({time.time() - t0:.2f}s)\n", flush=True)

    print("=== [3/4] VECTOR: Monopoly Chokepoint Scan ===", flush=True)
    t0 = time.time()
    results["vector"] = await vector.monopoly_scan("Space Quantum Sensors")
    print(f"✓ VECTOR Completed ({time.time() - t0:.2f}s)\n", flush=True)

    print("=== [4/4] SENTINEL: Survival & Threat Check ===", flush=True)
    t0 = time.time()
    results["sentinel"] = await sentinel.survival_check("Space-Based Quantum Computing")
    print(f"✓ SENTINEL Completed ({time.time() - t0:.2f}s)\n", flush=True)

    with open("./scripts/space_quantum_report.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("ALL 4 SYSTEMS COMPLETED SUCCESSFULLY.", flush=True)

if __name__ == "__main__":
    asyncio.run(main())
