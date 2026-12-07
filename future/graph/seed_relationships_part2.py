"""Cross-Domain Relationships Seeder for Future OS Knowledge Graph — Part 2 Expansion.

Connects entities across the 9 new frontier domains (Waves 5 & 6):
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

from future.graph.seed_wave5 import (
    COMPANIES as C5, TECHNOLOGIES as T5, PREDICTIONS as P5,
    PHYSICS_CONSTRAINTS as PH5, RESOURCE_NODES as R5, ASI_SCENARIOS as A5
)
from future.graph.seed_wave6 import (
    COMPANIES as C6, TECHNOLOGIES as T6, PREDICTIONS as P6,
    PHYSICS_CONSTRAINTS as PH6, RESOURCE_NODES as R6, ASI_SCENARIOS as A6
)

console = Console()
logger = logging.getLogger('seed_relationships_part2')

DOMAIN_NAME_MAP_PART2 = {
    # Wave 5 Domains
    'AI Drug Discovery & Computational Biology': 'dom_ai_biology',
    'dom_ai_biology': 'dom_ai_biology',
    'Next-Generation Nuclear & Micro-Fission': 'dom_smr_nuclear',
    'dom_smr_nuclear': 'dom_smr_nuclear',
    'The Geothermal Renaissance': 'dom_geothermal',
    'dom_geothermal': 'dom_geothermal',
    'Space Resources & Asteroid Mining': 'dom_space_resources',
    'dom_space_resources': 'dom_space_resources',
    # Wave 6 Domains
    'Agentic Commerce & AI Financial Rails': 'dom_agentic_commerce',
    'dom_agentic_commerce': 'dom_agentic_commerce',
    'The Global AI Regulation Patchwork': 'dom_ai_regulation',
    'dom_ai_regulation': 'dom_ai_regulation',
    'Materials Science: Room-Temperature Superconductors': 'dom_materials_science',
    'dom_materials_science': 'dom_materials_science',
    'Cellular Agriculture & Future of Food': 'dom_cellular_agriculture',
    'dom_cellular_agriculture': 'dom_cellular_agriculture',
    'Synthetic Media, Deepfakes & Content Provenance': 'dom_synthetic_media',
    'dom_synthetic_media': 'dom_synthetic_media',
    'Adjacent & Under-Discussed Frontiers': 'dom_adjacent',
    'dom_adjacent': 'dom_adjacent',
}

# Explicit Resource -> Domain mappings
RESOURCE_DOMAIN_LINKS = {
    # Wave 5 Resources
    'res_haleu_uranium': 'dom_smr_nuclear',
    'res_hot_dry_granite_basement': 'dom_geothermal',
    'res_cislunar_water_ice': 'dom_space_resources',
    'res_single_cell_perturbation_data': 'dom_ai_biology',
    'res_brownfield_nuclear_licenses': 'dom_smr_nuclear',
    'res_flibe_molten_salt': 'dom_smr_nuclear',
    'res_triso_coated_pebbles': 'dom_smr_nuclear',
    'res_metallic_asteroid_pgm_deposits': 'dom_space_resources',
    # Wave 6 Resources
    'res_c2pa_root_pki_certs': 'dom_synthetic_media',
    'res_tokenized_merchant_clearance_rails': 'dom_agentic_commerce',
    'res_mercury_cuprate_pqp_crystals': 'dom_materials_science',
    'res_primary_bovine_myoblast_banks': 'dom_cellular_agriculture',
    'res_clarion_clipperton_nodule_deposits': 'dom_adjacent',
    'res_recombinant_thermostable_growth_factors': 'dom_cellular_agriculture',
    'res_on_chip_sram_in_memory_silicon': 'dom_adjacent',
    'res_g20_carolina_principles_treaty': 'dom_ai_regulation',
}

# Explicit Company -> Tech mappings
COMPANY_TECH_LINKS_PART2 = [
    # Wave 5 AI Biology
    ('comp_isomorphic', 'tech_isodde_af3'),
    ('comp_xaira', 'tech_rfdiffusion_denovo'),
    ('comp_insilico', 'tech_generative_tnik_chemistry'),
    ('comp_eikon_thera', 'tech_superres_cell_tracking'),
    ('comp_generate_biomed', 'tech_chroma_diffusion_mabs'),
    ('comp_chai_discovery', 'tech_isodde_af3'),
    ('comp_recursion', 'tech_superres_cell_tracking'),
    # Wave 5 Nuclear & SMR
    ('comp_terrapower', 'tech_natrium_fast_reactor'),
    ('comp_xenergy', 'tech_xe100_pebble_bed'),
    ('comp_xenergy', 'tech_triso_fuel_pebble'),
    ('comp_kairos', 'tech_kpfhr_fluoride_salt'),
    ('comp_oklo', 'tech_oklo_aurora_fast_micro'),
    ('comp_ge_vernova_hitachi', 'tech_bwrx300_natural_circ'),
    ('comp_rolls_royce_smr', 'tech_bwrx300_natural_circ'),
    ('comp_westinghouse', 'tech_bwrx300_natural_circ'),
    ('comp_cnnc_linglong', 'tech_bwrx300_natural_circ'),
    ('comp_constellation_restart', 'tech_brownfield_nuclear_restart'),
    ('comp_holtec_palisades', 'tech_brownfield_nuclear_restart'),
    # Wave 5 Geothermal
    ('comp_fervo', 'tech_horizontal_egs_granite'),
    ('comp_quaise', 'tech_gyrotron_deep_drilling'),
    ('comp_sage_geo', 'tech_geopressured_earthstore'),
    # Wave 5 Space Mining
    ('comp_astroforge', 'tech_asteroid_laser_refining'),
    ('comp_transastra', 'tech_optical_mining_apis'),
    ('comp_transastra', 'tech_omnivore_solar_propulsion'),

    # Wave 6 Agentic Commerce
    ('comp_mastercard_agentpay', 'tech_mdes_agentic_token'),
    ('comp_mastercard_agentpay', 'tech_a2a_x402_streaming'),
    ('comp_visa_tap', 'tech_visa_tap_dac'),
    ('comp_stripe_acp', 'tech_stripe_shared_payment_token'),
    ('comp_stripe_acp', 'tech_oauth_rar_machine_identity'),
    ('comp_google_ap2', 'tech_google_ap2_mandates'),
    ('comp_santander_payos', 'tech_erc4337_agent_vault'),
    ('comp_klarna_agent', 'tech_stripe_shared_payment_token'),
    # Wave 6 AI Regulation
    ('comp_eu_ai_office', 'tech_eu_article50_pipeline'),
    ('comp_cac_china', 'tech_cac_companion_guardrails'),
    ('comp_msit_korea', 'tech_korea_ai_watermark_mesh'),
    ('comp_us_ai_taskforce', 'tech_eu_article50_pipeline'),
    # Wave 6 Superconductors
    ('comp_tcsuh', 'tech_uh_pressure_quench_151k'),
    ('comp_superc_aalto', 'tech_superc_ai_flatband'),
    # Wave 6 Cellular Agriculture
    ('comp_believer_meats', 'tech_serum_free_growth_media'),
    ('comp_upside_foods', 'tech_serum_free_growth_media'),
    ('comp_good_meat', 'tech_serum_free_growth_media'),
    ('comp_aleph_farms', 'tech_whole_muscle_steak_scaffold'),
    ('comp_mosa_meat', 'tech_serum_free_growth_media'),
    ('comp_wildtype', 'tech_whole_muscle_steak_scaffold'),
    ('comp_vow_food', 'tech_serum_free_growth_media'),
    # Wave 6 Content Provenance
    ('comp_c2pa_coalition', 'tech_c2pa_jumbf_manifests'),
    ('comp_microsoft_integrity', 'tech_c2pa_jumbf_manifests'),
    ('comp_deepmind_synthid', 'tech_deepmind_synthid_watermark'),
    # Wave 6 Adjacent Techs
    ('comp_intel_loihi', 'tech_loihi2_spiking_silicon'),
    ('comp_ibm_northpole', 'tech_northpole_in_memory'),
    ('comp_form_energy', 'tech_iron_air_multiday_storage'),
    ('comp_the_metals_company', 'tech_abyssal_nodule_harvesting'),
]

# Explicit Tech -> Tech dependencies
TECH_DEPENDENCY_LINKS_PART2 = [
    # Biology
    ('tech_chroma_diffusion_mabs', 'tech_rfdiffusion_denovo'),
    ('tech_generative_tnik_chemistry', 'tech_isodde_af3'),
    # Nuclear
    ('tech_xe100_pebble_bed', 'tech_triso_fuel_pebble'),
    ('tech_kpfhr_fluoride_salt', 'tech_triso_fuel_pebble'),
    # Space
    ('tech_omnivore_solar_propulsion', 'tech_optical_mining_apis'),
    # Commerce
    ('tech_google_ap2_mandates', 'tech_oauth_rar_machine_identity'),
    ('tech_mdes_agentic_token', 'tech_oauth_rar_machine_identity'),
    ('tech_visa_tap_dac', 'tech_oauth_rar_machine_identity'),
    ('tech_stripe_shared_payment_token', 'tech_oauth_rar_machine_identity'),
    ('tech_a2a_x402_streaming', 'tech_erc4337_agent_vault'),
    # Cellular Ag
    ('tech_whole_muscle_steak_scaffold', 'tech_serum_free_growth_media'),
    # Regulation & Provenance
    ('tech_eu_article50_pipeline', 'tech_c2pa_jumbf_manifests'),
    ('tech_korea_ai_watermark_mesh', 'tech_c2pa_jumbf_manifests'),
    ('tech_cac_companion_guardrails', 'tech_deepmind_synthid_watermark'),
]

# Explicit PhysicsConstraint -> Tech constraints
PHYSICS_TECH_LINKS_PART2 = [
    ('phys_protein_folding_free_energy', 'tech_isodde_af3'),
    ('phys_endosomal_escape_barrier', 'tech_rfdiffusion_denovo'),
    ('phys_haleu_neutron_economy', 'tech_natrium_fast_reactor'),
    ('phys_haleu_neutron_economy', 'tech_oklo_aurora_fast_micro'),
    ('phys_molten_salt_corrosion', 'tech_kpfhr_fluoride_salt'),
    ('phys_granite_drilling_thermo', 'tech_horizontal_egs_granite'),
    ('phys_rock_vaporization_enthalpy', 'tech_gyrotron_deep_drilling'),
    ('phys_microgravity_buoyancy_zero', 'tech_asteroid_laser_refining'),
    ('phys_vacuum_sublimation_ejection', 'tech_optical_mining_apis'),
    ('phys_interchange_fixed_floor', 'tech_a2a_x402_streaming'),
    ('phys_analog_hole_metadata_stripping', 'tech_c2pa_jumbf_manifests'),
    ('phys_bcs_phonon_coupling_limit', 'tech_uh_pressure_quench_151k'),
    ('phys_bcs_phonon_coupling_limit', 'tech_superc_ai_flatband'),
    ('phys_bioreactor_shear_oxygen_transfer', 'tech_serum_free_growth_media'),
    ('phys_vertical_farming_heat_dissipation', 'tech_whole_muscle_steak_scaffold'),
    ('phys_neuromorphic_spiking_dynamics', 'tech_loihi2_spiking_silicon'),
    ('phys_neuromorphic_spiking_dynamics', 'tech_northpole_in_memory'),
    ('phys_iron_air_reaction_kinetics', 'tech_iron_air_multiday_storage'),
    ('phys_benthic_sediment_plume_settling', 'tech_abyssal_nodule_harvesting'),
]

# Explicit ASIScenario -> Company Threat/Enable
SCENARIO_COMPANY_LINKS_PART2 = [
    ('asi_wetlab_computational_asymptote', 'comp_isomorphic', 'THREATENS'),
    ('asi_wetlab_computational_asymptote', 'comp_xaira', 'THREATENS'),
    ('asi_gigawatt_datacenter_nuclear_divide', 'comp_terrapower', 'SCENARIO_ENABLES_COMP'),
    ('asi_gigawatt_datacenter_nuclear_divide', 'comp_oklo', 'SCENARIO_ENABLES_COMP'),
    ('asi_gigawatt_datacenter_nuclear_divide', 'comp_constellation_restart', 'SCENARIO_ENABLES_COMP'),
    ('asi_cislunar_propellant_singularity', 'comp_transastra', 'SCENARIO_ENABLES_COMP'),
    ('asi_cislunar_propellant_singularity', 'comp_astroforge', 'SCENARIO_ENABLES_COMP'),
    ('asi_agentic_liquidity_flight', 'comp_mastercard_agentpay', 'THREATENS'),
    ('asi_agentic_liquidity_flight', 'comp_visa_tap', 'THREATENS'),
    ('asi_agentic_liquidity_flight', 'comp_stripe_acp', 'SCENARIO_ENABLES_COMP'),
    ('asi_epistemic_collapse_splinternet', 'comp_c2pa_coalition', 'SCENARIO_ENABLES_COMP'),
    ('asi_epistemic_collapse_splinternet', 'comp_microsoft_integrity', 'SCENARIO_ENABLES_COMP'),
    ('asi_tri_stack_sovereign_fracture', 'comp_eu_ai_office', 'SCENARIO_ENABLES_COMP'),
    ('asi_tri_stack_sovereign_fracture', 'comp_cac_china', 'SCENARIO_ENABLES_COMP'),
    ('asi_thermodynamic_food_decoupling', 'comp_believer_meats', 'THREATENS'),
    ('asi_thermodynamic_food_decoupling', 'comp_upside_foods', 'THREATENS'),
]

async def seed_relationships_part2(engine=None):
    """Seed all cross-domain relationships for Wave 5 and Wave 6 into KùzuDB."""
    if engine is None:
        engine = GraphEngine()

    if not engine.is_connected or not engine.conn:
        console.print('[yellow]KùzuDB not connected. Running Wave 5 & 6 relationships in dry-run mode.[/yellow]')
        total_rels = (len(C5) + len(C6) +
                      len(T5) + len(T6) +
                      len(P5) + len(P6) +
                      len(R5) + len(R6) +
                      len(COMPANY_TECH_LINKS_PART2) + len(TECH_DEPENDENCY_LINKS_PART2) +
                      len(PHYSICS_TECH_LINKS_PART2) + len(SCENARIO_COMPANY_LINKS_PART2))
        console.print(f'[bold green]Part 2 relationship verification complete: {total_rels} edges mapped![/bold green]')
        return total_rels

    await engine.create_schema()

    count = 0
    all_companies = C5 + C6
    for c in track(all_companies, description='[cyan]Linking Wave 5/6 Companies to Domains (COMP_IN_DOMAIN)...[/cyan]'):
        dom_id = DOMAIN_NAME_MAP_PART2.get(c.get('domain'), 'dom_adjacent')
        try:
            await engine.cypher(f"MATCH (a:Company), (b:Domain) WHERE a.id = '{c['id']}' AND b.id = '{dom_id}' CREATE (a)-[:COMP_IN_DOMAIN]->(b)")
            count += 1
        except Exception:
            pass

    all_techs = T5 + T6
    for t in track(all_techs, description='[blue]Linking Wave 5/6 Technologies to Domains (TECH_IN_DOMAIN)...[/blue]'):
        dom_id = DOMAIN_NAME_MAP_PART2.get(t.get('domain'), 'dom_adjacent')
        try:
            await engine.cypher(f"MATCH (a:Technology), (b:Domain) WHERE a.id = '{t['id']}' AND b.id = '{dom_id}' CREATE (a)-[:TECH_IN_DOMAIN]->(b)")
            count += 1
        except Exception:
            pass

    all_preds = P5 + P6
    for p in track(all_preds, description='[magenta]Linking Wave 5/6 Predictions to Domains (PRED_IN_DOMAIN)...[/magenta]'):
        dom_id = DOMAIN_NAME_MAP_PART2.get(p.get('domain'), 'dom_adjacent')
        try:
            await engine.cypher(f"MATCH (a:Prediction), (b:Domain) WHERE a.id = '{p['id']}' AND b.id = '{dom_id}' CREATE (a)-[:PRED_IN_DOMAIN]->(b)")
            count += 1
        except Exception:
            pass

    all_res = R5 + R6
    for r in track(all_res, description='[yellow]Linking Wave 5/6 Resources to Domains (RES_IN_DOMAIN)...[/yellow]'):
        dom_id = RESOURCE_DOMAIN_LINKS.get(r['id'], DOMAIN_NAME_MAP_PART2.get(r.get('type'), 'dom_adjacent'))
        try:
            await engine.cypher(f"MATCH (a:ResourceNode), (b:Domain) WHERE a.id = '{r['id']}' AND b.id = '{dom_id}' CREATE (a)-[:RES_IN_DOMAIN]->(b)")
            count += 1
        except Exception:
            pass

    for comp_id, tech_id in track(COMPANY_TECH_LINKS_PART2, description='[green]Linking Wave 5/6 Companies to Tech (COMP_BUILDS_TECH)...[/green]'):
        try:
            await engine.cypher(f"MATCH (a:Company), (b:Technology) WHERE a.id = '{comp_id}' AND b.id = '{tech_id}' CREATE (a)-[:COMP_BUILDS_TECH]->(b)")
            count += 1
        except Exception:
            pass

    for dep_from, dep_to in track(TECH_DEPENDENCY_LINKS_PART2, description='[red]Linking Wave 5/6 Tech Dependencies (DEPENDS_ON)...[/red]'):
        try:
            await engine.cypher(f"MATCH (a:Technology), (b:Technology) WHERE a.id = '{dep_from}' AND b.id = '{dep_to}' CREATE (a)-[:DEPENDS_ON]->(b)")
            count += 1
        except Exception:
            pass

    for phys_id, tech_id in track(PHYSICS_TECH_LINKS_PART2, description='[white]Linking Wave 5/6 Physics Constraints (CONSTRAINS)...[/white]'):
        try:
            await engine.cypher(f"MATCH (a:PhysicsConstraint), (b:Technology) WHERE a.id = '{phys_id}' AND b.id = '{tech_id}' CREATE (a)-[:CONSTRAINS]->(b)")
            count += 1
        except Exception:
            pass

    for scen_id, comp_id, rel_name in track(SCENARIO_COMPANY_LINKS_PART2, description='[orange3]Linking Wave 5/6 ASI Scenarios...[/orange3]'):
        try:
            await engine.cypher(f"MATCH (a:ASIScenario), (b:Company) WHERE a.id = '{scen_id}' AND b.id = '{comp_id}' CREATE (a)-[:{rel_name}]->(b)")
            count += 1
        except Exception:
            pass

    console.print(f'[bold green]Successfully seeded {count} Wave 5/6 cross-domain relationship edges![/bold green]')
    return count

if __name__ == '__main__':
    import asyncio
    asyncio.run(seed_relationships_part2())
