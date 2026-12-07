"""Multi-query verification & stress test for FUTURE OS with GLM-5.2."""

import asyncio
import json
import time
import sys

sys.path.append(".")

from future.graph.engine import GraphEngine
from future.systems.oracle import OracleSystem
from future.systems.vector import VectorSystem
from future.systems.sentinel import SentinelSystem
from future.systems.forge import ForgeSystem
from future.systems.vanguard import VanguardSystem

async def run_stress_test():
    print("==================================================")
    print("STARTING MULTI-QUERY STRESS TEST (GLM-5.2)")
    print("==================================================\n")

    engine = GraphEngine()
    oracle = OracleSystem(engine)
    vector = VectorSystem(engine)
    sentinel = SentinelSystem(engine)
    forge = ForgeSystem(engine)
    vanguard = VanguardSystem(engine)

    tests = [
        (
            "1. ORACLE: Subterranean Nuclear Data Centers",
            lambda: oracle.evaluate_idea(
                title="Subterranean Nuclear-Powered AI Compute Vaults",
                description="Buried SMR-powered datacenters with geothermal and closed-loop liquid metal heat sinks to bypass surface grid and thermal constraints.",
                domain="Energy & Compute"
            )
        ),
        (
            "2. VECTOR: Solid-State Battery (ASSB) Chokepoint Scan",
            lambda: vector.monopoly_scan("Sulfide Solid-State Batteries & Actuators")
        ),
        (
            "3. SENTINEL: AI Software Agent Survival Post-ASI",
            lambda: sentinel.survival_check("Standalone Software-Only AI Agent Frameworks & Wrappers")
        ),
        (
            "4. FORGE: Zero-Human Automated PCBA Fault-Isolation Swarm",
            lambda: forge.design_company(
                idea="Automated Drive-Through Optical & Thermal Metrology for Hardware PCBAs",
                domain="Robotics & Manufacturing"
            )
        ),
        (
            "5. VANGUARD: Daily Briefing & Topic Traversal",
            lambda: vanguard.get_daily_briefing()
        )
    ]

    results_summary = []

    for idx, (name, fn) in enumerate(tests, 1):
        t0 = time.time()
        print(f"[{idx}/5] Executing: {name}...")
        try:
            res = await fn()
            elapsed = time.time() - t0
            
            output_len = len(str(res))
            status = "SUCCESS" if output_len > 100 else "SUSPICIOUS_SHORT"
            print(f"    ✓ Status: {status} ({output_len} chars, {elapsed:.2f}s)")
            
            results_summary.append({
                "test": name,
                "status": status,
                "elapsed_seconds": round(elapsed, 2),
                "output_preview": str(res)[:300] + "..."
            })
        except Exception as e:
            elapsed = time.time() - t0
            print(f"    ✗ FAILED: {e} ({elapsed:.2f}s)")
            results_summary.append({
                "test": name,
                "status": "ERROR",
                "elapsed_seconds": round(elapsed, 2),
                "error": str(e)
            })

    out_file = "./scripts/stress_test_results.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(results_summary, f, indent=2)

    print("\n==================================================")
    print("STRESS TEST FINISHED. SUMMARY:")
    for r in results_summary:
        print(f" - {r['test']}: {r['status']} in {r['elapsed_seconds']}s")
    print(f"Detailed logs saved to: {out_file}")
    print("==================================================")

if __name__ == "__main__":
    asyncio.run(run_stress_test())
