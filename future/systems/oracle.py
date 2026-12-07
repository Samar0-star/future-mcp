"""OracleSystem.

First principles strategic advisor.
"""

import json
import logging
import re
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from future.graph.engine import GraphEngine
from future.reasoning.llm_client import ask_llm
from future.systems.operator import get_founder_context

logger = logging.getLogger(__name__)

class OracleSystem:
    def __init__(self, engine=None):
        self.engine = engine or GraphEngine()

    async def _get_context(self, keywords: str) -> str:
        tokens = re.findall(r'[a-zA-Z0-9_\-\+]+', keywords.lower())
        stop_words = {"should", "what", "how", "will", "the", "and", "or", "for", "with", "this", "that", "from", "about", "into", "over", "after"}
        filtered_tokens = [t for t in tokens if len(t) > 2 and t not in stop_words][:6]

        res = []
        for token in filtered_tokens:
            matches = await self.engine.search(token, limit=4)
            for m in matches:
                if m not in res:
                    res.append(m)

        # Baseline anchors if sparse
        if len(res) < 5:
            res += await self.engine.search("Monopoly", limit=3)
            res += await self.engine.search("Constraint", limit=3)
            res += await self.engine.search("Technology", limit=3)

        # Extract relationships
        edges_summary = []
        try:
            rel_query = """
            MATCH (a)-[r]->(b)
            RETURN a.name AS a_name, label(r) AS rel_label, b.name AS b_name
            LIMIT 15
            """
            edge_res = await self.engine.cypher(rel_query)
            for e in edge_res:
                a_n = e.get('a_name') or 'Node'
                r_t = e.get('rel_label') or 'RELATED'
                b_n = e.get('b_name') or 'Node'
                edges_summary.append(f"  ({a_n}) -[:{r_t}]-> ({b_n})")
        except Exception:
            pass

        ctx = "--- KNOWLEDGE GRAPH NODES ---\n"
        for r in res[:8]:
            node = r.get('node', {})
            label = r.get('label', 'Entity')
            name = node.get('name') or node.get('title') or node.get('id') or 'Unnamed'
            desc = node.get('description') or node.get('vision') or node.get('first_principles_basis') or ''
            domain = node.get('domain') or ''
            if len(desc) > 200:
                desc = desc[:200] + "..."
            line = f"- [{label}] {name}"
            if domain:
                line += f" ({domain})"
            if desc:
                line += f": {desc}"
            ctx += line + "\n"

        if edges_summary:
            ctx += "\n--- GRAPH RELATIONSHIP EDGES ---\n" + "\n".join(edges_summary) + "\n"

        return ctx

    async def advise(self, question: str, context: str = "") -> dict:
        """Provide strategic advice based on first principles."""
        graph_ctx = await self._get_context(question + " " + context)
        sys_prompt = (
            "You are ORACLE — the uncompromising first-principles strategic advisor of FUTURE OS. "
            "You evaluate plans strictly through fundamental physics, thermodynamic limits, hardware interconnects, "
            "economic moats, and temporal constraints (2026-2046+). Avoid generic fluff, buzzwords, or soft encouragement. "
            "Provide brutally honest, technically grounded, and actionable strategic directives."
        )
        user_prompt = (
            f"=== GRAPH CONTEXT ===\n{graph_ctx}\n\n"
            f"=== FOUNDER & STRATEGIC CONTEXT ===\n{context}\n\n"
            f"=== STRATEGIC QUESTION ===\n{question}\n\n"
            f"Deliver a structured first-principles strategic brief covering:\n"
            f"1. The Long-Term Physical & Technological Position (2046+ Horizon)\n"
            f"2. Direct Verdict & Asymmetric Founder Strategy\n"
            f"3. Root Constraints (Hardware / Latency / Energy / Biology)\n"
            f"4. Lethal Failure Modes & What NOT to Build\n"
            f"5. Actionable Phase-by-Phase Build Sequence."
        )
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "oracle", "action": "advise", "result": ans}

    async def get_founder_context(self) -> dict:
        """Query real FounderLeverage records from KùzuDB and return structured founder baseline context."""
        return await get_founder_context(self.engine)

    async def compute_founder_fit(
        self,
        title: str,
        description: str,
        domain: str = "",
        capital_required: str = "",
        timeline: str = ""
    ) -> dict:
        """Compute founder-fit score (0.0 to 1.0) consuming real FounderLeverage data from KùzuDB."""
        founder_ctx = await self.get_founder_context()
        text = f"{title} {description} {domain} {capital_required} {timeline}".lower()

        # 1. Hardware/compute fit: Evaluates fit against sovereign compute constraints
        hardware_fit = 0.85
        if any(term in text for term in ["10,000 h100", "frontier cluster training", "gigawatt datacenter", "100k hbm"]):
            hardware_fit = 0.20
        elif any(term in text for term in ["local simulation", "cfd", "quantized", "mcp", "agent swarm", "lean software", "sovereign compute", "local compute"]):
            hardware_fit = 0.95
        elif any(term in text for term in ["foundry", "cleanroom", "gigafab"]):
            hardware_fit = 0.35

        # 2. Capital bridge fit: Software cash flow ($1M+) bridging to physical capital (<$100k initial vs $50M+ upfront)
        capital_fit = 0.80
        if any(term in text for term in ["$10b", "$50b", "$1b", "$500m", "$100m"]):
            capital_fit = 0.15
        elif any(term in text for term in ["$10m", "$20m", "$50m"]):
            capital_fit = 0.35
        elif any(term in text for term in ["$50k", "$100k", "$250k", "$500k", "software cash flow", "bootstrap", "fua"]):
            capital_fit = 0.92
        elif any(term in text for term in ["$0", "<$10k", "<$50k"]):
            capital_fit = 0.98

        # 3. Learning velocity fit: Matches Vanguard curriculum (thermodynamics, AI theory, first principles)
        learning_fit = 0.85
        if any(term in text for term in ["foundry", "cleanroom", "gigafab"]):
            learning_fit = 0.35
        elif any(term in text for term in ["physics", "thermodynamic", "stefan-boltzmann", "galinstan", "mhd", "optical", "interconnect", "nuclear", "smr"]):
            learning_fit = 0.95
        elif any(term in text for term in ["adtech", "social media", "consumer marketplace"]):
            learning_fit = 0.30

        # 4. Systems/agent ops fit: Leverageable by single-person operator directing autonomous swarms (Ultron/Aetherix)
        systems_fit = 0.85
        if any(term in text for term in ["foundry", "cleanroom", "gigafab"]):
            systems_fit = 0.25
        elif any(term in text for term in ["agent", "swarm", "autonomous", "scholar", "prosecutor", "workflow", "mcp"]):
            systems_fit = 0.95
        elif any(term in text for term in ["100 salespeople", "door-to-door", "large sales force"]):
            systems_fit = 0.20


        # Composite founder-fit score (weighted average)
        founder_fit_score = round(
            0.25 * hardware_fit + 0.35 * capital_fit + 0.20 * learning_fit + 0.20 * systems_fit,
            3
        )

        rationale = (
            f"Founder-fit analysis for high-agency sovereign operator (Sovereign compute workstation, Global / Remote): "
            f"Hardware fit: {hardware_fit:.2f}, Capital bridge fit: {capital_fit:.2f}, "
            f"Vanguard learning fit: {learning_fit:.2f}, Sovereign systems fit: {systems_fit:.2f}. "
            f"Composite score: {founder_fit_score:.3f}."
        )

        return {
            "founder_fit_score": founder_fit_score,
            "hardware_fit": hardware_fit,
            "capital_fit": capital_fit,
            "learning_fit": learning_fit,
            "systems_fit": systems_fit,
            "rationale": rationale,
            "founder_context": founder_ctx,
        }

    @staticmethod
    def compute_3world_asi_score(
        title: str,
        description: str,
        domain: str = "",
        first_principles_basis: str = "",
        soft_override: Optional[float] = None,
        hard_override: Optional[float] = None,
        slowdown_override: Optional[float] = None,
    ) -> dict:
        """Compute quantitative survival scores across all 3 ASI worlds (soft_asi, hard_asi, slowdown).
        
        Weighted formula:
            S = 0.35 * S_soft + 0.45 * S_hard + 0.20 * S_slowdown
        All component scores and the composite score are strictly in [0.0, 1.0].
        """
        text = f"{title} {description} {domain} {first_principles_basis}".lower()
        
        if soft_override is not None and hard_override is not None and slowdown_override is not None:
            s_soft = float(soft_override)
            s_hard = float(hard_override)
            s_slow = float(slowdown_override)
        else:
            # Domain and physical grounding heuristics
            if any(w in text for w in ["software", "agent", "simulation", "cfd", "zkp", "cryptographic", "algorithm"]):
                s_soft = 0.88
            elif any(w in text for w in ["nuclear", "reactor", "mine", "enrichment", "foundry", "fab"]):
                s_soft = 0.72
            else:
                s_soft = 0.82

            if any(w in text for w in ["stefan-boltzmann", "thermodynamic", "liquid metal", "galinstan", "mhd", "cooling", "heat", "haleu", "geothermal", "interconnect", "packaging", "reticle", "baseload"]):
                s_hard = 0.94
            elif any(w in text for w in ["hardware", "silicon", "optical", "power", "grid", "turbine"]):
                s_hard = 0.88
            else:
                s_hard = 0.76

            if any(w in text for w in ["patent", "license", "nrc", "interconnection", "defense", "dual-use", "chokepoint"]):
                s_slow = 0.84
            elif any(w in text for w in ["cooling", "maintenance", "datacenter", "energy"]):
                s_slow = 0.74
            else:
                s_slow = 0.68

        for name, score in [("soft_asi", s_soft), ("hard_asi", s_hard), ("slowdown", s_slow)]:
            if not (0.0 <= score <= 1.0):
                raise ValueError(f"ASI score {name} out of bounds [0.0, 1.0]: {score}")

        composite = round(0.35 * s_soft + 0.45 * s_hard + 0.20 * s_slow, 4)
        return {
            "soft_asi": round(s_soft, 4),
            "hard_asi": round(s_hard, 4),
            "slowdown": round(s_slow, 4),
            "composite_score": composite,
        }

    async def evaluate_idea(
        self,
        title: str,
        description: str,
        domain: str,
        capital_required: str = "TBD",
        timeline: str = "TBD"
    ) -> dict:
        """Evaluate an idea against physics constraints, 3-world ASI survival, and real FounderLeverage baseline."""
        graph_ctx = await self._get_context(f"{title} {domain} {description}")
        founder_fit = await self.compute_founder_fit(
            title=title,
            description=description,
            domain=domain,
            capital_required=capital_required,
            timeline=timeline
        )
        asi_scores = self.compute_3world_asi_score(
            title=title,
            description=description,
            domain=domain,
        )
        asi_survival_score = asi_scores["composite_score"]

        sys_prompt = "You are ORACLE. Evaluate this idea against absolute physical, thermodynamic, manufacturing limits, and the founder's explicit leverage constraints."
        user_prompt = (
            f"Graph Context:\n{graph_ctx}\n\n"
            f"Founder Leverage Context:\n{founder_fit['rationale']}\n\n"
            f"Idea: {title}\nDesc: {description}\nDomain: {domain}"
        )
        ans = await ask_llm(sys_prompt, user_prompt)
        
        # Log idea to graph
        idea_id = f"idea_{uuid.uuid4().hex[:8]}"
        idea_node = {
            "id": idea_id,
            "title": title,
            "domain": domain,
            "description": description,
            "stage": "concept",
            "first_principles_basis": "Evaluating",
            "assumptions": "[]",
            "kill_conditions": "[]",
            "physical_bottleneck": "TBD",
            "infrastructure_layer": "TBD",
            "asi_survival_score": asi_survival_score,
            "capital_required": capital_required,
            "timeline_to_revenue": timeline,
            "moat_type": "TBD",
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        try:
            await self.engine.add_node("Idea", idea_node)
        except Exception as e:
            logger.warning(f"Note: Idea {idea_id} not persisted to graph ({e})")
        
        return {
            "system": "oracle",
            "action": "evaluate_idea",
            "idea_id": idea_id,
            "result": ans,
            "founder_fit_score": founder_fit["founder_fit_score"],
            "founder_fit": founder_fit,
            "asi_scores": asi_scores,
            "asi_survival_score": asi_survival_score,
        }

    async def compare_opportunities(self, opportunities: list) -> dict:
        """Compare multiple opportunities."""
        sys_prompt = "You are ORACLE. Rank these opportunities by their physical monopoly potential."
        user_prompt = f"Opportunities to compare:\n{opportunities}"
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "oracle", "action": "compare_opportunities", "result": ans}

