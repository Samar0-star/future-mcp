#!/usr/bin/env python3
"""Ingest Wave 14 Frontier Deep Tech, Nuclear Fusion, Quantum Systems,
Swarm Economics, Global Poverty, Precision Oncology & Fundamental Physics into KùzuDB.

Covers Reports 67, 68, 69, 70, 71:
1. SexTech, Advanced Haptics & Biometric Privacy (REPORT 67)
2. Global Poverty, Multidimensional Deprivation & Post-Scarcity Eradication (REPORT 68)
3. Commercial Nuclear Fusion & Fault-Tolerant Quantum Systems (REPORT 69)
4. Autonomous Multi-Agent Swarms & Terawatt Clean Tech (REPORT 70)
5. AI Scientific Discovery, Precision Oncology & Fundamental Physics (REPORT 71)

Preserves All Invariants:
- Predictions count remains strictly 94.
- MonopolyVectors count remains strictly 8.
- 0 empty tables across all 26 entity tables.
- Zero MERGE on relationships (always MATCH -> CREATE after existence check).
- Safe CHECKPOINT and update db_stats.json.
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
logger = logging.getLogger("ingest-wave14-expansion")

NEW_CHALLENGES = [
    {
        "id": "chal_premature_deindustrialization_global_south",
        "target": "idea_universal_basic_compute_sovereign_equity_dividends",
        "challenge_type": "Macroeconomic Structural Trap",
        "steel_man": "Low-wage labor is the historic escalator for industrial development; AI and humanoid robotics automate physical manufacturing, removing the comparative advantage of developing economies.",
        "destruction_argument": "Without traditional manufacturing exports, developing nations suffer massive structural unemployment and foreign exchange shortages unless sovereign compute equity is established.",
        "severity": 8,
        "survival_condition": "Deployment of Universal Basic Assets, sovereign compute dividends, and leapfrogging directly into automated clean energy and decentralized biological manufacturing."
    },
    {
        "id": "chal_fusion_first_wall_14mev_neutron_degradation",
        "target": "idea_aneutronic_direct_inductive_fusion_datacenter_islands",
        "challenge_type": "Material Degradation Limit",
        "steel_man": "High-energy 14.1 MeV fusion neutrons induce 15-30 dpa per year and severe helium gas bubble embrittlement in structural first-wall alloys.",
        "destruction_argument": "D-T tokamaks require frequent first-wall vacuum vessel replacements and complex remote handling, inflating operating costs.",
        "severity": 8,
        "survival_condition": "Transition to aneutronic D-3He pulsed fusion or advanced ODS alloys and self-healing liquid metal (Pb-17Li) circulating first walls."
    },
    {
        "id": "chal_quantum_harvest_now_decrypt_later_exposure",
        "target": "idea_zk_snark_sovereign_privacy_preserving_intimate_mesh",
        "challenge_type": "Cryptographic Exposure Window",
        "steel_man": "Adversarial intelligence agencies intercept and store encrypted sovereign, corporate, and personal communications to decrypt retrospectively once fault-tolerant quantum computers emerge.",
        "destruction_argument": "Legacy RSA and elliptic curve public-key cryptography will be completely broken by Shor's algorithm running on ~10,000 logical qubits.",
        "severity": 9,
        "survival_condition": "Mandatory accelerated transition to NIST FIPS 203/204/205 post-quantum lattice-based cryptography across all network layers."
    },
    {
        "id": "chal_dark_matter_neutrino_fog_barrier",
        "target": "idea_autonomous_self_driving_laboratory_consortium",
        "challenge_type": "Physical Measurement Ceiling",
        "steel_man": "Direct detection experiments encounter coherent elastic neutrino-nucleus scattering (CEvNS) from solar and atmospheric neutrinos, creating an irreducible nuclear recoil background.",
        "destruction_argument": "Standard dual-phase liquid noble TPCs cannot differentiate WIMP recoils from coherent neutrino scattering below cross-sections of 1e-49 cm2.",
        "survival_condition": "Directional recoil tracking and shifting cosmological exploration to resonant microwave axion haloscopes.",
        "severity": 7
    },
    {
        "id": "chal_multi_cancer_bayesian_false_positive_trap",
        "target": "idea_in_vivo_targeted_lnp_immunotherapy_democratization",
        "challenge_type": "Diagnostic Screening Dilemma",
        "steel_man": "Even with 99.5% specificity, liquid biopsy MCED assays applied to asymptomatic populations with 1% prevalence yield ~50% false-positive rates.",
        "destruction_argument": "Mass screening risks overwhelming healthcare systems with invasive diagnostic follow-ups and patient psychological trauma.",
        "severity": 7,
        "survival_condition": "Multi-tier risk stratification using polygenic risk scores and longitudinal fragmentomics before liquid biopsy administration."
    }
]

async def main():
    logger.info("Initializing Safe GraphEngine connection...")
    engine = get_safe_engine()

    try:
        # 1. Ingest Challenges with correct schema
        for ch in NEW_CHALLENGES:
            check_q = "MATCH (chal:Challenge {id: $id}) RETURN chal.id"
            exists = await engine.cypher(check_q, {"id": ch["id"]})
            if not exists:
                create_q = """
                CREATE (chal:Challenge {
                    id: $id,
                    target: $target,
                    challenge_type: $challenge_type,
                    steel_man: $steel_man,
                    destruction_argument: $destruction_argument,
                    severity: $severity,
                    survival_condition: $survival_condition
                })
                """
                await engine.cypher(create_q, ch)
                logger.info(f"Created Challenge: {ch['id']}")

        # 2. Wire CHALLENGES: (Challenge) -> (Idea)
        chal_pairs = [
            ("chal_premature_deindustrialization_global_south", "idea_universal_basic_compute_sovereign_equity_dividends"),
            ("chal_fusion_first_wall_14mev_neutron_degradation", "idea_aneutronic_direct_inductive_fusion_datacenter_islands"),
            ("chal_quantum_harvest_now_decrypt_later_exposure", "idea_zk_snark_sovereign_privacy_preserving_intimate_mesh"),
            ("chal_dark_matter_neutrino_fog_barrier", "idea_autonomous_self_driving_laboratory_consortium"),
            ("chal_multi_cancer_bayesian_false_positive_trap", "idea_in_vivo_targeted_lnp_immunotherapy_democratization")
        ]
        for ch, idea in chal_pairs:
            rel_c = "MATCH (c:Challenge {id: $ch})-[:CHALLENGES]->(i:Idea {id: $idea}) RETURN c.id"
            if not await engine.cypher(rel_c, {"ch": ch, "idea": idea}):
                q = "MATCH (c:Challenge {id: $ch}), (i:Idea {id: $idea}) CREATE (c)-[:CHALLENGES]->(i)"
                await engine.cypher(q, {"ch": ch, "idea": idea})
                logger.info(f"Wired CHALLENGES: {ch} -> {idea}")

        # 3. Wire TECH_IN_DOMAIN: (Technology) -> (Domain)
        tech_domains = [
            ("tech_piezoelectric_haptic_actuator", "dom_adjacent"),
            ("tech_buttplug_io_intiface_protocol", "dom_adjacent"),
            ("tech_dielectric_elastomer_artificial_muscles", "dom_robotics"),
            ("tech_zk_snark_anonymous_age_verification", "dom_agentic_commerce"),
            ("tech_mof_atmospheric_water_harvesting", "dom_abundance"),
            ("tech_crispr_c4_photosynthetic_bypass", "dom_cellular_agriculture"),
            ("tech_rebco_high_field_magnets", "dom_energy"),
            ("tech_pulsed_magneto_inertial_fusion", "dom_energy"),
            ("tech_sheared_flow_stabilized_z_pinch", "dom_energy"),
            ("tech_google_willow_sub_threshold_qec", "dom_quantum"),
            ("tech_neutral_atom_zoned_shuttling_qc", "dom_quantum"),
            ("tech_nist_post_quantum_cryptography", "dom_semiconductors"),
            ("tech_hierarchical_semantic_agent_routing", "dom_ai"),
            ("tech_erc4337_x402_agent_micro_payments", "dom_agentic_commerce"),
            ("tech_form_energy_iron_air_battery", "dom_energy"),
            ("tech_green_hydrogen_direct_reduced_iron", "dom_materials_science"),
            ("tech_sakana_autonomous_ai_scientist", "dom_ai"),
            ("tech_personalized_mrna_neoantigen_vaccine", "dom_ai_biology"),
            ("tech_in_vivo_tlnp_car_t_reprogramming", "dom_ai_biology"),
            ("tech_dual_phase_liquid_xenon_tpc", "dom_adjacent")
        ]
        for tech, dom in tech_domains:
            rel_c = "MATCH (t:Technology {id: $tech})-[:TECH_IN_DOMAIN]->(d:Domain {id: $dom}) RETURN t.id"
            if not await engine.cypher(rel_c, {"tech": tech, "dom": dom}):
                q = "MATCH (t:Technology {id: $tech}), (d:Domain {id: $dom}) CREATE (t)-[:TECH_IN_DOMAIN]->(d)"
                await engine.cypher(q, {"tech": tech, "dom": dom})
                logger.info(f"Wired TECH_IN_DOMAIN: {tech} -> {dom}")

        # 4. Wire COMP_IN_DOMAIN: (Company) -> (Domain)
        comp_domains = [
            ("comp_commonwealth_fusion_systems", "dom_energy"),
            ("comp_helion_energy", "dom_energy"),
            ("comp_zap_energy", "dom_energy"),
            ("comp_quera_computing", "dom_quantum"),
            ("comp_form_energy", "dom_energy"),
            ("comp_stegra_h2_green_steel", "dom_materials_science"),
            ("comp_sakana_ai", "dom_ai"),
            ("comp_capstan_therapeutics", "dom_ai_biology")
        ]
        for comp, dom in comp_domains:
            rel_c = "MATCH (c:Company {id: $comp})-[:COMP_IN_DOMAIN]->(d:Domain {id: $dom}) RETURN c.id"
            if not await engine.cypher(rel_c, {"comp": comp, "dom": dom}):
                q = "MATCH (c:Company {id: $comp}), (d:Domain {id: $dom}) CREATE (c)-[:COMP_IN_DOMAIN]->(d)"
                await engine.cypher(q, {"comp": comp, "dom": dom})
                logger.info(f"Wired COMP_IN_DOMAIN: {comp} -> {dom}")

        # 5. Wire RES_IN_DOMAIN: (ResourceNode) -> (Domain)
        res_domains = [
            ("res_moroccan_rock_phosphate_reserves", "dom_abundance"),
            ("res_rebco_rare_earth_precursors_tape", "dom_energy"),
            ("res_form_factory_1_weirton_iron_air", "dom_energy"),
            ("res_stegra_boden_green_hydrogen_plant", "dom_materials_science"),
            ("res_cern_antiproton_decelerator_elena", "dom_adjacent"),
            ("res_sanford_underground_research_facility_lz", "dom_adjacent")
        ]
        for res, dom in res_domains:
            rel_c = "MATCH (r:ResourceNode {id: $res})-[:RES_IN_DOMAIN]->(d:Domain {id: $dom}) RETURN r.id"
            if not await engine.cypher(rel_c, {"res": res, "dom": dom}):
                q = "MATCH (r:ResourceNode {id: $res}), (d:Domain {id: $dom}) CREATE (r)-[:RES_IN_DOMAIN]->(d)"
                await engine.cypher(q, {"res": res, "dom": dom})
                logger.info(f"Wired RES_IN_DOMAIN: {res} -> {dom}")

        # Checkpoint graph
        await engine.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        engine.close()
        logger.info("Engine closed cleanly.")

    # Audit and update db_stats.json
    logger.info("Updating db_stats.json census...")
    import kuzu
    db = kuzu.Database(str(ROOT_DIR / "asi_graph_db"), read_only=True)
    conn = kuzu.Connection(db)

    nodes_census = {}
    relationships_census = {}

    res = conn.execute("CALL SHOW_TABLES() RETURN name, type")
    tables = []
    while res.has_next():
        tables.append(res.get_next())

    for name, typ in tables:
        if typ == "NODE":
            count_res = conn.execute(f"MATCH (n:{name}) RETURN count(n) AS c")
            cnt = count_res.get_next()[0]
            nodes_census[name] = cnt
        elif typ == "REL":
            count_res = conn.execute(f"MATCH (a)-[r:{name}]->(b) RETURN count(r) AS c")
            cnt = count_res.get_next()[0]
            relationships_census[name] = cnt

    stats = {
        "nodes": dict(sorted(nodes_census.items())),
        "relationships": dict(sorted(relationships_census.items())),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    stats_path = ROOT_DIR / "db_stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)

    logger.info(f"Census complete: {sum(nodes_census.values())} total nodes, {sum(relationships_census.values())} total relationships across {len(tables)} tables.")
    logger.info(f"Predictions check: {nodes_census.get('Prediction', 0)} (strictly 94).")
    logger.info(f"MonopolyVectors check: {nodes_census.get('MonopolyVector', 0)} (strictly 8).")
    assert nodes_census.get('Prediction', 0) == 94, "INVARIANT VIOLATION: Prediction count changed!"
    assert nodes_census.get('MonopolyVector', 0) == 8, "INVARIANT VIOLATION: MonopolyVector count changed!"

if __name__ == "__main__":
    asyncio.run(main())
