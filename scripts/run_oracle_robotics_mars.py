"""Run FUTURE OS MCP tools for Robotics & Mars Strategic Analysis."""

import asyncio
import json
import os
import sys

sys.path.append(".")

from future.graph.engine import GraphEngine
from future.systems.oracle import OracleSystem
from future.systems.atlas import AtlasSystem
from future.systems.sentinel import SentinelSystem
from future.systems.vector import VectorSystem
from future.systems.forge import ForgeSystem

async def main():
    engine = GraphEngine()
    oracle = OracleSystem(engine)
    atlas = AtlasSystem(engine)
    sentinel = SentinelSystem(engine)
    vector = VectorSystem(engine)
    forge = ForgeSystem(engine)

    results = {}

    print("--- 1. ATLAS: Domain Intersection (Robotics + Space / Mars) ---")
    results["atlas_intersection"] = await atlas.find_intersection(["Robotics", "Space", "Extraterrestrial Infrastructure"])

    print("--- 2. ORACLE: Strategic First-Principles Advice ---")
    question = (
        "What will be the position of robotics and Mars civilization in 20+ years (2046+), "
        "and should a Frontier systems-integrator founder start a robotics company today? "
        "What is the first-principles constraint, failure mode, and winning asymmetric thesis?"
    )
    context = (
        "Founder Profile: Frontier founder, high-velocity coder mastering Aerospace/Engineering and AI. "
        "Goal: Deep-tech founder by 21. Horizon: 2026-2046+. Looking at the convergence of Embodied AI, "
        "autonomous manufacturing, and Mars off-world supply chains."
    )
    results["oracle_advice"] = await oracle.advise(question, context)

    print("--- 3. SENTINEL: 3-World Scenarios (Soft ASI / Hard ASI / Slowdown) ---")
    plan = "Building an embodied robotics & autonomous system company bridging Earth industrial automation to off-world Mars infrastructure"
    results["sentinel_scenarios"] = await sentinel.run_scenarios(plan)

    print("--- 4. VECTOR: Terafab & Incumbent Flank ---")
    results["vector_flank"] = await vector.terafab_flank("Tesla Optimus")

    print("--- 5. FORGE: Zero-Human Company / Build Sequence ---")
    results["forge_sequence"] = await forge.build_sequence(
        idea="Autonomous robotic subsystems & specialized actuator/power interfaces for harsh environments",
        capital="Bootstrapped to seed ($0 to $500k)",
        skills="C++, Embedded, ROS2, Control Systems, PyTorch, PCB Design"
    )

    with open("./scripts/robotics_mars_analysis.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("Analysis complete. Saved to robotics_mars_analysis.json")

if __name__ == "__main__":
    asyncio.run(main())
