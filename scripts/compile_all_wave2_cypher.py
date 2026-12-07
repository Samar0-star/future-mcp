#!/usr/bin/env python3
"""Compile all remaining Wave 2 reports (98, 101, 103, 104, 105) into clean Cypher chunks."""

import importlib.util
import json
import os
from pathlib import Path

OUT_DIR = Path("./scripts/cypher_chunks")
OUT_DIR.mkdir(parents=True, exist_ok=True)

def escape(val):
    if val is None:
        return '""'
    if isinstance(val, (int, float)):
        return str(val)
    if isinstance(val, list):
        val = json.dumps(val)
    val = str(val).replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
    return f'"{val}"'

# -------------------------------------------------------------
# 1. REPORT 98
# -------------------------------------------------------------
def compile_98():
    spec = importlib.util.spec_from_file_location('ingest98', './scripts/ingest_report98_liquid_metal_mhd.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    # Chunk A: Technologies and Companies
    stmts_a = []
    # Techs (skip first 2 already created)
    for t in mod.TECHNOLOGIES[2:]:
        stmts_a.append(f"""CREATE (t:Technology {{id: {escape(t['id'])}, name: {escape(t['name'])}, domain: {escape(t['domain'])}, trl: {escape(t['trl'])}, description: {escape(t['description'])}, physical_bottleneck: {escape(t['physical_bottleneck'])}, capital_bottleneck: {escape(t['capital_bottleneck'])}, when_mature: {escape(t['when_mature'])}, who_owns_it: {escape(t['who_owns_it'])}, opportunity_gap: {escape(t['opportunity_gap'])}, asi_acceleration: {escape(t['asi_acceleration'])}}})""")
    for c in mod.COMPANIES:
        stmts_a.append(f"""CREATE (c:Company {{id: {escape(c['id'])}, name: {escape(c['name'])}, domain: {escape(c['domain'])}, vision: {escape(c['vision'])}, infrastructure_layer: {escape(c['infrastructure_layer'])}, monopoly_vector: {escape(c['monopoly_vector'])}, moat_type: {escape(c['moat_type'])}, founder_leverage: {escape(c['founder_leverage'])}, terafab_relationship: {escape(c['terafab_relationship'])}, capital_path: {escape(c['capital_path'])}, asi_survival: {escape(c['asi_survival'])}, created_at: {escape(c['created_at'])}}})""")
    
    # Chunk B: Constraints, Predictions, Ideas, Challenges, KnowledgeEpisode
    stmts_b = []
    for p in mod.PHYSICS_CONSTRAINTS:
        stmts_b.append(f"""CREATE (pc:PhysicsConstraint {{id: {escape(p['id'])}, constraint_name: {escape(p['constraint_name'])}, domain: {escape(p['domain'])}, law: {escape(p['law'])}, current_limit: {escape(p['current_limit'])}, theoretical_limit: {escape(p['theoretical_limit'])}, gap_opportunity: {escape(p['gap_opportunity'])}}})""")
    for c in mod.CONSTRAINTS:
        stmts_b.append(f"""CREATE (co:Constraint {{name: {escape(c['name'])}, domain: {escape(c['domain'])}}})""")
    for p in mod.PREDICTIONS:
        stmts_b.append(f"""CREATE (p:Prediction {{id: {escape(p['id'])}, claim: {escape(p['claim'])}, domain: {escape(p['domain'])}, confidence: {escape(p['confidence'])}, timeframe: {escape(p['timeframe'])}, evidence_for: {escape(p['evidence_for'])}, evidence_against: {escape(p['evidence_against'])}, resolved: {p['resolved']}, resolution: {escape(p['resolution'])}, resolution_date: {escape(p['resolution_date'])}, created_at: {escape(p['created_at'])}}})""")
    for i in mod.IDEAS:
        stmts_b.append(f"""CREATE (i:Idea {{id: {escape(i['id'])}, title: {escape(i['title'])}, domain: {escape(i['domain'])}, description: {escape(i['description'])}, stage: {escape(i['stage'])}, first_principles_basis: {escape(i['first_principles_basis'])}, assumptions: {escape(i['assumptions'])}, kill_conditions: {escape(i['kill_conditions'])}, physical_bottleneck: {escape(i['physical_bottleneck'])}, infrastructure_layer: {escape(i['infrastructure_layer'])}, asi_survival_score: {escape(i['asi_survival_score'])}, capital_required: {escape(i['capital_required'])}, timeline_to_revenue: {escape(i['timeline_to_revenue'])}, moat_type: {escape(i['moat_type'])}, created_at: {escape(i['created_at'])}}})""")
    for ch in mod.CHALLENGES:
        stmts_b.append(f"""CREATE (chal:Challenge {{id: {escape(ch['id'])}, target: {escape(ch['target'])}, challenge_type: {escape(ch['challenge_type'])}, steel_man: {escape(ch['steel_man'])}, destruction_argument: {escape(ch['destruction_argument'])}, severity: {escape(ch['severity'])}, survival_condition: {escape(ch['survival_condition'])}}})""")
    ke = mod.KNOWLEDGE_EPISODE
    stmts_b.append(f"""CREATE (k:KnowledgeEpisode {{id: {escape(ke['id'])}, source: {escape(ke['source'])}, content_summary: {escape(ke['content_summary'])}, domain: {escape(ke['domain'])}, key_entities: {escape(ke['key_entities'])}, key_insights: {escape(ke['key_insights'])}, contradicts: {escape(ke['contradicts'])}, supports: {escape(ke['supports'])}, ingested_at: {escape(ke['ingested_at'])}}})""")

    # Chunk C: Relationships
    stmts_c = []
    d_id = mod.DOMAIN_DATA["id"]
    for t in mod.TECHNOLOGIES:
        stmts_c.append(f"""MATCH (t:Technology), (d:Domain) WHERE t.id = "{t['id']}" AND d.id = "{d_id}" CREATE (t)-[:TECH_IN_DOMAIN]->(d)""")
    for c in mod.COMPANIES:
        stmts_c.append(f"""MATCH (c:Company), (d:Domain) WHERE c.id = "{c['id']}" AND d.id = "{d_id}" CREATE (c)-[:COMP_IN_DOMAIN]->(d)""")
    for p in mod.PREDICTIONS:
        stmts_c.append(f"""MATCH (p:Prediction), (d:Domain) WHERE p.id = "{p['id']}" AND d.id = "{d_id}" CREATE (p)-[:PRED_IN_DOMAIN]->(d)""")
    for i in mod.IDEAS:
        stmts_c.append(f"""MATCH (i:Idea), (d:Domain) WHERE i.id = "{i['id']}" AND d.id = "{d_id}" CREATE (i)-[:BELONGS_TO]->(d)""")
    for i in mod.IDEAS:
        stmts_c.append(f"""MATCH (i:Idea), (mv:MonopolyVector) WHERE i.id = "{i['id']}" AND mv.id = "vec_orbital_thermal" CREATE (i)-[:PART_OF]->(mv)""")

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
        stmts_c.append(f"""MATCH (c:Company), (t:Technology) WHERE c.id = "{cid}" AND t.id = "{tid}" CREATE (c)-[:COMP_BUILDS_TECH]->(t)""")

    tech_deps = [
        ("tech_solid_state_mhd_pump", "tech_galinstan_eutectic_thermal_coolant"),
        ("tech_manifold_microchannel_lorentz_mixing", "tech_ald_tan_w_lme_barrier"),
        ("tech_manifold_microchannel_lorentz_mixing", "tech_solid_state_mhd_pump"),
        ("tech_orbital_liquid_droplet_radiator", "tech_galinstan_eutectic_thermal_coolant"),
        ("tech_orbital_liquid_droplet_radiator", "tech_solid_state_mhd_pump"),
        ("tech_solid_state_mhd_pump", "tech_sub_ppm_inert_chemical_passivation")
    ]
    for src, dst in tech_deps:
        stmts_c.append(f"""MATCH (t1:Technology), (t2:Technology) WHERE t1.id = "{src}" AND t2.id = "{dst}" CREATE (t1)-[:DEPENDS_ON]->(t2)""")

    phys_constraints_pairs = [
        ("phys_stefan_boltzmann_vacuum_radiation", "tech_orbital_liquid_droplet_radiator"),
        ("phys_gallium_aluminum_liquid_metal_embrittlement", "tech_ald_tan_w_lme_barrier"),
        ("phys_cuga2_intermetallic_parabolic_growth", "tech_ald_tan_w_lme_barrier"),
        ("phys_hartmann_flow_mhd_drag_penalty", "tech_solid_state_mhd_pump"),
        ("phys_hartmann_flow_mhd_drag_penalty", "tech_manifold_microchannel_lorentz_mixing")
    ]
    for pc, tid in phys_constraints_pairs:
        stmts_c.append(f"""MATCH (p:PhysicsConstraint), (t:Technology) WHERE p.id = "{pc}" AND t.id = "{tid}" CREATE (p)-[:CONSTRAINS]->(t)""")

    for chal in mod.CHALLENGES:
        stmts_c.append(f"""MATCH (ch:Challenge), (i:Idea) WHERE ch.id = "{chal['id']}" AND i.id = "{chal['target']}" CREATE (ch)-[:CHALLENGES]->(i)""")

    enables_pairs = [
        ("tech_galinstan_eutectic_thermal_coolant", "vec_orbital_thermal"),
        ("tech_solid_state_mhd_pump", "vec_orbital_thermal"),
        ("tech_ald_tan_w_lme_barrier", "vec_orbital_thermal"),
        ("tech_manifold_microchannel_lorentz_mixing", "vec_orbital_thermal"),
        ("tech_orbital_liquid_droplet_radiator", "vec_orbital_thermal")
    ]
    for tid, mvid in enables_pairs:
        stmts_c.append(f"""MATCH (t:Technology), (mv:MonopolyVector) WHERE t.id = "{tid}" AND mv.id = "{mvid}" CREATE (t)-[:ENABLES]->(mv)""")

    (OUT_DIR / "r98_a.cypher").write_text(";\n".join(stmts_a) + ";\n", encoding="utf-8")
    (OUT_DIR / "r98_b.cypher").write_text(";\n".join(stmts_b) + ";\n", encoding="utf-8")
    (OUT_DIR / "r98_c.cypher").write_text(";\n".join(stmts_c) + ";\n", encoding="utf-8")
    print(f"Report 98: chunks A ({len(stmts_a)}), B ({len(stmts_b)}), C ({len(stmts_c)}) written.")

compile_98()
