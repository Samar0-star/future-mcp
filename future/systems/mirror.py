"""MirrorSystem.

Brutally honest assumption challenger.
"""

import logging
from typing import Any, Dict, List, Optional
from future.graph.engine import GraphEngine
from future.reasoning.llm_client import ask_llm
from future.systems.operator import get_founder_context

logger = logging.getLogger(__name__)

class MirrorSystem:
    def __init__(self, engine=None):
        self.engine = engine or GraphEngine()

    async def get_founder_context(self) -> dict:
        """Query real FounderLeverage records from KùzuDB and return structured founder context."""
        return await get_founder_context(self.engine)

    async def destroy(self, idea_or_belief: str, founder_context: dict = None) -> dict:
        """Destroy an idea with 6 attack vectors (Physics, Capital, Timeline, Competition, Energy, Founder-Fit)."""
        ctx = founder_context or await self.get_founder_context()
        operator = ctx.get("operator", {})

        sys_prompt = (
            "You are MIRROR — the ruthless adversarial red-team destruction engine of FUTURE OS. "
            "Your mandate is to expose every fatal assumption, physical wall, capital mismatch, and founder vulnerability. "
            "Destroy this idea using 6 attack vectors: 1. Physics, 2. Capital, 3. ASI Timeline, 4. Competition, 5. Energy, 6. Founder-Fit. "
            "For Vector 6 (Founder-Fit), test strictly against the operator's real constraints and asymmetric leverage."
        )
        user_prompt = (
            f"Target Thesis / Idea: {idea_or_belief}\n\n"
            f"=== REAL FOUNDER LEVERAGE & CONSTRAINTS (Vector 6 Baseline) ===\n"
            f"- Demographic / Cognitive: High-agency sovereign operator, {operator.get('curriculum', 'STEM Curriculum')}, {operator.get('location', 'Global / Remote')}\n"
            f"- Hardware Limits: {operator.get('hardware', 'Sovereign compute workstation')}\n"
            f"- Daily Execution Velocity: {operator.get('daily_hours', '14-16h Vanguard protocol')}\n"
            f"- Systems Architecture: {operator.get('flagship', 'Aetherix/Ultron')} sovereign agent swarms\n"
            f"- Capital Path: {operator.get('capital_bridge', 'Software cash flow ($1M+) bridging to physical capital')}\n\n"
            f"Execute MIRROR's full 6-vector destruction sequence (Physics, Capital, Timeline, Competition, Energy, Founder-Fit). "
            f"For Vector 6 (Founder-Fit), specifically attack whether this high-agency sovereign operator with a sovereign compute workstation in Global / Remote "
            f"can realistically execute this without fatal capital, hardware, or regulatory failure."
        )
        ans = await ask_llm(sys_prompt, user_prompt)
        return {
            "system": "mirror",
            "action": "destroy",
            "target": idea_or_belief,
            "vectors": ["Physics", "Capital", "ASI Timeline", "Competition", "Energy", "Founder-Fit"],
            "founder_context": ctx,
            "result": ans,
        }

    async def evaluate_challenge(self, target: str, challenge_type: str = "founder-fit") -> dict:
        """Evaluate a targeted adversarial challenge against real FounderLeverage and system constraints."""
        founder_ctx = await self.get_founder_context()
        sys_prompt = (
            f"You are MIRROR — the adversarial red-teamer of FUTURE OS. "
            f"Conduct a brutal attack along the '{challenge_type}' vector against the target position. "
            f"Ground your attack in real physical constraints and the operator's actual baseline."
        )
        user_prompt = (
            f"Target Position: {target}\n"
            f"Challenge Vector: {challenge_type}\n"
            f"Operator Baseline: {founder_ctx.get('summary', '')}\n"
            f"Deliver:\n"
            f"1. Steel Man Formulation\n"
            f"2. Brutal Destruction Argument\n"
            f"3. Attack Severity (1-10)\n"
            f"4. Precise Survival Condition"
        )
        ans = await ask_llm(sys_prompt, user_prompt)
        return {
            "system": "mirror",
            "action": "evaluate_challenge",
            "target": target,
            "challenge_type": challenge_type,
            "founder_context": founder_ctx,
            "result": ans,
        }

    async def find_assumptions(self, plan: str) -> dict:
        """Find hidden assumptions."""
        sys_prompt = "You are MIRROR. Extract the hidden assumptions in this plan."
        user_prompt = f"Plan: {plan}"
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "mirror", "action": "find_assumptions", "result": ans}

    async def red_team(self, plan: str) -> dict:
        """Red team a plan."""
        sys_prompt = "You are MIRROR. Act as an adversarial red team against this plan."
        user_prompt = f"Plan: {plan}"
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "mirror", "action": "red_team", "result": ans}

    async def persist_challenge(self, challenge: dict) -> str:
        """Validate and persist a Challenge node in KùzuDB."""
        cid = challenge["id"]
        target = challenge["target"]
        ctype = challenge["challenge_type"]
        steel_man = challenge["steel_man"]
        destruction = challenge["destruction_argument"]
        severity = int(challenge["severity"])
        survival = challenge["survival_condition"]

        if not (1 <= severity <= 10):
            raise ValueError(f"Challenge severity must be in [1, 10], got {severity}")
        if not survival or len(survival.strip()) == 0:
            raise ValueError("Challenge survival_condition cannot be empty")

        res = await self.engine.cypher("MATCH (c:Challenge {id: $id}) RETURN c.id AS id", {"id": cid})
        if not res:
            await self.engine.add_node("Challenge", {
                "id": cid,
                "target": target,
                "challenge_type": ctype,
                "steel_man": steel_man,
                "destruction_argument": destruction,
                "severity": severity,
                "survival_condition": survival,
            })
            logger.info(f"Persisted Challenge {cid}")
        return cid

    async def execute_core_theses_red_team(self) -> List[dict]:
        """Execute full 6-vector destruction sequence against the 3 standing core theses."""
        theses_challenges = [
            # 1. 4 Hard Currencies Thesis
            {
                "id": "chal_4hard_physics",
                "target": "4 Hard Currencies Thesis (Baseload Power, Silicon, Prime Land, Heavy Rare Earths)",
                "challenge_type": "physics",
                "steel_man": "Physical computing requires continuous Megawatts, coherent silicon dies, prime geographic land, and rare earth elements.",
                "destruction_argument": "Landauer thermodynamic limit is outmatched by irreversible CMOS dissipation (>100,000x Landauer); reversible computing, 3D monolithic photonics, and orbital vacuum topologies can decouple compute throughput from terrestrial land and mineral concentrations.",
                "severity": 8,
                "survival_condition": "Focus on thermodynamic and topological bottlenecks where physical laws cannot be bypassed by algorithmic or photonic substitution.",
            },
            {
                "id": "chal_4hard_capital",
                "target": "4 Hard Currencies Thesis (Baseload Power, Silicon, Prime Land, Heavy Rare Earths)",
                "challenge_type": "capital",
                "steel_man": "Institutional capital ($100B+) is required to corner physical power plants and gigafabs.",
                "destruction_argument": "High interest rates and sovereign balance sheet strain make $50B single-site capex projects vulnerable to stranded asset risk if algorithmic test-time compute scaling reduces training Megawatt intensity.",
                "severity": 8,
                "survival_condition": "Position upstream in high-margin IP licensing and modular software simulation rather than capital-intensive asset ownership.",
            },
            {
                "id": "chal_4hard_timeline",
                "target": "4 Hard Currencies Thesis (Baseload Power, Silicon, Prime Land, Heavy Rare Earths)",
                "challenge_type": "timeline",
                "steel_man": "Transmission interconnection queues in PJM/ERCOT take 7+ years, guaranteeing incumbent monopoly value.",
                "destruction_argument": "Behind-the-meter co-location, stranded natural gas flare capture, and modular micro-reactors can bypass public utility queue timelines in 24-36 months.",
                "severity": 7,
                "survival_condition": "Deploy strictly behind-the-meter at existing operating nuclear/industrial sites with grandfathered switchyards.",
            },
            {
                "id": "chal_4hard_competition",
                "target": "4 Hard Currencies Thesis (Baseload Power, Silicon, Prime Land, Heavy Rare Earths)",
                "challenge_type": "competition",
                "steel_man": "Tech hyperscalers (Microsoft, Amazon, Alphabet, Meta) have multi-hundred-billion dollar balance sheets to lock in every baseload contract.",
                "destruction_argument": "Hyperscaler monopsony competition triggers anti-trust utility investigations and ratepayer backlash against rising residential electricity tariffs, capping hyperscaler capture.",
                "severity": 8,
                "survival_condition": "Sell critical enabling technology (substation cooling, MVDC breakers) neutrally to all competing hyperscalers.",
            },
            {
                "id": "chal_4hard_energy",
                "target": "4 Hard Currencies Thesis (Baseload Power, Silicon, Prime Land, Heavy Rare Earths)",
                "challenge_type": "energy",
                "steel_man": "Firm baseload power is non-negotiable; intermittency of wind/solar cannot power 99.999% SLA datacenters.",
                "destruction_argument": "Advanced ultra-deep EGS geothermal and modular supercritical CO2 cycles can achieve 95%+ capacity factors in non-traditional geographies, breaking geographic energy monopolies.",
                "severity": 7,
                "survival_condition": "Build closed-loop thermodynamic working fluid infrastructure that operates independent of surface water or local weather.",
            },
            {
                "id": "chal_4hard_founder_fit",
                "target": "4 Hard Currencies Thesis (Baseload Power, Silicon, Prime Land, Heavy Rare Earths)",
                "challenge_type": "founder-fit",
                "steel_man": "Owning physical power plants and deeded acreage guarantees ultimate civilizational leverage.",
                "destruction_argument": "Operator (High-agency sovereign operator, Sovereign compute workstation, Global / Remote) cannot acquire deeded US acreage or negotiate 20-year utility PPAs directly; direct physical ownership is impossible without institutional capital.",
                "severity": 8,
                "survival_condition": "Founder must operate as an asymmetric software/simulation layer, creating software cash flow ($1M+) and synthetic off-takes rather than attempting direct physical asset ownership.",
            },
            # 2. Terafab Scale Claims
            {
                "id": "chal_terafab_physics",
                "target": "Terafab Scale Claims (10x TSMC Gigafab, 100k wpm)",
                "challenge_type": "physics",
                "steel_man": "Concentrating 100,000 wafer-starts/month in a single mega-foundry maximizes economies of scale and automation.",
                "destruction_argument": "Extreme thermomechanical CTE warpage and reticle stitching yield decay on multi-reticle dies; cooling 2,000W+ packages exceeds conventional air/liquid cold-plate limits.",
                "severity": 9,
                "survival_condition": "Focus on monolithic 3D logic with backside power delivery (PowerVia) and micro-channel diamond substrates.",
            },
            {
                "id": "chal_terafab_capital",
                "target": "Terafab Scale Claims (10x TSMC Gigafab, 100k wpm)",
                "challenge_type": "capital",
                "steel_man": "Multi-fab gigaclusters amortize cleanroom infrastructure across millions of advanced dies.",
                "destruction_argument": "A single 10x gigafab costs >$150 Billion; equipment depreciation at 2nm/A16 nodes occurs in 36-48 months, exposing investors to catastrophic write-downs if architecture shifts to specialized ASICs.",
                "severity": 9,
                "survival_condition": "Target fabless component optimization and post-silicon photonic interposer integration.",
            },
            {
                "id": "chal_terafab_timeline",
                "target": "Terafab Scale Claims (10x TSMC Gigafab, 100k wpm)",
                "challenge_type": "timeline",
                "steel_man": "Advanced packaging and foundry construction can be completed within 4 years using modular cleanrooms.",
                "destruction_argument": "ASML High-NA EUV lithography tool lead times are 3-5 years with worldwide output capped at <20 units/yr; specialized optics from Zeiss have zero surge capacity.",
                "severity": 9,
                "survival_condition": "Build around existing mature EUV and deep-UV toolsets with novel 2.5D/3D heterogeneous packaging architectures.",
            },
            {
                "id": "chal_terafab_competition",
                "target": "Terafab Scale Claims (10x TSMC Gigafab, 100k wpm)",
                "challenge_type": "competition",
                "steel_man": "Western governments and private consortia will subsidize national champion mega-foundries.",
                "destruction_argument": "TSMC accumulated process engineering tacit knowledge cannot be replicated by capital alone; government subsidies create bloated cost structures with low operational yields.",
                "severity": 8,
                "survival_condition": "Compete on niche heterogeneous packaging and interconnect IP rather than monolithic front-end fab volume.",
            },
            {
                "id": "chal_terafab_energy",
                "target": "Terafab Scale Claims (10x TSMC Gigafab, 100k wpm)",
                "challenge_type": "energy",
                "steel_man": "Dedicated utility substations can supply the 2.5 GW required for continuous cleanroom operation.",
                "destruction_argument": "Ultra-pure water (UPW) recycling plants and liquid nitrogen cryogenic chillers consume 40% of fab electricity, competing directly with datacenter power allocations.",
                "severity": 8,
                "survival_condition": "Develop water-free cryogenic recycling loops and low-energy dielectric deposition processes.",
            },
            {
                "id": "chal_terafab_founder_fit",
                "target": "Terafab Scale Claims (10x TSMC Gigafab, 100k wpm)",
                "challenge_type": "founder-fit",
                "steel_man": "Semiconductor manufacturing is the foundation of the AI era and the ultimate strategic asset.",
                "destruction_argument": "Cleanroom construction requires >$50 Billion upfront and decades of materials science PhD teams; completely inaccessible to an early-stage solo operator.",
                "severity": 10,
                "survival_condition": "Operate purely at the EDA simulation, algorithmic interposer layout, and thermal CFD modeling layer on local sovereign compute hardware.",
            },
            # 3. 2036 Post-Money Abundance Horizon
            {
                "id": "chal_abundance_physics",
                "target": "2036 Post-Money Abundance Horizon (Nordhaus Singularity)",
                "challenge_type": "physics",
                "steel_man": "Complete automation of cognitive and robotic labor reduces the marginal cost of all goods and services to near zero.",
                "destruction_argument": "Thermodynamic entropy and finite crustal mineral reserves enforce hard physical floors on physical goods; Landauer limits constrain planetary compute density.",
                "severity": 8,
                "survival_condition": "Anchor business models in physical thermodynamic chokepoints and mineral recycling rather than theoretical infinite digital abundance.",
            },
            {
                "id": "chal_abundance_capital",
                "target": "2036 Post-Money Abundance Horizon (Nordhaus Singularity)",
                "challenge_type": "capital",
                "steel_man": "Capital abundance will eliminate interest rates and traditional financial scarcity by 2036.",
                "destruction_argument": "Hirsch positional goods (prime physical geography, historical artifacts, sovereign governance rights) have zero supply elasticity and will experience hyper-inflationary value concentration.",
                "severity": 9,
                "survival_condition": "Accumulate physical positional assets and sovereign compute governance infrastructure rather than depreciating software tokens.",
            },
            {
                "id": "chal_abundance_timeline",
                "target": "2036 Post-Money Abundance Horizon (Nordhaus Singularity)",
                "challenge_type": "timeline",
                "steel_man": "Recursive self-improving AI reaches superhuman engineering capability by 2030, transforming all manufacturing by 2036.",
                "destruction_argument": "Regulatory friction, environmental reviews (NEPA), nuclear safety licensing (NRC), and geopolitical conflict introduce multi-decade inertia that software intelligence cannot unilaterally bypass.",
                "severity": 8,
                "survival_condition": "Target unregulated and extra-jurisdictional domains (orbital compute, international waters, private off-grid microgrids).",
            },
            {
                "id": "chal_abundance_competition",
                "target": "2036 Post-Money Abundance Horizon (Nordhaus Singularity)",
                "challenge_type": "competition",
                "steel_man": "Open-source AI models and commoditized robotics will democratize production for all humanity.",
                "destruction_argument": "Acemoglu rent capture: Incumbent monopolies enforce intellectual property, spectrum, and physical land chokepoints to capture 90%+ of AI surplus, preventing post-money deflation.",
                "severity": 8,
                "survival_condition": "Position in physical chokepoints and proprietary thermodynamic infrastructure rather than broad software abundance.",
            },
            {
                "id": "chal_abundance_energy",
                "target": "2036 Post-Money Abundance Horizon (Nordhaus Singularity)",
                "challenge_type": "energy",
                "steel_man": "Fusion and planetary solar will provide infinite free energy, powering universal physical abundance.",
                "destruction_argument": "Heat rejection to the planetary biosphere is bounded by radiative equilibrium (Earth thermal balance limit of approx 0.1% solar irradiance); terrestrial energy growth hits a hard thermal cap regardless of generation method.",
                "severity": 8,
                "survival_condition": "Architect heat-rejection infrastructure for extraterrestrial orbital radiator topologies.",
            },
            {
                "id": "chal_abundance_founder_fit",
                "target": "2036 Post-Money Abundance Horizon (Nordhaus Singularity)",
                "challenge_type": "founder-fit",
                "steel_man": "A young founder can build broad software products and wait for global abundance to solve physical problems.",
                "destruction_argument": "Waiting for post-money abundance is passive optimism; an operator who does not secure cash flow and physical assets will be disintermediated by incumbent AI conglomerates.",
                "severity": 9,
                "survival_condition": "Ruthlessly compound software cash flow ($1M+) through sovereign agent swarms during the 2026-2030 window to acquire proprietary hardware assets before hyper-financialization locks them out.",
            },
        ]

        results = []
        for c in theses_challenges:
            await self.persist_challenge(c)
            results.append(c)

        return results

