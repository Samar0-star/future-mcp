#!/usr/bin/env python3
"""Ingest Fossil Fuel Civilizational Foundation, Petrochemical Architecture, and AI Dash for Gas Intelligence into KùzuDB.

Breakthroughs & Foundations Ingested:
1. Natural Gas Combined Cycle (NGCC) & Aeroderivative Turbines for AI Baseload (GE Vernova 7HA/9HA, Siemens 60-64% efficiency)
2. Haber-Bosch Catalytic Ammonia Synthesis (Methane-Coupled, ~4 Billion Caloric Population Dependency)
3. Ultra-Long Lateral Hydraulic Fracturing & Horizontal Drilling (Permian/Marcellus tight shale exploitation)
4. Fluid Catalytic Cracking (FCC) & Steam Cracking Petrochemical Synthesis (Olefins, Aromatics, Material Bedrock)
5. Global Fossil Fuel 86% Primary Energy Dominance (Energy density wall, heavy transport impossibility)
6. AI Datacenter Dash for Gas Turbines (3-7 year transmission queue bypass, behind-the-meter co-location)
7. Haber-Bosch Four Billion Caloric Sustenance (50% human tissue nitrogen derivation)
"""

import asyncio
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path

# Setup paths
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from future.systems.operator import get_safe_engine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ingest-fossil-fuel")

NEW_TECHNOLOGIES = [
    {
        "id": "tech_ngcc_gas_turbines_ai_power",
        "name": "Natural Gas Combined Cycle (NGCC) & Aeroderivative Turbines for AI Baseload",
        "domain": "dom_energy",
        "trl": 9,
        "description": "Advanced heavy-duty H-class (GE Vernova 7HA/9HA, Siemens SGT5-9000HL) and modular aeroderivative gas turbines (GE LM6000) deployed behind-the-meter for 1-5 GW hyperscaler AI datacenter campuses, delivering 60-64% thermal efficiency, 99.999% baseload availability, and 12-18 month commissioning to bypass 3-7 year transmission grid interconnect delays.",
        "physical_bottleneck": "High-temperature nickel-base superalloy single-crystal turbine blade creep and thermal barrier ceramic coatings operating above 1,600°C; pipeline natural gas supply line pressure stabilization.",
        "capital_bottleneck": "Turbine manufacturing order backlogs (2-4 year lead times) and massive CapEx ($1.2M-$1.8M per MW installed capacity).",
        "when_mature": "2024",
        "who_owns_it": "GE Vernova / Siemens Energy / Mitsubishi Heavy Industries",
        "opportunity_gap": "Modular rapid-deploy containerized gas turbines with on-site fuel blending and microgrid synchronous inertia control for multi-hundred-megawatt GPU clusters.",
        "asi_acceleration": "Critical — provides the only viable physical electric baseload capable of powering the 2025-2030 AGI training run expansions."
    },
    {
        "id": "tech_haber_bosch_ammonia_synthesis",
        "name": "Haber-Bosch Catalytic Ammonia Synthesis (Methane-Coupled)",
        "domain": "dom_cellular_agriculture",
        "trl": 9,
        "description": "Thermochemical catalytic fixation of unreactive atmospheric dinitrogen (N2) using hydrogen produced via Steam Methane Reforming (SMR) of natural gas over promoted iron catalysts at 15-25 MPa and 400-500°C, producing ~180 million tonnes of ammonia per year and sustaining ~50% of global human caloric protein intake (~4 billion people).",
        "physical_bottleneck": "High activation energy barrier of the N≡N triple bond (945 kJ/mol) requiring extreme pressure and temperature, balancing thermodynamic conversion equilibrium against kinetic reaction rates.",
        "capital_bottleneck": "Capital-intensive world-scale ammonia synthesis plants ($1B-$2B per facility) and pipeline infrastructure.",
        "when_mature": "1913",
        "who_owns_it": "Nutrien / Yara International / CF Industries / SABIC / Sinopec",
        "opportunity_gap": "Electrocatalytic ambient nitrogen reduction, small-scale modular green ammonia reactors, and bio-engineered synthetic diazotrophic soil microbiomes.",
        "asi_acceleration": "High — represents the non-negotiable chemical foundation of global human biological survival during the AGI transition."
    },
    {
        "id": "tech_hydraulic_fracturing_shale_unconventional",
        "name": "Ultra-Long Lateral Hydraulic Fracturing & Horizontal Drilling",
        "domain": "dom_energy",
        "trl": 9,
        "description": "Subsurface hydrocarbon extraction technology utilizing 3-5 km horizontal laterals into ultra-tight shale formations (<0.1 millidarcies), injecting high-pressure slickwater (70-100 MPa) and high-sphericity ceramic proppants to stimulate capillary hydrocarbon permeability, unlocking vast tight-oil and shale-gas reserves in the Permian, Marcellus, and Bakken basins.",
        "physical_bottleneck": "Subsurface fracture network propagation physics, proppant embedment/crushing under high closure stress, and steep decline curves (60-70% production drop in Year 1).",
        "capital_bottleneck": "Continuous high-rate drilling and completion (D&C) capital expenditure required to offset rapid production decline rates.",
        "when_mature": "2010",
        "who_owns_it": "ExxonMobil / Chevron / EOG Resources / SLB / Halliburton",
        "opportunity_gap": "AI-driven autonomous rotary steerable systems (RSS), smart proppants with downhole micro-sensors, and waterless supercritical CO2 fracturing.",
        "asi_acceleration": "High — secured North American energy sovereignty and inexpensive natural gas feedstocks for US AI hyperscalers."
    },
    {
        "id": "tech_fluid_catalytic_cracking_petrochemicals",
        "name": "Fluid Catalytic Cracking (FCC) & Steam Cracking Petrochemical Synthesis",
        "domain": "dom_materials_science",
        "trl": 9,
        "description": "Continuous thermochemical conversion systems cracking high-molecular-weight petroleum fractions (vacuum gas oils, naphtha, ethane) over ultrastable Y-zeolite catalysts at 500-850°C to produce essential light olefins (ethylene, propylene, butadiene) and aromatics (BTX) that serve as the non-energy building blocks for 100% of modern plastics, synthetic elastomers, lubricants, and carbon fibers.",
        "physical_bottleneck": "Coke deposition deactivation of catalytic acid sites, equilibrium catalyst makeup requirements, and extreme furnace tube metallurgy under high-temperature carburization.",
        "capital_bottleneck": "Multi-billion-dollar world-scale petrochemical complexes and cryogenic distillation fractionation columns.",
        "when_mature": "1942",
        "who_owns_it": "Dow / LyondellBasell / BASF / ExxonMobil Chemical / Sinopec / SABIC",
        "opportunity_gap": "Crude-to-chemicals direct catalytic conversion (reducing intermediate refining stages) and electric cracking furnace heating via high-temperature plasma.",
        "asi_acceleration": "Foundational — supplies the physical carbon substrate for all robotics, medical hardware, cleanroom consumables, and semiconductor packaging."
    }
]

NEW_KNOWLEDGE_EPISODES = [
    {
        "id": "know_global_fossil_fuel_86_percent_primary_energy",
        "source": "Energy Institute Statistical Review of World Energy (2024-2026)",
        "content_summary": "Despite multi-decade global transition investments, fossil fuels (oil, natural gas, coal) continue to provide 84%–86% of global primary energy in 2025/2026, reaching all-time record absolute consumption (~103M barrels/day oil, 4.1T m³ gas, 8.7B tonnes coal). Hydrocarbons possess a 50x gravimetric energy density advantage over lithium-ion batteries.",
        "domain": "dom_energy",
        "key_entities": "Fossil Fuels, Primary Energy, Energy Density, Crude Oil, Natural Gas, Coal, Energy Institute, IEA",
        "key_insights": "Civilization's physical thermodynamic layer cannot be rapidly decarbonized without resolving gravimetric energy density deficits in heavy shipping, trans-continental aviation, and high-heat industrial manufacturing.",
        "contradicts": "Popular narratives asserting fossil fuels are in rapid, near-term terminal decline across heavy industry and transport.",
        "supports": "The 4 Hard Currencies thesis, Breguet Range transport impossibility theorems, and physical realism in compute and infrastructure planning.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_ai_datacenter_dash_for_gas_turbines",
        "source": "Hyperscaler 10-K Filings, PJM Interconnection & ERCOT Interconnect Filings (2025-2026)",
        "content_summary": "Facing 3-to-7 year utility grid transmission interconnection queues and renewable intermittency, hyperscalers (Microsoft, Meta, AWS, Google, xAI) are procuring gigawatt-scale behind-the-meter Natural Gas Combined Cycle (NGCC) and aeroderivative turbines for AI datacenter clusters.",
        "domain": "dom_energy",
        "key_entities": "AI Datacenters, Natural Gas Turbines, GE Vernova, Siemens Energy, PJM, ERCOT, Hyperscalers, Baseload Power",
        "key_insights": "Natural gas is the indispensable physical bridge for the 2025-2030 AGI scaling phase; without behind-the-meter gas generation, gigawatt AI clusters cannot achieve required 99.999% uptime.",
        "contradicts": "Assumptions that 100% intermittent renewable generation (wind/solar) can independently power synchronous multi-gigawatt GPU superclusters.",
        "supports": "Energy as the foundational hard currency of artificial intelligence; behind-the-meter microgrid architectures.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_haber_bosch_four_billion_population_support",
        "source": "Vaclav Smil: Enriching the Earth; Nature Geoscience Demographic Nitrogen Audits",
        "content_summary": "Haber-Bosch synthetic nitrogen fertilizer production, powered by Steam Methane Reforming of natural gas, provides the nitrogen atoms for ~50% of the proteins in the human body; approximately 4 billion humans (half the global population) directly depend on natural gas for caloric survival.",
        "domain": "dom_cellular_agriculture",
        "key_entities": "Haber-Bosch, Vaclav Smil, Steam Methane Reforming, Synthetic Fertilizer, Nitrogen Cycle, Global Caloric Baseline",
        "key_insights": "Natural gas is not merely an energy vector; it is the non-negotiable chemical feedstock preventing catastrophic global famine; terminating natural gas inputs causes 4 billion human starvation within 12-18 months.",
        "contradicts": "Arguments that natural gas extraction can be abruptly halted without immediate, catastrophic loss of human life.",
        "supports": "Civilizational fragility models, synthetic biology and decentralized nutrient synthesis research.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    }
]

async def main():
    logger.info("Initializing GraphEngine in write mode...")
    engine = get_safe_engine(read_only=False)

    try:
        # 1. Ingest Technologies
        for t in NEW_TECHNOLOGIES:
            check_q = "MATCH (tech:Technology {id: $id}) RETURN tech.id"
            existing = await engine.cypher(check_q, {"id": t["id"]})
            if not existing:
                insert_q = """
                CREATE (tech:Technology {
                    id: $id,
                    name: $name,
                    domain: $domain,
                    trl: $trl,
                    description: $description,
                    physical_bottleneck: $physical_bottleneck,
                    capital_bottleneck: $capital_bottleneck,
                    when_mature: $when_mature,
                    who_owns_it: $who_owns_it,
                    opportunity_gap: $opportunity_gap,
                    asi_acceleration: $asi_acceleration
                })
                """
                await engine.cypher(insert_q, t)
                logger.info(f"Created Technology node: {t['id']}")
            else:
                logger.info(f"Technology node {t['id']} already exists, skipping.")

            # Connect TECH_IN_DOMAIN safely without MERGE on relationship
            rel_check = "MATCH (tech:Technology {id: $id})-[:TECH_IN_DOMAIN]->(dom:Domain {id: $domain}) RETURN tech.id"
            existing_rel = await engine.cypher(rel_check, {"id": t["id"], "domain": t["domain"]})
            if not existing_rel:
                rel_q = """
                MATCH (tech:Technology {id: $id}), (dom:Domain {id: $domain})
                CREATE (tech)-[:TECH_IN_DOMAIN]->(dom)
                """
                await engine.cypher(rel_q, {"id": t["id"], "domain": t["domain"]})
                logger.info(f"Connected {t['id']} -> {t['domain']}")

        # 2. Ingest Knowledge Episodes
        for k in NEW_KNOWLEDGE_EPISODES:
            check_q = "MATCH (ep:KnowledgeEpisode {id: $id}) RETURN ep.id"
            existing = await engine.cypher(check_q, {"id": k["id"]})
            if not existing:
                insert_q = """
                CREATE (ep:KnowledgeEpisode {
                    id: $id,
                    source: $source,
                    content_summary: $content_summary,
                    domain: $domain,
                    key_entities: $key_entities,
                    key_insights: $key_insights,
                    contradicts: $contradicts,
                    supports: $supports,
                    ingested_at: $ingested_at
                })
                """
                await engine.cypher(insert_q, k)
                logger.info(f"Created KnowledgeEpisode node: {k['id']}")
            else:
                logger.info(f"KnowledgeEpisode node {k['id']} already exists, skipping.")

        # Checkpoint graph
        await engine.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        engine.close()
        logger.info("Engine closed cleanly.")

if __name__ == "__main__":
    asyncio.run(main())
