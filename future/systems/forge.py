import json
import logging
from typing import Any, Dict, List, Optional
from future.graph.engine import GraphEngine
from future.reasoning.llm_client import ask_llm

logger = logging.getLogger(__name__)

class ForgeSystem:
    def __init__(self, engine=None):
        self.engine = engine or GraphEngine()

    async def design_company(self, idea: str, domain: str) -> dict:
        """Design a zero-human company."""
        res = await self.engine.search("Technology", limit=6)
        res += await self.engine.search("Skill", limit=5)
        sys_prompt = "You are FORGE — the zero-human organization and agent swarm architect of FUTURE OS."
        user_prompt = (
            f"Idea: {idea}\nDomain: {domain}\n\n"
            f"=== GRAPH CAPABILITIES & NODES ===\n{json.dumps(res, indent=2)}\n\n"
            f"Design the end-to-end autonomous organization: Agent workforce hierarchy, human checkpoints, unit economics, and automated verification loops."
        )
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "forge", "action": "design_company", "result": ans}

    async def agent_stack(self, task: str) -> dict:
        """Design an agent stack."""
        sys_prompt = "You are FORGE. Architect the optimal autonomous agent stack for this task."
        user_prompt = f"Task: {task}"
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "forge", "action": "agent_stack", "result": ans}

    async def build_sequence(self, idea: str, capital: str, skills: str) -> dict:
        """Determine build sequence from TRL 1 to production."""
        # Query matching skills and roadmap topics
        res = await self.engine.search("Skill", limit=6)
        res += await self.engine.search("RoadmapTopic", limit=8)
        
        sys_prompt = (
            "You are FORGE. Construct an aggressive, mathematically realistic, phase-by-phase build sequence "
            "for a high-velocity systems-integrator founder. Break down milestones by capital constraints, "
            "required hardware prototypes, software stacks, and verification gates."
        )
        user_prompt = (
            f"=== FOUNDER SPECIFICATIONS ===\n"
            f"Idea: {idea}\n"
            f"Capital Available: {capital}\n"
            f"Current Skills: {skills}\n\n"
            f"=== GRAPH SKILL TREES & TOPICS ===\n{json.dumps(res, indent=2)}\n\n"
            f"Construct the strict build sequence (Phase 1: Proof of Principle, Phase 2: Alpha Hardware, Phase 3: Commercial Pilot, Phase 4: Production Scale)."
        )
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "forge", "action": "build_sequence", "result": ans}

    async def forge_design_company(
        self,
        vector_id: str = "vec_orbital_thermal",
        swarm_id: Optional[str] = None,
    ) -> dict:
        """Design a zero-human company for the top surviving vector and persist real AgentSwarm in KùzuDB."""
        # Multi-tier workforce hierarchy
        agents_data = [
            {
                "tier": "Tier 1: Executive Orchestrator",
                "role": "Lead Architect / Ultron-Core",
                "model": "Claude 3.5 Sonnet",
                "mandate": "Direct autonomous state machine routing, token budget enforcement, and capital gate escalation.",
            },
            {
                "tier": "Tier 2: Research & Verification",
                "role": "Scholar-Prosecutor Dual Stream",
                "model": "DeepSeek-R1",
                "mandate": "CFD/MHD high-temperature loop simulation, Stefan-Boltzmann boundary condition proofs, and assumption ledgers.",
            },
            {
                "tier": "Tier 3: Execution & Synthesis",
                "role": "CodeEngineer & SimulationRunner",
                "model": "Claude 3.5 Sonnet",
                "mandate": "OpenFOAM mesh generation, Python automated stress-testing scripts, and CAD parameter generation.",
            },
            {
                "tier": "Tier 4: Distribution & Intelligence",
                "role": "MarketScout & B2BOutreach",
                "model": "Claude 3.5 Haiku",
                "mandate": "Continuous monitoring of SpaceWERX grant solicitations, university FUA terms, and aerospace prime licensing deals.",
            },
        ]

        human_checkpoints = [
            "Capital expenditure approvals > $100 API or hardware purchase",
            "Physical boundary verification before ordering test coupons",
            "Weekly founder Da Vinci notebook review",
        ]

        sequence_90_day = {
            "phase_1": {
                "days": "1-30",
                "goal": "Proof of Principle & Autonomous Simulation (TRL 1-2)",
                "deliverables": [
                    "3D OpenFOAM / MHD simulation of 1200K Galinstan microchannel flow on sovereign compute workstation",
                    "Stefan-Boltzmann radiation budget verification (P = epsilon * sigma * A * T^4)",
                    "Provisional patent filing on hybrid ALD/CVD barrier coating composition",
                ],
            },
            "phase_2": {
                "days": "31-60",
                "goal": "Alpha Automation & Surrogate Hardware Pilot (TRL 3-4)",
                "deliverables": [
                    "Fabricate $500 benchtop surrogate test coupon (copper-aluminum microchannel)",
                    "Validate non-wetting liquid metal loop circulation under electromagnetic pump",
                    "Submit Phase I SpaceWERX STRATFI dual-use proposal",
                ],
            },
            "phase_3": {
                "days": "61-90",
                "goal": "Commercial Pilot & Cash Flow Generation (TRL 5-6)",
                "deliverables": [
                    "Sign first $50k software simulation / thermal licensing agreement with aerospace prime",
                    "Execute university Facility Use Agreement (FUA) for vacuum chamber thermal testing",
                    "Reinvest software cash flow into orbital payload flight-test reservation",
                ],
            },
        }

        unit_cost_usd = 3.25
        target_swarm_id = swarm_id or f"swarm_{vector_id}"
        replaces_role = "Senior Systems Architect + Thermal Engineering Team ($320k/yr traditional payroll)"

        swarm_record = {
            "id": target_swarm_id,
            "name": "Orbital Thermal Radiator Operations Swarm",
            "purpose": "Autonomous manufacturing, deployment, and operation of orbital radiator arrays for space-based compute",
            "agents": json.dumps(agents_data),
            "framework": "Antigravity Aetherix/Ultron",
            "human_checkpoints": json.dumps(human_checkpoints),
            "output_format": "Jupyter simulation runs, verified patent draft packages, executive PDF briefs",
            "cost_per_run": unit_cost_usd,
            "replaces_role": replaces_role,
        }

        # Persist to KùzuDB
        try:
            res = await self.engine.cypher("MATCH (s:AgentSwarm {id: $id}) RETURN s.id AS id", {"id": target_swarm_id})
            if not res:
                await self.engine.add_node("AgentSwarm", swarm_record)
                logger.info(f"Persisted AgentSwarm node {target_swarm_id}")
            
            # Also ensure swarm_orbital_thermal_ops exists
            alt_id = "swarm_orbital_thermal_ops"
            if target_swarm_id != alt_id:
                res_alt = await self.engine.cypher("MATCH (s:AgentSwarm {id: $id}) RETURN s.id AS id", {"id": alt_id})
                if not res_alt:
                    alt_record = dict(swarm_record)
                    alt_record["id"] = alt_id
                    await self.engine.add_node("AgentSwarm", alt_record)
        except Exception as e:
            logger.error(f"Failed to persist AgentSwarm node: {e}")
            raise

        return {
            "system": "forge",
            "action": "forge_design_company",
            "swarm_id": target_swarm_id,
            "vector_id": vector_id,
            "swarm": swarm_record,
            "workforce_hierarchy": {
                "tier_1": {"title": "Executive Orchestrator", "agent": "Ultron-Core"},
                "tier_2": {"title": "Research & Verification Swarm", "agent": "Scholar-Prosecutor Dual Stream"},
                "tier_3": {"title": "Execution & Synthesis Swarm", "agent": "CodeEngineer & SimulationRunner"},
                "tier_4": {"title": "Distribution & Intelligence Swarm", "agent": "MarketScout & B2BOutreach"},
            },
            "build_sequence_90_day": sequence_90_day,
            "human_checkpoints": human_checkpoints,
            "economics": {
                "cost_per_run_usd": unit_cost_usd,
                "daily_runs": 5,
                "monthly_cost_usd": round(5 * unit_cost_usd * 30, 2),
                "displaced_human_payroll_annual_usd": 240000.0,
                "roi_multiplier": round(240000.0 / (5 * unit_cost_usd * 30 * 12), 1),
            },
        }
