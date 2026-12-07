#!/usr/bin/env python3
"""Deep Ingestion of Fossil Fuel Civilizational Entities, Physics Constraints, Resource Nodes, Companies, Ideas, and Challenges into KùzuDB.

Ingests:
1. Physics Constraints:
   - Breguet Range Battery Aviation Gravimetric Deficit
   - Carnot Thermal Efficiency Limit on Combined-Cycle Turbines
   - Dinitrogen Triple Bond Dissociation Energy Barrier (945 kJ/mol)
2. Resource Nodes:
   - Permian Basin Unconventional Hydrocarbon Reservoirs
   - Strait of Hormuz 20.5M bpd Strategic Maritime Artery
   - Marcellus & Utica Shale Gas Basin
3. Companies:
   - GE Vernova (7HA/9HA & LM6000 gas turbines for AI baseload)
   - Siemens Energy (SGT5-9000HL & HVDC grid infrastructure)
   - CF Industries Holdings (World-scale Haber-Bosch ammonia synthesis network)
4. Ideas:
   - Wellhead & Pipeline Behind-the-Meter Natural Gas AI Datacenter Island
   - Modular Electrocatalytic Ambient-Pressure Ammonia Synthesis
5. Challenges:
   - Attack on All-Electric Battery Long-Haul Aviation & Shipping
   - Attack on Unilateral Rapid Natural Gas Moratorium (Haber-Bosch Demographic Famine)
6. Synaptic Edge Wiring across CONSTRAINS, RES_IN_DOMAIN, COMP_IN_DOMAIN, COMP_BUILDS_TECH, PART_OF, CHALLENGES, DEPENDS_ON, ENABLES.
7. Database stats update in db_stats.json and checkpointing.
"""

import asyncio
import json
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
logger = logging.getLogger("ingest-fossil-deep-mesh")

NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_breguet_range_battery_aviation_wall",
        "constraint_name": "Breguet Range Battery Gravimetric Deficit for Aviation",
        "domain": "dom_transport",
        "law": "Breguet Range Equation: R = (V / (g * SFC)) * (L/D) * ln(W_initial / W_final)",
        "current_limit": "Li-ion pack density 0.9 MJ/kg (250 Wh/kg) yields constant mass W_initial = W_final; max theoretical range capped at <900 km (usable <400 km with reserves).",
        "theoretical_limit": "Jet-A combustion enthalpy of 43.2 MJ/kg with exponential weight shedding allows trans-continental ranges >14,000 km.",
        "gap_opportunity": "Hybrid-electric turbofans, sustainable aviation fuels (SAF), and high-density synthetic hydrocarbons; battery replacement mathematically impossible for trans-oceanic flight."
    },
    {
        "id": "phys_carnot_hydrocarbon_combustion_efficiency",
        "constraint_name": "Carnot Thermal Efficiency Limit on Combined-Cycle Turbines",
        "domain": "dom_energy",
        "law": "Carnot Efficiency: eta = 1 - (T_cold / T_hot)",
        "current_limit": "Advanced H-class Natural Gas Combined Cycle (NGCC: GE Vernova 7HA/9HA, Siemens SGT5-9000HL) operates at 60%-64% net thermal efficiency with turbine firing temperatures exceeding 1,600°C.",
        "theoretical_limit": "Upper Carnot ceiling of ~75% constrained by nickel-base single-crystal superalloy blade creep and ceramic thermal barrier coating delamination.",
        "gap_opportunity": "High-entropy alloy turbine blades, closed-loop steam cooling, and supercritical CO2 (sCO2) Allam-Fetvedt cycle zero-emission power."
    },
    {
        "id": "phys_haber_bosch_nitrogen_dissociation_barrier",
        "constraint_name": "Dinitrogen Triple Bond Dissociation Energy Barrier",
        "domain": "dom_cellular_agriculture",
        "law": "Molecular Dissociation Energy: N≡N triple bond dissociation enthalpy is 945 kJ/mol",
        "current_limit": "Requires high-temperature (400-500°C) and high-pressure (15-25 MPa) thermochemical cracking of natural gas (SMR) over iron catalysts.",
        "theoretical_limit": "Biological nitrogenase enzymatic turnover is kinetically slow (~1-2 N2/s per FeMo cofactor); electrochemical ambient reduction constrained by parasitic hydrogen evolution reaction (HER).",
        "gap_opportunity": "Transition-metal electrocatalysts with suppressed HER, bio-engineered synthetic diazotrophs, and modular plasma-assisted nitrogen fixation."
    }
]

NEW_RESOURCE_NODES = [
    {
        "id": "res_permian_basin_tight_oil_and_gas",
        "name": "Permian Basin Wolfcamp & Bone Spring Unconventional Reservoirs",
        "type": "Energy & Hydrocarbon Basin",
        "why_scarce": "Ultra-low permeability tight shale (<0.1 millidarcies) requiring multi-kilometer horizontal laterals, high-pressure hydraulic fracturing, and continuous drilling CapEx to offset steep 65% Year-1 decline curves.",
        "current_controller": "ExxonMobil (Pioneer), Chevron, ConocoPhillips, Occidental, Diamondback",
        "access_path": "Mineral rights leaseholds, midstream pipeline interconnects, and water recycling infrastructure.",
        "value_2040": "Essential anchor of North American energy independence, petrochemical feedstock, and behind-the-meter datacenter natural gas generation ($1.5T+ asset valuation)."
    },
    {
        "id": "res_strait_of_hormuz_chokepoint",
        "name": "Strait of Hormuz Maritime Hydrocarbon Chokepoint",
        "type": "Geopolitical Maritime Chokepoint",
        "why_scarce": "Only maritime egress from the Persian Gulf, funneling 20.5 million barrels/day of petroleum liquids (~20% of global consumption) through two 2-mile-wide navigable corridors.",
        "current_controller": "Sovereign territorial waters of Oman and Islamic Republic of Iran (IRGC Navy coastal missile batteries).",
        "access_path": "Naval escort convoys, East-West Saudi crude pipelines, and UAE Habshan-Fujairah pipeline bypasses.",
        "value_2040": "The world's most critical energy chokepoint; interdiction triggers immediate global oil price spikes exceeding $200/barrel and cascading economic disruption."
    },
    {
        "id": "res_marcellus_shale_gas_play",
        "name": "Marcellus & Utica Shale Gas Basin",
        "type": "Dry Natural Gas Basin",
        "why_scarce": "Largest dry natural gas formation in North America, geologically constrained by Appalachian pipeline egress bottlenecks and Mid-Atlantic environmental regulatory barriers.",
        "current_controller": "EQT Corporation, Chesapeake/Expand Energy, Range Resources, Coterra Energy",
        "access_path": "Interstate natural gas pipelines (Mountain Valley, Transco) and on-site behind-the-meter utility interconnects.",
        "value_2040": "Prime physical power reservoir for Mid-Atlantic (PJM) hyperscaler AI datacenter campuses and Haber-Bosch ammonia synthesis plants."
    }
]

NEW_COMPANIES = [
    {
        "id": "comp_ge_vernova_turbines",
        "name": "GE Vernova (Power & Electrification)",
        "domain": "dom_energy",
        "vision": "Powering the global energy transition and AI compute explosion via high-efficiency H-class gas turbines, grid switchgear, and aeroderivative generation.",
        "infrastructure_layer": "Heavy Industrial & Power Generation Hardware",
        "monopoly_vector": "vec_1",
        "moat_type": "Proprietary high-temperature single-crystal metallurgy, global turbine service agreements, and multi-year manufacturing backlog.",
        "founder_leverage": "Energy infrastructure supply-chain partner for multi-gigawatt behind-the-meter AI compute campuses.",
        "terafab_relationship": "Turbine prime contractor for terrestrial utility and hyperscaler power installations.",
        "capital_path": "Public corporate spin-off with multi-billion-dollar recurring service cash flows and expanding AI datacenter order book.",
        "asi_survival": "High — physical turbine manufacturing and power delivery cannot be replaced by algorithmic code.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_siemens_energy_gas",
        "name": "Siemens Energy",
        "domain": "dom_energy",
        "vision": "Providing synchronous grid inertia, large-frame gas turbines (SGT5/6-9000HL), and high-voltage transmission equipment to stabilize global electrical grids.",
        "infrastructure_layer": "Grid Transmission & Heavy Generation Hardware",
        "monopoly_vector": "vec_1",
        "moat_type": "HVDC transformer manufacturing oligopoly, gas turbine thermodynamic patents, and global utility integration.",
        "founder_leverage": "Substation hardware and turbine procurement partner for off-grid compute clusters.",
        "terafab_relationship": "High-voltage transmission and gas turbine supplier for advanced industrial facilities.",
        "capital_path": "European industrial powerhouse backed by sovereign German industrial guarantees and global utility contracts.",
        "asi_survival": "High — physical electric generation and high-voltage grid physics remain indispensable in all ASI scenarios.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_cf_industries_ammonia",
        "name": "CF Industries Holdings",
        "domain": "dom_cellular_agriculture",
        "vision": "Operating the world's largest synthetic nitrogen fertilizer production network, sustaining global agricultural caloric yields via steam methane reforming.",
        "infrastructure_layer": "Chemical Synthesis & Agricultural Commodity Distribution",
        "monopoly_vector": "vec_1",
        "moat_type": "Donaldsonville Louisiana world-scale ammonia synthesis complex, pipeline distribution network, and low-cost North American natural gas access.",
        "founder_leverage": "Foundational benchmark for civilizational caloric security and green ammonia transition kinetics.",
        "terafab_relationship": "Bulk chemical precursor supplier for industrial and agricultural nitrogen products.",
        "capital_path": "Public dividend-generating chemical giant with multi-billion-dollar asset replacement cost barriers.",
        "asi_survival": "Critical — human biological survival during the AGI transition depends entirely on synthetic nitrogen output.",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

NEW_IDEAS = [
    {
        "id": "idea_behind_the_meter_gas_turbine_ai_island",
        "title": "Wellhead & Pipeline Behind-the-Meter Natural Gas AI Datacenter Island",
        "domain": "dom_energy",
        "description": "Autonomous multi-hundred-megawatt AI training datacenter co-located directly at natural gas pipeline compressor stations or wellhead processing plants, utilizing modular aeroderivative and NGCC gas turbines to bypass 3-7 year utility transmission queues.",
        "stage": "concept",
        "first_principles_basis": "First-law energy conservation: natural gas pipeline chemical transport capacity (>10 GW equivalent in a 36-inch pipe) exceeds electrical high-voltage transmission capacity by an order of magnitude; burning gas on-site bypasses electrical line losses and interconnect delays.",
        "assumptions": json.dumps(["Natural gas prices in Permian/Marcellus remain <$3.50/MMBtu", "Modular turbine emissions permitting can be fast-tracked under private microgrid rules", "Liquid cooling heat rejection can utilize dry coolers or closed-loop evaporative loops"]),
        "kill_conditions": json.dumps(["EPA or state regulations impose total moratorium on behind-the-meter gas generation", "Local gas supply line pressure variations trigger turbine trip-outs"]),
        "physical_bottleneck": "On-site water consumption for cooling towers and high-pressure gas supply conditioning.",
        "infrastructure_layer": "Power Generation & Sovereign Datacenter Infrastructure",
        "asi_survival_score": 0.92,
        "capital_required": "$150,000,000 (Initial 100 MW module)",
        "timeline_to_revenue": "14-18 months",
        "moat_type": "Physical Pipeline Interconnect & Permitted Microgrid Generation",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_electrocatalytic_ambient_nitrogen_synthesis",
        "title": "Modular Electrocatalytic Ambient-Pressure Ammonia Synthesis",
        "domain": "dom_cellular_agriculture",
        "description": "Decentralized electrochemical ammonia reactor operating at near-ambient pressure and temperature using nanostructured transition metal nitride/phosphide catalysts to bypass Haber-Bosch megaplants and natural gas pipelines.",
        "stage": "research",
        "first_principles_basis": "Direct proton-coupled electron transfer (PCET) to unreactive N2: N2 + 6H+ + 6e- -> 2NH3; substituting thermal SMR activation with electrochemical potential.",
        "assumptions": json.dumps(["Faradaic efficiency toward NH3 can be boosted from current 20-30% to >70% by suppressing the parasitic hydrogen evolution reaction (HER)", "Catalyst lifetime exceeds 5,000 continuous operating hours"]),
        "kill_conditions": json.dumps(["Hydrogen selectivity remains >80%, making water electrolysis plus traditional Haber-Bosch permanently more thermodynamically efficient", "Electrode poisoning by trace oxygen in electrolyte"]),
        "physical_bottleneck": "Competitive adsorption kinetics of water (H+) vs non-polar N2 on catalytic active sites.",
        "infrastructure_layer": "Distributed Agricultural Chemical Hardware",
        "asi_survival_score": 0.88,
        "capital_required": "$500,000 (Benchtop demonstration)",
        "timeline_to_revenue": "24-36 months",
        "moat_type": "Proprietary Nanostructured Electrocatalyst & Gas-Diffusion Electrode Architecture",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

NEW_CHALLENGES = [
    {
        "id": "chal_green_aviation_shipping_battery_fallacy",
        "target": "idea_behind_the_meter_gas_turbine_ai_island",
        "challenge_type": "Thermodynamic & Weight Penalty Attack",
        "steel_man": "Battery energy density will continue exponential Wright's Law improvements, eventually enabling all-electric commercial aviation and zero-emission container shipping.",
        "destruction_argument": "The Breguet Range equation and ship buoyancy mechanics prove that battery weight remains constant throughout transit, whereas hydrocarbons burn off mass exponentially. Even at theoretical Li-ion limits (400 Wh/kg), battery weight consumes over 60% of aircraft MTOW and 100% of ship cargo capacity, making trans-continental payload transport physically impossible without hydrocarbons or nuclear propulsion.",
        "severity": 9,
        "survival_condition": "Focus capital exclusively on hydrocarbon drop-in synthetic fuels (SAF), methane/LNG maritime propulsion, or direct nuclear propulsion; reject battery electrification for long-haul heavy transport."
    },
    {
        "id": "chal_rapid_natural_gas_phaseout_demographic_famine",
        "target": "idea_electrocatalytic_ambient_nitrogen_synthesis",
        "challenge_type": "Demographic Caloric Collapse Attack",
        "steel_man": "Global environmental policy must mandate an immediate, unilateral cessation of natural gas extraction to prevent atmospheric greenhouse gas tipping points.",
        "destruction_argument": "Haber-Bosch synthetic nitrogen fertilizer derived from natural gas Steam Methane Reforming sustains approximately 50% of the nitrogen in human body tissues. Abruptly halting natural gas production eliminates global synthetic fertilizer supplies, precipitating catastrophic crop yield collapse and the starvation of ~4 billion human beings within 12 to 18 months.",
        "severity": 10,
        "survival_condition": "Maintain continuous natural gas extraction for Haber-Bosch inputs until electrocatalytic green ammonia or bio-engineered synthetic nitrogen-fixing microbiomes reach verified gigatonne civilizational manufacturing scale."
    }
]

async def main():
    logger.info("Initializing GraphEngine in write mode...")
    engine = get_safe_engine(read_only=False)

    try:
        # 1. Ingest PhysicsConstraints
        for pc in NEW_PHYSICS_CONSTRAINTS:
            check = await engine.cypher("MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id", {"id": pc["id"]})
            if not check:
                q = """
                CREATE (p:PhysicsConstraint {
                    id: $id,
                    constraint_name: $constraint_name,
                    domain: $domain,
                    law: $law,
                    current_limit: $current_limit,
                    theoretical_limit: $theoretical_limit,
                    gap_opportunity: $gap_opportunity
                })
                """
                await engine.cypher(q, pc)
                logger.info(f"Created PhysicsConstraint: {pc['id']}")
            else:
                logger.info(f"PhysicsConstraint {pc['id']} exists, skipping.")

        # 2. Ingest ResourceNodes
        for rn in NEW_RESOURCE_NODES:
            check = await engine.cypher("MATCH (r:ResourceNode {id: $id}) RETURN r.id", {"id": rn["id"]})
            if not check:
                q = """
                CREATE (r:ResourceNode {
                    id: $id,
                    name: $name,
                    type: $type,
                    why_scarce: $why_scarce,
                    current_controller: $current_controller,
                    access_path: $access_path,
                    value_2040: $value_2040
                })
                """
                await engine.cypher(q, rn)
                logger.info(f"Created ResourceNode: {rn['id']}")
            else:
                logger.info(f"ResourceNode {rn['id']} exists, skipping.")

        # 3. Ingest Companies
        for comp in NEW_COMPANIES:
            check = await engine.cypher("MATCH (c:Company {id: $id}) RETURN c.id", {"id": comp["id"]})
            if not check:
                q = """
                CREATE (c:Company {
                    id: $id,
                    name: $name,
                    domain: $domain,
                    vision: $vision,
                    infrastructure_layer: $infrastructure_layer,
                    monopoly_vector: $monopoly_vector,
                    moat_type: $moat_type,
                    founder_leverage: $founder_leverage,
                    terafab_relationship: $terafab_relationship,
                    capital_path: $capital_path,
                    asi_survival: $asi_survival,
                    created_at: $created_at
                })
                """
                await engine.cypher(q, comp)
                logger.info(f"Created Company: {comp['id']}")
            else:
                logger.info(f"Company {comp['id']} exists, skipping.")

        # 4. Ingest Ideas
        for idea in NEW_IDEAS:
            check = await engine.cypher("MATCH (i:Idea {id: $id}) RETURN i.id", {"id": idea["id"]})
            if not check:
                q = """
                CREATE (i:Idea {
                    id: $id,
                    title: $title,
                    domain: $domain,
                    description: $description,
                    stage: $stage,
                    first_principles_basis: $first_principles_basis,
                    assumptions: $assumptions,
                    kill_conditions: $kill_conditions,
                    physical_bottleneck: $physical_bottleneck,
                    infrastructure_layer: $infrastructure_layer,
                    asi_survival_score: $asi_survival_score,
                    capital_required: $capital_required,
                    timeline_to_revenue: $timeline_to_revenue,
                    moat_type: $moat_type,
                    created_at: $created_at
                })
                """
                await engine.cypher(q, idea)
                logger.info(f"Created Idea: {idea['id']}")
            else:
                logger.info(f"Idea {idea['id']} exists, skipping.")

        # 5. Ingest Challenges
        for chal in NEW_CHALLENGES:
            check = await engine.cypher("MATCH (c:Challenge {id: $id}) RETURN c.id", {"id": chal["id"]})
            if not check:
                q = """
                CREATE (c:Challenge {
                    id: $id,
                    target: $target,
                    challenge_type: $challenge_type,
                    steel_man: $steel_man,
                    destruction_argument: $destruction_argument,
                    severity: $severity,
                    survival_condition: $survival_condition
                })
                """
                await engine.cypher(q, chal)
                logger.info(f"Created Challenge: {chal['id']}")
            else:
                logger.info(f"Challenge {chal['id']} exists, skipping.")

        # 6. Wire Relationships
        # CONSTRAINS: (PhysicsConstraint)->(Technology)
        constrain_pairs = [
            ("phys_breguet_range_battery_aviation_wall", "tech_ngcc_gas_turbines_ai_power"),
            ("phys_carnot_hydrocarbon_combustion_efficiency", "tech_ngcc_gas_turbines_ai_power"),
            ("phys_haber_bosch_nitrogen_dissociation_barrier", "tech_haber_bosch_ammonia_synthesis"),
        ]
        for src, dst in constrain_pairs:
            chk = await engine.cypher("MATCH (a:PhysicsConstraint {id: $src})-[:CONSTRAINS]->(b:Technology {id: $dst}) RETURN a.id", {"src": src, "dst": dst})
            if not chk:
                await engine.cypher("MATCH (a:PhysicsConstraint {id: $src}), (b:Technology {id: $dst}) CREATE (a)-[:CONSTRAINS]->(b)", {"src": src, "dst": dst})
                logger.info(f"Wired CONSTRAINS: {src} -> {dst}")

        # RES_IN_DOMAIN: (ResourceNode)->(Domain)
        res_domain_pairs = [
            ("res_permian_basin_tight_oil_and_gas", "dom_energy"),
            ("res_strait_of_hormuz_chokepoint", "dom_sovereign_capital"),
            ("res_marcellus_shale_gas_play", "dom_energy"),
        ]
        for src, dst in res_domain_pairs:
            chk = await engine.cypher("MATCH (a:ResourceNode {id: $src})-[:RES_IN_DOMAIN]->(b:Domain {id: $dst}) RETURN a.id", {"src": src, "dst": dst})
            if not chk:
                await engine.cypher("MATCH (a:ResourceNode {id: $src}), (b:Domain {id: $dst}) CREATE (a)-[:RES_IN_DOMAIN]->(b)", {"src": src, "dst": dst})
                logger.info(f"Wired RES_IN_DOMAIN: {src} -> {dst}")

        # COMP_IN_DOMAIN: (Company)->(Domain)
        comp_domain_pairs = [
            ("comp_ge_vernova_turbines", "dom_energy"),
            ("comp_siemens_energy_gas", "dom_energy"),
            ("comp_cf_industries_ammonia", "dom_cellular_agriculture"),
        ]
        for src, dst in comp_domain_pairs:
            chk = await engine.cypher("MATCH (a:Company {id: $src})-[:COMP_IN_DOMAIN]->(b:Domain {id: $dst}) RETURN a.id", {"src": src, "dst": dst})
            if not chk:
                await engine.cypher("MATCH (a:Company {id: $src}), (b:Domain {id: $dst}) CREATE (a)-[:COMP_IN_DOMAIN]->(b)", {"src": src, "dst": dst})
                logger.info(f"Wired COMP_IN_DOMAIN: {src} -> {dst}")

        # COMP_BUILDS_TECH: (Company)->(Technology)
        comp_tech_pairs = [
            ("comp_ge_vernova_turbines", "tech_ngcc_gas_turbines_ai_power"),
            ("comp_siemens_energy_gas", "tech_ngcc_gas_turbines_ai_power"),
            ("comp_cf_industries_ammonia", "tech_haber_bosch_ammonia_synthesis"),
        ]
        for src, dst in comp_tech_pairs:
            chk = await engine.cypher("MATCH (a:Company {id: $src})-[:COMP_BUILDS_TECH]->(b:Technology {id: $dst}) RETURN a.id", {"src": src, "dst": dst})
            if not chk:
                await engine.cypher("MATCH (a:Company {id: $src}), (b:Technology {id: $dst}) CREATE (a)-[:COMP_BUILDS_TECH]->(b)", {"src": src, "dst": dst})
                logger.info(f"Wired COMP_BUILDS_TECH: {src} -> {dst}")

        # PART_OF: (Idea)->(MonopolyVector)
        idea_mono_pairs = [
            ("idea_behind_the_meter_gas_turbine_ai_island", "vec_1"),
            ("idea_electrocatalytic_ambient_nitrogen_synthesis", "vec_1"),
        ]
        for src, dst in idea_mono_pairs:
            chk = await engine.cypher("MATCH (a:Idea {id: $src})-[:PART_OF]->(b:MonopolyVector {id: $dst}) RETURN a.id", {"src": src, "dst": dst})
            if not chk:
                await engine.cypher("MATCH (a:Idea {id: $src}), (b:MonopolyVector {id: $dst}) CREATE (a)-[:PART_OF]->(b)", {"src": src, "dst": dst})
                logger.info(f"Wired PART_OF: {src} -> {dst}")

        # CHALLENGES: (Challenge)->(Idea)
        chal_idea_pairs = [
            ("chal_green_aviation_shipping_battery_fallacy", "idea_behind_the_meter_gas_turbine_ai_island"),
            ("chal_rapid_natural_gas_phaseout_demographic_famine", "idea_electrocatalytic_ambient_nitrogen_synthesis"),
        ]
        for src, dst in chal_idea_pairs:
            chk = await engine.cypher("MATCH (a:Challenge {id: $src})-[:CHALLENGES]->(b:Idea {id: $dst}) RETURN a.id", {"src": src, "dst": dst})
            if not chk:
                await engine.cypher("MATCH (a:Challenge {id: $src}), (b:Idea {id: $dst}) CREATE (a)-[:CHALLENGES]->(b)", {"src": src, "dst": dst})
                logger.info(f"Wired CHALLENGES: {src} -> {dst}")

        # DEPENDS_ON: (Technology)->(Technology)
        tech_dep_pairs = [
            ("tech_haber_bosch_ammonia_synthesis", "tech_hydraulic_fracturing_shale_unconventional"),
        ]
        for src, dst in tech_dep_pairs:
            chk = await engine.cypher("MATCH (a:Technology {id: $src})-[:DEPENDS_ON]->(b:Technology {id: $dst}) RETURN a.id", {"src": src, "dst": dst})
            if not chk:
                await engine.cypher("MATCH (a:Technology {id: $src}), (b:Technology {id: $dst}) CREATE (a)-[:DEPENDS_ON]->(b)", {"src": src, "dst": dst})
                logger.info(f"Wired DEPENDS_ON: {src} -> {dst}")

        # ENABLES: (Technology)->(MonopolyVector)
        tech_enables_pairs = [
            ("tech_ngcc_gas_turbines_ai_power", "vec_1"),
        ]
        for src, dst in tech_enables_pairs:
            chk = await engine.cypher("MATCH (a:Technology {id: $src})-[:ENABLES]->(b:MonopolyVector {id: $dst}) RETURN a.id", {"src": src, "dst": dst})
            if not chk:
                await engine.cypher("MATCH (a:Technology {id: $src}), (b:MonopolyVector {id: $dst}) CREATE (a)-[:ENABLES]->(b)", {"src": src, "dst": dst})
                logger.info(f"Wired ENABLES: {src} -> {dst}")

        # Checkpoint graph
        await engine.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

        # Compute full live statistics across all tables
        tables_res = await engine.cypher("CALL SHOW_TABLES() RETURN *;")
        node_tables = []
        rel_tables = []
        for row in tables_res:
            tname = row["name"]
            ttype = row["type"]
            if ttype == "NODE":
                node_tables.append(tname)
            elif ttype == "REL":
                rel_tables.append(tname)

        node_counts = {}
        for nt in sorted(node_tables):
            c_res = await engine.cypher(f"MATCH (n:{nt}) RETURN count(n);")
            node_counts[nt] = list(c_res[0].values())[0] if c_res else 0

        rel_counts = {}
        for rt in sorted(rel_tables):
            c_res = await engine.cypher(f"MATCH ()-[r:{rt}]->() RETURN count(r);")
            rel_counts[rt] = list(c_res[0].values())[0] if c_res else 0

        stats_payload = {
            "nodes": node_counts,
            "relationships": rel_counts,
            "updated_at": datetime.now(timezone.utc).isoformat()
        }

        stats_path = ROOT_DIR / "db_stats.json"
        stats_path.write_text(json.dumps(stats_payload, indent=2), encoding="utf-8")
        logger.info(f"Updated db_stats.json: Total Nodes={sum(node_counts.values())}, Total Rels={sum(rel_counts.values())}")

    finally:
        engine.close()
        logger.info("Engine closed cleanly.")

if __name__ == "__main__":
    asyncio.run(main())
