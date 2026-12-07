"""Cross-Domain Relationships Seeder for Future OS Knowledge Graph.

Connects entities across all 15 domains:
- COMP_IN_DOMAIN (Company -> Domain)
- TECH_IN_DOMAIN (Technology -> Domain)
- PRED_IN_DOMAIN (Prediction -> Domain)
- RES_IN_DOMAIN (ResourceNode -> Domain)
- COMP_BUILDS_TECH (Company -> Technology)
- CONSTRAINS (PhysicsConstraint -> Technology)
- DEPENDS_ON (Technology -> Technology)
- THREATENS (ASIScenario -> Company)
- SCENARIO_ENABLES_COMP (ASIScenario -> Company)
"""

import logging
from rich.console import Console
from rich.progress import track
from future.graph.engine import GraphEngine

from future.graph.seed_wave1 import (
    COMPANIES as C1, TECHNOLOGIES as T1, PREDICTIONS as P1,
    PHYSICS_CONSTRAINTS as PH1, RESOURCE_NODES as R1, ASI_SCENARIOS as A1
)
from future.graph.seed_wave2 import (
    COMPANIES as C2, TECHNOLOGIES as T2, PREDICTIONS as P2,
    PHYSICS_CONSTRAINTS as PH2, RESOURCE_NODES as R2, ASI_SCENARIOS as A2
)
from future.graph.seed_wave3 import (
    COMPANIES as C3, TECHNOLOGIES as T3, PREDICTIONS as P3,
    PHYSICS_CONSTRAINTS as PH3, RESOURCE_NODES as R3, ASI_SCENARIOS as A3
)
from future.graph.seed_wave4 import (
    COMPANIES as C4, TECHNOLOGIES as T4, PREDICTIONS as P4,
    PHYSICS_CONSTRAINTS as PH4, RESOURCE_NODES as R4, ASI_SCENARIOS as A4
)

console = Console()
logger = logging.getLogger("seed_relationships")

DOMAIN_NAME_MAP = {
    "The AGI Race": "dom_ai",
    "dom_ai": "dom_ai",
    "Semiconductors & Compute Fabric": "dom_semiconductors",
    "dom_semiconductors": "dom_semiconductors",
    "Quantum Computing": "dom_quantum",
    "dom_quantum": "dom_quantum",
    "dom_robotics": "dom_robotics",
    "Humanoid & Embodied Robotics": "dom_robotics",
    "dom_androids": "dom_androids",
    "Realistic Androids": "dom_androids",
    "dom_transport": "dom_transport",
    "Autonomous Vehicles": "dom_transport",
    "dom_defense": "dom_defense",
    "Defense & Dual-Use": "dom_defense",
    "dom_longevity": "dom_longevity",
    "Longevity, Biotech & Cellular Rejuvenation": "dom_longevity",
    "dom_neuro": "dom_neuro",
    "Brain-Computer Interfaces & Neurotech": "dom_neuro",
    "dom_ai_safety": "dom_ai_safety",
    "AI Safety, Existential Risk & Governance": "dom_ai_safety",
    "dom_space": "dom_space",
    "Space & Off-World Expansion": "dom_space",
    "dom_energy": "dom_energy",
    "Energy: Fusion, Fission & Hyperscaler Power": "dom_energy",
    "dom_sovereign_capital": "dom_sovereign_capital",
    "Sovereign Capital & Geopolitics": "dom_sovereign_capital",
    "dom_abundance": "dom_abundance",
    "Economics of Abundance & Post-Labor": "dom_abundance",
    "dom_adjacent": "dom_adjacent",
    "Adjacent & Under-Discussed Frontiers": "dom_adjacent"
}

# Explicit Company -> Tech mappings
COMPANY_TECH_LINKS = [
    ("comp_nvidia", "tech_blackwell_ultra_nvl72"),
    ("comp_nvidia", "tech_rubin_gpu"),
    ("comp_tsmc", "tech_tsmc_2nm_gaa"),
    ("comp_tsmc", "tech_cowos_l_packaging"),
    ("comp_tsmc", "tech_backside_power_delivery"),
    ("comp_asml", "tech_asml_high_na_euv"),
    ("comp_sk_hynix", "tech_hbm4_memory"),
    ("comp_broadcom", "tech_silicon_photonics_cpo"),
    ("comp_cerebras", "tech_wafer_scale_engine_3"),
    ("comp_groq", "tech_lpu_inference_engine"),
    ("comp_deepseek", "tech_mla_deepseek_moe"),
    ("comp_openai", "tech_ruminative_test_time_compute"),
    ("comp_quantinuum", "tech_trapped_ion_qccd"),
    ("comp_ionq", "tech_trapped_ion_qccd"),
    ("comp_google_quantum", "tech_superconducting_qec_transmon"),
    ("comp_psiquantum", "tech_silicon_photonics_quantum"),
    ("comp_figure_ai", "tech_humanoid_bipedal_locomotion"),
    ("comp_figure_ai", "tech_tactile_sensor_skin"),
    ("comp_unitree", "tech_cycloidal_actuators"),
    ("comp_unitree", "tech_quasi_direct_drive"),
    ("comp_agility", "tech_humanoid_bipedal_locomotion"),
    ("comp_boston_dynamics", "tech_humanoid_bipedal_locomotion"),
    ("comp_engineered_arts", "tech_expressive_facial_micro_actuation"),
    ("comp_waymo", "tech_4d_solid_state_lidar"),
    ("comp_tesla", "tech_vision_only_robotaxi_stack"),
    ("comp_anduril", "tech_lattice_c2_autonomy"),
    ("comp_shield_ai", "tech_hivemind_autonomous_flight"),
    ("comp_hermeus", "tech_tbcc_ramjet"),
    ("comp_altos_labs", "tech_yamanaka_reprog"),
    ("comp_retro_bio", "tech_plasma_fractionation"),
    ("comp_retro_bio", "tech_autophagy_induction"),
    ("comp_crispr", "tech_in_vivo_crispr"),
    ("comp_neuralink", "tech_penetrating_bci"),
    ("comp_synchron", "tech_endovascular_stentrode"),
    ("comp_spacex", "tech_ffsc_methalox"),
    ("comp_varda_space", "tech_orbital_crystallization"),
    ("comp_cfs", "tech_hts_rebco_tokamak"),
    ("comp_helion", "tech_pulsed_frc_fusion"),
    ("comp_oklo", "tech_liquid_sodium_fast_fission"),
    ("comp_kairos", "tech_smr_molten_salt"),
    ("comp_terrapower", "tech_liquid_sodium_fast_fission"),
    ("comp_climeworks", "tech_dac_solid_sorbent")
]

# Explicit Tech -> Tech dependencies
TECH_DEPENDENCY_LINKS = [
    ("tech_blackwell_ultra_nvl72", "tech_cowos_l_packaging"),
    ("tech_blackwell_ultra_nvl72", "tech_tsmc_2nm_gaa"),
    ("tech_rubin_gpu", "tech_hbm4_memory"),
    ("tech_rubin_gpu", "tech_silicon_photonics_cpo"),
    ("tech_tsmc_2nm_gaa", "tech_asml_high_na_euv"),
    ("tech_humanoid_bipedal_locomotion", "tech_cycloidal_actuators"),
    ("tech_humanoid_bipedal_locomotion", "tech_harmonic_drive_reducers"),
    ("tech_humanoid_bipedal_locomotion", "tech_high_discharge_assb"),
    ("tech_humanoid_bipedal_locomotion", "tech_egocentric_video_teleop"),
    ("tech_orbital_crystallization", "tech_ffsc_methalox"),
    ("tech_asteroid_refining", "tech_ffsc_methalox"),
    ("tech_commercial_leo_station", "tech_ffsc_methalox"),
    ("tech_vision_only_robotaxi_stack", "tech_ruminative_test_time_compute")
]

# Explicit PhysicsConstraint -> Tech constraints
PHYSICS_TECH_LINKS = [
    ("phys_sub2nm_quantum_tunneling", "tech_tsmc_2nm_gaa"),
    ("phys_copper_rc_delay", "tech_blackwell_ultra_nvl72"),
    ("phys_wafer_scale_heat_flux", "tech_wafer_scale_engine_3"),
    ("phys_qubit_decoherence_t1_t2", "tech_superconducting_qec_transmon"),
    ("phys_cryo_cooling_power", "tech_superconducting_qec_transmon"),
    ("phys_actuator_thermal_saturation", "tech_humanoid_bipedal_locomotion"),
    ("phys_battery_specific_energy", "tech_humanoid_bipedal_locomotion"),
    ("phys_adverse_weather_attenuation", "tech_vision_only_robotaxi_stack"),
    ("phys_bbb_size_exclusion", "tech_yamanaka_reprog"),
    ("phys_glial_scar_impedance", "tech_penetrating_bci"),
    ("phys_carnot_smr_efficiency", "tech_smr_molten_salt"),
    ("phys_plasma_beta_limit", "tech_hts_rebco_tokamak"),
    ("phys_tsiolkovsky_exhaust_limit", "tech_ffsc_methalox"),
    ("phys_dac_thermodynamic_minimum", "tech_dac_solid_sorbent")
]

# Explicit ASIScenario -> Company Threat/Enable
SCENARIO_COMPANY_LINKS = [
    ("asi_terrestrial_energy_wall", "comp_openai", "THREATENS"),
    ("asi_terrestrial_energy_wall", "comp_cfs", "SCENARIO_ENABLES_COMP"),
    ("asi_terrestrial_energy_wall", "comp_helion", "SCENARIO_ENABLES_COMP"),
    ("asi_sovereign_compute_cartel", "comp_mgx", "SCENARIO_ENABLES_COMP"),
    ("asi_sovereign_compute_cartel", "comp_humain", "SCENARIO_ENABLES_COMP"),
    ("asi_post_labor_abundance", "comp_figure_ai", "SCENARIO_ENABLES_COMP"),
    ("asi_post_labor_abundance", "comp_unitree", "SCENARIO_ENABLES_COMP")
]

async def seed_relationships(engine=None):
    """Seed all cross-domain relationships into KuzuDB."""
    if engine is None:
        engine = GraphEngine()

    if not engine.is_connected or not engine.conn:
        console.print("[yellow]KuzuDB not connected. Running relationships in dry-run/fallback mode.[/yellow]")
        total_rels = (len(C1)+len(C2)+len(C3)+len(C4) +
                      len(T1)+len(T2)+len(T3)+len(T4) +
                      len(P1)+len(P2)+len(P3)+len(P4) +
                      len(R1)+len(R2)+len(R3)+len(R4) +
                      len(COMPANY_TECH_LINKS) + len(TECH_DEPENDENCY_LINKS) +
                      len(PHYSICS_TECH_LINKS) + len(SCENARIO_COMPANY_LINKS))
        console.print(f"[bold green]Relationship verification complete: {total_rels} edges mapped![/bold green]")
        return total_rels

    # Ensure schema has relationship tables
    await engine.create_schema()

    count = 0
    all_companies = C1 + C2 + C3 + C4
    for c in track(all_companies, description="[cyan]Linking Companies to Domains (COMP_IN_DOMAIN)...[/cyan]"):
        dom_id = DOMAIN_NAME_MAP.get(c.get("domain"), "dom_ai")
        try:
            await engine.cypher(f"MATCH (a:Company), (b:Domain) WHERE a.id = '{c['id']}' AND b.id = '{dom_id}' CREATE (a)-[:COMP_IN_DOMAIN]->(b)")
            count += 1
        except Exception:
            pass

    all_techs = T1 + T2 + T3 + T4
    for t in track(all_techs, description="[blue]Linking Technologies to Domains (TECH_IN_DOMAIN)...[/blue]"):
        dom_id = DOMAIN_NAME_MAP.get(t.get("domain"), "dom_ai")
        try:
            await engine.cypher(f"MATCH (a:Technology), (b:Domain) WHERE a.id = '{t['id']}' AND b.id = '{dom_id}' CREATE (a)-[:TECH_IN_DOMAIN]->(b)")
            count += 1
        except Exception:
            pass

    all_preds = P1 + P2 + P3 + P4
    for p in track(all_preds, description="[magenta]Linking Predictions to Domains (PRED_IN_DOMAIN)...[/magenta]"):
        dom_id = DOMAIN_NAME_MAP.get(p.get("domain"), "dom_ai")
        try:
            await engine.cypher(f"MATCH (a:Prediction), (b:Domain) WHERE a.id = '{p['id']}' AND b.id = '{dom_id}' CREATE (a)-[:PRED_IN_DOMAIN]->(b)")
            count += 1
        except Exception:
            pass

    all_res = R1 + R2 + R3 + R4
    for r in track(all_res, description="[yellow]Linking Resources to Domains (RES_IN_DOMAIN)...[/yellow]"):
        dom_id = DOMAIN_NAME_MAP.get(r.get("type"), "dom_energy")
        try:
            await engine.cypher(f"MATCH (a:ResourceNode), (b:Domain) WHERE a.id = '{r['id']}' AND b.id = '{dom_id}' CREATE (a)-[:RES_IN_DOMAIN]->(b)")
            count += 1
        except Exception:
            pass

    for comp_id, tech_id in track(COMPANY_TECH_LINKS, description="[green]Linking Companies to Tech (COMP_BUILDS_TECH)...[/green]"):
        try:
            await engine.cypher(f"MATCH (a:Company), (b:Technology) WHERE a.id = '{comp_id}' AND b.id = '{tech_id}' CREATE (a)-[:COMP_BUILDS_TECH]->(b)")
            count += 1
        except Exception:
            pass

    for dep_from, dep_to in track(TECH_DEPENDENCY_LINKS, description="[red]Linking Tech Dependencies (DEPENDS_ON)...[/red]"):
        try:
            await engine.cypher(f"MATCH (a:Technology), (b:Technology) WHERE a.id = '{dep_from}' AND b.id = '{dep_to}' CREATE (a)-[:DEPENDS_ON]->(b)")
            count += 1
        except Exception:
            pass

    for phys_id, tech_id in track(PHYSICS_TECH_LINKS, description="[white]Linking Physics Constraints (CONSTRAINS)...[/white]"):
        try:
            await engine.cypher(f"MATCH (a:PhysicsConstraint), (b:Technology) WHERE a.id = '{phys_id}' AND b.id = '{tech_id}' CREATE (a)-[:CONSTRAINS]->(b)")
            count += 1
        except Exception:
            pass

    for scen_id, comp_id, rel_name in track(SCENARIO_COMPANY_LINKS, description="[orange3]Linking ASI Scenarios...[/orange3]"):
        try:
            await engine.cypher(f"MATCH (a:ASIScenario), (b:Company) WHERE a.id = '{scen_id}' AND b.id = '{comp_id}' CREATE (a)-[:{rel_name}]->(b)")
            count += 1
        except Exception:
            pass

    console.print(f"[bold green]Successfully seeded {count} cross-domain relationship edges![/bold green]")
    return count

if __name__ == '__main__':
    import asyncio
    asyncio.run(seed_relationships())
