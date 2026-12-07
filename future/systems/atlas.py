"""AtlasSystem.

Domain knowledge graph & technology maps.
"""

import json
from future.graph.engine import GraphEngine
from future.reasoning.llm_client import ask_llm

class AtlasSystem:
    def __init__(self, engine=None):
        self.engine = engine or GraphEngine()

    async def get_domain(self, domain: str) -> dict:
        """Map a domain."""
        res = await self.engine.search(f"Domain {domain}", limit=5)
        res += await self.engine.search(f"RoadmapTopic {domain}", limit=5)
        sys_prompt = "You are ATLAS — the technology and domain cartographer of FUTURE OS."
        user_prompt = f"Graph data:\n{json.dumps(res, indent=2)}\n\nMap out the domain state, readiness level, and critical bottlenecks."
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "atlas", "action": "get_domain", "result": ans}

    async def find_intersection(self, domains: list) -> dict:
        """Find intersection between domains."""
        all_nodes = []
        for d in domains:
            matches = await self.engine.search(d, limit=4)
            for m in matches:
                if m not in all_nodes:
                    all_nodes.append(m)

        sys_prompt = (
            "You are ATLAS. Find the critical intersection points, latent synergies, and friction boundaries "
            "between the provided domains. Identify non-obvious technological bridges."
        )
        user_prompt = (
            f"Intersecting Domains: {domains}\n\n"
            f"=== GRAPH NODES IN THESE DOMAINS ===\n{json.dumps(all_nodes, indent=2)}\n\n"
            f"Provide the deep intersection matrix, bottleneck synthesis, and emerging opportunity nodes."
        )
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "atlas", "action": "find_intersection", "result": ans}

    async def technology_map(self, domain_or_tech: str) -> dict:
        """Map technology maturity."""
        res = await self.engine.search(f"Technology {domain_or_tech}", limit=10)
        sys_prompt = "You are ATLAS. Map the technology readiness levels (TRL 1-9) based on graph data."
        user_prompt = f"Graph data: {res}"
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "atlas", "action": "technology_map", "result": ans}
