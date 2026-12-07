#!/usr/bin/env python3
"""Unified compiler for all remaining Wave 2 reports (98, 101, 103, 104, 105) into Cypher batch files."""

import importlib.util
import json
import os
from pathlib import Path

OUT_DIR = Path("./scripts/cypher_batches")
OUT_DIR.mkdir(parents=True, exist_ok=True)

def esc(val):
    if val is None:
        return '""'
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, (int, float)):
        return str(val)
    if isinstance(val, list):
        val = json.dumps(val)
    val = str(val).replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
    return f'"{val}"'

all_statements = []

# =====================================================================
# REPORT 98
# =====================================================================
spec98 = importlib.util.spec_from_file_location('mod98', './scripts/ingest_report98_liquid_metal_mhd.py')
mod98 = importlib.util.module_from_spec(spec98)
spec98.loader.exec_module(mod98)

# Domain already created; skip domain CREATE
# Techs: skip first 2 already created
for t in mod98.TECHNOLOGIES[2:]:
    all_statements.append(f"""CREATE (t:Technology {{id: {esc(t['id'])}, name: {esc(t['name'])}, domain: {esc(t['domain'])}, trl: {esc(t['trl'])}, description: {esc(t['description'])}, physical_bottleneck: {esc(t['physical_bottleneck'])}, capital_bottleneck: {esc(t['capital_bottleneck'])}, when_mature: {esc(t['when_mature'])}, who_owns_it: {esc(t['who_owns_it'])}, opportunity_gap: {esc(t['opportunity_gap'])}, asi_acceleration: {esc(t['asi_acceleration'])}}})""")

for c in mod98.COMPANIES:
    all_statements.append(f"""CREATE (c:Company {{id: {esc(c['id'])}, name: {esc(c['name'])}, domain: {esc(c['domain'])}, vision: {esc(c['vision'])}, infrastructure_layer: {esc(c['infrastructure_layer'])}, monopoly_vector: {esc(c['monopoly_vector'])}, moat_type: {esc(c['moat_type'])}, founder_leverage: {esc(c['founder_leverage'])}, terafab_relationship: {esc(c['terafab_relationship'])}, capital_path: {esc(c['capital_path'])}, asi_survival: {esc(c['asi_survival'])}, created_at: {esc(c['created_at'])}}})""")

for p in mod98.PHYSICS_CONSTRAINTS:
    all_statements.append(f"""CREATE (pc:PhysicsConstraint {{id: {esc(p['id'])}, constraint_name: {esc(p['constraint_name'])}, domain: {esc(p['domain'])}, law: {esc(p['law'])}, current_limit: {esc(p['current_limit'])}, theoretical_limit: {esc(p['theoretical_limit'])}, gap_opportunity: {esc(p['gap_opportunity'])}}})""")

for c in mod98.CONSTRAINTS:
    all_statements.append(f"""CREATE (co:Constraint {{name: {esc(c['name'])}, domain: {esc(c['domain'])}}})""")

for p in mod98.PREDICTIONS:
    all_statements.append(f"""CREATE (p:Prediction {{id: {esc(p['id'])}, claim: {esc(p['claim'])}, domain: {esc(p['domain'])}, confidence: {esc(p['confidence'])}, timeframe: {esc(p['timeframe'])}, evidence_for: {esc(p['evidence_for'])}, evidence_against: {esc(p['evidence_against'])}, resolved: {esc(p['resolved'])}, resolution: {esc(p['resolution'])}, resolution_date: {esc(p['resolution_date'])}, created_at: {esc(p['created_at'])}}})""")

for i in mod98.IDEAS:
    all_statements.append(f"""CREATE (i:Idea {{id: {esc(i['id'])}, title: {esc(i['title'])}, domain: {esc(i['domain'])}, description: {esc(i['description'])}, stage: {esc(i['stage'])}, first_principles_basis: {esc(i['first_principles_basis'])}, assumptions: {esc(i['assumptions'])}, kill_conditions: {esc(i['kill_conditions'])}, physical_bottleneck: {esc(i['physical_bottleneck'])}, infrastructure_layer: {esc(i['infrastructure_layer'])}, asi_survival_score: {esc(i['asi_survival_score'])}, capital_required: {esc(i['capital_required'])}, timeline_to_revenue: {esc(i['timeline_to_revenue'])}, moat_type: {esc(i['moat_type'])}, created_at: {esc(i['created_at'])}}})""")

for ch in mod98.CHALLENGES:
    all_statements.append(f"""CREATE (chal:Challenge {{id: {esc(ch['id'])}, target: {esc(ch['target'])}, challenge_type: {esc(ch['challenge_type'])}, steel_man: {esc(ch['steel_man'])}, destruction_argument: {esc(ch['destruction_argument'])}, severity: {esc(ch.get('severity', 9))}, survival_condition: {esc(ch['survival_condition'])}}})""")

ke98 = mod98.KNOWLEDGE_EPISODE
all_statements.append(f"""CREATE (k:KnowledgeEpisode {{id: {esc(ke98['id'])}, source: {esc(ke98['source'])}, content_summary: {esc(ke98['content_summary'])}, domain: {esc(ke98['domain'])}, key_entities: {esc(ke98['key_entities'])}, key_insights: {esc(ke98['key_insights'])}, contradicts: {esc(ke98['contradicts'])}, supports: {esc(ke98['supports'])}, ingested_at: {esc(ke98['ingested_at'])}}})""")

d98_id = mod98.DOMAIN_DATA["id"]
for t in mod98.TECHNOLOGIES:
    all_statements.append(f"""MATCH (t:Technology), (d:Domain) WHERE t.id = "{t['id']}" AND d.id = "{d98_id}" CREATE (t)-[:TECH_IN_DOMAIN]->(d)""")
for c in mod98.COMPANIES:
    all_statements.append(f"""MATCH (c:Company), (d:Domain) WHERE c.id = "{c['id']}" AND d.id = "{d98_id}" CREATE (c)-[:COMP_IN_DOMAIN]->(d)""")
for p in mod98.PREDICTIONS:
    all_statements.append(f"""MATCH (p:Prediction), (d:Domain) WHERE p.id = "{p['id']}" AND d.id = "{d98_id}" CREATE (p)-[:PRED_IN_DOMAIN]->(d)""")
for i in mod98.IDEAS:
    all_statements.append(f"""MATCH (i:Idea), (d:Domain) WHERE i.id = "{i['id']}" AND d.id = "{d98_id}" CREATE (i)-[:BELONGS_TO]->(d)""")
    all_statements.append(f"""MATCH (i:Idea), (mv:MonopolyVector) WHERE i.id = "{i['id']}" AND mv.id = "vec_orbital_thermal" CREATE (i)-[:PART_OF]->(mv)""")

comp_tech_pairs_98 = [
    ("comp_aetherix_orbital_thermal", "tech_solid_state_mhd_pump"),
    ("comp_aetherix_orbital_thermal", "tech_ald_tan_w_lme_barrier"),
    ("comp_aetherix_orbital_thermal", "tech_manifold_microchannel_lorentz_mixing"),
    ("comp_aetherix_orbital_thermal", "tech_orbital_liquid_droplet_radiator"),
    ("comp_coollaboratory_thermal", "tech_galinstan_eutectic_thermal_coolant"),
    ("comp_coollaboratory_thermal", "tech_sub_ppm_inert_chemical_passivation"),
    ("comp_materion_advanced_materials", "tech_ald_tan_w_lme_barrier")
]
for cid, tid in comp_tech_pairs_98:
    all_statements.append(f"""MATCH (c:Company), (t:Technology) WHERE c.id = "{cid}" AND t.id = "{tid}" CREATE (c)-[:COMP_BUILDS_TECH]->(t)""")

tech_deps_98 = [
    ("tech_solid_state_mhd_pump", "tech_galinstan_eutectic_thermal_coolant"),
    ("tech_manifold_microchannel_lorentz_mixing", "tech_ald_tan_w_lme_barrier"),
    ("tech_manifold_microchannel_lorentz_mixing", "tech_solid_state_mhd_pump"),
    ("tech_orbital_liquid_droplet_radiator", "tech_galinstan_eutectic_thermal_coolant"),
    ("tech_orbital_liquid_droplet_radiator", "tech_solid_state_mhd_pump"),
    ("tech_solid_state_mhd_pump", "tech_sub_ppm_inert_chemical_passivation")
]
for src, dst in tech_deps_98:
    all_statements.append(f"""MATCH (t1:Technology), (t2:Technology) WHERE t1.id = "{src}" AND t2.id = "{dst}" CREATE (t1)-[:DEPENDS_ON]->(t2)""")

for chal in mod98.CHALLENGES:
    all_statements.append(f"""MATCH (ch:Challenge), (i:Idea) WHERE ch.id = "{chal['id']}" AND i.id = "{chal['target']}" CREATE (ch)-[:CHALLENGES]->(i)""")

for pc, tid in [
    ("phys_stefan_boltzmann_vacuum_radiation", "tech_orbital_liquid_droplet_radiator"),
    ("phys_gallium_aluminum_liquid_metal_embrittlement", "tech_ald_tan_w_lme_barrier"),
    ("phys_cuga2_intermetallic_parabolic_growth", "tech_ald_tan_w_lme_barrier"),
    ("phys_hartmann_flow_mhd_drag_penalty", "tech_solid_state_mhd_pump"),
    ("phys_hartmann_flow_mhd_drag_penalty", "tech_manifold_microchannel_lorentz_mixing")
]:
    all_statements.append(f"""MATCH (p:PhysicsConstraint), (t:Technology) WHERE p.id = "{pc}" AND t.id = "{tid}" CREATE (p)-[:CONSTRAINS]->(t)""")

for tid in [
    "tech_galinstan_eutectic_thermal_coolant", "tech_solid_state_mhd_pump",
    "tech_ald_tan_w_lme_barrier", "tech_manifold_microchannel_lorentz_mixing",
    "tech_orbital_liquid_droplet_radiator"
]:
    all_statements.append(f"""MATCH (t:Technology), (mv:MonopolyVector) WHERE t.id = "{tid}" AND mv.id = "vec_orbital_thermal" CREATE (t)-[:ENABLES]->(mv)""")


# =====================================================================
# REPORT 101
# =====================================================================
spec101 = importlib.util.spec_from_file_location('mod101', './scripts/ingest_report101_gsgfet_bci_neural_mesh.py')
mod101 = importlib.util.module_from_spec(spec101)
spec101.loader.exec_module(mod101)

d101 = mod101.DOMAIN_DATA
all_statements.append(f"""CREATE (d:Domain {{id: {esc(d101['id'])}, name: {esc(d101['name'])}, current_state_2026: {esc(d101['current_state_2026'])}, physical_constraints: {esc(d101['physical_constraints'])}, capital_constraints: {esc(d101['capital_constraints'])}, key_players: {esc(d101['key_players'])}, prediction_2030: {esc(d101['prediction_2030'])}, prediction_2035: {esc(d101['prediction_2035'])}, prediction_2040: {esc(d101['prediction_2040'])}, asi_impact: {esc(d101['asi_impact'])}, opportunity_windows: {esc(d101['opportunity_windows'])}, dead_zones: {esc(d101['dead_zones'])}}})""")

for t in mod101.NEW_TECHNOLOGIES:
    all_statements.append(f"""CREATE (t:Technology {{id: {esc(t['id'])}, name: {esc(t['name'])}, domain: {esc(t['domain'])}, trl: {esc(t['trl'])}, description: {esc(t['description'])}, physical_bottleneck: {esc(t['physical_bottleneck'])}, capital_bottleneck: {esc(t['capital_bottleneck'])}, when_mature: {esc(t['when_mature'])}, who_owns_it: {esc(t['who_owns_it'])}, opportunity_gap: {esc(t['opportunity_gap'])}, asi_acceleration: {esc(t['asi_acceleration'])}}})""")

for c in mod101.NEW_COMPANIES:
    all_statements.append(f"""CREATE (c:Company {{id: {esc(c['id'])}, name: {esc(c['name'])}, domain: {esc(c['domain'])}, vision: {esc(c['vision'])}, infrastructure_layer: {esc(c['infrastructure_layer'])}, monopoly_vector: {esc(c['monopoly_vector'])}, moat_type: {esc(c['moat_type'])}, founder_leverage: {esc(c['founder_leverage'])}, terafab_relationship: {esc(c['terafab_relationship'])}, capital_path: {esc(c['capital_path'])}, asi_survival: {esc(c['asi_survival'])}, created_at: {esc(c['created_at'])}}})""")

for p in mod101.NEW_PREDICTIONS:
    all_statements.append(f"""CREATE (p:Prediction {{id: {esc(p['id'])}, claim: {esc(p['claim'])}, domain: {esc(p['domain'])}, confidence: {esc(p['confidence'])}, timeframe: {esc(p['timeframe'])}, evidence_for: {esc(p['evidence_for'])}, evidence_against: {esc(p['evidence_against'])}, resolved: {esc(p['resolved'])}, resolution: {esc(p['resolution'])}, resolution_date: {esc(p['resolution_date'])}, created_at: {esc(p['created_at'])}}})""")

for pc in mod101.NEW_PHYSICS_CONSTRAINTS:
    all_statements.append(f"""CREATE (pc:PhysicsConstraint {{id: {esc(pc['id'])}, constraint_name: {esc(pc['constraint_name'])}, domain: {esc(pc['domain'])}, law: {esc(pc['law'])}, current_limit: {esc(pc['current_limit'])}, theoretical_limit: {esc(pc['theoretical_limit'])}, gap_opportunity: {esc(pc['gap_opportunity'])}}})""")

for i in mod101.NEW_IDEAS:
    all_statements.append(f"""CREATE (i:Idea {{id: {esc(i['id'])}, title: {esc(i['title'])}, domain: {esc(i['domain'])}, description: {esc(i['description'])}, stage: {esc(i['stage'])}, first_principles_basis: {esc(i['first_principles_basis'])}, assumptions: {esc(i['assumptions'])}, kill_conditions: {esc(i['kill_conditions'])}, physical_bottleneck: {esc(i['physical_bottleneck'])}, infrastructure_layer: {esc(i['infrastructure_layer'])}, asi_survival_score: {esc(i['asi_survival_score'])}, capital_required: {esc(i['capital_required'])}, timeline_to_revenue: {esc(i['timeline_to_revenue'])}, moat_type: {esc(i['moat_type'])}, created_at: {esc(i['created_at'])}}})""")

for ch in mod101.NEW_CHALLENGES:
    all_statements.append(f"""CREATE (chal:Challenge {{id: {esc(ch['id'])}, target: {esc(ch['target'])}, challenge_type: {esc(ch['challenge_type'])}, steel_man: {esc(ch['steel_man'])}, destruction_argument: {esc(ch['destruction_argument'])}, severity: {esc(ch.get('severity', 9))}, survival_condition: {esc(ch['survival_condition'])}}})""")

d101_id = d101["id"]
for t in mod101.NEW_TECHNOLOGIES:
    all_statements.append(f"""MATCH (t:Technology), (d:Domain) WHERE t.id = "{t['id']}" AND d.id = "{d101_id}" CREATE (t)-[:TECH_IN_DOMAIN]->(d)""")
for c in mod101.NEW_COMPANIES:
    all_statements.append(f"""MATCH (c:Company), (d:Domain) WHERE c.id = "{c['id']}" AND d.id = "{d101_id}" CREATE (c)-[:COMP_IN_DOMAIN]->(d)""")
for p in mod101.NEW_PREDICTIONS:
    all_statements.append(f"""MATCH (p:Prediction), (d:Domain) WHERE p.id = "{p['id']}" AND d.id = "{d101_id}" CREATE (p)-[:PRED_IN_DOMAIN]->(d)""")
for i in mod101.NEW_IDEAS:
    all_statements.append(f"""MATCH (i:Idea), (d:Domain) WHERE i.id = "{i['id']}" AND d.id = "{d101_id}" CREATE (i)-[:BELONGS_TO]->(d)""")

comp_tech_101 = [
    ("comp_inbrain_neuroelectronics", "tech_gsgfet_active_transducer"),
    ("comp_inbrain_neuroelectronics", "tech_porous_graphene_icms_stim"),
    ("comp_inbrain_neuroelectronics", "tech_submilliwatt_onchip_spike_sorter"),
    ("comp_axoft", "tech_macroporous_syringe_mesh"),
    ("comp_axoft", "tech_thought_to_embedding_decoder")
]
for cid, tid in comp_tech_101:
    all_statements.append(f"""MATCH (c:Company), (t:Technology) WHERE c.id = "{cid}" AND t.id = "{tid}" CREATE (c)-[:COMP_BUILDS_TECH]->(t)""")

phys_tech_101 = [
    ("phys_fitts_neuromuscular_bottleneck", "tech_thought_to_embedding_decoder"),
    ("phys_interfacial_shear_parenchyma_mismatch", "tech_macroporous_syringe_mesh"),
    ("phys_gsgfet_quantum_capacitance_limit", "tech_gsgfet_active_transducer"),
    ("phys_shannon_mccreery_water_window_limit", "tech_porous_graphene_icms_stim")
]
for pid, tid in phys_tech_101:
    all_statements.append(f"""MATCH (p:PhysicsConstraint), (t:Technology) WHERE p.id = "{pid}" AND t.id = "{tid}" CREATE (p)-[:CONSTRAINS]->(t)""")

tech_deps_101 = [
    ("tech_thought_to_embedding_decoder", "tech_submilliwatt_onchip_spike_sorter"),
    ("tech_thought_to_embedding_decoder", "tech_gsgfet_active_transducer"),
    ("tech_submilliwatt_onchip_spike_sorter", "tech_gsgfet_active_transducer"),
    ("tech_macroporous_syringe_mesh", "tech_gsgfet_active_transducer"),
    ("tech_transcutaneous_uwb_inductive_link", "tech_submilliwatt_onchip_spike_sorter")
]
for t1, t2 in tech_deps_101:
    all_statements.append(f"""MATCH (t1:Technology), (t2:Technology) WHERE t1.id = "{t1}" AND t2.id = "{t2}" CREATE (t1)-[:DEPENDS_ON]->(t2)""")

for ch in mod101.NEW_CHALLENGES:
    all_statements.append(f"""MATCH (ch:Challenge), (i:Idea) WHERE ch.id = "{ch['id']}" AND i.id = "{ch['target']}" CREATE (ch)-[:CHALLENGES]->(i)""")

for tid in ["tech_gsgfet_active_transducer", "tech_macroporous_syringe_mesh", "tech_thought_to_embedding_decoder"]:
    all_statements.append(f"""MATCH (t:Technology), (mv:MonopolyVector) WHERE t.id = "{tid}" AND mv.id = "vec_3" CREATE (t)-[:ENABLES]->(mv)""")


# =====================================================================
# REPORT 103
# =====================================================================
spec103 = importlib.util.spec_from_file_location('mod103', './scripts/ingest_report103_software_hardware_capital_bridge.py')
mod103 = importlib.util.module_from_spec(spec103)
spec103.loader.exec_module(mod103)

d103 = mod103.DOMAIN_DATA
all_statements.append(f"""CREATE (d:Domain {{id: {esc(d103['id'])}, name: {esc(d103['name'])}, current_state_2026: {esc(d103['current_state_2026'])}, physical_constraints: {esc(d103['physical_constraints'])}, capital_constraints: {esc(d103['capital_constraints'])}, key_players: {esc(d103['key_players'])}, prediction_2030: {esc(d103['prediction_2030'])}, prediction_2035: {esc(d103['prediction_2035'])}, prediction_2040: {esc(d103['prediction_2040'])}, asi_impact: {esc(d103['asi_impact'])}, opportunity_windows: {esc(d103['opportunity_windows'])}, dead_zones: {esc(d103['dead_zones'])}}})""")

for t in mod103.TECHNOLOGIES:
    all_statements.append(f"""CREATE (t:Technology {{id: {esc(t['id'])}, name: {esc(t['name'])}, domain: {esc(t['domain'])}, trl: {esc(t['trl'])}, description: {esc(t['description'])}, physical_bottleneck: {esc(t['physical_bottleneck'])}, capital_bottleneck: {esc(t['capital_bottleneck'])}, when_mature: {esc(t['when_mature'])}, who_owns_it: {esc(t['who_owns_it'])}, opportunity_gap: {esc(t['opportunity_gap'])}, asi_acceleration: {esc(t['asi_acceleration'])}}})""")

for c in mod103.COMPANIES:
    all_statements.append(f"""CREATE (c:Company {{id: {esc(c['id'])}, name: {esc(c['name'])}, domain: {esc(c['domain'])}, vision: {esc(c['vision'])}, infrastructure_layer: {esc(c['infrastructure_layer'])}, monopoly_vector: {esc(c['monopoly_vector'])}, moat_type: {esc(c['moat_type'])}, founder_leverage: {esc(c['founder_leverage'])}, terafab_relationship: {esc(c['terafab_relationship'])}, capital_path: {esc(c['capital_path'])}, asi_survival: {esc(c['asi_survival'])}, created_at: {esc(c['created_at'])}}})""")

for p in mod103.PREDICTIONS:
    all_statements.append(f"""CREATE (p:Prediction {{id: {esc(p['id'])}, claim: {esc(p['claim'])}, domain: {esc(p['domain'])}, confidence: {esc(p['confidence'])}, timeframe: {esc(p['timeframe'])}, evidence_for: {esc(p['evidence_for'])}, evidence_against: {esc(p['evidence_against'])}, resolved: {esc(p['resolved'])}, resolution: {esc(p['resolution'])}, resolution_date: {esc(p['resolution_date'])}, created_at: {esc(p['created_at'])}}})""")

for pc in mod103.PHYSICS_CONSTRAINTS:
    all_statements.append(f"""CREATE (pc:PhysicsConstraint {{id: {esc(pc['id'])}, constraint_name: {esc(pc['constraint_name'])}, domain: {esc(pc['domain'])}, law: {esc(pc['law'])}, current_limit: {esc(pc['current_limit'])}, theoretical_limit: {esc(pc['theoretical_limit'])}, gap_opportunity: {esc(pc['gap_opportunity'])}}})""")

for co in mod103.CONSTRAINTS:
    all_statements.append(f"""CREATE (co:Constraint {{name: {esc(co['name'])}, domain: {esc(co['domain'])}}})""")

for i in mod103.IDEAS:
    all_statements.append(f"""CREATE (i:Idea {{id: {esc(i['id'])}, title: {esc(i['title'])}, domain: {esc(i['domain'])}, description: {esc(i['description'])}, stage: {esc(i['stage'])}, first_principles_basis: {esc(i['first_principles_basis'])}, assumptions: {esc(i['assumptions'])}, kill_conditions: {esc(i['kill_conditions'])}, physical_bottleneck: {esc(i['physical_bottleneck'])}, infrastructure_layer: {esc(i['infrastructure_layer'])}, asi_survival_score: {esc(i['asi_survival_score'])}, capital_required: {esc(i['capital_required'])}, timeline_to_revenue: {esc(i['timeline_to_revenue'])}, moat_type: {esc(i['moat_type'])}, created_at: {esc(i['created_at'])}}})""")

for ch in mod103.CHALLENGES:
    all_statements.append(f"""CREATE (chal:Challenge {{id: {esc(ch['id'])}, target: {esc(ch['target'])}, challenge_type: {esc(ch['challenge_type'])}, steel_man: {esc(ch['steel_man'])}, destruction_argument: {esc(ch['destruction_argument'])}, severity: {esc(ch.get('severity', 9))}, survival_condition: {esc(ch['survival_condition'])}}})""")

ke103 = mod103.KNOWLEDGE_EPISODE
all_statements.append(f"""CREATE (k:KnowledgeEpisode {{id: {esc(ke103['id'])}, source: {esc(ke103['source'])}, content_summary: {esc(ke103['content_summary'])}, domain: {esc(ke103['domain'])}, key_entities: {esc(ke103['key_entities'])}, key_insights: {esc(ke103['key_insights'])}, contradicts: {esc(ke103['contradicts'])}, supports: {esc(ke103['supports'])}, ingested_at: {esc(ke103['ingested_at'])}}})""")

for rel_name, src_tbl, src_id, dst_tbl, dst_id in mod103.RELATIONSHIPS:
    all_statements.append(f"""MATCH (s:{src_tbl}), (d:{dst_tbl}) WHERE s.id = "{src_id}" AND d.id = "{dst_id}" CREATE (s)-[:{rel_name}]->(d)""")


# =====================================================================
# REPORT 104
# =====================================================================
spec104 = importlib.util.spec_from_file_location('mod104', './scripts/ingest_report104_uhi_thermodynamic_currencies.py')
mod104 = importlib.util.module_from_spec(spec104)
spec104.loader.exec_module(mod104)

d104 = mod104.NEW_DOMAIN
all_statements.append(f"""CREATE (d:Domain {{id: {esc(d104['id'])}, name: {esc(d104['name'])}, current_state_2026: {esc(d104['current_state_2026'])}, physical_constraints: {esc(d104['physical_constraints'])}, capital_constraints: {esc(d104['capital_constraints'])}, key_players: {esc(d104['key_players'])}, prediction_2030: {esc(d104['prediction_2030'])}, prediction_2035: {esc(d104['prediction_2035'])}, prediction_2040: {esc(d104['prediction_2040'])}, asi_impact: {esc(d104['asi_impact'])}, opportunity_windows: {esc(d104['opportunity_windows'])}, dead_zones: {esc(d104['dead_zones'])}}})""")

for t in mod104.NEW_TECHNOLOGIES:
    all_statements.append(f"""CREATE (t:Technology {{id: {esc(t['id'])}, name: {esc(t['name'])}, domain: {esc(t['domain'])}, trl: {esc(t['trl'])}, description: {esc(t['description'])}, physical_bottleneck: {esc(t['physical_bottleneck'])}, capital_bottleneck: {esc(t['capital_bottleneck'])}, when_mature: {esc(t['when_mature'])}, who_owns_it: {esc(t['who_owns_it'])}, opportunity_gap: {esc(t['opportunity_gap'])}, asi_acceleration: {esc(t['asi_acceleration'])}}})""")

for c in mod104.NEW_COMPANIES:
    all_statements.append(f"""CREATE (c:Company {{id: {esc(c['id'])}, name: {esc(c['name'])}, domain: {esc(c['domain'])}, vision: {esc(c['vision'])}, infrastructure_layer: {esc(c['infrastructure_layer'])}, monopoly_vector: {esc(c['monopoly_vector'])}, moat_type: {esc(c['moat_type'])}, founder_leverage: {esc(c['founder_leverage'])}, terafab_relationship: {esc(c['terafab_relationship'])}, capital_path: {esc(c['capital_path'])}, asi_survival: {esc(c['asi_survival'])}, created_at: {esc(c['created_at'])}}})""")

for p in mod104.NEW_PREDICTIONS:
    all_statements.append(f"""CREATE (p:Prediction {{id: {esc(p['id'])}, claim: {esc(p['claim'])}, domain: {esc(p['domain'])}, confidence: {esc(p['confidence'])}, timeframe: {esc(p['timeframe'])}, evidence_for: {esc(p['evidence_for'])}, evidence_against: {esc(p['evidence_against'])}, resolved: {esc(p['resolved'])}, resolution: {esc(p['resolution'])}, resolution_date: {esc(p['resolution_date'])}, created_at: {esc(p['created_at'])}}})""")

for pc in mod104.NEW_PHYSICS_CONSTRAINTS:
    all_statements.append(f"""CREATE (pc:PhysicsConstraint {{id: {esc(pc['id'])}, constraint_name: {esc(pc['constraint_name'])}, domain: {esc(pc['domain'])}, law: {esc(pc['law'])}, current_limit: {esc(pc['current_limit'])}, theoretical_limit: {esc(pc['theoretical_limit'])}, gap_opportunity: {esc(pc['gap_opportunity'])}}})""")

for co in mod104.NEW_CONSTRAINTS:
    all_statements.append(f"""CREATE (co:Constraint {{name: {esc(co['name'])}, domain: {esc(co['domain'])}}})""")

for i in mod104.NEW_IDEAS:
    all_statements.append(f"""CREATE (i:Idea {{id: {esc(i['id'])}, title: {esc(i['title'])}, domain: {esc(i['domain'])}, description: {esc(i['description'])}, stage: {esc(i['stage'])}, first_principles_basis: {esc(i['first_principles_basis'])}, assumptions: {esc(i['assumptions'])}, kill_conditions: {esc(i['kill_conditions'])}, physical_bottleneck: {esc(i['physical_bottleneck'])}, infrastructure_layer: {esc(i['infrastructure_layer'])}, asi_survival_score: {esc(i['asi_survival_score'])}, capital_required: {esc(i['capital_required'])}, timeline_to_revenue: {esc(i['timeline_to_revenue'])}, moat_type: {esc(i['moat_type'])}, created_at: {esc(i['created_at'])}}})""")

for ch in mod104.NEW_CHALLENGES:
    all_statements.append(f"""CREATE (chal:Challenge {{id: {esc(ch['id'])}, target: {esc(ch['target'])}, challenge_type: {esc(ch['challenge_type'])}, steel_man: {esc(ch['steel_man'])}, destruction_argument: {esc(ch['destruction_argument'])}, severity: {esc(ch.get('severity', 9))}, survival_condition: {esc(ch['survival_condition'])}}})""")

ke104 = mod104.NEW_KNOWLEDGE_EPISODE
all_statements.append(f"""CREATE (k:KnowledgeEpisode {{id: {esc(ke104['id'])}, source: {esc(ke104['source'])}, content_summary: {esc(ke104['content_summary'])}, domain: {esc(ke104['domain'])}, key_entities: {esc(ke104['key_entities'])}, key_insights: {esc(ke104['key_insights'])}, contradicts: {esc(ke104['contradicts'])}, supports: {esc(ke104['supports'])}, ingested_at: {esc(ke104['ingested_at'])}}})""")

for rel_name, src_tbl, src_id, dst_tbl, dst_id in mod104.RELATIONSHIPS:
    all_statements.append(f"""MATCH (s:{src_tbl}), (d:{dst_tbl}) WHERE s.id = "{src_id}" AND d.id = "{dst_id}" CREATE (s)-[:{rel_name}]->(d)""")


# =====================================================================
# REPORT 105
# =====================================================================
spec105 = importlib.util.spec_from_file_location('mod105', './scripts/ingest_report105_ultron_production_spec.py')
mod105 = importlib.util.module_from_spec(spec105)
spec105.loader.exec_module(mod105)

d105 = mod105.NEW_DOMAIN
all_statements.append(f"""CREATE (d:Domain {{id: {esc(d105['id'])}, name: {esc(d105['name'])}, current_state_2026: {esc(d105['current_state_2026'])}, physical_constraints: {esc(d105['physical_constraints'])}, capital_constraints: {esc(d105['capital_constraints'])}, key_players: {esc(d105['key_players'])}, prediction_2030: {esc(d105['prediction_2030'])}, prediction_2035: {esc(d105['prediction_2035'])}, prediction_2040: {esc(d105['prediction_2040'])}, asi_impact: {esc(d105['asi_impact'])}, opportunity_windows: {esc(d105['opportunity_windows'])}, dead_zones: {esc(d105['dead_zones'])}}})""")

for t in mod105.NEW_TECHNOLOGIES:
    all_statements.append(f"""CREATE (t:Technology {{id: {esc(t['id'])}, name: {esc(t['name'])}, domain: {esc(t['domain'])}, trl: {esc(t['trl'])}, description: {esc(t['description'])}, physical_bottleneck: {esc(t['physical_bottleneck'])}, capital_bottleneck: {esc(t['capital_bottleneck'])}, when_mature: {esc(t['when_mature'])}, who_owns_it: {esc(t['who_owns_it'])}, opportunity_gap: {esc(t['opportunity_gap'])}, asi_acceleration: {esc(t['asi_acceleration'])}}})""")

for c in mod105.NEW_COMPANIES:
    all_statements.append(f"""CREATE (c:Company {{id: {esc(c['id'])}, name: {esc(c['name'])}, domain: {esc(c['domain'])}, vision: {esc(c['vision'])}, infrastructure_layer: {esc(c['infrastructure_layer'])}, monopoly_vector: {esc(c['monopoly_vector'])}, moat_type: {esc(c['moat_type'])}, founder_leverage: {esc(c['founder_leverage'])}, terafab_relationship: {esc(c['terafab_relationship'])}, capital_path: {esc(c['capital_path'])}, asi_survival: {esc(c['asi_survival'])}, created_at: {esc(c['created_at'])}}})""")

for p in mod105.NEW_PREDICTIONS:
    all_statements.append(f"""CREATE (p:Prediction {{id: {esc(p['id'])}, claim: {esc(p['claim'])}, domain: {esc(p['domain'])}, confidence: {esc(p['confidence'])}, timeframe: {esc(p['timeframe'])}, evidence_for: {esc(p['evidence_for'])}, evidence_against: {esc(p['evidence_against'])}, resolved: {esc(p['resolved'])}, resolution: {esc(p['resolution'])}, resolution_date: {esc(p['resolution_date'])}, created_at: {esc(p['created_at'])}}})""")

for pc in mod105.NEW_PHYSICS_CONSTRAINTS:
    all_statements.append(f"""CREATE (pc:PhysicsConstraint {{id: {esc(pc['id'])}, constraint_name: {esc(pc['constraint_name'])}, domain: {esc(pc['domain'])}, law: {esc(pc['law'])}, current_limit: {esc(pc['current_limit'])}, theoretical_limit: {esc(pc['theoretical_limit'])}, gap_opportunity: {esc(pc['gap_opportunity'])}}})""")

for co in mod105.NEW_CONSTRAINTS:
    all_statements.append(f"""CREATE (co:Constraint {{name: {esc(co['name'])}, domain: {esc(co['domain'])}}})""")

for i in mod105.NEW_IDEAS:
    all_statements.append(f"""CREATE (i:Idea {{id: {esc(i['id'])}, title: {esc(i['title'])}, domain: {esc(i['domain'])}, description: {esc(i['description'])}, stage: {esc(i['stage'])}, first_principles_basis: {esc(i['first_principles_basis'])}, assumptions: {esc(i['assumptions'])}, kill_conditions: {esc(i['kill_conditions'])}, physical_bottleneck: {esc(i['physical_bottleneck'])}, infrastructure_layer: {esc(i['infrastructure_layer'])}, asi_survival_score: {esc(i['asi_survival_score'])}, capital_required: {esc(i['capital_required'])}, timeline_to_revenue: {esc(i['timeline_to_revenue'])}, moat_type: {esc(i['moat_type'])}, created_at: {esc(i['created_at'])}}})""")

for ch in mod105.NEW_CHALLENGES:
    all_statements.append(f"""CREATE (chal:Challenge {{id: {esc(ch['id'])}, target: {esc(ch['target'])}, challenge_type: {esc(ch['challenge_type'])}, steel_man: {esc(ch['steel_man'])}, destruction_argument: {esc(ch['destruction_argument'])}, severity: {esc(ch.get('severity', 9))}, survival_condition: {esc(ch['survival_condition'])}}})""")

ke105 = mod105.NEW_KNOWLEDGE_EPISODE
all_statements.append(f"""CREATE (k:KnowledgeEpisode {{id: {esc(ke105['id'])}, source: {esc(ke105['source'])}, content_summary: {esc(ke105['content_summary'])}, domain: {esc(ke105['domain'])}, key_entities: {esc(ke105['key_entities'])}, key_insights: {esc(ke105['key_insights'])}, contradicts: {esc(ke105['contradicts'])}, supports: {esc(ke105['supports'])}, ingested_at: {esc(ke105['ingested_at'])}}})""")

d105_id = d105["id"]
for t in mod105.NEW_TECHNOLOGIES:
    all_statements.append(f"""MATCH (t:Technology), (d:Domain) WHERE t.id = "{t['id']}" AND d.id = "{d105_id}" CREATE (t)-[:TECH_IN_DOMAIN]->(d)""")
for c in mod105.NEW_COMPANIES:
    all_statements.append(f"""MATCH (c:Company), (d:Domain) WHERE c.id = "{c['id']}" AND d.id = "{d105_id}" CREATE (c)-[:COMP_IN_DOMAIN]->(d)""")
for p in mod105.NEW_PREDICTIONS:
    all_statements.append(f"""MATCH (p:Prediction), (d:Domain) WHERE p.id = "{p['id']}" AND d.id = "{d105_id}" CREATE (p)-[:PRED_IN_DOMAIN]->(d)""")
for i in mod105.NEW_IDEAS:
    all_statements.append(f"""MATCH (i:Idea), (d:Domain) WHERE i.id = "{i['id']}" AND d.id = "{d105_id}" CREATE (i)-[:BELONGS_TO]->(d)""")

comp_tech_105 = [
    ("comp_deepmind_lean_formal", "tech_lean4_autoformalizer"),
    ("comp_meta_eval_benchmarks", "tech_prosecutor_falsification_agent"),
    ("comp_kuzu_graph_db", "tech_kuzu_micro_context_retriever"),
    ("comp_anthropic_constitutional", "tech_scholar_prosecutor_consensus"),
    ("comp_apple_silicon_edge", "tech_zero_cost_edge_inference")
]
for cid, tid in comp_tech_105:
    all_statements.append(f"""MATCH (c:Company), (t:Technology) WHERE c.id = "{cid}" AND t.id = "{tid}" CREATE (c)-[:COMP_BUILDS_TECH]->(t)""")

phys_tech_105 = [
    ("phys_context_rot_shannon_decay", "tech_kuzu_micro_context_retriever"),
    ("phys_halting_problem_incompleteness", "tech_lean4_autoformalizer"),
    ("phys_dram_memory_bandwidth_wall", "tech_zero_cost_edge_inference"),
    ("phys_thermodynamic_reversible_landauer_limit", "tech_zero_cost_edge_inference")
]
for pid, tid in phys_tech_105:
    all_statements.append(f"""MATCH (p:PhysicsConstraint), (t:Technology) WHERE p.id = "{pid}" AND t.id = "{tid}" CREATE (p)-[:CONSTRAINS]->(t)""")

tech_deps_105 = [
    ("tech_scholar_prosecutor_consensus", "tech_kuzu_micro_context_retriever"),
    ("tech_prosecutor_falsification_agent", "tech_lean4_autoformalizer"),
    ("tech_survivor_ledger_graph_engine", "tech_kuzu_micro_context_retriever"),
    ("tech_zero_cost_edge_inference", "tech_scholar_prosecutor_consensus"),
    ("tech_speculative_verification_pipeline", "tech_prosecutor_falsification_agent")
]
for t1, t2 in tech_deps_105:
    all_statements.append(f"""MATCH (t1:Technology), (t2:Technology) WHERE t1.id = "{t1}" AND t2.id = "{t2}" CREATE (t1)-[:DEPENDS_ON]->(t2)""")

for ch in mod105.NEW_CHALLENGES:
    all_statements.append(f"""MATCH (ch:Challenge), (i:Idea) WHERE ch.id = "{ch['id']}" AND i.id = "{ch['target']}" CREATE (ch)-[:CHALLENGES]->(i)""")

for tid in ["tech_scholar_prosecutor_consensus", "tech_kuzu_micro_context_retriever", "tech_lean4_autoformalizer"]:
    all_statements.append(f"""MATCH (t:Technology), (mv:MonopolyVector) WHERE t.id = "{tid}" AND mv.id = "vec_1" CREATE (t)-[:ENABLES]->(mv)""")

# =====================================================================
# SPLIT INTO CHUNKS OF ~25 STATEMENTS
# =====================================================================
CHUNK_SIZE = 25
total_chunks = (len(all_statements) + CHUNK_SIZE - 1) // CHUNK_SIZE
print(f"Total compiled statements: {len(all_statements)} across {total_chunks} chunks.")

for idx in range(total_chunks):
    chunk = all_statements[idx * CHUNK_SIZE : (idx + 1) * CHUNK_SIZE]
    chunk_file = OUT_DIR / f"wave2_batch_{idx:02d}.cypher"
    chunk_file.write_text(";\n".join(chunk) + ";\n", encoding="utf-8")
    print(f"Wrote {chunk_file.name} with {len(chunk)} statements.")
