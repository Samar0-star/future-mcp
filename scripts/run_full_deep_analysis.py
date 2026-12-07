"""Execute complete deep first-principles analysis suite on Robotics & Mars 2046+."""

import asyncio
import json
import os
import sys

sys.path.append(".")

from future.graph.engine import GraphEngine
from future.systems.atlas import AtlasSystem
from future.systems.oracle import OracleSystem
from future.systems.sentinel import SentinelSystem
from future.systems.vector import VectorSystem
from future.systems.forge import ForgeSystem

async def main():
    engine = GraphEngine()
    atlas = AtlasSystem(engine)
    oracle = OracleSystem(engine)
    sentinel = SentinelSystem(engine)
    vector = VectorSystem(engine)
    forge = ForgeSystem(engine)

    results = {}

    print("=== [1/5] ATLAS: Multidisciplinary Domain Cartography ===")
    results["atlas"] = await atlas.find_intersection(["Robotics", "Spacecraft", "Extraterrestrial Supply Chains", "Energy"])
    print("✓ ATLAS Completed.")

    print("\n=== [2/5] ORACLE: First-Principles Strategic Advisor ===")
    question = (
        "What will be the exact position of robotics and Mars civilization in 20+ years (2046+), "
        "and should a Frontier high-velocity systems-integrator founder start a robotics company today? "
        "Provide the definitive first-principles constraint breakdown, lethal failure modes, and winning asymmetric thesis."
    )
    context = (
        "Founder Profile: Operator, Frontier founder, professional developer mastering dual roadmaps in Aerospace/Engineering and AI. "
        "Goal: Deep-tech systems-integrator founder by 21. Horizon: 2026-2046+. "
        "Assets: Embedded systems, C/C++, ROS2, Control Systems, Power Electronics, Transformer architectures, Reinforcement Learning."
    )
    results["oracle"] = await oracle.advise(question, context)
    print("✓ ORACLE Completed.")

    print("\n=== [3/5] SENTINEL: 3-World Scenarios (Soft ASI / Hard ASI / Hardware Plateau) ===")
    plan = (
        "Build a constraint-systems robotics and modular autonomous infrastructure company: "
        "Phase 1 (Terrestrial): High-reliability ruggedized actuators, drive-through autonomous metrology, and hot-swappable MRO core packs for harsh terrestrial industrial environments (mining, energy, foundries). "
        "Phase 2 (Extraterrestrial): Autonomous site preparation, ISRU regolith processing, and off-world robotic supply chain standards for Mars."
    )
    results["sentinel"] = await sentinel.run_scenarios(plan)
    print("✓ SENTINEL Completed.")

    print("\n=== [4/5] VECTOR: Monopoly Chokepoint & Incumbent Flank ===")
    results["vector"] = await vector.terafab_flank("Tesla Optimus & SpaceX Ecosystem")
    print("✓ VECTOR Completed.")

    print("\n=== [5/5] FORGE: Phase-by-Phase Build Sequence & Agent Stack ===")
    results["forge"] = await forge.build_sequence(
        idea="Modular Autonomous MRO Core Exchange & Optical/Drive-Through Metrology Systems for Extreme Environments",
        capital="Bootstrapped to $250k Angel/Pre-Seed",
        skills="C/C++, STM32, RTOS, ROS2, Kinematics, Field-Oriented Control, Power Electronics, PyTorch"
    )
    print("✓ FORGE Completed.")

    out_path = "./scripts/full_deep_strategic_report.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"\n=======================================================")
    print(f"ALL 5 SYSTEMS COMPLETED SUCCESSFULLY. REPORT SAVED TO:")
    print(f"{out_path}")
    print(f"=======================================================")

if __name__ == "__main__":
    asyncio.run(main())
