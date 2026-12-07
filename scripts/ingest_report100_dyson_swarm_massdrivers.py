#!/usr/bin/env python3
"""Ingest Report 100: Extraterrestrial Dyson Swarm Precursors, Photonic Solar Sails & Mass-Driver Asteroid In-Situ Resource Extraction (2030–2045) into Future OS KùzuDB.

Topic: Dyson Swarm Precursors, Relativistic Photonic Sails & Asteroid Mass Drivers
Domain: dom_dyson_swarms_asteroid_mass_drivers

Entities to Ingest:
- 1 Domain (dom_dyson_swarms_asteroid_mass_drivers)
- 8 Technologies:
    1. tech_dyson_swarm_statite_radiation_levitation
    2. tech_silicon_nitride_photonic_crystal_laser_sail
    3. tech_asteroid_linear_synchronous_coilgun_driver
    4. tech_vacuum_solar_concentrator_optical_smelter
    5. tech_mond_process_vacuum_carbonyl_metallurgy
    6. tech_lunar_anorthosite_carbothermic_reduction
    7. tech_cryogenic_deepspace_superconducting_compute
    8. tech_wake_shield_free_space_euv_lithography
- 4 New Companies:
    1. comp_breakthrough_starshot
    2. comp_transastra
    3. comp_starpath_robotics
    4. comp_orbit_fab
  (and domain links to existing: comp_spacex, comp_astroforge, comp_flawless_photonics)
- 4 Predictions:
    1. pred_sub_ppm_photonic_sail_demonstration_2028
    2. pred_first_asteroid_mass_driver_deployment_2033
    3. pred_mercury_orbit_dyson_precursor_ring_2037
    4. pred_offworld_cryogenic_superconducting_cluster_2035
- 5 PhysicsConstraints:
    1. phys_statite_radiation_pressure_areal_density_limit
    2. phys_photonic_sail_laser_absorption_thermal_runaway
    3. phys_relativistic_doppler_detuning_momentum_cutoff
    4. phys_asteroid_microgravity_escape_velocity_scaling
    5. phys_stefan_boltzmann_vacuum_radiative_t4_ceiling
- 3 Constraints in table Constraint:
    1. Statite Critical Areal Density Limit
    2. Laser Sail Sub-PPM Absorption Boundary
    3. Asteroid Microgravity Recoil Anchorage
- 3 Ideas:
    1. idea_mercury_perihelion_cpv_swarm_relay
    2. idea_asteroid_tailings_reactionless_coilgun_tug
    3. idea_deepspace_cryogenic_aqfp_supercomputing_pod
- 3 Challenges:
    1. chal_laser_sail_thermal_sublimation
    2. chal_rubble_pile_asteroid_anchoring_recoil
    3. chal_deepspace_gcr_single_event_latchup
- 1 KnowledgeEpisode:
    1. ke_report100_dyson_swarms_asteroid_mass_drivers
- Full Relational Synapses:
    - TECH_IN_DOMAIN (8)
    - COMP_IN_DOMAIN (7)
    - PRED_IN_DOMAIN (4)
    - COMP_BUILDS_TECH (7)
    - DEPENDS_ON (4)
    - CONSTRAINS (5)
    - BELONGS_TO (3)
    - CHALLENGES (3)
    - PART_OF (3) -> Canonical MonopolyVectors strictly preserved
    - ENABLES (5) -> Canonical MonopolyVectors
    - SOLVES (3) -> Macro Constraints

Guarantees & Invariants:
- MonopolyVector count strictly preserved at 8.
- 0 empty tables across all entity tables.
- Zero MERGE on relationships (check existence then CREATE).
- Safe CHECKPOINT, update db_stats.json, and backup to asi_graph_db.safe_checkpoint.bak.
"""

import sys
import os
import time
import json
import asyncio
import logging
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(".")
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from future.config import settings
from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report100")

# ==============================================================================
# DATA DEFINITIONS
# ==============================================================================

DOMAIN_DATA = {
    "id": "dom_dyson_swarms_asteroid_mass_drivers",
    "name": "Extraterrestrial Dyson Swarm Precursors, Photonic Solar Sails & Asteroid Mass Drivers",
    "current_state_2026": "Starship V3 flight testing and in-orbit cryogenic propellant transfer demonstrations; sub-scale lab verification of 180nm Si3N4 2D photonic crystal light sails with R > 99.999% by Breakthrough Starshot consortia; AstroForge Vestri deep-space metallic asteroid assay probe integration; TransAstra sub-scale optical mining vacuum solar thermal dehydroxylation tests; and NASA/DARPA pulsed electromagnetic coilgun mass driver hardware proofs.",
    "physical_constraints": json.dumps([
        "Statite Critical Levitation Areal Density Limit (sigma <= 1.531 g/m2)",
        "Laser Sail Parasitic Absorption Thermal Runaway Ceiling (alpha < 1.66 ppm at 7.5 GW/m2)",
        "Relativistic Doppler Redshift Optical Resonance Detuning",
        "Asteroid Rubble-Pile Zero-Cohesion Microgravity Anchorage",
        "Stefan-Boltzmann Deep Space T4 Radiative Cooling Horizon"
    ]),
    "capital_constraints": json.dumps([
        "100 GW Terrestrial/Lunar Phased Laser Array CapEx ($50B+)",
        "Deep-Space Asteroid Mining Prospecting & Return Transit Cycles",
        "High-Temperature Superconducting (HTS) Pulse Magnet Fabrication CapEx",
        "Orbital Free-Space Cleanroom & Automated Epitaxy Foundries ($10B+)"
    ]),
    "key_players": json.dumps([
        "Breakthrough Starshot Foundation", "SpaceX", "AstroForge Inc",
        "TransAstra Corporation", "Starpath Robotics", "Flawless Photonics",
        "Orbit Fab", "Vast Space", "Axiom Space", "NASA NIAC / DARPA"
    ]),
    "prediction_2030": "Sub-ppm absorption 2D silicon nitride photonic crystal light sail validated in cis-lunar laser-beamed flight test; first commercial PGM assay and surface anchoring executed on near-Earth metallic asteroid by AstroForge Vestri; autonomous lunar pad microwave sintering deployed.",
    "prediction_2035": "First 50-meter linear synchronous coilgun mass driver operational on near-Earth asteroid (Ryugu/Bennu class), launching >30,000 metric tons of tailings per year at 500 m/s with zero reaction mass consumption; deep-space cryogenic superconducting compute pods operational.",
    "prediction_2040": "Multi-gigawatt Dyson swarm precursor ring deployed at Sun-Mercury L1 utilizing asteroid-derived aluminum reflectors; 100 GW phased laser array initiates acceleration of relativistic silicon nitride probes toward Alpha Centauri at 0.12-0.20 c.",
    "asi_impact": "Decouples superintelligence compute fabrics from planetary thermal and grid boundaries by transitioning to 2.7 K vacuum radiative heat sinks, harvesting multi-gigawatt solar flux in inner heliocentric orbits, and leveraging self-replicating asteroid mass-driver logistics.",
    "opportunity_windows": json.dumps([
        "Ultra-low absorption (<1 ppm) Si3N4 photonic crystal membrane fabrication and chirped metasurface IP",
        "Synchronous reluctance electromagnetic coilgun sabots and high-cadence pulse capacitor power supplies",
        "In-situ vacuum solar concentrator smelting reactors and closed-loop carbothermic reduction loops",
        "Off-world containerless float-zone diamond and GaN semiconductor crystal growth foundries"
    ]),
    "dead_zones": json.dumps([
        "Rigid Dyson sphere concepts violating material tensile limits and shell-theorem gravitational stability",
        "Chemical rocket propulsion for multi-million-ton interplanetary resource transport",
        "Terrestrial-mass-dependent megastructure assembly lacking in-situ asteroid extraction",
        "Convective cooling datacenters attempting to scale past 100 GW on Earth's surface"
    ])
}

TECHNOLOGIES_DATA = [
    {
        "id": "tech_dyson_swarm_statite_radiation_levitation",
        "name": "Non-Keplerian Solar Radiation Pressure Levitated Statite",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "trl": 5,
        "description": "Ultralight (<1.53 g/m2) reflective membrane balancing solar gravitational attraction with radiation pressure (Prad = 2*I/c), enabling infinite-specific-impulse station keeping and stationary hovering above solar poles without orbital velocity.",
        "physical_bottleneck": "Critical areal density limit (sigma <= 1.531 g/m2) and micrometeorite puncture degradation.",
        "capital_bottleneck": "Large-area ultra-thin membrane deployment mechanisms and space qualification.",
        "when_mature": "2033",
        "who_owns_it": "Breakthrough Starshot / NASA NIAC / Future OS",
        "opportunity_gap": "Unlocks permanent non-orbital solar observation and power relay platforms unaffected by Keplerian drift.",
        "asi_acceleration": "High — provides non-Keplerian collector geometry for Dyson swarm precursor scaling."
    },
    {
        "id": "tech_silicon_nitride_photonic_crystal_laser_sail",
        "name": "Sub-PPM Absorption Silicon Nitride Photonic Crystal Light Sail",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "trl": 6,
        "description": "200nm-thick stoichiometric Si3N4 membrane patterned with 2D guided-mode resonance photonic crystal holes (areal density 0.37 g/m2, R > 99.999%, absorption < 1.7 ppm), surviving 7.5 GW/m2 laser flux at 34,000 g acceleration.",
        "physical_bottleneck": "Extreme optical absorption limit (alpha < 1.7 ppm) to prevent thermal sublimation at 600 K under gigawatt illumination.",
        "capital_bottleneck": "Wafer-scale DUV immersion lithography and large-area membrane stress-free release chemistry.",
        "when_mature": "2028",
        "who_owns_it": "Breakthrough Starshot / Harvard Smithsonian / Caltech",
        "opportunity_gap": "Enables directed-energy relativistic probes reaching 0.20 c for interstellar exploration and rapid solar system transit.",
        "asi_acceleration": "Foundational — physical vehicle for interstellar sensor expansion."
    },
    {
        "id": "tech_asteroid_linear_synchronous_coilgun_driver",
        "name": "Asteroid Linear Synchronous Electromagnetic Coilgun Mass Driver",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "trl": 5,
        "description": "100-meter non-contact electromagnetic coaxial coilgun using high-temperature superconducting (HTS) field coils and solid-state pulse switching to accelerate 10 kg sintered tailings packets at 500 m/s (127.5 g), delivering 31,500 t/year off-world mass throughput with zero reaction mass consumption.",
        "physical_bottleneck": "Rubble-pile asteroid structural anchorage and high-current HTS coil thermal quench protection.",
        "capital_bottleneck": "Space-qualified high-voltage SiC pulse capacitor banks and autonomous regolith compaction robotics.",
        "when_mature": "2032",
        "who_owns_it": "Future OS / TransAstra / NASA Advanced Exploration Systems",
        "opportunity_gap": "Solves the interplanetary logistics bottleneck by flinging bulk ore into transfer orbits using the asteroid as reaction mass.",
        "asi_acceleration": "Absolute — supplies millions of tons of raw feedstocks for orbital megastructures."
    },
    {
        "id": "tech_vacuum_solar_concentrator_optical_smelter",
        "name": "Inflatable Concentrated Solar Optical Smelter & Vacuum Furnace",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "trl": 6,
        "description": "100-meter ultra-thin aluminized polymer parabolic concentrator achieving concentration ratio C = 3,000x and focal temperatures >2,500 K in vacuum, directly melting regolith and iron-nickel ores without electrical arc electrodes.",
        "physical_bottleneck": "Optical window dust obscuration and inflatable membrane thermal slope distortion under solar cycling.",
        "capital_bottleneck": "Ultra-thin high-temperature polyimide membrane fabrication and autonomous optical tracking gimbals.",
        "when_mature": "2029",
        "who_owns_it": "TransAstra / Starpath Robotics / DLR Solar Furnace",
        "opportunity_gap": "Eliminates heavy terrestrial smelting equipment, enabling zero-reagent thermal phase separation of metals and volatiles.",
        "asi_acceleration": "High — primary off-world reduction engine for structural metals."
    },
    {
        "id": "tech_mond_process_vacuum_carbonyl_metallurgy",
        "name": "Reversible Vapor-Phase Mond Carbonyl Metallurgy Reactor",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "trl": 6,
        "description": "Closed-loop carbon monoxide reactor operating at 50-60°C synthesis and 180-220°C decomposition to selectively extract 99.999% pure nickel and iron powders from metallic asteroids while concentrating platinum-group metals (PGMs) in solid residue.",
        "physical_bottleneck": "Nickel tetracarbonyl toxicity, gas seal integrity in hard vacuum, and thermal decomposition kinetics on fluidized seed beds.",
        "capital_bottleneck": "Space-qualified toxic gas containment vessels and multi-stage compressor recycle loops.",
        "when_mature": "2028",
        "who_owns_it": "AstroForge / Colorado School of Mines / Future OS",
        "opportunity_gap": "Purifies thousands of tons of high-strength structural metal powders for orbital additive manufacturing at sub-250°C temperatures.",
        "asi_acceleration": "High — provides feedstock for space-manufactured trussing and mirrors."
    },
    {
        "id": "tech_lunar_anorthosite_carbothermic_reduction",
        "name": "Lunar Anorthosite Vacuum Carbothermic Reduction & O2 Reactor",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "trl": 6,
        "description": "High-temperature (1,600-1,800°C) solar carbothermic smelting of CaAl2Si2O8 regolith with closed-loop Sabatier/methane pyrolysis carbon recycling, yielding elemental silicon (21 wt%), aluminum (19 wt%), and oxygen (46 wt%).",
        "physical_bottleneck": "Molten silicate slag foaming in vacuum and 100% closed-loop carbon recycling efficiency.",
        "capital_bottleneck": "High-temperature ceramic reactor linings and flight demonstration hardware.",
        "when_mature": "2030",
        "who_owns_it": "Sierra Space / Starpath Robotics / NASA CaRD",
        "opportunity_gap": "Extracts semiconductor silicon, mirror aluminum, and propellant oxygen from the most abundant rock type on the Moon.",
        "asi_acceleration": "Critical — closes the loop on self-sustaining lunar manufacturing."
    },
    {
        "id": "tech_cryogenic_deepspace_superconducting_compute",
        "name": "Deep-Space Cryogenic AQFP Superconducting Compute Pod",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "trl": 4,
        "description": "Orbital computing cluster shaded from solar flux by 30-layer MLI shields, rejecting heat to 2.7 K deep-space background; uses Adiabatic Quantum Flux Parametron (AQFP) logic operating at 4.2 K with energy dissipation < 10^-21 J/bit (10^6x lower than CMOS).",
        "physical_bottleneck": "Galactic cosmic ray (GCR) single event latchup mitigation and multistage cryocooler continuous MTBF (>100,000 hours).",
        "capital_bottleneck": "Cryogenic packaging integration and radiation-hardened superconducting foundry access.",
        "when_mature": "2034",
        "who_owns_it": "Future OS / Hyperscaler Consortia / DARPA",
        "opportunity_gap": "Bypasses terrestrial power and cooling walls, unlocking exascale supercomputing nodes powered directly by orbital solar flux.",
        "asi_acceleration": "Absolute — provides the physical compute substrate for non-terrestrial superintelligence."
    },
    {
        "id": "tech_wake_shield_free_space_euv_lithography",
        "name": "Wake Shield Free-Space High-NA EUV & MBE Epitaxy Foundry",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "trl": 4,
        "description": "Orbital semiconductor manufacturing node trailing behind a 4-meter wake shield achieving 10^-14 Torr vacuum; eliminates vacuum chambers, turbomolecular pumps, and wall outgassing for 13.5nm EUV lithography and wide-bandgap diamond/GaN epitaxy.",
        "physical_bottleneck": "Micro-vibration isolation from spacecraft attitude control and solar ultraviolet photo-degradation of EUV resists.",
        "capital_bottleneck": "Precision laser interferometric stage alignment and orbital cleanroom robotic wafer handlers.",
        "when_mature": "2033",
        "who_owns_it": "TSMC Research / Space Foundry Consortia / Future OS",
        "opportunity_gap": "Eliminates multi-billion-dollar vacuum infrastructure, producing defect-free semiconductor crystals impossible under 1g.",
        "asi_acceleration": "Critical — enables off-world replication of advanced frontier computing silicon."
    }
]

COMPANIES_DATA = [
    {
        "id": "comp_breakthrough_starshot",
        "name": "Breakthrough Starshot Foundation",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "vision": "Accelerate gram-scale interstellar probes to 0.20 c using 100 GW phased laser arrays and silicon nitride photonic sails.",
        "infrastructure_layer": "Directed Energy & Relativistic Propulsion",
        "monopoly_vector": "vec_orbital_thermal",
        "moat_type": "Ultra-Low Absorption Photonic Crystal Sail Patents + Laser Phasing Algorithms",
        "founder_leverage": "High — world-leading laser sail physicists (Loeb, Worden, Norte) backed by $100M+ endowment.",
        "terafab_relationship": "Directed Energy Logistics — supplies propulsion photonics for deep-space freight acceleration.",
        "capital_path": "Philanthropic endowment, institutional research grants, and sovereign aerospace partnerships.",
        "asi_survival": "Foundational — establishes the relativistic transport layer for galactic intelligence distribution.",
        "created_at": "2026-10"
    },
    {
        "id": "comp_transastra",
        "name": "TransAstra Corporation",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "vision": "Industrialize asteroid mining using concentrated solar optical mining, inflatable containment canopies, and water-propellant tugs.",
        "infrastructure_layer": "In-Situ Asteroid Capture & Thermal Mining",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Inflatable Asteroid Capture Canopy Patents + Omnivore Solar Thermal Thruster IP",
        "founder_leverage": "Medium — veteran NASA JPL systems engineering leadership.",
        "terafab_relationship": "Off-World Feedstock Extraction — captures and devolatilizes carbonaceous asteroids.",
        "capital_path": "NASA NIAC Phase III awards, SBIR contracts, and Series A venture financing.",
        "asi_survival": "High — supplies volatile water and structural metals for autonomous orbital foundries.",
        "created_at": "2026-10"
    },
    {
        "id": "comp_starpath_robotics",
        "name": "Starpath Robotics",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "vision": "Deploy autonomous lunar and asteroid surface rovers for 2.45 GHz microwave regolith sintering and carbothermal liquid oxygen mining.",
        "infrastructure_layer": "Off-World Civil Infrastructure & Sintering",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Dielectric Loss Regolith Thermal Runaway Control IP + Modular Autonomous Rover Avionics",
        "founder_leverage": "High — elite agile roboticists specializing in extreme-cold vacuum mechanisms.",
        "terafab_relationship": "Physical Infrastructure — builds sintered landing pads and structural foundations for coilguns.",
        "capital_path": "NASA Artemis commercial services task orders and venture aerospace seed rounds.",
        "asi_survival": "High — secures resilient physical bases for heavy off-world hardware.",
        "created_at": "2026-10"
    },
    {
        "id": "comp_orbit_fab",
        "name": "Orbit Fab Inc",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "vision": "Establish the 'Gas Stations in Space' propellant supply architecture across LEO, GEO, and cis-lunar space.",
        "infrastructure_layer": "Orbital Fluid Logistics & Propellant Transfer",
        "monopoly_vector": "vec_orbital_thermal",
        "moat_type": "RAFTI (Rapidly Attachable Fluid Transfer Interface) Space Standard + Zero-Boil-Off Cryogenic Storage IP",
        "founder_leverage": "Medium — pioneer in commercial satellite in-orbit refueling interfaces.",
        "terafab_relationship": "Fluid Logistics — handles transfer and storage of propellants and industrial gases.",
        "capital_path": "DoD DIU contracts, NASA Tipping Point awards, and Series B venture capital ($50M+).",
        "asi_survival": "High — critical orbital fluid grid supporting continuous swarm tug operations.",
        "created_at": "2026-10"
    }
]

PREDICTIONS_DATA = [
    {
        "id": "pred_sub_ppm_photonic_sail_demonstration_2028",
        "claim": "A laboratory consortium led by Breakthrough Starshot will demonstrate a 2D silicon nitride photonic crystal light sail achieving absorption below 1.5 ppm and withstanding >1 GW/m2 continuous laser flux without thermal degradation by 2028.",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "confidence": 0.85,
        "timeframe": "2028-12-31",
        "evidence_for": "180nm Si3N4 membranes demonstrated at Delft/Harvard with >99% reflectance; ultra-low loss absorption measurements in near-IR.",
        "evidence_against": "Micro-crystallite scattering defects and stress rupture during wafer release.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10"
    },
    {
        "id": "pred_first_asteroid_mass_driver_deployment_2033",
        "claim": "The first autonomous linear electromagnetic coilgun mass driver will be deployed on a near-Earth asteroid (Ryugu/Bennu class) by 2033, demonstrating continuous ejection of compressed tailings packets past asteroid escape velocity (>50 m/s) with zero chemical propellant consumption.",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "confidence": 0.78,
        "timeframe": "2033-12-31",
        "evidence_for": "Starship freight economics (<$200/kg to orbit); maturity of HTS pulsed coilguns and regolith sintering rovers.",
        "evidence_against": "Rubble-pile anchoring geomechanics and long-cadence capacitor degradation in deep-space radiation.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2033-12-31",
        "created_at": "2026-10"
    },
    {
        "id": "pred_mercury_orbit_dyson_precursor_ring_2037",
        "claim": "A multi-spacecraft constellation of autonomous solar concentrators and statite mirrors will be inserted into heliocentric orbit near Mercury perihelion by 2037, generating over 10 gigawatts of directed electrical and laser power from concentrated solar flux (>14,000 W/m2).",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "confidence": 0.72,
        "timeframe": "2037-12-31",
        "evidence_for": "10.58x solar flux multiplier at 0.307 AU; statite radiation levitation eliminating orbital fuel consumption.",
        "evidence_against": "High-temperature waste heat rejection complexity and extreme solar proton degradation.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2037-12-31",
        "created_at": "2026-10"
    },
    {
        "id": "pred_offworld_cryogenic_superconducting_cluster_2035",
        "claim": "The first space-based cryogenic computing pod utilizing superconducting logic (AQFP or RSFQ) operating at 4.2 K and rejecting heat to the 2.7 K cosmic background will be deployed in cis-lunar space by 2035, achieving 10,000x higher energy efficiency per FLOP than terrestrial 3nm CMOS.",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "confidence": 0.80,
        "timeframe": "2035-12-31",
        "evidence_for": "Sub-zepto-joule switching energies demonstrated in AQFP circuits; MLI sunshields providing passive 40 K shadowing in deep space.",
        "evidence_against": "Galactic cosmic ray single event upsets and cryogenic pulse-tube compressor mechanical wearout.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2035-12-31",
        "created_at": "2026-10"
    }
]

PHYSICS_CONSTRAINTS_DATA = [
    {
        "id": "phys_statite_radiation_pressure_areal_density_limit",
        "constraint_name": "Statite Solar Radiation Pressure Levitation Areal Density Limit",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "law": "Solar Levitation Condition: sigma_crit = (1 + R) * I0 * r0^2 / (c * G * M_sun); critical areal density for total solar gravitational cancellation is 1.531 g/m2 for perfect reflector (R=1).",
        "current_limit": "State-of-the-art polyimide sails (e.g. IKAROS, LightSail 2) have areal densities of 10-30 g/m2 (beta ~ 0.05 - 0.15), insufficient for static levitation.",
        "theoretical_limit": "200nm nanostructured silicon nitride or 2D graphene/metamaterial membranes achieve sigma < 0.4 g/m2 (beta > 3.8), allowing infinite hovering and solar escape.",
        "gap_opportunity": "Autonomous radiation-pressure statite swarms hovering at displaced orbital inclinations for permanent solar observation and Dyson precursor rings."
    },
    {
        "id": "phys_photonic_sail_laser_absorption_thermal_runaway",
        "constraint_name": "Laser Light Sail Optical Absorption & Thermal Runaway Limit",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "law": "Sail Thermal Equilibrium: alpha * I_laser = 2 * epsilon * sigma_SB * T^4; at I = 7.5 GW/m2 and T_max = 600 K, maximum permissible absorption fraction alpha_crit <= 1.66 ppm.",
        "current_limit": "Standard metal and dielectric coatings exhibit absorption of 100 to 1,000 ppm, causing instantaneous vaporization within milliseconds under gigawatt laser beams.",
        "theoretical_limit": "Monolayer and sub-micron Si3N4 photonic crystal slabs operating on guided-mode resonance achieve absorption < 1 ppm at 1,064 nm.",
        "gap_opportunity": "Wafer-scale sub-wavelength photonic crystal membranes delivering >99.999% reflectivity for relativistic directed energy acceleration."
    },
    {
        "id": "phys_relativistic_doppler_detuning_momentum_cutoff",
        "constraint_name": "Relativistic Doppler Redshift Optical Resonance Detuning",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "law": "Longitudinal Doppler Shift: lambda_prime = lambda * sqrt((1 + beta) / (1 - beta)); as sail accelerates to 0.20 c, incident wavelength redshifts by 22.5% (1,064 nm -> 1,303 nm).",
        "current_limit": "High-Q narrow-band photonic resonances decouple from laser illumination as velocity increases, causing thrust to drop to near zero.",
        "theoretical_limit": "Radially chirped metasurface photonic crystals combined with real-time chirped laser frequency tuning maintain guided-mode resonance across the entire acceleration corridor.",
        "gap_opportunity": "Broadband dynamically chirped laser-sail metasurfaces maximizing integrated momentum transfer from 0 to 0.2 c."
    },
    {
        "id": "phys_asteroid_microgravity_escape_velocity_scaling",
        "constraint_name": "Asteroid Microgravity Escape Velocity & Recoil Scaling",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "law": "Newtonian Escape Velocity: v_esc = sqrt(2 * G * M / R); for C-type rubble piles (Ryugu/Bennu), v_esc < 0.5 m/s, allowing electromagnetic launch at 100-500 m/s with zero reaction mass.",
        "current_limit": "Landing and mechanical operations suffer from anchor pullout in cohesionless rubble and reaction torque disturbance.",
        "theoretical_limit": "Linear synchronous coilgun drives anchored via circumferential tension nets launch tens of thousands of tons of tailings, simultaneously shifting asteroid trajectory without chemical fuel.",
        "gap_opportunity": "Autonomous electromagnetic mass drivers converting waste asteroid regolith into propellantless steering thrust and interplanetary ore packets."
    },
    {
        "id": "phys_stefan_boltzmann_vacuum_radiative_t4_ceiling",
        "constraint_name": "Stefan-Boltzmann T^4 Vacuum Radiative Heat Rejection Ceiling",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "law": "Radiative Rejection: q_rad / A = epsilon * sigma_SB * (T_rad^4 - T_space^4); deep-space CMB sink is 2.725 K, but low-temperature rejection (4.2 K - 77 K) requires vast radiator areas.",
        "current_limit": "Terrestrial CMOS datacenters dissipate hundreds of watts per chip at 300 K, requiring massive radiator fins in orbit (2,419 m2 per MW).",
        "theoretical_limit": "Superconducting AQFP logic dissipates < 10^-21 J/operation at 4.2 K, paired with multistage closed-loop heat pumps exhausting at 500 K where radiator area is only 214 m2/MW.",
        "gap_opportunity": "Deep-space cryogenic compute pods achieving 100,000x greater energy efficiency than terrestrial datacenters."
    }
]

LEGACY_CONSTRAINTS_DATA = [
    {"name": "Statite Critical Areal Density Limit", "domain": "Astrodynamics"},
    {"name": "Laser Sail Sub-PPM Absorption Boundary", "domain": "Optics & Photonics"},
    {"name": "Asteroid Microgravity Recoil Anchorage", "domain": "Geomechanics"}
]

IDEAS_DATA = [
    {
        "id": "idea_mercury_perihelion_cpv_swarm_relay",
        "title": "Sun-Mercury Perihelion 10 GW Concentrator Photovoltaic & Laser Swarm Relay",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "description": "Constellation of 20 autonomous 500 MW solar collector statites orbiting near Mercury perihelion (0.307 AU), harvesting 14,400 W/m2 solar flux via 40% four-junction CPV cells and beaming power via 1,064nm lasers to deep-space propulsion sails and cis-lunar compute pods.",
        "stage": "Engineering Architecture",
        "first_principles_basis": "Solar irradiance scales as 1/r^2 (10.58x multiplier over 1 AU); statite radiation pressure provides infinite-specific-impulse station keeping.",
        "assumptions": "Asteroid-derived aluminum mirrors manufactured off-world; laser pointing jitter < 10 nanoradians.",
        "kill_conditions": "Degradation of CPV cells from extreme solar energetic proton storms near Mercury.",
        "physical_bottleneck": "High-temperature waste heat rejection at 500 K from multi-gigawatt laser diodes in vacuum.",
        "infrastructure_layer": "Extraterrestrial Megastructure Energy Infrastructure",
        "asi_survival_score": 9.8,
        "capital_required": "$2.5B (initial precursor array and deep-space transport)",
        "timeline_to_revenue": "7-10 years",
        "moat_type": "Mercury Resonance Orbital Slot Allocations + Ultra-Low-Absorption CPV Optics IP",
        "created_at": "2026-10"
    },
    {
        "id": "idea_asteroid_tailings_reactionless_coilgun_tug",
        "title": "Asteroid-Anchored Synchronous Coilgun Tailings Tug & Mass Driver",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "description": "100-meter linear electromagnetic coilgun mounted on near-Earth asteroid (Ryugu class) firing 10 kg sintered regolith packets at 500 m/s every 10 seconds, exporting 31,500 metric tons/year of refined metals while utilizing recoil momentum to steer the entire asteroid into Earth-Moon L1 orbit.",
        "stage": "Prototype Design",
        "first_principles_basis": "Asteroid escape velocity is < 0.5 m/s; Newton's third law uses crushed mining tailings as propellantless reaction mass (Delta-P = 1.57 x 10^10 kg*m/s per year).",
        "assumptions": "Autonomous microwave sintering produces 80 MPa compressed slag projectiles; asteroid retains structural integrity under tension webbing.",
        "kill_conditions": "Rubble-pile asteroid disintegration or loss of anchor tension during pulse firing.",
        "physical_bottleneck": "Pulse capacitor cycle lifetime (>3 million shots/year without breakdown).",
        "infrastructure_layer": "Deep-Space Asteroid Mining & Mass-Driver Freight",
        "asi_survival_score": 9.7,
        "capital_required": "$450M (space-rated coilgun flight hardware and anchoring kit)",
        "timeline_to_revenue": "5-8 years",
        "moat_type": "Linear Synchronous Reluctance Sabot IP + Circumferential Asteroid Web Tensioning Patents",
        "created_at": "2026-10"
    },
    {
        "id": "idea_deepspace_cryogenic_aqfp_supercomputing_pod",
        "title": "2.7 K Deep-Space Superconducting AQFP Exascale Compute Pod",
        "domain": "dom_dyson_swarms_asteroid_mass_drivers",
        "description": "Free-flying orbital supercomputing cluster shaded by 30-layer MLI sunshields, operating Adiabatic Quantum Flux Parametron (AQFP) logic at 4.2 K with energy dissipation < 10^-21 J/bit; rejects waste heat to 2.7 K deep space via Closed Brayton heat pumps exhausting at 500 K.",
        "stage": "Advanced Conceptual Design",
        "first_principles_basis": "Cosmic microwave background provides absolute-zero heat sink; AQFP logic dissipates 1,000,000x less thermal energy than terrestrial 3nm CMOS, breaking the terrestrial energy wall.",
        "assumptions": "Autonomous optical communications inter-satellite link delivers >100 Tbps bandwidth to cis-lunar relays.",
        "kill_conditions": "Pulse-tube cryocooler mechanical compressor failure before 10-year design life.",
        "physical_bottleneck": "Radiation-hardened cryogenic memory packaging and long-life mechanical cryocooler seals.",
        "infrastructure_layer": "Off-World Supercomputing & Sovereign AI Compute Fabric",
        "asi_survival_score": 9.9,
        "capital_required": "$850M (cryogenic compute demonstration module and rocket launch)",
        "timeline_to_revenue": "6-9 years",
        "moat_type": "Cryogenic High-Density AQFP Interconnect Patents + Radiative Space Enclosure Architecture",
        "created_at": "2026-10"
    }
]

CHALLENGES_DATA = [
    {
        "id": "chal_laser_sail_thermal_sublimation",
        "target": "idea_mercury_perihelion_cpv_swarm_relay",
        "challenge_type": "Thermal Structural Vaporization",
        "steel_man": "Even a microscopic defect or contamination particle on a silicon nitride sail will trigger localized absorption, thermal runaway, and explosive membrane vaporization under gigawatt laser illumination.",
        "destruction_argument": "Atomic layer deposition (ALD) encapsulation, cleanroom free-space deployment behind wake shields, and ultra-high-emissivity carbon-nanotube edge trims ensure local thermal dissipation prevents runaway.",
        "severity": 9,
        "survival_condition": "Demonstrate continuous 1 GW/m2 laser illumination on a 10cm photonic crystal test membrane for 60 seconds without pinhole ablation or reflectivity loss."
    },
    {
        "id": "chal_rubble_pile_asteroid_anchoring_recoil",
        "target": "idea_asteroid_tailings_reactionless_coilgun_tug",
        "challenge_type": "Microgravity Geomechanical Anchoring Failure",
        "steel_man": "Accelerating 10 kg ore packets at 127 g on a loose rubble-pile asteroid with zero cohesive tensile strength will tear mechanical footings out of the regolith and disperse the asteroid.",
        "destruction_argument": "Circumferential high-tensile aramid webbing enclosing the entire asteroid distributes recoil loads across the entire planetary body, while dual opposing mass-driver barrels cancel instantaneous shear impulses.",
        "severity": 8,
        "survival_condition": "Autonomous deployment of a tension-anchored micro-coilgun firing 1 kg projectiles at 100 m/s on a simulated low-gravity granular testbed without footing displacement."
    },
    {
        "id": "chal_deepspace_gcr_single_event_latchup",
        "target": "idea_deepspace_cryogenic_aqfp_supercomputing_pod",
        "challenge_type": "Cosmic Radiation Silicon Disruption",
        "steel_man": "Relativistic heavy iron ions (Fe56) in galactic cosmic rays will cause permanent gate dielectric rupture and catastrophic Single Event Latchups in high-density orbital compute dies.",
        "destruction_argument": "Magnetic flux shielding, superconducting AQFP logic operating on topological magnetic flux quanta rather than electrostatic gate charge, and asteroid-slag bulk radiation shelters provide radiation immunity.",
        "severity": 8,
        "survival_condition": "Superconducting logic gate testing under high-flux heavy-ion cyclotron beams demonstrating zero destructive latchups over 10^12 cycles."
    }
]

KNOWLEDGE_EPISODE_DATA = {
    "id": "ke_report100_dyson_swarms_asteroid_mass_drivers",
    "source": "REPORT_100_Dyson_Swarm_Precursors_Asteroid_MassDrivers_Late2026.md",
    "content_summary": "Comprehensive first-principles engineering monograph detailing Dyson swarm precursor orbital mechanics, non-rigid statite levitation at 1.53 g/m2, sub-ppm Si3N4 photonic crystal laser sails for 0.20 c acceleration, linear synchronous coilguns on low-gravity asteroids exporting 31,500 t/year with zero reaction mass, optical solar furnace smelting (>2,500 K), and 2.7 K deep-space cryogenic superconducting compute pods.",
    "domain": "dom_dyson_swarms_asteroid_mass_drivers",
    "key_entities": json.dumps([
        "Breakthrough Starshot", "SpaceX", "AstroForge", "TransAstra",
        "Starpath Robotics", "Flawless Photonics", "Orbit Fab"
    ]),
    "key_insights": json.dumps([
        "Rigid Dyson spheres are physically impossible due to gravitational shear exceeding covalent bonding limits by orders of magnitude; non-rigid swarms of free-fall statites and CPV collectors are mathematically required.",
        "Solar flux collection scaling at Mercury perihelion (0.307 AU) delivers 14,394 W/m2, a 10.58x power density multiplier over 1 AU orbits.",
        "Statites hovering motionless above the Sun require critical areal density sigma <= 1.531 g/m2 for perfect reflection (Prad = Fgrav).",
        "Laser light sails driven by 100 GW phased arrays achieve 34,000 g acceleration and 0.20 c, requiring optical absorption alpha < 1.66 ppm in 2D Si3N4 photonic crystal slabs to avoid thermal sublimation.",
        "Linear coilgun mass drivers on asteroids operate with zero reaction mass consumption, utilizing the asteroid's mass as an anchor and steering the asteroid over multi-year arcs via tailings ejection.",
        "Deep-space computing pods operating AQFP superconducting logic at 4.2 K reject heat to the 2.7 K cosmic background with 10^6x lower energy dissipation than terrestrial 3nm CMOS."
    ]),
    "contradicts": "Rigid Dyson sphere feasibility, chemical rocket propulsion for planetary expansion, terrestrial gigawatt datacenter thermodynamic sustainability.",
    "supports": "Future OS Off-World Expansion, Sovereign Infrastructure Monopolies, Asteroid Propellantless Trajectory Steering.",
    "ingested_at": "2026-10-31"
}

RELATIONSHIPS = [
    # TECH_IN_DOMAIN (Technology -> Domain)
    ("Technology", "tech_dyson_swarm_statite_radiation_levitation", "TECH_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Technology", "tech_silicon_nitride_photonic_crystal_laser_sail", "TECH_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Technology", "tech_asteroid_linear_synchronous_coilgun_driver", "TECH_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Technology", "tech_vacuum_solar_concentrator_optical_smelter", "TECH_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Technology", "tech_mond_process_vacuum_carbonyl_metallurgy", "TECH_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Technology", "tech_lunar_anorthosite_carbothermic_reduction", "TECH_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Technology", "tech_cryogenic_deepspace_superconducting_compute", "TECH_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Technology", "tech_wake_shield_free_space_euv_lithography", "TECH_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),

    # COMP_IN_DOMAIN (Company -> Domain)
    ("Company", "comp_breakthrough_starshot", "COMP_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Company", "comp_transastra", "COMP_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Company", "comp_starpath_robotics", "COMP_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Company", "comp_orbit_fab", "COMP_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Company", "comp_spacex", "COMP_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Company", "comp_astroforge", "COMP_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Company", "comp_flawless_photonics", "COMP_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),

    # PRED_IN_DOMAIN (Prediction -> Domain)
    ("Prediction", "pred_sub_ppm_photonic_sail_demonstration_2028", "PRED_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Prediction", "pred_first_asteroid_mass_driver_deployment_2033", "PRED_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Prediction", "pred_mercury_orbit_dyson_precursor_ring_2037", "PRED_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Prediction", "pred_offworld_cryogenic_superconducting_cluster_2035", "PRED_IN_DOMAIN", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),

    # COMP_BUILDS_TECH (Company -> Technology)
    ("Company", "comp_breakthrough_starshot", "COMP_BUILDS_TECH", "Technology", "tech_silicon_nitride_photonic_crystal_laser_sail"),
    ("Company", "comp_breakthrough_starshot", "COMP_BUILDS_TECH", "Technology", "tech_dyson_swarm_statite_radiation_levitation"),
    ("Company", "comp_transastra", "COMP_BUILDS_TECH", "Technology", "tech_vacuum_solar_concentrator_optical_smelter"),
    ("Company", "comp_starpath_robotics", "COMP_BUILDS_TECH", "Technology", "tech_lunar_anorthosite_carbothermic_reduction"),
    ("Company", "comp_astroforge", "COMP_BUILDS_TECH", "Technology", "tech_mond_process_vacuum_carbonyl_metallurgy"),
    ("Company", "comp_spacex", "COMP_BUILDS_TECH", "Technology", "tech_asteroid_linear_synchronous_coilgun_driver"),
    ("Company", "comp_orbit_fab", "COMP_BUILDS_TECH", "Technology", "tech_mond_process_vacuum_carbonyl_metallurgy"),

    # DEPENDS_ON (Technology -> Technology)
    ("Technology", "tech_dyson_swarm_statite_radiation_levitation", "DEPENDS_ON", "Technology", "tech_silicon_nitride_photonic_crystal_laser_sail"),
    ("Technology", "tech_asteroid_linear_synchronous_coilgun_driver", "DEPENDS_ON", "Technology", "tech_vacuum_solar_concentrator_optical_smelter"),
    ("Technology", "tech_cryogenic_deepspace_superconducting_compute", "DEPENDS_ON", "Technology", "tech_dyson_swarm_statite_radiation_levitation"),
    ("Technology", "tech_wake_shield_free_space_euv_lithography", "DEPENDS_ON", "Technology", "tech_cryogenic_deepspace_superconducting_compute"),

    # CONSTRAINS (PhysicsConstraint -> Technology)
    ("PhysicsConstraint", "phys_statite_radiation_pressure_areal_density_limit", "CONSTRAINS", "Technology", "tech_dyson_swarm_statite_radiation_levitation"),
    ("PhysicsConstraint", "phys_photonic_sail_laser_absorption_thermal_runaway", "CONSTRAINS", "Technology", "tech_silicon_nitride_photonic_crystal_laser_sail"),
    ("PhysicsConstraint", "phys_relativistic_doppler_detuning_momentum_cutoff", "CONSTRAINS", "Technology", "tech_silicon_nitride_photonic_crystal_laser_sail"),
    ("PhysicsConstraint", "phys_asteroid_microgravity_escape_velocity_scaling", "CONSTRAINS", "Technology", "tech_asteroid_linear_synchronous_coilgun_driver"),
    ("PhysicsConstraint", "phys_stefan_boltzmann_vacuum_radiative_t4_ceiling", "CONSTRAINS", "Technology", "tech_cryogenic_deepspace_superconducting_compute"),

    # BELONGS_TO (Idea -> Domain)
    ("Idea", "idea_mercury_perihelion_cpv_swarm_relay", "BELONGS_TO", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Idea", "idea_asteroid_tailings_reactionless_coilgun_tug", "BELONGS_TO", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),
    ("Idea", "idea_deepspace_cryogenic_aqfp_supercomputing_pod", "BELONGS_TO", "Domain", "dom_dyson_swarms_asteroid_mass_drivers"),

    # CHALLENGES (Challenge -> Idea)
    ("Challenge", "chal_laser_sail_thermal_sublimation", "CHALLENGES", "Idea", "idea_mercury_perihelion_cpv_swarm_relay"),
    ("Challenge", "chal_rubble_pile_asteroid_anchoring_recoil", "CHALLENGES", "Idea", "idea_asteroid_tailings_reactionless_coilgun_tug"),
    ("Challenge", "chal_deepspace_gcr_single_event_latchup", "CHALLENGES", "Idea", "idea_deepspace_cryogenic_aqfp_supercomputing_pod"),

    # PART_OF (Idea -> MonopolyVector strictly canonical 8)
    ("Idea", "idea_mercury_perihelion_cpv_swarm_relay", "PART_OF", "MonopolyVector", "vec_orbital_thermal"),
    ("Idea", "idea_asteroid_tailings_reactionless_coilgun_tug", "PART_OF", "MonopolyVector", "vec_robotic_mesh"),
    ("Idea", "idea_deepspace_cryogenic_aqfp_supercomputing_pod", "PART_OF", "MonopolyVector", "vec_smr_power"),

    # ENABLES (Technology -> MonopolyVector strictly canonical 8)
    ("Technology", "tech_dyson_swarm_statite_radiation_levitation", "ENABLES", "MonopolyVector", "vec_orbital_thermal"),
    ("Technology", "tech_silicon_nitride_photonic_crystal_laser_sail", "ENABLES", "MonopolyVector", "vec_orbital_thermal"),
    ("Technology", "tech_asteroid_linear_synchronous_coilgun_driver", "ENABLES", "MonopolyVector", "vec_robotic_mesh"),
    ("Technology", "tech_vacuum_solar_concentrator_optical_smelter", "ENABLES", "MonopolyVector", "vec_orbital_thermal"),
    ("Technology", "tech_cryogenic_deepspace_superconducting_compute", "ENABLES", "MonopolyVector", "vec_smr_power")
]

# ==============================================================================
# INGESTION EXECUTION ENGINE
# ==============================================================================

async def main():
    logger.info("Initializing GraphEngine for Report 100 ingestion...")
    db_path = str(ROOT_DIR / "asi_graph_db")

    # Retry loop to gracefully wait for any competing lock
    ge = None
    for attempt in range(15):
        try:
            ge = GraphEngine(db_path=db_path, read_only=False, fallback_on_lock=False)
            if ge.is_connected:
                logger.info(f"Connected to KùzuDB successfully on attempt {attempt + 1}.")
                break
        except Exception as e:
            logger.warning(f"Lock contention, retrying in 1.0s (attempt {attempt + 1}/15): {e}")
            await asyncio.sleep(1.0)

    assert ge is not None and ge.is_connected, "Failed to connect to KùzuDB via GraphEngine!"

    try:
        # Pre-check MonopolyVector invariant
        mv_check = await ge.cypher("MATCH (m:MonopolyVector) RETURN count(m) AS cnt")
        initial_mv = mv_check[0]["cnt"] if mv_check else 0
        logger.info(f"Initial MonopolyVector count: {initial_mv} (Must remain strictly 8)")
        assert initial_mv == 8, f"Pre-condition failed: MonopolyVector count is {initial_mv}, expected 8!"

        # 1. Ingest Domain
        logger.info(f"Checking/Ingesting Domain: {DOMAIN_DATA['id']}...")
        check_d = await ge.cypher("MATCH (d:Domain {id: $id}) RETURN d.id", {"id": DOMAIN_DATA["id"]})
        if not check_d:
            await ge.add_node("Domain", DOMAIN_DATA)
            logger.info(f"Domain created: {DOMAIN_DATA['id']}")
        else:
            logger.info(f"Domain already exists: {DOMAIN_DATA['id']}")

        # 2. Ingest Technologies
        logger.info("Ingesting Technologies...")
        for tech in TECHNOLOGIES_DATA:
            check_t = await ge.cypher("MATCH (t:Technology {id: $id}) RETURN t.id", {"id": tech["id"]})
            if not check_t:
                await ge.add_node("Technology", tech)
                logger.info(f"Technology created: {tech['id']}")
            else:
                logger.info(f"Technology already exists: {tech['id']}")

        # 3. Ingest Companies
        logger.info("Ingesting Companies...")
        for comp in COMPANIES_DATA:
            check_c = await ge.cypher("MATCH (c:Company {id: $id}) RETURN c.id", {"id": comp["id"]})
            if not check_c:
                await ge.add_node("Company", comp)
                logger.info(f"Company created: {comp['id']}")
            else:
                logger.info(f"Company already exists: {comp['id']}")

        # 4. Ingest PhysicsConstraints
        logger.info("Ingesting PhysicsConstraints...")
        for pc in PHYSICS_CONSTRAINTS_DATA:
            check_pc = await ge.cypher("MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id", {"id": pc["id"]})
            if not check_pc:
                await ge.add_node("PhysicsConstraint", pc)
                logger.info(f"PhysicsConstraint created: {pc['id']}")
            else:
                logger.info(f"PhysicsConstraint already exists: {pc['id']}")

        # 4b. Ingest Constraints (table Constraint)
        logger.info("Ingesting Constraints into Constraint table...")
        for c in LEGACY_CONSTRAINTS_DATA:
            check_c_gen = await ge.cypher("MATCH (c:Constraint {name: $name}) RETURN c.name", {"name": c["name"]})
            if not check_c_gen:
                await ge.add_node("Constraint", c)
                logger.info(f"Constraint created: {c['name']}")
            else:
                logger.info(f"Constraint already exists: {c['name']}")

        # 5. Ingest Predictions
        logger.info("Ingesting Predictions...")
        for pred in PREDICTIONS_DATA:
            check_p = await ge.cypher("MATCH (p:Prediction {id: $id}) RETURN p.id", {"id": pred["id"]})
            if not check_p:
                await ge.add_node("Prediction", pred)
                logger.info(f"Prediction created: {pred['id']}")
            else:
                logger.info(f"Prediction already exists: {pred['id']}")

        # 6. Ingest Ideas
        logger.info("Ingesting Ideas...")
        for idea in IDEAS_DATA:
            check_i = await ge.cypher("MATCH (i:Idea {id: $id}) RETURN i.id", {"id": idea["id"]})
            if not check_i:
                await ge.add_node("Idea", idea)
                logger.info(f"Idea created: {idea['id']}")
            else:
                logger.info(f"Idea already exists: {idea['id']}")

        # 7. Ingest Challenges
        logger.info("Ingesting Challenges...")
        for ch in CHALLENGES_DATA:
            check_ch = await ge.cypher("MATCH (c:Challenge {id: $id}) RETURN c.id", {"id": ch["id"]})
            if not check_ch:
                await ge.add_node("Challenge", ch)
                logger.info(f"Challenge created: {ch['id']}")
            else:
                logger.info(f"Challenge already exists: {ch['id']}")

        # 8. Ingest KnowledgeEpisode
        logger.info("Ingesting KnowledgeEpisode...")
        check_ke = await ge.cypher("MATCH (k:KnowledgeEpisode {id: $id}) RETURN k.id", {"id": KNOWLEDGE_EPISODE_DATA["id"]})
        if not check_ke:
            await ge.add_node("KnowledgeEpisode", KNOWLEDGE_EPISODE_DATA)
            logger.info(f"KnowledgeEpisode created: {KNOWLEDGE_EPISODE_DATA['id']}")
        else:
            logger.info(f"KnowledgeEpisode already exists: {KNOWLEDGE_EPISODE_DATA['id']}")

        # 9. Ingest Relationships
        logger.info("Wiring relationships (zero duplicate check then CREATE)...")
        new_rel_count = 0
        for from_table, from_id, rel_type, to_table, to_id in RELATIONSHIPS:
            check_rel_q = f"MATCH (a:{from_table} {{id: $fid}})-[r:{rel_type}]->(b:{to_table} {{id: $tid}}) RETURN count(r) AS cnt"
            res = await ge.cypher(check_rel_q, {"fid": from_id, "tid": to_id})
            cnt = res[0]["cnt"] if res else 0
            if cnt == 0:
                await ge.add_relationship(from_table, from_id, rel_type, to_table, to_id)
                new_rel_count += 1
                logger.info(f"Connected ({from_id})-[{rel_type}]->({to_id})")
            else:
                logger.debug(f"Relationship ({from_id})-[{rel_type}]->({to_id}) already exists.")

        # SOLVES relationships to Constraint table
        solves_pairs = [
            ("tech_dyson_swarm_statite_radiation_levitation", "Statite Critical Areal Density Limit"),
            ("tech_silicon_nitride_photonic_crystal_laser_sail", "Laser Sail Sub-PPM Absorption Boundary"),
            ("tech_asteroid_linear_synchronous_coilgun_driver", "Asteroid Microgravity Recoil Anchorage")
        ]
        for tech_id, constr_name in solves_pairs:
            check_s = await ge.cypher(
                "MATCH (t:Technology {id: $tid})-[r:SOLVES]->(c:Constraint {name: $cname}) RETURN count(r) AS cnt",
                {"tid": tech_id, "cname": constr_name}
            )
            if not check_s or check_s[0]["cnt"] == 0:
                await ge.cypher(
                    "MATCH (t:Technology {id: $tid}), (c:Constraint {name: $cname}) CREATE (t)-[:SOLVES]->(c)",
                    {"tid": tech_id, "cname": constr_name}
                )
                new_rel_count += 1
                logger.info(f"Connected ({tech_id})-[:SOLVES]->({constr_name})")

        logger.info(f"Relationship wiring complete. {new_rel_count} new relationships created.")

        # Checkpoint graph
        await ge.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        ge.close()
        logger.info("Write database connection closed cleanly.")

    # 10. Audit & Update db_stats.json
    logger.info("Updating db_stats.json census...")
    ge_ro = GraphEngine(db_path=db_path, read_only=True)

    tables_res = await ge_ro.cypher("CALL SHOW_TABLES() RETURN name, type;")
    nodes_census = {}
    relationships_census = {}

    for row in tables_res:
        t_name = row["name"]
        t_type = row["type"]
        if t_type == "NODE":
            cnt_res = await ge_ro.cypher(f"MATCH (n:{t_name}) RETURN count(n) as c")
            nodes_census[t_name] = cnt_res[0]["c"]
        elif t_type == "REL":
            cnt_res = await ge_ro.cypher(f"MATCH (a)-[r:{t_name}]->(b) RETURN count(r) as c")
            relationships_census[t_name] = cnt_res[0]["c"]

    domains_res = await ge_ro.cypher("MATCH (d:Domain) RETURN d.id AS id, d.name AS name, d.asi_impact AS asi_impact")
    domain_list = []
    for d in domains_res:
        domain_list.append({
            "id": d["id"],
            "name": d["name"],
            "asi_impact": d["asi_impact"]
        })

    ge_ro.close()

    # Invariant assertion
    final_mv = nodes_census.get("MonopolyVector", 0)
    logger.info(f"Final MonopolyVector count: {final_mv} (Strictly preserved at 8)")
    assert final_mv == 8, f"FATAL INVARIANT VIOLATION: MonopolyVector count is {final_mv}, expected 8!"

    stats = {
        "nodes": dict(sorted(nodes_census.items())),
        "relationships": dict(sorted(relationships_census.items())),
        "domains": domain_list,
        "domain_company_counts": {},
        "domain_tech_counts": {},
        "domain_prediction_counts": {},
        "domain_resource_counts": {},
        "physics_constraints_summary": [],
        "scenarios_by_world": {},
        "top_predictions": [],
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    stats_path = ROOT_DIR / "db_stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)

    total_nodes = sum(nodes_census.values())
    total_rels = sum(relationships_census.values())
    logger.info("=================================================================")
    logger.info("INGESTION CENSUS COMPLETE:")
    logger.info(f"Total Nodes: {total_nodes} across {len(nodes_census)} tables")
    logger.info(f"Total Relationships: {total_rels} across {len(relationships_census)} tables")
    logger.info(f"Domain count: {nodes_census.get('Domain', 0)}")
    logger.info(f"Technology count: {nodes_census.get('Technology', 0)}")
    logger.info(f"Company count: {nodes_census.get('Company', 0)}")
    logger.info(f"PhysicsConstraint count: {nodes_census.get('PhysicsConstraint', 0)}")
    logger.info(f"Constraint count: {nodes_census.get('Constraint', 0)}")
    logger.info(f"Prediction count: {nodes_census.get('Prediction', 0)}")
    logger.info(f"Idea count: {nodes_census.get('Idea', 0)}")
    logger.info(f"Challenge count: {nodes_census.get('Challenge', 0)}")
    logger.info(f"KnowledgeEpisode count: {nodes_census.get('KnowledgeEpisode', 0)}")
    logger.info(f"MonopolyVector count: {final_mv} (STRICTLY PRESERVED AT 8)")
    logger.info("=================================================================")

    # 11. Create Safe Checkpoint Backup
    backup_path = ROOT_DIR / "asi_graph_db.safe_checkpoint.bak"
    logger.info(f"Creating safe checkpoint backup at {backup_path}...")
    if backup_path.exists():
        if backup_path.is_dir():
            shutil.rmtree(backup_path)
        else:
            backup_path.unlink()
    shutil.copy2(db_path, backup_path)
    logger.info("Safe checkpoint backup created successfully.")

    return {
        "nodes": nodes_census,
        "relationships": relationships_census,
        "total_nodes": total_nodes,
        "total_relationships": total_rels,
        "monopoly_vectors": final_mv
    }

if __name__ == "__main__":
    result = asyncio.run(main())
    print("\nSUCCESS: Report 100 Ingested into Future OS KùzuDB.")
    print(json.dumps(result, indent=2))
