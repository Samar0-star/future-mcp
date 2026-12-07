"""SentinelSystem.

ASI timeline tracking, 3-world scenarios, and existential resilience analysis.
"""

import json
from future.graph.engine import GraphEngine
from future.reasoning.llm_client import ask_llm

class SentinelSystem:
    def __init__(self, engine=None):
        self.engine = engine or GraphEngine()

    async def asi_status(self) -> dict:
        """Get the current ASI status from the graph."""
        res = await self.engine.search("ASI", limit=6)
        res += await self.engine.search("Artificial Superintelligence", limit=4)
        res += await self.engine.search("Scaling", limit=4)
        res += await self.engine.search("Frontier", limit=4)
        if not res:
            res = await self.engine.search("Technology", limit=6)
        sys_prompt = (
            "You are SENTINEL — the ASI threat, timeline, and transition monitoring intelligence. "
            "Analyze current frontier AI acceleration, compute scaling bottlenecks, recursive self-improvement signals, "
            "and civilizational transition horizons based on first principles."
        )
        user_prompt = f"Graph data / Frontier telemetry:\n{res}\n\nSynthesize the current ASI status, inflection milestones, and timeline shifts."
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "sentinel", "action": "asi_status", "result": ans}

    async def run_scenarios(self, plan: str) -> dict:
        """Run scenarios across 3 worlds: Soft ASI, Hard ASI, and Slowdown."""
        # Retrieve graph constraints & technologies
        res = await self.engine.search("Constraint", limit=4)
        res += await self.engine.search("Technology", limit=4)
        res += await self.engine.search("Monopoly", limit=3)
        
        sys_prompt = (
            "You are SENTINEL. Evaluate the proposed business / strategic plan across the 3 definitive ASI scenarios:\n"
            "1. World A — Soft Takeoff (Gradual AGI 2028-2030, ASI by 2035)\n"
            "2. World B — Hard Takeoff / Fast Takeoff (Recursive Self-Improvement by 2028, Rapid Disruption)\n"
            "3. World C — Hardware / Energy Plateau & Slowdown (Scaling laws plateau, physical manufacturing & energy bottleneck dominate)\n\n"
            "Assess survival rate, mortal vulnerabilities, and the adaptive hedge for each world."
        )
        user_prompt = (
            f"=== GRAPH CONSTRAINTS & TECH ===\n{json.dumps(res, indent=2)}\n\n"
            f"=== PROPOSED STRATEGIC PLAN ===\n{plan}\n\n"
            f"Provide an uncompromising survival report across World A, World B, and World C."
        )
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "sentinel", "action": "run_scenarios", "result": ans}

    async def survival_check(self, thing: str) -> dict:
        """Check survival of a thing post-ASI."""
        res = await self.engine.search(thing, limit=4)
        sys_prompt = "You are SENTINEL. Determine whether this business model, skill, or asset survives the ASI transition. State exact reasons."
        user_prompt = f"Target: {thing}\nGraph Context: {res}"
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "sentinel", "action": "survival_check", "result": ans}

    async def track_signal(self, signal: str, domain: str, source: str) -> dict:
        """Track an ASI signal."""
        sys_prompt = "You are SENTINEL. Analyze this signal for timeline acceleration or systemic disruption."
        user_prompt = f"Signal: {signal}\nDomain: {domain}\nSource: {source}"
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "sentinel", "action": "track_signal", "result": ans}
