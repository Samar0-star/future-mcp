"""VectorSystem.

Monopoly mapper and moat analyzer.
"""

import json
from future.graph.engine import GraphEngine
from future.reasoning.llm_client import ask_llm

class VectorSystem:
    def __init__(self, engine=None):
        self.engine = engine or GraphEngine()

    async def monopoly_scan(self, focus_domain: str = "all") -> dict:
        """Scan for monopoly vectors."""
        res = await self.engine.search("Monopoly", limit=8)
        res += await self.engine.search("Technology", limit=6)
        res += await self.engine.search("Constraint", limit=4)
        sys_prompt = "You are VECTOR — the strategic monopoly and physical moat analyzer of FUTURE OS."
        user_prompt = (
            f"Focus Domain: {focus_domain}\n\n"
            f"=== GRAPH MONOPOLY & CONSTRAINT NODES ===\n{json.dumps(res, indent=2)}\n\n"
            f"Identify the non-obvious, unassailable physical and infrastructural chokepoints in this domain."
        )
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "vector", "action": "monopoly_scan", "result": ans}

    async def terafab_flank(self, musk_company: str) -> dict:
        """Find an asymmetric flank against a mega-company (e.g. Tesla, SpaceX, Starlink)."""
        res = await self.engine.search("Technology", limit=8)
        res += await self.engine.search("Monopoly", limit=6)
        res += await self.engine.search("Constraint", limit=4)
        
        sys_prompt = (
            "You are VECTOR. Find the blind spots and physical bottlenecks of the targeted mega-incumbent. "
            "Never propose frontal competition against vertical integration and manufacturing scale. "
            "Identify an asymmetric, complementary, or upstream/downstream flank that the incumbent cannot easily absorb."
        )
        user_prompt = (
            f"Target Incumbent: {musk_company}\n\n"
            f"=== GRAPH ASSETS & INFRASTRUCTURE ===\n{json.dumps(res, indent=2)}\n\n"
            f"Deliver an asymmetric flanking strategy with entry wedges, supply chain chokepoints, and moat mechanics."
        )
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "vector", "action": "terafab_flank", "result": ans}

    async def timing_window(self, domain: str = "all") -> dict:
        """Analyze timing windows."""
        res = await self.engine.search(f"Domain {domain}", limit=5)
        sys_prompt = "You are VECTOR. Identify the narrow timing windows for market entry before incumbents or commoditization close the window."
        user_prompt = f"Graph data: {res}"
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "vector", "action": "timing_window", "result": ans}
