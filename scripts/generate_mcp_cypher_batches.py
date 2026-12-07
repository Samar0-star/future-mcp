#!/usr/bin/env python3
"""Generate Cypher batch files for Reports 98, 101, 103, 104, 105 to ingest via graph_raw_cypher."""

import importlib.util
import json
import os
from pathlib import Path

OUTPUT_DIR = Path("./scripts/cypher_batches")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def escape(val):
    if val is None:
        return '""'
    if isinstance(val, (int, float)):
        return str(val)
    if isinstance(val, list):
        val = json.dumps(val)
    val = str(val).replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
    return f'"{val}"'

def build_report_98():
    spec = importlib.util.spec_from_file_location('ingest98', './scripts/ingest_report98_liquid_metal_mhd.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    stmts = []
    # Technologies remaining (excluding the 2 we just created)
    created_techs = {'tech_galinstan_eutectic_thermal_coolant', 'tech_solid_state_mhd_pump'}
    for t in mod.TECHNOLOGIES:
        if t['id'] in created_techs:
            continue
        stmts.append(f"""CREATE (t:Technology {{id: {escape(t['id'])}, name: {escape(t['name'])}, domain: {escape(t['domain'])}, trl: {escape(t['trl'])}, description: {escape(t['description'])}, physical_bottleneck: {escape(t['physical_bottleneck'])}, capital_bottleneck: {escape(t['capital_bottleneck'])}, when_mature: {escape(t['when_mature'])}, who_owns_it: {escape(t['who_owns_it'])}, opportunity_gap: {escape(t['opportunity_gap'])}, asi_acceleration: {escape(t['asi_acceleration'])}}})""")

    for c in mod.COMPANIES:
        stmts.append(f"""CREATE (c:Company {{id: {escape(c['id'])}, name: {escape(c['name'])}, domain: {escape(c['domain'])}, vision: {escape(c['vision'])}, infrastructure_layer: {escape(c['infrastructure_layer'])}, monopoly_vector: {escape(c['monopoly_vector'])}, moat_type: {escape(c['moat_type'])}, founder_leverage: {escape(c['founder_leverage'])}, terafab_relationship: {escape(c['terafab_relationship'])}, capital_path: {escape(c['capital_path'])}, asi_survival: {escape(c['asi_survival'])}, created_at: {escape(c['created_at'])}}})""")

    for p in mod.PHYSICS_CONSTRAINTS:
        stmts.append(f"""CREATE (pc:PhysicsConstraint {{id: {escape(p['id'])}, name: {escape(p['name'])}, domain: {escape(p['domain'])}, formula: {escape(p['formula'])}, theoretical_limit: {escape(p['theoretical_limit'])}, current_empirical_value: {escape(p['current_empirical_value'])}, engineering_barrier: {escape(p['engineering_barrier'])}, countermeasure: {escape(p['countermeasure'])}, asi_bypass: {escape(p['asi_bypass'])}, created_at: {escape(p['created_at'])}}})""")

    for p in mod.PREDICTIONS:
        stmts.append(f"""CREATE (p:Prediction {{id: {escape(p['id'])}, claim: {escape(p['claim'])}, domain: {escape(p['domain'])}, timeframe: {escape(p['timeframe'])}, confidence: {escape(p['confidence'])}, falsification_criteria: {escape(p['falsification_criteria'])}, leading_indicator: {escape(p['leading_indicator'])}, impact: {escape(p['impact'])}, resolution_date: {escape(p['resolution_date'])}, resolved: {p['resolved']}}})""")

    for i in mod.IDEAS:
        stmts.append(f"""CREATE (i:Idea {{id: {escape(i['id'])}, name: {escape(i['name'])}, soft_asi: {escape(i['soft_asi'])}, hard_asi: {escape(i['hard_asi'])}, slowdown: {escape(i['slowdown'])}, composite_score: {escape(i['composite_score'])}}})""")

    for c in mod.CHALLENGES:
        stmts.append(f"""CREATE (ch:Challenge {{id: {escape(c['id'])}, target: {escape(c['target'])}, challenge_type: {escape(c['challenge_type'])}, steel_man: {escape(c['steel_man'])}, destruction_argument: {escape(c['destruction_argument'])}, severity: {escape(c['severity'])}, survival_condition: {escape(c['survival_condition'])}}})""")

    ke = mod.KNOWLEDGE_EPISODE
    stmts.append(f"""CREATE (k:KnowledgeEpisode {{id: {escape(ke['id'])}, source: {escape(ke['source'])}, content_summary: {escape(ke['content_summary'])}, domain: {escape(ke['domain'])}, key_entities: {escape(ke['key_entities'])}, key_insights: {escape(ke['key_insights'])}, contradicts: {escape(ke['contradicts'])}, supports: {escape(ke['supports'])}, ingested_at: {escape(ke['ingested_at'])}}})""")

    # Relationships
    d_id = mod.DOMAIN_DATA["id"]
    for t in mod.TECHNOLOGIES:
        stmts.append(f"""MATCH (t:Technology), (d:Domain) WHERE t.id = "{t['id']}" AND d.id = "{d_id}" CREATE (t)-[:TECH_IN_DOMAIN]->(d)""")
    for c in mod.COMPANIES:
        stmts.append(f"""MATCH (c:Company), (d:Domain) WHERE c.id = "{c['id']}" AND d.id = "{d_id}" CREATE (c)-[:COMP_IN_DOMAIN]->(d)""")
    for p in mod.PREDICTIONS:
        stmts.append(f"""MATCH (p:Prediction), (d:Domain) WHERE p.id = "{p['id']}" AND d.id = "{d_id}" CREATE (p)-[:PRED_IN_DOMAIN]->(d)""")
    for i in mod.IDEAS:
        stmts.append(f"""MATCH (i:Idea), (d:Domain) WHERE i.id = "{i['id']}" AND d.id = "{d_id}" CREATE (i)-[:BELONGS_TO]->(d)""")

    comp_tech_pairs = [
        ("comp_aetherix_orbital_thermal", "tech_solid_state_mhd_pump"),
        ("comp_aetherix_orbital_thermal", "tech_ald_tan_w_lme_barrier"),
        ("comp_aetherix_orbital_thermal", "tech_manifold_microchannel_lorentz_mixing"),
        ("comp_aetherix_orbital_thermal", "tech_orbital_liquid_droplet_radiator"),
        ("comp_coollaboratory_thermal", "tech_galinstan_eutectic_thermal_coolant"),
        ("comp_coollaboratory_thermal", "tech_sub_ppm_inert_chemical_passivation"),
        ("comp_materion_advanced_materials", "tech_ald_tan_w_lme_barrier")
    ]
    for cid, tid in comp_tech_pairs:
        stmts.append(f"""MATCH (c:Company), (t:Technology) WHERE c.id = "{cid}" AND t.id = "{tid}" CREATE (c)-[:COMP_BUILDS_TECH]->(t)""")

    tech_deps = [
        ("tech_solid_state_mhd_pump", "tech_galinstan_eutectic_thermal_coolant"),
        ("tech_manifold_microchannel_lorentz_mixing", "tech_ald_tan_w_lme_barrier"),
        ("tech_manifold_microchannel_lorentz_mixing", "tech_solid_state_mhd_pump"),
        ("tech_orbital_liquid_droplet_radiator", "tech_galinstan_eutectic_thermal_coolant"),
        ("tech_orbital_liquid_droplet_radiator", "tech_solid_state_mhd_pump"),
        ("tech_solid_state_mhd_pump", "tech_sub_ppm_inert_chemical_passivation")
    ]
    for src, dst in tech_deps:
        stmts.append(f"""MATCH (t1:Technology), (t2:Technology) WHERE t1.id = "{src}" AND t2.id = "{dst}" CREATE (t1)-[:DEPENDS_ON]->(t2)""")

    phys_constraints_pairs = [
        ("phys_stefan_boltzmann_vacuum_radiation", "tech_orbital_liquid_droplet_radiator"),
        ("phys_gallium_aluminum_liquid_metal_embrittlement", "tech_ald_tan_w_lme_barrier"),
        ("phys_cuga2_intermetallic_parabolic_growth", "tech_ald_tan_w_lme_barrier"),
        ("phys_hartmann_flow_mhd_drag_penalty", "tech_solid_state_mhd_pump"),
        ("phys_hartmann_flow_mhd_drag_penalty", "tech_manifold_microchannel_lorentz_mixing")
    ]
    for pc, tid in phys_constraints_pairs:
        stmts.append(f"""MATCH (p:PhysicsConstraint), (t:Technology) WHERE p.id = "{pc}" AND t.id = "{tid}" CREATE (p)-[:CONSTRAINS]->(t)""")

    for chal in mod.CHALLENGES:
        stmts.append(f"""MATCH (ch:Challenge), (i:Idea) WHERE ch.id = "{chal['id']}" AND i.id = "{chal['target']}" CREATE (ch)-[:CHALLENGES]->(i)""")

    enables_pairs = [
        ("tech_galinstan_eutectic_thermal_coolant", "vec_orbital_thermal"),
        ("tech_solid_state_mhd_pump", "vec_orbital_thermal"),
        ("tech_ald_tan_w_lme_barrier", "vec_orbital_thermal"),
        ("tech_manifold_microchannel_lorentz_mixing", "vec_orbital_thermal"),
        ("tech_orbital_liquid_droplet_radiator", "vec_orbital_thermal")
    ]
    for tid, mvid in enables_pairs:
        stmts.append(f"""MATCH (t:Technology), (mv:MonopolyVector) WHERE t.id = "{tid}" AND mv.id = "{mvid}" CREATE (t)-[:ENABLES]->(mv)""")

    for i in mod.IDEAS:
        stmts.append(f"""MATCH (i:Idea), (mv:MonopolyVector) WHERE i.id = "{i['id']}" AND mv.id = "vec_orbital_thermal" CREATE (i)-[:PART_OF]->(mv)""")

    return stmts

stmts_98 = build_report_98()
(OUTPUT_DIR / "batch_98.cypher").write_text(";\n".join(stmts_98) + ";\n", encoding="utf-8")
print(f"Report 98: generated {len(stmts_98)} statements into {OUTPUT_DIR / 'batch_98.cypher'}")
