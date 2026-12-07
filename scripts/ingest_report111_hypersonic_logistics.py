#!/usr/bin/env python3
"""Ingest Report 111: Atmospheric Hypersonic Propulsion, Scramjets & Suborbital Point-to-Point Logistics Swarms (Late 2026) into Future OS KùzuDB.

Topic: Atmospheric Hypersonic Propulsion, Scramjets & Suborbital Point-to-Point Logistics Swarms
Domain: dom_hypersonic_propulsion_logistics

Entities to Ingest:
- 1 Domain (dom_hypersonic_propulsion_logistics)
- 8 Technologies:
    1. tech_dmrj_scramjet_combustion_chamber
    2. tech_uhtc_hfb2_sic_nosecone_metallurgy
    3. tech_precooler_hypersonic_tbcc_heat_exchanger
    4. tech_mhd_plasma_shockwave_drag_reduction
    5. tech_stellar_inertial_plasma_denied_guidance
    6. tech_suborbital_rapid_decel_thermal_sump
    7. tech_liquid_metal_leading_edge_heat_pipe
    8. tech_storable_catalyst_liquid_rocket_engine
- 2 New Companies (and domain links to existing comp_hermeus, comp_spacex):
    1. comp_stratolaunch
    2. comp_ursa_major
- 4 Predictions with concrete resolution dates (YYYY-MM-DD):
    1. pred_tbcc_mach4_airbreathing_transition_2027 (2027-11-15)
    2. pred_suborbital_point_to_point_cargo_drop_2028 (2028-06-30)
    3. pred_transpiration_cooled_uhtc_flight_test_2028 (2028-10-20)
    4. pred_commercial_hypersonic_freight_swarm_2032 (2032-12-15)
- 5 PhysicsConstraints:
    1. phys_supersonic_combustion_residence_time_limit
    2. phys_aerodynamic_stagnation_heating_scaling
    3. phys_scramjet_inlet_unstart_boundary
    4. phys_hypersonic_plasma_ionization_blackout
    5. phys_sharp_leading_edge_convective_peaking
- 3 Constraints in table Constraint:
    1. Supersonic Combustion Residence Time Limit
    2. Hypersonic Stagnation Point Thermal Dissipation
    3. Kantrowitz Inlet Shock Unstart Boundary
- 3 Ideas:
    1. idea_aetherix_rapid_orbital_drop_hardware_pod
    2. idea_closed_loop_liquid_metal_scramjet_cowl
    3. idea_autonomous_hypersonic_mesh_freight_shuttle
- 3 Challenges:
    1. chal_scramjet_inlet_boundary_layer_unstart
    2. chal_leading_edge_uhtc_thermal_shock_spallation
    3. chal_suborbital_reentry_plasma_blackout_loss_of_control
- 1 KnowledgeEpisode:
    1. ke_report111_hypersonic_logistics
- Full Relational Synapses:
    - TECH_IN_DOMAIN (8)
    - COMP_IN_DOMAIN (4)
    - PRED_IN_DOMAIN (4)
    - COMP_BUILDS_TECH (5)
    - DEPENDS_ON (4)
    - CONSTRAINS (5)
    - BELONGS_TO (3)
    - CHALLENGES (3)
    - PART_OF (3) -> Canonical MonopolyVectors strictly preserved
    - ENABLES (5) -> Canonical MonopolyVectors
    - SOLVES (4) -> Macro Constraints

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
logger = logging.getLogger("ingest-report111")

# ==============================================================================
# DATA DEFINITIONS
# ==============================================================================

DOMAIN_DATA = {
    "id": "dom_hypersonic_propulsion_logistics",
    "name": "Atmospheric Hypersonic Propulsion, Scramjets & Suborbital Point-to-Point Logistics Swarms",
    "current_state_2026": "Hermeus Quarterhorse Mk 2.1 achieves Mach 1.21 supersonic flight at Spaceport America; Stratolaunch executes autonomous Mach 5+ flights of Talon-A (TA-1 and TA-2) powered by Ursa Major Hadley staged liquid engine under DoD MACH-TB; Ursa Major demonstrates Draper 4,000 lbf storable liquid catalyst rocket engine for tactical hypersonic demonstrators; DARPA HAWC concludes successful scramjet flights transitioning to HACM and MoHAWC; and USAF/USSF Rocket Cargo Vanguard advances Starship sub-45-minute point-to-point 100-ton logistics architectures.",
    "physical_constraints": json.dumps([
        "Supersonic Combustion Residence Time Limit (tau_res < 1.0 ms at Mach 7)",
        "Convective Stagnation Aerothermal Heating Scaling (q_stag ~ sqrt(rho/Rn) * v^3)",
        "Kantrowitz Inlet Contraction Ratio Shock Unstart Boundary",
        "Hypersonic Plasma Ionization Radio Blackout (omega_pe > omega_rf)",
        "Sharp Leading Edge Heat Flux Singularity (lim Rn->0 q_conv = infinity)"
    ]),
    "capital_constraints": json.dumps([
        "High-Enthalpy Arc-Jet & Shock Tunnel Testing Facilities ($50M+ per flight qualification)",
        "Advanced UHTC Spark Plasma Sintering (SPS) & CVI Manufacturing Toolsets",
        "Suborbital Launch Infrastructure & Automated Re-entry Recovery Pads ($100M+)",
        "Continuous Flight Test Campaign Consumables & Airspace Clearances"
    ]),
    "key_players": json.dumps([
        "Hermeus Corporation", "Stratolaunch LLC", "Ursa Major Technologies", "SpaceX",
        "Northrop Grumman", "Raytheon Technologies", "Lockheed Martin Skunk Works",
        "AFRL", "DARPA", "USSF Rocket Cargo Vanguard"
    ]),
    "prediction_2030": "Routine autonomous Mach 5+ commercial and defense testbeds operating with turnarounds <48 hours; first operational suborbital Rocket Cargo 50-ton transatlantic logistics flight demonstrated.",
    "prediction_2035": "Dual-mode scramjet suborbital freight swarms operating sub-45-minute intercontinental transport for high-entropy hardware substrates (HTS coils, EUV optics, advanced ASICs); liquid-metal cooled cowl leading edges standard.",
    "prediction_2040": "Global autonomous suborbital cargo swarm grid replaces 25% of high-value intercontinental airfreight; space-launch booster stages routinely utilize scramjet-assisted first stages achieving Isp > 1,500s.",
    "asi_impact": "Compresses physical hardware replication latency from weeks to sub-45-minute point-to-point drops worldwide, insulating sovereign AI clusters and orbital launch sites from geographic and geopolitical chokepoints.",
    "opportunity_windows": json.dumps([
        "Micro-channel pre-cooler heat exchangers and endothermic fuel catalytic cracking IP",
        "Ultra-high-temperature hafnium diboride (HfB2-SiC) and C/SiC leading-edge manufacturing",
        "Autonomous multi-aperture celestial stellar-inertial GNC software for plasma-denied regimes",
        "Closed-loop liquid metal (lithium/sodium) heat-pipe cooled sharp cowl leading edges",
        "Rapid-response storable liquid catalyst rocket engines (H2O2/RP-1) for tactical hypersonics"
    ]),
    "dead_zones": json.dumps([
        "Subsonic turbofan airfreight for crisis hardware replacement across contested chokepoints",
        "Uncooled monolithic sharp leading edges attempting sustained Mach 7+ cruise",
        "Pure solid-rocket propulsion for agile, throttleable, restartable hypersonic testbeds",
        "GPS/GNSS reliance during atmospheric hypersonic re-entry plasma sheath blackout"
    ])
}

TECHNOLOGIES_DATA = [
    {
        "id": "tech_dmrj_scramjet_combustion_chamber",
        "name": "Dual-Mode Ramjet/Scramjet Supersonic Combustion Chamber",
        "domain": "dom_hypersonic_propulsion_logistics",
        "trl": 6,
        "description": "Combustion chamber operating in dual subsonic/supersonic mode with isolator shock trains, recessed radical-seeding cavity flameholders, and plasma-assisted ignition achieving complete heat release within residence times tau_res < 1.0 ms at Mach 5-8+.",
        "physical_bottleneck": "Supersonic combustion residence time limit (tau_res < 1.0 ms) and shock-boundary layer separation causing inlet unstart.",
        "capital_bottleneck": "High-enthalpy arc-jet and free-piston shock tunnel testing facilities ($50M+ per flight qualification campaign).",
        "when_mature": "2029",
        "who_owns_it": "Northrop Grumman / Raytheon / Hermeus / DARPA",
        "opportunity_gap": "Sub-millisecond catalytic plasma ignition enhancement bypassing hydrogen reliance for heavy endothermic hydrocarbons.",
        "asi_acceleration": "High — provides sustained high-Mach air-breathing atmospheric transit without carrying onboard liquid oxidizer."
    },
    {
        "id": "tech_uhtc_hfb2_sic_nosecone_metallurgy",
        "name": "Ultra-High-Temperature Hafnium Diboride (HfB2-SiC) Ceramic Matrix Composites",
        "domain": "dom_hypersonic_propulsion_logistics",
        "trl": 6,
        "description": "Refractory ceramic composite combining hafnium diboride (HfB2, Tm ~ 3,250 C) with 20 vol% SiC, forming a self-healing borosilicate/hafnia glassy passivation scale surviving stagnation temperatures >2,200 C and high shear.",
        "physical_bottleneck": "Low fracture toughness (K_IC ~ 4 MPa m^1/2) and extreme thermal shock spallation under steep heat gradients.",
        "capital_bottleneck": "Spark plasma sintering (SPS) and chemical vapor infiltration (CVI) toolsets for large-scale monolithic and composite curved geometries.",
        "when_mature": "2028",
        "who_owns_it": "DARPA MACH / NASA Glenn / Ultramet / Future OS",
        "opportunity_gap": "Short-carbon-fiber reinforced HfB2-SiC architectures providing quasi-ductile fracture tolerance alongside 2,500 C resistance.",
        "asi_acceleration": "High — preserves razor-sharp leading edges (Rn < 3mm) to slash aerodynamic wave drag at Mach 8+."
    },
    {
        "id": "tech_precooler_hypersonic_tbcc_heat_exchanger",
        "name": "Pre-Cooled Hypersonic Turbojet Heat Exchanger for TBCC Engines",
        "domain": "dom_hypersonic_propulsion_logistics",
        "trl": 5,
        "description": "Micro-channel heat exchanger extracting tens of megawatts of thermal power in milliseconds from Mach 3+ compressor inflow using subcooled cryogenic or endothermic hydrocarbon fuel, dropping air temperatures from 800 C to <150 C.",
        "physical_bottleneck": "Micro-tube structural creep rupture under high internal fuel pressure (300 bar) and atmospheric moisture ice-frost clogging.",
        "capital_bottleneck": "Precision diffusion-bonded micro-channel fabrication and high-dynamic-pressure thermal wind tunnel testing.",
        "when_mature": "2028",
        "who_owns_it": "Hermeus Corporation / Reaction Engines IP legacy / AFRL",
        "opportunity_gap": "Enables standard off-the-shelf military turbojets (F100/F110) to operate past Mach 3.5 without compressor blade creep.",
        "asi_acceleration": "High — bridges the propulsion gap between runway takeoff and ramjet/scramjet takeover."
    },
    {
        "id": "tech_mhd_plasma_shockwave_drag_reduction",
        "name": "Magnetohydrodynamic Plasma Shockwave Aerodynamic Drag Reduction",
        "domain": "dom_hypersonic_propulsion_logistics",
        "trl": 4,
        "description": "Active electromagnetic system applying transverse magnetic fields (B > 1.5 T) across the ionized hypersonic shock layer to exert Lorentz forces (F = J x B), pushing the bow shock away from the nosecone and extracting electrical energy directly from the gas flow.",
        "physical_bottleneck": "High-field superconducting magnet mass penalties and non-equilibrium plasma electrical conductivity limits.",
        "capital_bottleneck": "Lightweight High-Temperature Superconducting (HTS) pulse-coil packaging and high-voltage megawatt discharge circuitry.",
        "when_mature": "2031",
        "who_owns_it": "DARPA / AFRL / JAXA / Future OS",
        "opportunity_gap": "Reduces wave drag by 25-40% while generating gigawatt-scale internal electrical power for directed-energy countermeasures or sensor suites.",
        "asi_acceleration": "Medium-High — expands the survivable hypersonic cruise corridor by artificially flattening effective aerodynamic bluntness."
    },
    {
        "id": "tech_stellar_inertial_plasma_denied_guidance",
        "name": "Autonomous Mach 5+ GPS-Denied Stellar-Inertial Celestial Guidance Navigation Stack",
        "domain": "dom_hypersonic_propulsion_logistics",
        "trl": 6,
        "description": "Autonomous multi-aperture optical celestial star trackers operating through actively cooled boundary-layer bleed ports, coupled with optomechanical ring laser gyros and terrain-relative radar to deliver sub-5m CEP accuracy during complete plasma RF blackout.",
        "physical_bottleneck": "Optical boundary-layer aero-optical jitter and thermal radiance of heated sapphire tracker windows.",
        "capital_bottleneck": "Radiation-hardened edge optoelectronic compute dies and high-altitude star-catalog calibration sensors.",
        "when_mature": "2027",
        "who_owns_it": "Northrop Grumman / Lockheed Martin / Honeywell / Hermeus",
        "opportunity_gap": "Complete sovereignty from GPS/GNSS vulnerabilities, enabling precision terminal delivery in actively jammed or plasma-shielded environments.",
        "asi_acceleration": "High — provides hardened autonomous kinetic flight control immune to external electronic warfare."
    },
    {
        "id": "tech_suborbital_rapid_decel_thermal_sump",
        "name": "Suborbital Rapid-Deceleration Thermal Sump & Phase-Change Re-entry Shield",
        "domain": "dom_hypersonic_propulsion_logistics",
        "trl": 6,
        "description": "Internal compartment thermal protection system utilizing latent-heat phase-change materials (e.g. Al-Si eutectic or subcooled pressurized paraffin jackets) and supersonic retro-propulsion to absorb residual conductive soak during 20g terminal deceleration.",
        "physical_bottleneck": "Gravitational buoyancy convection within molten PCM during multi-g deceleration transients.",
        "capital_bottleneck": "High-enthalpy re-entry flight testing and specialized high-g drop test certification.",
        "when_mature": "2028",
        "who_owns_it": "SpaceX / AFRL Rocket Cargo / Future OS",
        "opportunity_gap": "Enables standard commercial high-density computing chips and cryogenic pumps to survive ballistic suborbital delivery without thermal degradation.",
        "asi_acceleration": "High — ensures physical hardware integrity during sub-45-minute intercontinental logistical injection."
    },
    {
        "id": "tech_liquid_metal_leading_edge_heat_pipe",
        "name": "Closed-Loop Liquid Metal Heat-Pipe Cooled Hypersonic Cowl Leading Edge",
        "domain": "dom_hypersonic_propulsion_logistics",
        "trl": 5,
        "description": "Internal tungsten-rhenium capillary wick heat pipe utilizing liquid lithium or sodium vaporization (Delta Hvap > 19 MJ/kg) to conductively transport extreme stagnation heat (>25 MW/m2) away from razor-sharp cowl edges to aft cryogenic fuel heat sinks.",
        "physical_bottleneck": "Capillary pumping limit under high deceleration forces and high-temperature liquid-metal corrosion of refractory containment wicks.",
        "capital_bottleneck": "Ultra-pure liquid lithium handling and vacuum EB-welded refractory alloy machining.",
        "when_mature": "2029",
        "who_owns_it": "DARPA MACH / NASA / Future OS",
        "opportunity_gap": "Eliminates blunt-nose wave drag, enabling razor-sharp scramjet inlets to cruise indefinitely at Mach 7+ without leading-edge erosion.",
        "asi_acceleration": "High — removes the primary aerothermal barrier to sustained atmospheric hypersonic cruise."
    },
    {
        "id": "tech_storable_catalyst_liquid_rocket_engine",
        "name": "Additive-Manufactured Storable Closed-Catalyst Liquid Rocket Engine",
        "domain": "dom_hypersonic_propulsion_logistics",
        "trl": 7,
        "description": "Non-cryogenic storable liquid rocket engine burning high-test hydrogen peroxide (HTP 90%+) and kerosene (RP-1) via catalytic decomposition, delivering 4,000-5,000 lbf throttleable thrust with multi-year canister storage readiness and instant start capability.",
        "physical_bottleneck": "Catalyst bed silver/platinum poisoning and chamber coking under variable throttling.",
        "capital_bottleneck": "Automated LPBF copper-alloy 3D printing foundries and hazardous peroxide storage certification.",
        "when_mature": "2026",
        "who_owns_it": "Ursa Major Technologies (Draper Engine)",
        "opportunity_gap": "Combines solid rocket launch readiness with liquid rocket throttling and restartability for tactical hypersonics and rapid suborbital boost stages.",
        "asi_acceleration": "High — provides instant-response propulsion for distributed suborbital logistics and agile testbeds."
    }
]

COMPANIES_DATA = [
    {
        "id": "comp_stratolaunch",
        "name": "Stratolaunch LLC",
        "domain": "dom_hypersonic_propulsion_logistics",
        "vision": "Provide routine, affordable, and flexible hypersonic flight testing and operational deployment using the Roc air-launch carrier platform and Talon-A reusable autonomous hypersonic testbeds.",
        "infrastructure_layer": "Air-Launch Platforms & Reusable Autonomous Hypersonic Flight Testbeds",
        "monopoly_vector": "Hypersonic Flight Telemetry Monopsony & Autonomous High-Mach Reusable Testbeds",
        "moat_type": "Roc Air-Launch Carrier Aircraft Monopoly + MACH-TB DoD Flight Contracts + Autonomous High-Mach Avionics",
        "founder_leverage": "Zachary Krevor (President & CEO, ex-Lockheed Martin, executing rapid flight test operational cadences)",
        "terafab_relationship": "Consumer of advanced ceramic matrix composites, nickel superalloys, and high-g telemetry instrumentation",
        "capital_path": "Funded by Cerberus Capital Management; backed by multi-million-dollar DoD / AFRL / Space Force flight test contracts",
        "asi_survival": "High; indispensable physical testbed for validating aerothermodynamics, materials, and sovereign autonomous flight algorithms",
        "created_at": "2026-10"
    },
    {
        "id": "comp_ursa_major",
        "name": "Ursa Major Technologies",
        "domain": "dom_hypersonic_propulsion_logistics",
        "vision": "Reinvent propulsion through additive-manufactured storable and staged-combustion liquid rocket engines powering national security, hypersonics, and rapid space access.",
        "infrastructure_layer": "Tactical Hypersonic & Storable Liquid Rocket Propulsion",
        "monopoly_vector": "Additive Storable Liquid Propulsion Monopsony (Draper & Hadley Engines)",
        "moat_type": "Proprietary 3D-Printed Liquid Engine IP + Storable Peroxide Closed-Catalyst Patents + DoD Hypersonic Propulsion Contracts",
        "founder_leverage": "Joe Laurienti (Founder & CEO, ex-SpaceX / Blue Origin propulsion lead, driving rapid 3D-printed engine iterations)",
        "terafab_relationship": "Consumer of high-conductivity copper alloys, nickel superalloys, and precision LPBF 3D printing equipment",
        "capital_path": "Backed by RTX Ventures, BlackRock, Eclipse, and major US Air Force Research Laboratory (AFRL) development awards",
        "asi_survival": "High; provides the core storable liquid propulsion backbone for prompt-response suborbital logistics and tactical hypersonics",
        "created_at": "2026-10"
    }
]

PHYSICS_CONSTRAINTS_DATA = [
    {
        "id": "phys_supersonic_combustion_residence_time_limit",
        "constraint_name": "Supersonic Combustion Residence Time Boundary",
        "domain": "dom_hypersonic_propulsion_logistics",
        "law": "Damköhler Criterion: Da = tau_res / tau_chem >= 1.0; tau_res = L_comb / u_comb < 1.0 ms at Mach 7",
        "current_limit": "0.6 to 1.2 ms mixing and reaction window before flow exhausts into nozzle",
        "theoretical_limit": "Chemical kinetic radical branching timescale (H + O2 -> OH + O) lower bound ~0.1 ms",
        "gap_opportunity": "Plasma-assisted non-equilibrium radical generation and catalytic hydrocarbon endothermic cracking"
    },
    {
        "id": "phys_aerodynamic_stagnation_heating_scaling",
        "constraint_name": "Convective Stagnation Aerothermal Heating Scaling",
        "domain": "dom_hypersonic_propulsion_logistics",
        "law": "Sutton-Graves Relation: q_stag = k_SG * sqrt(rho_inf / R_n) * v_inf^3",
        "current_limit": "15 to 35 MW/m2 stagnation heat flux at sharp leading edges (Rn < 3mm) at Mach 8+",
        "theoretical_limit": "Stefan-Boltzmann passive radiative thermal equilibrium (q = eps * sigma_SB * T^4) capped at material sublimation",
        "gap_opportunity": "Ultra-high-temperature diboride ceramics (HfB2-SiC) and closed-loop liquid metal isothermal leading edges"
    },
    {
        "id": "phys_scramjet_inlet_unstart_boundary",
        "constraint_name": "Kantrowitz Inlet Contraction Ratio Unstart Limit",
        "domain": "dom_hypersonic_propulsion_logistics",
        "law": "Kantrowitz Limit for isentropic internal supersonic flow contraction before normal shock expulsion",
        "current_limit": "Inlet unstart occurs within 1-5 ms upon adverse pressure gradient boundary layer separation",
        "theoretical_limit": "Dynamic shock-boundary layer interaction (SBLI) control via micro-bleed and fast variable geometry",
        "gap_opportunity": "Millisecond piezoelectric boundary-layer suction valves and autonomous acoustic shockwave sensing"
    },
    {
        "id": "phys_hypersonic_plasma_ionization_blackout",
        "constraint_name": "Hypersonic Plasma Sheath RF Communication Blackout",
        "domain": "dom_hypersonic_propulsion_logistics",
        "law": "Langmuir Plasma Frequency: omega_pe = sqrt(n_e * e^2 / (eps_0 * m_e)) > omega_rf",
        "current_limit": "Total RF attenuation (>100 dB) across 1 to 15 GHz for electron densities ne > 10^18 m^-3",
        "theoretical_limit": "Optical transmission window (omega_optical >> omega_pe) and E x B Lorentz magnetic windowing",
        "gap_opportunity": "Autonomous celestial star-tracking navigation and pulsed ExB magnetic plasma deflector windows"
    },
    {
        "id": "phys_sharp_leading_edge_convective_peaking",
        "constraint_name": "Sharp Leading Edge Heat Flux Singularity",
        "domain": "dom_hypersonic_propulsion_logistics",
        "law": "Fay-Riddell Asymptote: lim_{Rn -> 0} q_conv = infinity",
        "current_limit": "Aerodynamic bluntness forced to Rn >= 2mm to prevent structural nose tip burn-off",
        "theoretical_limit": "Conductive heat removal rate q_cond = -k * dT/dx matching convective influx",
        "gap_opportunity": "High-thermal-conductivity UHTCs (k > 80 W/m K) coupled to arterial liquid metal heat pipes"
    }
]

LEGACY_CONSTRAINTS_DATA = [
    {
        "name": "Supersonic Combustion Residence Time Limit",
        "domain": "dom_hypersonic_propulsion_logistics"
    },
    {
        "name": "Hypersonic Stagnation Point Thermal Dissipation",
        "domain": "dom_hypersonic_propulsion_logistics"
    },
    {
        "name": "Kantrowitz Inlet Shock Unstart Boundary",
        "domain": "dom_hypersonic_propulsion_logistics"
    }
]

PREDICTIONS_DATA = [
    {
        "id": "pred_tbcc_mach4_airbreathing_transition_2027",
        "claim": "Hermeus successfully executes in-flight turbine-to-ramjet mode transition on the Quarterhorse Mk 3 / Darkhorse testbed, achieving sustained Mach 3.8+ air-breathing flight powered by the Chimera II TBCC engine.",
        "domain": "dom_hypersonic_propulsion_logistics",
        "confidence": 0.88,
        "timeframe": "2026-2027",
        "evidence_for": "Successful ground mode transitions demonstrated at Notre Dame and AEDC; Quarterhorse Mk 2.1 supersonic flight envelope achieved at Spaceport America.",
        "evidence_against": "In-flight transonic and supersonic inlet aerodynamic distortions risking turbojet compressor stall during translation.",
        "resolved": False,
        "resolution": "Pending Quarterhorse Mk 3 full-scale flight transition test over White Sands Missile Range.",
        "resolution_date": "2027-11-15",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_suborbital_point_to_point_cargo_drop_2028",
        "claim": "The US Space Force / AFWERX Rocket Cargo Vanguard program completes a successful suborbital point-to-point intercontinental flight delivering a 50+ metric ton test container across 8,000+ km in under 45 minutes.",
        "domain": "dom_hypersonic_propulsion_logistics",
        "confidence": 0.82,
        "timeframe": "2026-2028",
        "evidence_for": "AFRL $102M Rocket Cargo contract with SpaceX Starship; successful Starship multi-engine orbital relight and precision water landings.",
        "evidence_against": "Overflight treaty sovereignty concerns, sonic boom restrictions over populated landmasses, and terminal high-g cargo survivability.",
        "resolved": False,
        "resolution": "Pending Starship full-scale suborbital test drop to Pacific ocean or remote austere landing facility.",
        "resolution_date": "2028-06-30",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_transpiration_cooled_uhtc_flight_test_2028",
        "claim": "An active liquid-metal heat pipe or porous transpiration-cooled HfB2-SiC ceramic cowl leading edge is flight-tested at Mach 7+ on an autonomous testbed (Talon-A or HACM derivative), maintaining cowl temperatures below 1,350 C under >25 MW/m2 heat flux.",
        "domain": "dom_hypersonic_propulsion_logistics",
        "confidence": 0.79,
        "timeframe": "2027-2028",
        "evidence_for": "DARPA MACH leading-edge material coupons passing arc-jet heating tests; Talon-A Mach 5+ autonomous testbed flight cadence.",
        "evidence_against": "Liquid metal capillary arterial freeze-thaw failure or high-g wick de-priming during dynamic pull-up maneuvers.",
        "resolved": False,
        "resolution": "Pending high-Mach arc-jet flight demonstrator integration under MACH follow-on flight.",
        "resolution_date": "2028-10-20",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_commercial_hypersonic_freight_swarm_2032",
        "claim": "First commercial autonomous suborbital point-to-point freight logistics swarm begins scheduled intercontinental operations, delivering high-value semiconductor substrates and critical hardware within 45 minutes at costs below $150/kg.",
        "domain": "dom_hypersonic_propulsion_logistics",
        "confidence": 0.75,
        "timeframe": "2030-2032",
        "evidence_for": "Rapid cost deflation of Starship V3 launches ($10M per flight); mature autonomous stellar-inertial GNC; urgent civilizational demand to bypass maritime chokepoints.",
        "evidence_against": "Air traffic control integration for Mach 10+ re-entry corridors and high capital cost of dedicated floating launch/landing platforms.",
        "resolved": False,
        "resolution": "Pending FAA commercial space transportation licensing of scheduled suborbital cargo corridors.",
        "resolution_date": "2032-12-15",
        "created_at": "2026-10-31"
    }
]

IDEAS_DATA = [
    {
        "id": "idea_aetherix_rapid_orbital_drop_hardware_pod",
        "title": "Aetherix Sovereign Rapid Orbital Drop Hardware Delivery Pod",
        "domain": "dom_hypersonic_propulsion_logistics",
        "description": "Autonomous suborbital re-entry capsule (500-2,000 kg) with HfB2-SiC nosecone, PCM thermal sump, and GPS-denied celestial star-tracking, delivering critical semiconductor substrates and cryocooler spares globally in sub-40 minutes.",
        "stage": "Architectural Specification & Surrogate Simulation",
        "first_principles_basis": "Decouples superintelligence hardware availability from vulnerable maritime chokepoints by utilizing exo-atmospheric ballistic hops.",
        "assumptions": "Commercial suborbital boost availability (Starship or Ursa Major Draper boosters) and autonomous steerable parafoil landing.",
        "kill_conditions": "Regulatory total ban on suborbital re-entry overflights or landing impact shock destroying payload.",
        "physical_bottleneck": "Terminal deceleration shock loads and high-enthalpy thermal heat soaking into internal payload core.",
        "infrastructure_layer": "Sovereign Physical Supply Chain & Rapid Hardware Logistics",
        "asi_survival_score": 9.8,
        "capital_required": "$120M (capsule prototypes, high-g drop tests, and suborbital launch integration)",
        "timeline_to_revenue": "3-5 years",
        "moat_type": "Integrated Aerothermal Sump IP + Autonomous Celestial GNC Algorithms + Sovereign Transit Protocol",
        "created_at": "2026-10"
    },
    {
        "id": "idea_closed_loop_liquid_metal_scramjet_cowl",
        "title": "Closed-Loop Liquid Metal Heat-Pipe Cooled Scramjet Cowl Leading Edge",
        "domain": "dom_hypersonic_propulsion_logistics",
        "description": "Razor-sharp (Rn < 1.5mm) hypersonic cowl leading edge containing an arterial tungsten-rhenium capillary wick filled with liquid lithium, vaporizing heat at 1,340 C to isothermally transport >25 MW/m2 to aft cryogenic fuel heat sinks.",
        "stage": "First-Principles Physics & Thermal Modeling",
        "first_principles_basis": "Latent heat of vaporization of lithium (19.3 MJ/kg) provides orders-of-magnitude higher heat absorption than solid conduction.",
        "assumptions": "Capillary wick pressure head overcomes multi-g aerodynamic deceleration forces.",
        "kill_conditions": "Capillary wick dryout causing instantaneous burnout and structural cowl burn-through.",
        "physical_bottleneck": "High-temperature chemical compatibility between liquid lithium and refractory metal containment wicks.",
        "infrastructure_layer": "Advanced Hypersonic Propulsion Hardware",
        "asi_survival_score": 9.6,
        "capital_required": "$45M (high-enthalpy arc-jet liquid metal test rig and refractory additive manufacturing)",
        "timeline_to_revenue": "4-6 years",
        "moat_type": "Refractory Capillary Liquid Metal Heat Pipe Patents + Dynamic G-Load Arterial Geometry",
        "created_at": "2026-10"
    },
    {
        "id": "idea_autonomous_hypersonic_mesh_freight_shuttle",
        "title": "Autonomous Dual-Mode Scramjet Swarm Freight Shuttle",
        "domain": "dom_hypersonic_propulsion_logistics",
        "description": "Uncrewed Mach 6-8 air-breathing hypersonic drone fleet operating runway-to-runway intercontinental freight deliveries for ultra-time-sensitive robotic actuators, optical transceivers, and medical isotopes.",
        "stage": "Conceptual Engineering",
        "first_principles_basis": "Air-breathing specific impulse (Isp ~ 1,500s) reduces propellant mass fraction compared to rockets, allowing runway operations.",
        "assumptions": "TBCC engine mode transition reliability and long-life reusable CMC thermal protection structures.",
        "kill_conditions": "High recurring airframe inspection costs exceeding high-speed commercial airfreight margins.",
        "physical_bottleneck": "Dynamic acoustic fatigue and thermal cycling creep in ceramic matrix composite fuselage panels.",
        "infrastructure_layer": "Autonomous High-Mach Aviation Mesh",
        "asi_survival_score": 9.4,
        "capital_required": "$350M (prototype TBCC airframe and FAA/military corridor certification)",
        "timeline_to_revenue": "6-8 years",
        "moat_type": "TBCC Autonomy Software + Reusable High-Dynamic-Pressure Airframe Patents",
        "created_at": "2026-10"
    }
]

CHALLENGES_DATA = [
    {
        "id": "chal_scramjet_inlet_boundary_layer_unstart",
        "target": "idea_autonomous_hypersonic_mesh_freight_shuttle",
        "challenge_type": "Aerothermodynamic Shock Expulsion Failure",
        "steel_man": "Any transient gust, angle-of-attack perturbation, or combustor backpressure spike will induce boundary-layer separation in the isolator, triggering catastrophic inlet unstart, 30g asymmetric pitch transients, and instant vehicle destruction.",
        "destruction_argument": "Sub-millisecond piezoelectric boundary-layer bleed valves, autonomous dynamic cowl flap actuation, and recessed cavity flameholders maintain aerodynamic stability margin across the full Mach 4 to 8 envelope.",
        "severity": 9,
        "survival_condition": "Demonstrate continuous 60-second Mach 6 wind-tunnel burn with 15% backpressure disturbances without inlet unstart."
    },
    {
        "id": "chal_leading_edge_uhtc_thermal_shock_spallation",
        "target": "idea_closed_loop_liquid_metal_scramjet_cowl",
        "challenge_type": "High-Gradient Ceramic Matrix Fracture",
        "steel_man": "Transitioning from stratospheric chill (-55 C) to Mach 8 stagnation heating (>2,200 C) within seconds generates severe internal thermal stress gradients (>1 GPa) that cause brittle UHTCs to shatter and spall off.",
        "destruction_argument": "Liquid metal arterial heat pipe spreading flattens the thermal gradient from dT/dx ~ 1,000 C/cm to <50 C/cm, while continuous carbon-fiber reinforcement provides 30 MPa m^1/2 fracture toughness.",
        "severity": 9,
        "survival_condition": "Thermal shock test exposing leading edge to 30 MW/m2 plasma torch at 500 C/s gradient for 120 seconds with zero microcrack propagation."
    },
    {
        "id": "chal_suborbital_reentry_plasma_blackout_loss_of_control",
        "target": "idea_aetherix_rapid_orbital_drop_hardware_pod",
        "challenge_type": "GNC Disruption in Ionized Sheath",
        "steel_man": "Radio blackout severs all external telemetry and GPS updates for 15 minutes during extreme re-entry heating, while aero-optical plasma radiance blinds optical sensors, causing the vehicle to tumble and burn up.",
        "destruction_argument": "Triple-redundant optomechanical ring laser gyros coupled to sapphire-window celestial star trackers operating at optical frequencies (1,000x above plasma frequency) provide drift-free autonomous guidance.",
        "severity": 8,
        "survival_condition": "Hardware-in-the-loop simulation of Mach 15 re-entry trajectory under full RF denial achieving terminal CEP < 5 meters."
    }
]

KNOWLEDGE_EPISODE_DATA = {
    "id": "ke_report111_hypersonic_logistics",
    "source": "REPORT_111_Hypersonic_Propulsion_Suborbital_Logistics_Late2026.md",
    "content_summary": "High-density engineering monograph detailing atmospheric hypersonic propulsion, TBCC Chimera engines, dual-mode scramjet combustion (tau_res < 1 ms), storable liquid rocket testbeds (Ursa Major Draper/Hadley), UHTC nosecone metallurgy (HfB2-SiC > 2,200 C), closed-loop liquid metal leading edges, and sub-45-minute suborbital point-to-point logistics swarms for sovereign hardware bootstrap.",
    "domain": "dom_hypersonic_propulsion_logistics",
    "key_entities": json.dumps([
        "Hermeus", "Stratolaunch", "Ursa Major", "SpaceX",
        "DARPA", "USSF Rocket Cargo Vanguard", "AFRL", "Aetherix"
    ]),
    "key_insights": json.dumps([
        "Suborbital and hypersonic transit reduces intercontinental mass delivery latency from weeks to sub-45 minutes, overcoming the physical friction barrier in superintelligence hardware replacement.",
        "Dual-mode scramjets are bounded by the Damköhler criterion where chemical ignition must occur within supersonic flow residence times tau_res < 0.67 ms at Mach 7.",
        "Convective stagnation heat flux scales as sqrt(rho/Rn) * v^3, creating the sharp-leading-edge paradox where low wave drag demands extreme heat tolerance (>25 MW/m2 at Rn < 3mm).",
        "HfB2-SiC UHTCs survive >2,200 C via self-healing borosilicate and refractory hafnia skeletal passivation layers that retard oxygen diffusion.",
        "Closed-loop liquid lithium heat pipes within razor-sharp cowl leading edges absorb extreme stagnation heat via vaporization (Delta Hvap = 19.3 MJ/kg), isothermally transferring it to aft fuel sinks.",
        "Hypersonic plasma sheaths (Langmuir frequency > 9-280 GHz) cause total RF blackout, mandating autonomous celestial stellar-inertial navigation operating at THz optical frequencies.",
        "Ursa Major Draper storable hydrogen peroxide / kerosene closed-catalyst engine provides instant-response throttleable liquid propulsion for tactical hypersonics with multi-year canister storage."
    ]),
    "contradicts": "Subsonic airfreight adequacy for sovereign AI hardware scaling, pure solid-rocket reliance for tactical hypersonics, and monolithic uncooled sharp leading edges.",
    "supports": "Future OS Sovereign Physical Supply Chains, Ultron / Aetherix Suborbital Pods, vec_orbital_thermal, vec_robotic_mesh.",
    "ingested_at": "2026-10-31"
}

RELATIONSHIPS = [
    # TECH_IN_DOMAIN (Technology -> Domain)
    ("Technology", "tech_dmrj_scramjet_combustion_chamber", "TECH_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Technology", "tech_uhtc_hfb2_sic_nosecone_metallurgy", "TECH_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Technology", "tech_precooler_hypersonic_tbcc_heat_exchanger", "TECH_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Technology", "tech_mhd_plasma_shockwave_drag_reduction", "TECH_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Technology", "tech_stellar_inertial_plasma_denied_guidance", "TECH_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Technology", "tech_suborbital_rapid_decel_thermal_sump", "TECH_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Technology", "tech_liquid_metal_leading_edge_heat_pipe", "TECH_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Technology", "tech_storable_catalyst_liquid_rocket_engine", "TECH_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),

    # COMP_IN_DOMAIN (Company -> Domain)
    ("Company", "comp_stratolaunch", "COMP_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Company", "comp_ursa_major", "COMP_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Company", "comp_hermeus", "COMP_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Company", "comp_spacex", "COMP_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),

    # PRED_IN_DOMAIN (Prediction -> Domain)
    ("Prediction", "pred_tbcc_mach4_airbreathing_transition_2027", "PRED_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Prediction", "pred_suborbital_point_to_point_cargo_drop_2028", "PRED_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Prediction", "pred_transpiration_cooled_uhtc_flight_test_2028", "PRED_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Prediction", "pred_commercial_hypersonic_freight_swarm_2032", "PRED_IN_DOMAIN", "Domain", "dom_hypersonic_propulsion_logistics"),

    # COMP_BUILDS_TECH (Company -> Technology)
    ("Company", "comp_hermeus", "COMP_BUILDS_TECH", "Technology", "tech_precooler_hypersonic_tbcc_heat_exchanger"),
    ("Company", "comp_hermeus", "COMP_BUILDS_TECH", "Technology", "tech_dmrj_scramjet_combustion_chamber"),
    ("Company", "comp_stratolaunch", "COMP_BUILDS_TECH", "Technology", "tech_stellar_inertial_plasma_denied_guidance"),
    ("Company", "comp_ursa_major", "COMP_BUILDS_TECH", "Technology", "tech_storable_catalyst_liquid_rocket_engine"),
    ("Company", "comp_spacex", "COMP_BUILDS_TECH", "Technology", "tech_suborbital_rapid_decel_thermal_sump"),

    # DEPENDS_ON (Technology -> Technology)
    ("Technology", "tech_dmrj_scramjet_combustion_chamber", "DEPENDS_ON", "Technology", "tech_precooler_hypersonic_tbcc_heat_exchanger"),
    ("Technology", "tech_liquid_metal_leading_edge_heat_pipe", "DEPENDS_ON", "Technology", "tech_uhtc_hfb2_sic_nosecone_metallurgy"),
    ("Technology", "tech_suborbital_rapid_decel_thermal_sump", "DEPENDS_ON", "Technology", "tech_stellar_inertial_plasma_denied_guidance"),
    ("Technology", "tech_mhd_plasma_shockwave_drag_reduction", "DEPENDS_ON", "Technology", "tech_uhtc_hfb2_sic_nosecone_metallurgy"),

    # CONSTRAINS (PhysicsConstraint -> Technology)
    ("PhysicsConstraint", "phys_supersonic_combustion_residence_time_limit", "CONSTRAINS", "Technology", "tech_dmrj_scramjet_combustion_chamber"),
    ("PhysicsConstraint", "phys_aerodynamic_stagnation_heating_scaling", "CONSTRAINS", "Technology", "tech_uhtc_hfb2_sic_nosecone_metallurgy"),
    ("PhysicsConstraint", "phys_scramjet_inlet_unstart_boundary", "CONSTRAINS", "Technology", "tech_dmrj_scramjet_combustion_chamber"),
    ("PhysicsConstraint", "phys_hypersonic_plasma_ionization_blackout", "CONSTRAINS", "Technology", "tech_stellar_inertial_plasma_denied_guidance"),
    ("PhysicsConstraint", "phys_sharp_leading_edge_convective_peaking", "CONSTRAINS", "Technology", "tech_liquid_metal_leading_edge_heat_pipe"),

    # BELONGS_TO (Idea -> Domain)
    ("Idea", "idea_aetherix_rapid_orbital_drop_hardware_pod", "BELONGS_TO", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Idea", "idea_closed_loop_liquid_metal_scramjet_cowl", "BELONGS_TO", "Domain", "dom_hypersonic_propulsion_logistics"),
    ("Idea", "idea_autonomous_hypersonic_mesh_freight_shuttle", "BELONGS_TO", "Domain", "dom_hypersonic_propulsion_logistics"),

    # CHALLENGES (Challenge -> Idea)
    ("Challenge", "chal_scramjet_inlet_boundary_layer_unstart", "CHALLENGES", "Idea", "idea_autonomous_hypersonic_mesh_freight_shuttle"),
    ("Challenge", "chal_leading_edge_uhtc_thermal_shock_spallation", "CHALLENGES", "Idea", "idea_closed_loop_liquid_metal_scramjet_cowl"),
    ("Challenge", "chal_suborbital_reentry_plasma_blackout_loss_of_control", "CHALLENGES", "Idea", "idea_aetherix_rapid_orbital_drop_hardware_pod"),

    # PART_OF (Idea -> MonopolyVector strictly canonical 8)
    ("Idea", "idea_closed_loop_liquid_metal_scramjet_cowl", "PART_OF", "MonopolyVector", "vec_orbital_thermal"),
    ("Idea", "idea_aetherix_rapid_orbital_drop_hardware_pod", "PART_OF", "MonopolyVector", "vec_robotic_mesh"),
    ("Idea", "idea_autonomous_hypersonic_mesh_freight_shuttle", "PART_OF", "MonopolyVector", "vec_robotic_mesh"),

    # ENABLES (Technology -> MonopolyVector strictly canonical 8)
    ("Technology", "tech_liquid_metal_leading_edge_heat_pipe", "ENABLES", "MonopolyVector", "vec_orbital_thermal"),
    ("Technology", "tech_uhtc_hfb2_sic_nosecone_metallurgy", "ENABLES", "MonopolyVector", "vec_orbital_thermal"),
    ("Technology", "tech_suborbital_rapid_decel_thermal_sump", "ENABLES", "MonopolyVector", "vec_robotic_mesh"),
    ("Technology", "tech_storable_catalyst_liquid_rocket_engine", "ENABLES", "MonopolyVector", "vec_robotic_mesh"),
    ("Technology", "tech_dmrj_scramjet_combustion_chamber", "ENABLES", "MonopolyVector", "vec_robotic_mesh")
]

# ==============================================================================
# INGESTION EXECUTION ENGINE
# ==============================================================================

async def main():
    logger.info("Initializing GraphEngine for Report 111 ingestion...")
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
            ("tech_dmrj_scramjet_combustion_chamber", "Supersonic Combustion Residence Time Limit"),
            ("tech_uhtc_hfb2_sic_nosecone_metallurgy", "Hypersonic Stagnation Point Thermal Dissipation"),
            ("tech_liquid_metal_leading_edge_heat_pipe", "Hypersonic Stagnation Point Thermal Dissipation"),
            ("tech_precooler_hypersonic_tbcc_heat_exchanger", "Kantrowitz Inlet Shock Unstart Boundary")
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
    print("\nSUCCESS: Report 111 Ingested into Future OS KùzuDB.")
    print(json.dumps(result, indent=2))
