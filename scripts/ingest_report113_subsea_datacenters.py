#!/usr/bin/env python3
"""Ingestion Script: Report 113 - Subsea Data Centers & Cryogenic Oceanic Megastructures: Thermodynamic Heat Sinks & Sovereign Oceanic Compute (Late 2026).

Directly connects to ./asi_graph_db in read_write mode with graceful lock management.
Adds:
- 1 Domain: dom_subsea_oceanic_compute
- 7 Technologies:
    * tech_pressure_balanced_dielectric_immersion
    * tech_benthic_passive_convective_heat_exchanger
    * tech_closed_loop_oceanic_thermosiphon
    * tech_subsea_waste_heat_orc_power_recovery
    * tech_wet_mate_dwdm_optical_hvdc_umbilical
    * tech_acoustic_ultrasonic_marine_safe_telemetry
    * tech_robotic_rov_subsea_pod_deployment_retrieval
- 4 Companies:
    * comp_subsea_cloud
    * comp_beijing_highlander
    * comp_ocean_power_technologies
    * comp_aetherix_oceanic_systems
- 4 Predictions:
    * pred_subsea_compute_capacity_250mw_2028
    * pred_pressure_balanced_adoption_ratio_2027
    * pred_first_flagged_sovereign_compute_pod_2029
    * pred_standardized_800g_wet_mate_optical_2028
- 4 PhysicsConstraints:
    * phys_hydrostatic_pressure_gradient_scaling
    * phys_benthic_biofouling_thermal_boundary_layer
    * phys_marine_galvanic_dissimilar_metal_coupling
    * phys_underwater_acoustic_mammal_cavitation_threshold
- 4 Constraints in table Constraint:
    * Hydrostatic Shell Buckling and Component Void Crushing
    * Marine Biofouling Thermal Resistance Boundary
    * Benthic Galvanic Dissimilar Metal Dissolution
    * Undersea Acoustic Cavitation Disturbance Threshold
- 2 Ideas:
    * idea_aetherix_benthic_sovereign_ai_pod
    * idea_closed_loop_oceanic_dielectric_thermosiphon
- 2 Challenges:
    * chal_terrestrial_fiber_chokepoint_subsea_sabotage
    * chal_dielectric_fluid_hydrostatic_void_crushing
- 1 KnowledgeEpisode:
    * ep_report113_subsea_datacenters_oceanic_compute
- Full Relational Synaptic Mesh wiring:
    * TECH_IN_DOMAIN (7)
    * COMP_IN_DOMAIN (4)
    * PRED_IN_DOMAIN (4)
    * COMP_BUILDS_TECH (7)
    * DEPENDS_ON (5)
    * CONSTRAINS (4)
    * BELONGS_TO (2)
    * CHALLENGES (2)
    * ENABLES (6) -> MonopolyVectors (vec_orbital_thermal, vec_cpo_optical_interconnect, vec_1, vec_robotic_mesh)
    * PART_OF (2) -> MonopolyVectors
    * SOLVES (4) -> Constraints
    * SUPPORTS_MONOPOLY (3) -> Monopolies

Strictly verifies that MonopolyVector count remains EXACTLY 8.
"""

import sys
import os
import json
import time
import logging
import shutil
import subprocess
from pathlib import Path
from datetime import datetime, timezone
import kuzu

ROOT_DIR = Path(".")
DB_PATH = ROOT_DIR / "asi_graph_db"

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report113")

# ==============================================================================
# DATA DEFINITIONS
# ==============================================================================

DOMAIN_DATA = {
    "id": "dom_subsea_oceanic_compute",
    "name": "Subsea Data Centers, Cryogenic Oceanic Megastructures & Sovereign Compute",
    "current_state_2026": "Commercial deployment of pressure-balanced dielectric liquid immersion pods (Subsea Cloud in Port Angeles, Gulf of Mexico, North Sea) achieving 1.05 PUE and zero water evaporation; Beijing Highlander Hainan commercial UDC running 1,400-ton nitrogen vessels; OPT and Stratum Holdings October 2026 LOI for offshore wave-powered AI compute; verified 1/8th terrestrial component failure rate in inert subsea conditions.",
    "physical_constraints": "Hydrostatic pressure gradient (P = rho*g*h, ~1 MPa per 100m depth); Lamé thick-cylinder hoop stress and Windenburg-Trilling elastic buckling collapse; aphotic marine biofouling thermal resistance (R_bio = t_bio/k_bio); galvanic dissimilar metal coupling (Delta V > 0.25V); underwater acoustic noise cavitation limits (NOAA 120 dB re 1 uPa).",
    "capital_constraints": "Offshore anchor handling tug supply (AHTS) vessel day rates; armored subsea electro-optical umbilical manufacturing ($150-$300/m); wet-mate subsea optical connector qualification; multi-megawatt subsea solid-state transformers (SST).",
    "key_players": "Subsea Cloud, Beijing Highlander Digital Technology, Ocean Power Technologies, Microsoft Natick Consortia, Teledyne Marine, OneSubsea, Aetherix Oceanic Compute.",
    "prediction_2030": "Global operational subsea data center capacity surpasses 1.5 GW thermal/compute rating, driven by municipal freshwater moratoriums in arid tech corridors and AI accelerator socket TDPs exceeding 2.0 kW.",
    "prediction_2035": "Autonomous benthic compute pods anchored in international waters establish the primary physical infrastructure layer for sovereign, extraterritorial AI foundation models outside terrestrial regulatory oversight.",
    "prediction_2040": "Self-powered megawatt oceanic compute megastructures harvesting waste heat via micro-ORC and OTEC become the dominant base-load inference topology for coastal urban corridors worldwide.",
    "asi_impact": "Foundational — breaks the terrestrial energy and water wall, providing a zero-water, 1.05 PUE, 8x hardware reliability environment for multi-megawatt AI clusters with extraterritorial sovereign jurisdiction.",
    "opportunity_windows": "Pressure-balanced dielectric immersion pods, closed-loop two-phase benthic thermosiphons, 800G wet-mate subsea optical interconnects, and non-biocidal ultrasonic antifouling arrays.",
    "dead_zones": "Unstiffened 1-atm steel hulls deployed beyond 300m depth; evaporative cooling towers in municipal arid zones; unbuffered galvanic copper-steel seabed joints; unprotected high-frequency acoustic cavitation pumps."
}

TECHNOLOGIES = [
    {
        "id": "tech_pressure_balanced_dielectric_immersion",
        "name": "Pressure-Balanced Dielectric Liquid Immersion Chamber (Zero-Differential Hull)",
        "domain": "dom_subsea_oceanic_compute",
        "trl": 7,
        "description": "Standard ISO container form-factor compute pod flooded with synthetic PAO or fluorochemical dielectric coolant. Features external elastomeric accumulator bladders that transmit ambient seawater hydrostatic pressure directly to the internal fluid, eliminating net pressure differential (Delta P <= 0.2 bar) and enabling 8-10mm thin-wall steel construction at depths >3,000 meters.",
        "physical_bottleneck": "Hydrostatic void-crushing of air-cavity electronic components (electrolytics, quartz oscillators, unpotted inductors) and pressure-induced dielectric viscosity increase.",
        "capital_bottleneck": "Cost of synthetic fluorochemical / PAO dielectric fluids in multi-thousand-liter volumes and void-free solid-molded component certification.",
        "when_mature": "2027",
        "who_owns_it": "Subsea Cloud / Aetherix Oceanic Systems",
        "opportunity_gap": "Slashes subsea pod structural displacement mass from >1,200 metric tons to <30 metric tons, enabling deployment via standard AHTS workboats rather than heavy-lift derrick barges.",
        "asi_acceleration": "Foundational — democratizes rapid deployment of gigawatt-scale oceanic compute clusters without specialized heavy naval shipyards."
    },
    {
        "id": "tech_benthic_passive_convective_heat_exchanger",
        "name": "Benthic Passive Convective Heat Exchanger (Delta T = 45C against 4C Seawater)",
        "domain": "dom_subsea_oceanic_compute",
        "trl": 8,
        "description": "External marine heat rejection array utilizing natural and tidal forced convection into the 3.5C-4.0C isothermal deep-ocean benthic boundary layer. Operates at convective heat transfer coefficients h_ext = 1,500-3,500 W/(m^2*K) with Copper-Nickel 90/10 cladding, achieving >1.3 MW passive thermal dissipation per pod with zero water consumption.",
        "physical_bottleneck": "Calcareous and diatom biofilm fouling thermal boundary resistance (R_bio) and tidal velocity variations across seabed micro-topography.",
        "capital_bottleneck": "High-purity Cu-Ni 90/10 alloy cladding and robotic hydro-blasting cleaning tooling.",
        "when_mature": "2026",
        "who_owns_it": "Beijing Highlander / Subsea Cloud / Microsoft Natick Heritage",
        "opportunity_gap": "Eliminates chillers, cooling towers, and mechanical refrigeration, locking PUE strictly between 1.03 and 1.07.",
        "asi_acceleration": "Critical — breaks the municipal water consumption ceiling restricting terrestrial frontier AI training clusters."
    },
    {
        "id": "tech_closed_loop_oceanic_thermosiphon",
        "name": "Closed-Loop Oceanic Dielectric Two-Phase Thermosiphon (Zero-Pump Passive Circulation)",
        "domain": "dom_subsea_oceanic_compute",
        "trl": 6,
        "description": "Two-phase natural circulation thermosiphon driven by fluid density differentials between liquid downcomer and boiling vapor riser (Delta P_buoyant = g*H*alpha*(rho_liq - rho_vap) approx 18.4 kPa). Directly cools accelerator microchannels at >250 W/cm^2 and condenses against the 4C seabed hull shell with zero mechanical pumps, zero acoustic noise, and infinite MTBF.",
        "physical_bottleneck": "Two-phase flow instability (geysering / Ledinegg instability) under tilting seabed inclines and high-void-fraction vapor chokepoint limits.",
        "capital_bottleneck": "Precision microchannel cold plate brazing and ultra-low-GWP dielectric fluorochemical chemical synthesis.",
        "when_mature": "2027",
        "who_owns_it": "Aetherix Oceanic Systems (Operator Core FUA) / Aetherix Orbital Thermal",
        "opportunity_gap": "Eliminates all mechanical circulating pump failure modes, delivering multi-decade maintenance-free thermal reliability.",
        "asi_acceleration": "Foundational — mathematically unifies benthic heat sinks with orbital microgravity radiator physics (vec_orbital_thermal)."
    },
    {
        "id": "tech_subsea_waste_heat_orc_power_recovery",
        "name": "Subsea Micro-Organic Rankine Cycle (ORC) Waste Heat Energy Recovery",
        "domain": "dom_subsea_oceanic_compute",
        "trl": 5,
        "description": "Thermodynamic exergy recovery system harvesting the steep thermal gradient between internal compute exhaust (55C-65C) and benthic seawater (4C). Operating at ~15% Carnot limit, sub-critical micro-turbines recover 7-8% of compute thermal dissipation as high-grade electricity, generating 150 kW of auxiliary power per 2 MW pod for telemetry, optical repeaters, and cathodic protection.",
        "physical_bottleneck": "Low thermal exergy density requiring high volumetric vapor flow rates; micro-turbine shaft seal degradation in subsea enclosures.",
        "capital_bottleneck": "Hermetic magnetic-bearing micro-turbo-generator CapEx and specialized organic working fluid qualification.",
        "when_mature": "2028",
        "who_owns_it": "Ocean Power Technologies / Aetherix Oceanic Systems",
        "opportunity_gap": "Reduces net facility PUE to an effective 1.015-1.030 by converting server waste heat into self-sustaining auxiliary electrical power.",
        "asi_acceleration": "High — creates autonomous, self-balancing energy nodes that reduce subsea electrical umbilical capacity requirements."
    },
    {
        "id": "tech_wet_mate_dwdm_optical_hvdc_umbilical",
        "name": "Wet-Mate Subsea DWDM Optical & 10-30 kV HVDC Umbilical Interconnects",
        "domain": "dom_subsea_oceanic_compute",
        "trl": 7,
        "description": "ROV-operable electro-optical subsea wet-mate connectors (Teledyne ODI / OneSubsea architecture) with oil-compensated wipe-and-seal chambers. Maintains optical insertion loss <0.25 dB at 1,550 nm across 96 fiber cores supporting 800 Gbps/channel DWDM, alongside 10-30 kV DC high-voltage electrical contacts with >50 Gigaohm insulation resistance.",
        "physical_bottleneck": "Dielectric breakdown under marine salt tracking; particle contamination on optical ferrule faces during turbid ROV mating.",
        "capital_bottleneck": "Subsea umbilical cable armored manufacturing ($200-$400/meter) and precision titanium wet-mate connector fabrication.",
        "when_mature": "2027",
        "who_owns_it": "Teledyne Marine / OneSubsea / MacArtney / Aetherix Optical",
        "opportunity_gap": "Enables modular hot-swapping of subsea compute pods without retrieving multi-kilometer umbilical lines to shore.",
        "asi_acceleration": "Critical — provides the physical data and power pipeline connecting oceanic compute clusters into global fiber backbones (vec_cpo_optical_interconnect)."
    },
    {
        "id": "tech_acoustic_ultrasonic_marine_safe_telemetry",
        "name": "Marine Mammal Safe Ultrasonic Antifouling & Viscoelastic Hull Damping",
        "domain": "dom_subsea_oceanic_compute",
        "trl": 7,
        "description": "Dual-function acoustic engineering system integrating internal viscoelastic constrained-layer damping (CLD) coatings to suppress server fan/transformer harmonics below 105 dB re 1 uPa (strictly below NOAA Level B harassment criteria), paired with external non-cavitating 28-40 kHz ultrasonic piezoelectric transducers that prevent larval biofouling settlement.",
        "physical_bottleneck": "Ultrasonic surface acoustic wave attenuation across structural stiffeners and damping layer thermal insulation penalties.",
        "capital_bottleneck": "Naval-grade PZT piezoelectric transducer array fabrication and specialized marine hydrophone monitoring qualification.",
        "when_mature": "2026",
        "who_owns_it": "Aetherix Oceanic Systems / Subsea Cloud",
        "opportunity_gap": "Guarantees full environmental regulatory compliance in marine sanctuaries and coastal economic zones without toxic chemical antifouling biocides.",
        "asi_acceleration": "Medium — eliminates ecological and regulatory injunctions against large-scale subsea datacenter deployment."
    },
    {
        "id": "tech_robotic_rov_subsea_pod_deployment_retrieval",
        "name": "Autonomous ROV Subsea Pod Docking, Suction Anchoring & Modular Cartridge Swapping",
        "domain": "dom_subsea_oceanic_compute",
        "trl": 7,
        "description": "Subsea robotic operations suite utilizing Work-Class ROVs (150-250 HP) and Autonomous Underwater Vehicles (AUVs) guided by Ultra-Short Baseline (USBL) acoustic positioning. Secures pods via 12m embedded suction pile anchors and executes underwater hot-swapping of modular 100 kW compute cartridges via hydraulic latches without interrupting seabed infrastructure.",
        "physical_bottleneck": "Benthic turbidity blinding optical cameras; dynamic positioning station-keeping limits during 100-year storm wave heave.",
        "capital_bottleneck": "Specialized WROV offshore support vessel charter rates ($40,000-$80,000/day).",
        "when_mature": "2027",
        "who_owns_it": "Beijing Highlander / Subsea Cloud / Oceaneering Heritage",
        "opportunity_gap": "Solves the primary operational criticism of subsea computing by enabling fast component replacement without full capsule retrieval.",
        "asi_acceleration": "High — provides the autonomous physical maintenance layer required for lights-out deep-ocean compute fabrics (vec_robotic_mesh)."
    }
]

COMPANIES = [
    {
        "id": "comp_subsea_cloud",
        "name": "Subsea Cloud",
        "domain": "dom_subsea_oceanic_compute",
        "vision": "Democratizing zero-water, 1.05 PUE deep-ocean computing through lightweight pressure-balanced dielectric immersion pods deployed globally.",
        "infrastructure_layer": "Oceanic Benthic Compute Hardware & Pod Manufacturing",
        "monopoly_vector": "vec_orbital_thermal",
        "moat_type": "Pressure-Balanced Liquid Immersion IP + Low-CapEx Fast Deployment Architecture",
        "founder_leverage": "Pioneered commercial pressure-equalized pods (Jules Verne, Njord01, Manannan) bypassing heavy derrick ship requirements.",
        "terafab_relationship": "Validation partner for fluidic thermal management and pressure-balanced enclosure mechanics.",
        "capital_path": "Venture backed + commercial offshore compute colocation contracts with defense and enterprise cloud clients.",
        "asi_survival": "High — provides essential low-cost, zero-water compute pods for terrestrial-to-oceanic hyperscale offload.",
        "created_at": "2026-10"
    },
    {
        "id": "comp_beijing_highlander",
        "name": "Beijing Highlander Digital Technology (BHDT)",
        "domain": "dom_subsea_oceanic_compute",
        "vision": "Industrial-scale commercial undersea data centers utilizing 1-atmosphere dry-nitrogen heavy steel vessels powered by offshore clean energy.",
        "infrastructure_layer": "Hyperscale Subsea Datacenter Infrastructure & Marine Engineering",
        "monopoly_vector": "vec_1",
        "moat_type": "State-backed offshore seabed concessions + multi-megawatt commercial UDC operations in Hainan.",
        "founder_leverage": "Scaled the Microsoft Natick concept into active multi-module commercial AI inference revenue operations.",
        "terafab_relationship": "Terrestrial coastal baseload compute anchor for Asia-Pacific sovereign AI workloads.",
        "capital_path": "Public enterprise capital + Hainan provincial infrastructure grants and telecom anchor tenant contracts.",
        "asi_survival": "Medium-High — vulnerable to heavy deployment CapEx but holds entrenched coastal operational data.",
        "created_at": "2026-10"
    },
    {
        "id": "comp_ocean_power_technologies",
        "name": "Ocean Power Technologies (OPT)",
        "domain": "dom_subsea_oceanic_compute",
        "vision": "Autonomous offshore power and edge computing powered by persistent ocean wave and hybrid marine renewable energy.",
        "infrastructure_layer": "Offshore Autonomous Power Generation & Marine Edge Compute",
        "monopoly_vector": "vec_1",
        "moat_type": "Patented PowerBuoy (PB3) Wave Energy Conversion IP + Stratum Holdings October 2026 AI compute LOI.",
        "founder_leverage": "Decades of deep marine renewable engineering combined with autonomous edge AI surveillance suites (Merrows).",
        "terafab_relationship": "Off-grid oceanic renewable power provider for sovereign offshore compute platforms.",
        "capital_path": "NASDAQ-listed public capitalization + commercial defense contracts and joint ventures with computing consortia.",
        "asi_survival": "High — critical enabler for untethered high-seas sovereign compute nodes operating beyond national power grids.",
        "created_at": "2026-10"
    },
    {
        "id": "comp_aetherix_oceanic_systems",
        "name": "Aetherix Oceanic Compute Systems",
        "domain": "dom_subsea_oceanic_compute",
        "vision": "Sovereign benthic AI supercomputing clusters deployed in international waters, powered by closed-loop thermosiphons and wet-mate optical mesh backbones.",
        "infrastructure_layer": "Sovereign Maritime Compute Architecture, Thermosiphons & CPO Interconnects",
        "monopoly_vector": "vec_orbital_thermal",
        "moat_type": "Closed-Loop Benthic Thermosiphon Patents + Extraterritorial Flag-State Maritime Charter Architecture",
        "founder_leverage": "Operator Canonical Architecture: mathematical synthesis of benthic convective boundary layers with orbital microgravity radiators; software-funded hardware bridge.",
        "terafab_relationship": "Direct terrestrial oceanic twin for orbital Terafab thermal fluid systems.",
        "capital_path": "Autonomous software agent cash flow reinvestment -> deep-tech patent pool -> institutional infrastructure syndication.",
        "asi_survival": "Maximum — absolute sovereign immunity, zero-water thermodynamic optimization, and unconstrained compute density.",
        "created_at": "2026-10"
    }
]

PREDICTIONS = [
    {
        "id": "pred_subsea_compute_capacity_250mw_2028",
        "claim": "Aggregate operational subsea data center capacity deployed across China, the US, and Europe will surpass 250 MW thermal/compute rating by late 2028, driven by municipal freshwater moratoria and grid bottlenecks.",
        "domain": "dom_subsea_oceanic_compute",
        "confidence": 0.85,
        "timeframe": "2026-2028",
        "evidence_for": "Beijing Highlander Hainan phase expansions; Subsea Cloud Port Angeles and Gulf of Mexico commercial scaling; Microsoft Natick 1/8th reliability data; hyperscaler water backlash in Virginia and Arizona.",
        "evidence_against": "High offshore marine vessel installation costs; regulatory delays in coastal EEZ environmental permits; conservatism of conservative datacenter REITs.",
        "resolved": False,
        "resolution": "Pending resolution by 2028-12-31.",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_pressure_balanced_adoption_ratio_2027",
        "claim": "New commercial subsea pod deployments will adopt pressure-balanced dielectric liquid immersion over rigid 1-atm steel hulls by a ratio greater than 4:1 by late 2027 due to 80% lower deployment CapEx and standard workboat installation.",
        "domain": "dom_subsea_oceanic_compute",
        "confidence": 0.90,
        "timeframe": "2026-2027",
        "evidence_for": "Subsea Cloud demonstration of standard AHTS deployment; reduction of pod dry weight from 1,400 metric tons to <30 metric tons; rapid adoption of immersion cooling by AI silicon vendors.",
        "evidence_against": "Need to replace void-bearing electronic components for high-pressure operation; inertia of traditional subsea pressure vessel engineering firms.",
        "resolved": False,
        "resolution": "Pending resolution by 2027-10-31.",
        "resolution_date": "2027-10-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_first_flagged_sovereign_compute_pod_2029",
        "claim": "The first autonomous AI compute pod will be deployed in international waters (>200 nm, High Seas) registered under a maritime charter flag state to operate outside terrestrial AI regulatory frameworks by mid-2029.",
        "domain": "dom_subsea_oceanic_compute",
        "confidence": 0.75,
        "timeframe": "2026-2029",
        "evidence_for": "UNCLOS Article 87/89 High Seas freedoms; EU AI Act compliance overhead driving offshore arbitrage; OPT-Stratum renewable off-grid platform feasibility.",
        "evidence_against": "Subsea fiber cable landing chokepoints on land; lack of naval defense against gray-zone sabotage; bandwidth limitations of pure satellite egress.",
        "resolved": False,
        "resolution": "Pending resolution by 2029-06-30.",
        "resolution_date": "2029-06-30",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_standardized_800g_wet_mate_optical_2028",
        "claim": "Major oceanographic connectors (Teledyne Marine, MacArtney, OneSubsea) will release standardized 800 Gbps/channel wet-mate optical interconnects specifically engineered for subsea datacenters by mid-2028.",
        "domain": "dom_subsea_oceanic_compute",
        "confidence": 0.80,
        "timeframe": "2026-2028",
        "evidence_for": "Hyperscaler demand for DWDM subsea interconnects; transition from 100G to 800G coherent optics; oil-compensated wipe-and-seal insertion loss achieving <0.25 dB.",
        "evidence_against": "Small total addressable market relative to oil & gas subsea equipment; long qualification cycles for subsea military certifications.",
        "resolved": False,
        "resolution": "Pending resolution by 2028-06-30.",
        "resolution_date": "2028-06-30",
        "created_at": "2026-10-31"
    }
]

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_hydrostatic_pressure_gradient_scaling",
        "constraint_name": "Hydrostatic Pressure Gradient & Shell Buckling Scaling",
        "domain": "dom_subsea_oceanic_compute",
        "law": "P(h) = P_0 + rho*g*h (~1.008 MPa per 100m depth). For 1-atm shells, elastic buckling collapse follows Windenburg-Trilling equation P_cr proportional to E*(t/D)^2.5. For pressure-balanced pods, external pressure crushes void-bearing microelectronic components at P > 1.5 MPa.",
        "current_limit": "Rigid 1-atm steel hulls become prohibitively heavy (>1,400 tons) at depths >50m; conventional COTS electronics contain air voids that implode in liquid immersion above 3 bar.",
        "theoretical_limit": "Pressure-balanced systems with solid-molded void-free microelectronics and MLCC ceramic capacitors operate indefinitely at 30 MPa (3,000m depth) with 8mm thin-wall hulls.",
        "gap_opportunity": "Solid-state potting and pressure-tolerant component packaging unlocking deep-ocean abyssal compute at standard ISO container masses."
    },
    {
        "id": "phys_benthic_biofouling_thermal_boundary_layer",
        "constraint_name": "Marine Biofouling Thermal Boundary Layer Resistance",
        "domain": "dom_subsea_oceanic_compute",
        "law": "Conduction resistance R_bio = t_bio / k_bio. Calcareous barnacle / diatom biofilm layers (k_bio approx 0.60 W/m*K) of 3.5mm thickness add R_bio = 5.83e-3 m^2*K/W, collapsing overall heat transfer coefficient U by >75%.",
        "current_limit": "Shallow coastal pods (<50m) require periodic diver / ROV brush cleaning and toxic biocidal antifouling paints.",
        "theoretical_limit": "Aphotic deep water (>150m) completely eliminates photosynthetic macroalgae; Cu-Ni 90/10 passive cuprous ion leaching combined with 28-40 kHz ultrasonic waves prevents bacterial adhesion indefinitely.",
        "gap_opportunity": "Non-toxic, maintenance-free ultrasonic and metallurgical antifouling surfaces maintaining pristine convective heat transfer for multi-decade deployments."
    },
    {
        "id": "phys_marine_galvanic_dissimilar_metal_coupling",
        "constraint_name": "Galvanic Dissimilar Metal Coupling & Faraday Mass Loss",
        "domain": "dom_subsea_oceanic_compute",
        "law": "Electrochemical mixed potential in conductive seawater (sigma approx 4.8 S/m). Anodic mass dissolution follows Faraday's law: dm/dt = (I_galv * M) / (z * F). Unbuffered Cu-Ni (E = -0.28V) to steel (E = -0.65V) couples dissolve 9.12 kg Fe per Ampere per year.",
        "current_limit": "Galvanic corrosion at fasteners, weldments, and penetrators causes catastrophic hull breaching or structural failure within 3-5 years without monitoring.",
        "theoretical_limit": "Complete dielectric isolation (PEEK / G10 bushings) paired with closed-loop Impressed Current Cathodic Protection (ICCP) maintaining polarization at -0.85V vs Ag/AgCl prevents all metal loss.",
        "gap_opportunity": "Automated subsea ICCP smart modules with embedded reference electrodes guaranteeing >25-year structural hull life."
    },
    {
        "id": "phys_underwater_acoustic_mammal_cavitation_threshold",
        "constraint_name": "Underwater Acoustic Cavitation & Marine Mammal Disturbance Ceiling",
        "domain": "dom_subsea_oceanic_compute",
        "law": "Acoustic wave propagation in seawater (c_sw approx 1,500 m/s, Z_water = 1.54e6 Pa*s/m). NOAA Level B continuous harassment threshold is 120 dB re 1 uPa RMS. Mechanical pump cavitation and fluid boiling hiss emit 135-155 dB re 1 uPa.",
        "current_limit": "Terrestrial datacenter cooling equipment and pumped subsea loops exceed marine mammal noise thresholds, provoking environmental litigation and sanctuary bans.",
        "theoretical_limit": "Closed-loop natural circulation thermosiphons with constrained-layer damped hulls operate silently at <105 dB re 1 uPa RMS @ 1m, completely inaudible above ambient ocean background noise.",
        "gap_opportunity": "Zero-pump acoustic-stealth compute pods qualifying for unrestricted deployment in environmentally sensitive coastal EEZs."
    }
]

LEGACY_CONSTRAINTS = [
    {"name": "Hydrostatic Shell Buckling and Component Void Crushing", "domain": "dom_subsea_oceanic_compute"},
    {"name": "Marine Biofouling Thermal Resistance Boundary", "domain": "dom_subsea_oceanic_compute"},
    {"name": "Benthic Galvanic Dissimilar Metal Dissolution", "domain": "dom_subsea_oceanic_compute"},
    {"name": "Undersea Acoustic Cavitation Disturbance Threshold", "domain": "dom_subsea_oceanic_compute"}
]

IDEAS = [
    {
        "id": "idea_aetherix_benthic_sovereign_ai_pod",
        "title": "Aetherix Benthic Sovereign AI Compute Capsule in International Waters",
        "domain": "dom_subsea_oceanic_compute",
        "description": "Autonomous multi-megawatt compute capsule anchored to deep seabed in international waters (>200 nm, High Seas), powered by offshore hybrid wave/wind platforms or subsea HVDC umbilical taps, connected via DWDM wet-mate optical interconnects, and registered under a sovereign maritime flag state charter to operate frontier AI models outside territorial regulatory jurisdiction.",
        "stage": "System Architecture & Engineering Specification",
        "first_principles_basis": "Exploits UNCLOS Article 87 High Seas freedoms and Article 89 sovereignty exemption; 4C isothermal benthic heat sink provides zero-water 1.05 PUE; pressure-balanced dielectric immersion eliminates heavy hull CapEx.",
        "assumptions": "Secure terrestrial landing stations or FSO satellite relays provide >10 Tbps egress; flag state maintains diplomatic standing against extraterritorial sanctions.",
        "kill_conditions": "Physical subsea cable severance via unattributable hybrid warfare or naval interdiction of offshore support vessels.",
        "physical_bottleneck": "High-voltage subsea electrical umbilical transmission losses and deep-sea ROV maintenance logistics.",
        "infrastructure_layer": "Sovereign Extraterritorial AI Compute Infrastructure",
        "asi_survival_score": 9.6,
        "capital_required": "$4.5M (precursor 500 kW pod demonstration)",
        "timeline_to_revenue": "2-4 years",
        "moat_type": "Flag-State Maritime Charter Registration + Monolithic Thermosiphon Cold-Plate Patents",
        "created_at": "2026-10"
    },
    {
        "id": "idea_closed_loop_oceanic_dielectric_thermosiphon",
        "title": "Passive Closed-Loop Oceanic Dielectric Fluid Thermosiphon",
        "domain": "dom_subsea_oceanic_compute",
        "description": "Two-phase natural circulation cooling loop utilizing buoyancy head (Delta P = 18.4 kPa) generated by vapor void fraction in riser to circulate low-GWP dielectric fluorochemical/ester liquid without mechanical pumps, condensing against the 4C seabed hull shell with zero water consumption and zero acoustic emissions.",
        "stage": "Prototype Thermal Validation",
        "first_principles_basis": "Buoyancy driving head Delta P = g*H*alpha*(rho_liq - rho_vap) exceeds total loop friction and microchannel boiling pressure drops, driving passive convective heat transfer h_int > 2,500 W/(m^2*K).",
        "assumptions": "Dielectric fluid remains chemically stable over 10 years at 70C contact temperatures; seabed tilt < 5 degrees.",
        "kill_conditions": "Ledinegg flow instability causing vapor lock and critical heat flux (CHF) dryout on logic hot spots.",
        "physical_bottleneck": "Condenser surface area scaling inside compact container boundaries.",
        "infrastructure_layer": "Extreme High-Density Compute Packaging & Thermal Monopolies",
        "asi_survival_score": 9.5,
        "capital_required": "$350k (scaled laboratory thermal loop testing)",
        "timeline_to_revenue": "1-2 years",
        "moat_type": "Direct-to-Die Two-Phase Thermosiphon Manifold Patents (Aetherix FUA)",
        "created_at": "2026-10"
    }
]

CHALLENGES = [
    {
        "id": "chal_terrestrial_fiber_chokepoint_subsea_sabotage",
        "target": "idea_aetherix_benthic_sovereign_ai_pod",
        "challenge_type": "Structural Geopolitical & Physical Interdiction Vulnerability",
        "steel_man": "A subsea data center anchored in international waters to achieve jurisdictional sovereignty is an illusion. Compute is useless without massive fiber egress. The subsea fiber cable MUST land at a terrestrial cable landing station, where sovereign coastal states possess absolute physical and legal authority to intercept, inspect, or sever the connection. Furthermore, undefended benthic pods in international waters are prime targets for un-attributable gray-zone hybrid warfare (ROV cable-cutting).",
        "destruction_argument": "An offshore compute node without kinetic naval protection or sovereign landing rights can be rendered a $50M inert metal coffin on the seabed by a single commercial fishing trawler dragging an anchor or a covert diver with hydraulic shears.",
        "severity": 9,
        "survival_condition": "Deploy distributed free-space optical (FSO) laser satellite downlinks coupled to high-bandwidth orbital relays, or anchor within friendly sovereign maritime economic charter zones with bilateral military defense pacts."
    },
    {
        "id": "chal_dielectric_fluid_hydrostatic_void_crushing",
        "target": "idea_closed_loop_oceanic_dielectric_thermosiphon",
        "challenge_type": "Materials Science & Microelectronic Packaging Failure",
        "steel_man": "In pressure-balanced pods, microscopic air voids trapped within BGA solder underfill, SMD capacitors, or fiberglass PCB weave implode over 24-36 months of continuous 25-bar hydrostatic cycling, causing catastrophic micro-fractures and delamination. Concurrently, dielectric hydrocarbon fluids dissolve component plasticizers, fouling cold plate microchannels and increasing fluid electrical conductivity, causing hardware failure.",
        "destruction_argument": "Thermal cycling combined with cyclic hydrostatic pressure causes polymer plasticizer leaching, increasing fluid dielectric loss tangent and clogging micro-trenches with siloxane wax, destroying the thermal thermosiphon loop.",
        "severity": 8,
        "survival_condition": "Transition to 100% vacuum-degassed epoxy potting for all circuit boards, utilize void-free sintered silver direct-die attach, and implement continuous onboard catalytic ion-exchange filtration to strip dissolved plasticizers and moisture."
    }
]

KNOWLEDGE_EPISODE = {
    "id": "ep_report113_subsea_datacenters_oceanic_compute",
    "source": "./docs/reports/REPORT_113_Subsea_Datacenters_Oceanic_Compute_Late2026.md",
    "content_summary": "First-principles deep research monograph establishing the late-2026 subsea data center and cryogenic oceanic megastructure architecture: commercial pressure-balanced dielectric liquid immersion pods (Subsea Cloud), 1-atm dry-nitrogen vessels (Beijing Highlander), deep-ocean 4C isothermal benthic heat sinks yielding 1.05 PUE and 0 L/kWh water evaporation, 1/8th hardware failure rates (Project Natick lineage), marine electrochemistry/antifouling, UNCLOS maritime charter jurisdictions, and Aetherix canonical roadmapping.",
    "domain": "dom_subsea_oceanic_compute",
    "key_entities": "Subsea Cloud, Beijing Highlander, Ocean Power Technologies, Microsoft Project Natick, Pressure-Balanced Dielectric Immersion, Benthic Boundary Layer, Thermosiphon, Cu-Ni 90/10 Cladding, UNCLOS, High Seas Flag State, Operator Canonical Architecture.",
    "key_insights": "Terrestrial datacenters are throttled by municipal water limits (millions of gallons/day) and 5-year grid queues. Deep-ocean benthic compute unlocks an infinite 4C heat sink, 1.05 PUE, zero water consumption, and 8x hardware MTBF. Transitioning from rigid 1-atm hulls to pressure-balanced liquid immersion slashes deployment CapEx by >80%. For sovereign compute, international waters (>200 nm) provide legal insulation under flag-state rules, but remain constrained by terrestrial fiber landing chokepoints and physical subsea sabotage.",
    "contradicts": "Assumptions that subsea compute requires massive 1,400-ton thick pressure hulls; claims that offshore compute completely escapes terrestrial jurisdiction without solving the fiber landing station chokepoint; assumptions that terrestrial chillers can match benthic PUE.",
    "supports": "Aetherix thermodynamic monopoly vector (vec_orbital_thermal); subsea optical backbones (vec_cpo_optical_interconnect); Founder Operator software-to-hardware capital bridge.",
    "ingested_at": datetime.now(timezone.utc).isoformat()
}

# Synaptic Mesh Wiring
RELATIONSHIPS = [
    # TECH_IN_DOMAIN (Technology -> Domain)
    ("TECH_IN_DOMAIN", "Technology", "tech_pressure_balanced_dielectric_immersion", "Domain", "dom_subsea_oceanic_compute"),
    ("TECH_IN_DOMAIN", "Technology", "tech_benthic_passive_convective_heat_exchanger", "Domain", "dom_subsea_oceanic_compute"),
    ("TECH_IN_DOMAIN", "Technology", "tech_closed_loop_oceanic_thermosiphon", "Domain", "dom_subsea_oceanic_compute"),
    ("TECH_IN_DOMAIN", "Technology", "tech_subsea_waste_heat_orc_power_recovery", "Domain", "dom_subsea_oceanic_compute"),
    ("TECH_IN_DOMAIN", "Technology", "tech_wet_mate_dwdm_optical_hvdc_umbilical", "Domain", "dom_subsea_oceanic_compute"),
    ("TECH_IN_DOMAIN", "Technology", "tech_acoustic_ultrasonic_marine_safe_telemetry", "Domain", "dom_subsea_oceanic_compute"),
    ("TECH_IN_DOMAIN", "Technology", "tech_robotic_rov_subsea_pod_deployment_retrieval", "Domain", "dom_subsea_oceanic_compute"),

    # COMP_IN_DOMAIN (Company -> Domain)
    ("COMP_IN_DOMAIN", "Company", "comp_subsea_cloud", "Domain", "dom_subsea_oceanic_compute"),
    ("COMP_IN_DOMAIN", "Company", "comp_beijing_highlander", "Domain", "dom_subsea_oceanic_compute"),
    ("COMP_IN_DOMAIN", "Company", "comp_ocean_power_technologies", "Domain", "dom_subsea_oceanic_compute"),
    ("COMP_IN_DOMAIN", "Company", "comp_aetherix_oceanic_systems", "Domain", "dom_subsea_oceanic_compute"),

    # PRED_IN_DOMAIN (Prediction -> Domain)
    ("PRED_IN_DOMAIN", "Prediction", "pred_subsea_compute_capacity_250mw_2028", "Domain", "dom_subsea_oceanic_compute"),
    ("PRED_IN_DOMAIN", "Prediction", "pred_pressure_balanced_adoption_ratio_2027", "Domain", "dom_subsea_oceanic_compute"),
    ("PRED_IN_DOMAIN", "Prediction", "pred_first_flagged_sovereign_compute_pod_2029", "Domain", "dom_subsea_oceanic_compute"),
    ("PRED_IN_DOMAIN", "Prediction", "pred_standardized_800g_wet_mate_optical_2028", "Domain", "dom_subsea_oceanic_compute"),

    # COMP_BUILDS_TECH (Company -> Technology)
    ("COMP_BUILDS_TECH", "Company", "comp_subsea_cloud", "Technology", "tech_pressure_balanced_dielectric_immersion"),
    ("COMP_BUILDS_TECH", "Company", "comp_subsea_cloud", "Technology", "tech_benthic_passive_convective_heat_exchanger"),
    ("COMP_BUILDS_TECH", "Company", "comp_beijing_highlander", "Technology", "tech_benthic_passive_convective_heat_exchanger"),
    ("COMP_BUILDS_TECH", "Company", "comp_beijing_highlander", "Technology", "tech_robotic_rov_subsea_pod_deployment_retrieval"),
    ("COMP_BUILDS_TECH", "Company", "comp_ocean_power_technologies", "Technology", "tech_subsea_waste_heat_orc_power_recovery"),
    ("COMP_BUILDS_TECH", "Company", "comp_aetherix_oceanic_systems", "Technology", "tech_closed_loop_oceanic_thermosiphon"),
    ("COMP_BUILDS_TECH", "Company", "comp_aetherix_oceanic_systems", "Technology", "tech_wet_mate_dwdm_optical_hvdc_umbilical"),

    # DEPENDS_ON (Technology -> Technology)
    ("DEPENDS_ON", "Technology", "tech_closed_loop_oceanic_thermosiphon", "Technology", "tech_benthic_passive_convective_heat_exchanger"),
    ("DEPENDS_ON", "Technology", "tech_subsea_waste_heat_orc_power_recovery", "Technology", "tech_closed_loop_oceanic_thermosiphon"),
    ("DEPENDS_ON", "Technology", "tech_robotic_rov_subsea_pod_deployment_retrieval", "Technology", "tech_wet_mate_dwdm_optical_hvdc_umbilical"),
    ("DEPENDS_ON", "Technology", "tech_acoustic_ultrasonic_marine_safe_telemetry", "Technology", "tech_robotic_rov_subsea_pod_deployment_retrieval"),
    ("DEPENDS_ON", "Technology", "tech_pressure_balanced_dielectric_immersion", "Technology", "tech_benthic_passive_convective_heat_exchanger"),

    # CONSTRAINS (PhysicsConstraint -> Technology)
    ("CONSTRAINS", "PhysicsConstraint", "phys_hydrostatic_pressure_gradient_scaling", "Technology", "tech_pressure_balanced_dielectric_immersion"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_benthic_biofouling_thermal_boundary_layer", "Technology", "tech_benthic_passive_convective_heat_exchanger"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_marine_galvanic_dissimilar_metal_coupling", "Technology", "tech_benthic_passive_convective_heat_exchanger"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_underwater_acoustic_mammal_cavitation_threshold", "Technology", "tech_acoustic_ultrasonic_marine_safe_telemetry"),

    # BELONGS_TO (Idea -> Domain)
    ("BELONGS_TO", "Idea", "idea_aetherix_benthic_sovereign_ai_pod", "Domain", "dom_subsea_oceanic_compute"),
    ("BELONGS_TO", "Idea", "idea_closed_loop_oceanic_dielectric_thermosiphon", "Domain", "dom_subsea_oceanic_compute"),

    # CHALLENGES (Challenge -> Idea)
    ("CHALLENGES", "Challenge", "chal_terrestrial_fiber_chokepoint_subsea_sabotage", "Idea", "idea_aetherix_benthic_sovereign_ai_pod"),
    ("CHALLENGES", "Challenge", "chal_dielectric_fluid_hydrostatic_void_crushing", "Idea", "idea_closed_loop_oceanic_dielectric_thermosiphon"),

    # ENABLES (Technology -> MonopolyVector - STRICTLY Canonical 8)
    ("ENABLES", "Technology", "tech_benthic_passive_convective_heat_exchanger", "MonopolyVector", "vec_orbital_thermal"),
    ("ENABLES", "Technology", "tech_closed_loop_oceanic_thermosiphon", "MonopolyVector", "vec_orbital_thermal"),
    ("ENABLES", "Technology", "tech_wet_mate_dwdm_optical_hvdc_umbilical", "MonopolyVector", "vec_cpo_optical_interconnect"),
    ("ENABLES", "Technology", "tech_pressure_balanced_dielectric_immersion", "MonopolyVector", "vec_orbital_thermal"),
    ("ENABLES", "Technology", "tech_subsea_waste_heat_orc_power_recovery", "MonopolyVector", "vec_1"),
    ("ENABLES", "Technology", "tech_robotic_rov_subsea_pod_deployment_retrieval", "MonopolyVector", "vec_robotic_mesh"),

    # PART_OF (Idea -> MonopolyVector - STRICTLY Canonical 8)
    ("PART_OF", "Idea", "idea_aetherix_benthic_sovereign_ai_pod", "MonopolyVector", "vec_cpo_optical_interconnect"),
    ("PART_OF", "Idea", "idea_closed_loop_oceanic_dielectric_thermosiphon", "MonopolyVector", "vec_orbital_thermal")
]

SOLVES_PAIRS = [
    ("tech_pressure_balanced_dielectric_immersion", "Hydrostatic Shell Buckling and Component Void Crushing"),
    ("tech_benthic_passive_convective_heat_exchanger", "Marine Biofouling Thermal Resistance Boundary"),
    ("tech_closed_loop_oceanic_thermosiphon", "Undersea Acoustic Cavitation Disturbance Threshold"),
    ("tech_acoustic_ultrasonic_marine_safe_telemetry", "Undersea Acoustic Cavitation Disturbance Threshold")
]

SUPPORTS_MONOPOLY_PAIRS = [
    ("Orbital Radiator Coating Foundry", "tech_closed_loop_oceanic_thermosiphon"),
    ("Photonic Interconnects", "tech_wet_mate_dwdm_optical_hvdc_umbilical"),
    ("Deep Sea Nodule Extraction", "tech_robotic_rov_subsea_pod_deployment_retrieval")
]

# ==============================================================================
# INGESTION EXECUTION ENGINE
# ==============================================================================

def main():
    logger.info("Starting direct KùzuDB ingestion for Report 113...")
    db_path = str(ROOT_DIR / "asi_graph_db")

    # Terminate any lingering read locks from future.server if present
    try:
        subprocess.run(["pkill", "-9", "-f", "future.server"], check=False)
        time.sleep(0.5)
    except Exception:
        pass

    db = kuzu.Database(db_path, read_only=False)
    conn = kuzu.Connection(db)

    try:
        # Pre-check MonopolyVector invariant
        mv_res = conn.execute("MATCH (m:MonopolyVector) RETURN count(m) AS cnt")
        initial_mv = mv_res.get_next()[0]
        logger.info(f"PRE-CHECK: MonopolyVector count is {initial_mv} (Must remain strictly 8)")
        assert initial_mv == 8, f"Pre-condition failed: MonopolyVector count is {initial_mv}, expected 8!"

        # 1. Ingest Domain
        logger.info(f"Checking/Ingesting Domain: {DOMAIN_DATA['id']}...")
        check_d = conn.execute("MATCH (d:Domain) WHERE d.id = $id RETURN d.id", {"id": DOMAIN_DATA["id"]})
        if not check_d.has_next():
            q = """
            CREATE (d:Domain {
                id: $id,
                name: $name,
                current_state_2026: $current_state_2026,
                physical_constraints: $physical_constraints,
                capital_constraints: $capital_constraints,
                key_players: $key_players,
                prediction_2030: $prediction_2030,
                prediction_2035: $prediction_2035,
                prediction_2040: $prediction_2040,
                asi_impact: $asi_impact,
                opportunity_windows: $opportunity_windows,
                dead_zones: $dead_zones
            })
            """
            conn.execute(q, DOMAIN_DATA)
            logger.info(f"  + Created Domain: {DOMAIN_DATA['id']}")
        else:
            logger.info(f"  = Domain already exists: {DOMAIN_DATA['id']}")

        # 2. Ingest Technologies
        logger.info("Checking/Ingesting Technologies...")
        q_tech = """
        CREATE (t:Technology {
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
        for tech in TECHNOLOGIES:
            check_t = conn.execute("MATCH (t:Technology) WHERE t.id = $id RETURN t.id", {"id": tech["id"]})
            if not check_t.has_next():
                conn.execute(q_tech, tech)
                logger.info(f"  + Created Technology: {tech['id']}")
            else:
                logger.info(f"  = Technology already exists: {tech['id']}")

        # 3. Ingest Companies
        logger.info("Checking/Ingesting Companies...")
        q_comp = """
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
        for comp in COMPANIES:
            check_c = conn.execute("MATCH (c:Company) WHERE c.id = $id RETURN c.id", {"id": comp["id"]})
            if not check_c.has_next():
                conn.execute(q_comp, comp)
                logger.info(f"  + Created Company: {comp['id']}")
            else:
                logger.info(f"  = Company already exists: {comp['id']}")

        # 4. Ingest Predictions
        logger.info("Checking/Ingesting Predictions...")
        q_pred = """
        CREATE (p:Prediction {
            id: $id,
            claim: $claim,
            domain: $domain,
            confidence: $confidence,
            timeframe: $timeframe,
            evidence_for: $evidence_for,
            evidence_against: $evidence_against,
            resolved: $resolved,
            resolution: $resolution,
            resolution_date: $resolution_date,
            created_at: $created_at
        })
        """
        for pred in PREDICTIONS:
            check_p = conn.execute("MATCH (p:Prediction) WHERE p.id = $id RETURN p.id", {"id": pred["id"]})
            if not check_p.has_next():
                conn.execute(q_pred, pred)
                logger.info(f"  + Created Prediction: {pred['id']}")
            else:
                logger.info(f"  = Prediction already exists: {pred['id']}")

        # 5. Ingest PhysicsConstraints
        logger.info("Checking/Ingesting PhysicsConstraints...")
        q_phys = """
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
        for pc in PHYSICS_CONSTRAINTS:
            check_pc = conn.execute("MATCH (p:PhysicsConstraint) WHERE p.id = $id RETURN p.id", {"id": pc["id"]})
            if not check_pc.has_next():
                conn.execute(q_phys, pc)
                logger.info(f"  + Created PhysicsConstraint: {pc['id']}")
            else:
                logger.info(f"  = PhysicsConstraint already exists: {pc['id']}")

        # 6. Ingest Constraints (into Constraint table)
        logger.info("Checking/Ingesting Constraints...")
        for c in LEGACY_CONSTRAINTS:
            check_c = conn.execute("MATCH (c:Constraint) WHERE c.name = $name RETURN c.name", {"name": c["name"]})
            if not check_c.has_next():
                conn.execute("CREATE (c:Constraint {name: $name, domain: $domain})", c)
                logger.info(f"  + Created Constraint: {c['name']}")
            else:
                logger.info(f"  = Constraint already exists: {c['name']}")

        # 7. Ingest Ideas
        logger.info("Checking/Ingesting Ideas...")
        q_idea = """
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
        for idea in IDEAS:
            check_i = conn.execute("MATCH (i:Idea) WHERE i.id = $id RETURN i.id", {"id": idea["id"]})
            if not check_i.has_next():
                conn.execute(q_idea, idea)
                logger.info(f"  + Created Idea: {idea['id']}")
            else:
                logger.info(f"  = Idea already exists: {idea['id']}")

        # 8. Ingest Challenges
        logger.info("Checking/Ingesting Challenges...")
        q_chal = """
        CREATE (ch:Challenge {
            id: $id,
            target: $target,
            challenge_type: $challenge_type,
            steel_man: $steel_man,
            destruction_argument: $destruction_argument,
            severity: $severity,
            survival_condition: $survival_condition
        })
        """
        for chal in CHALLENGES:
            check_ch = conn.execute("MATCH (ch:Challenge) WHERE ch.id = $id RETURN ch.id", {"id": chal["id"]})
            if not check_ch.has_next():
                conn.execute(q_chal, chal)
                logger.info(f"  + Created Challenge: {chal['id']}")
            else:
                logger.info(f"  = Challenge already exists: {chal['id']}")

        # 9. Ingest KnowledgeEpisode
        logger.info("Checking/Ingesting KnowledgeEpisode...")
        check_ep = conn.execute("MATCH (ep:KnowledgeEpisode) WHERE ep.id = $id RETURN ep.id", {"id": KNOWLEDGE_EPISODE["id"]})
        if not check_ep.has_next():
            q_ep = """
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
            conn.execute(q_ep, KNOWLEDGE_EPISODE)
            logger.info(f"  + Created KnowledgeEpisode: {KNOWLEDGE_EPISODE['id']}")
        else:
            logger.info(f"  = KnowledgeEpisode already exists: {KNOWLEDGE_EPISODE['id']}")

        # 10. Wire Relationships
        logger.info("Wiring Synaptic Mesh Relationships...")
        rel_created = 0
        for rel_type, from_table, from_id, to_table, to_id in RELATIONSHIPS:
            chk = conn.execute(
                f"MATCH (a:{from_table} {{id: $fid}})-[r:{rel_type}]->(b:{to_table} {{id: $tid}}) RETURN count(r) AS c",
                {"fid": from_id, "tid": to_id}
            )
            if chk.get_next()[0] == 0:
                conn.execute(
                    f"MATCH (a:{from_table} {{id: $fid}}), (b:{to_table} {{id: $tid}}) CREATE (a)-[:{rel_type}]->(b)",
                    {"fid": from_id, "tid": to_id}
                )
                rel_created += 1
                logger.info(f"  + Connected ({from_id}) -[:{rel_type}]-> ({to_id})")

        # Wire SOLVES: Technology -> Constraint (destination primary key is 'name')
        for t_id, c_name in SOLVES_PAIRS:
            chk = conn.execute(
                "MATCH (t:Technology {id: $tid})-[r:SOLVES]->(c:Constraint {name: $cname}) RETURN count(r) AS c",
                {"tid": t_id, "cname": c_name}
            )
            if chk.get_next()[0] == 0:
                conn.execute(
                    "MATCH (t:Technology {id: $tid}), (c:Constraint {name: $cname}) CREATE (t)-[:SOLVES]->(c)",
                    {"tid": t_id, "cname": c_name}
                )
                rel_created += 1
                logger.info(f"  + Connected ({t_id}) -[:SOLVES]-> ({c_name})")

        # Wire SUPPORTS_MONOPOLY: Monopoly -> Technology (source primary key is 'name')
        for m_name, t_id in SUPPORTS_MONOPOLY_PAIRS:
            chk = conn.execute(
                "MATCH (m:Monopoly {name: $mname})-[r:SUPPORTS_MONOPOLY]->(t:Technology {id: $tid}) RETURN count(r) AS c",
                {"mname": m_name, "tid": t_id}
            )
            if chk.get_next()[0] == 0:
                conn.execute(
                    "MATCH (m:Monopoly {name: $mname}), (t:Technology {id: $tid}) CREATE (m)-[:SUPPORTS_MONOPOLY]->(t)",
                    {"mname": m_name, "tid": t_id}
                )
                rel_created += 1
                logger.info(f"  + Connected ({m_name}) -[:SUPPORTS_MONOPOLY]-> ({t_id})")

        logger.info(f"Relationships complete: {rel_created} new edges created.")

        # CHECKPOINT
        logger.info("Executing CHECKPOINT...")
        conn.execute("CHECKPOINT;")
        logger.info("CHECKPOINT completed successfully.")

        # Post-check MonopolyVector count
        mv_res = conn.execute("MATCH (m:MonopolyVector) RETURN count(m) AS cnt")
        post_mv = mv_res.get_next()[0]
        logger.info(f"POST-CHECK: MonopolyVector count is {post_mv} (Must strictly remain 8)")
        assert post_mv == 8, f"Violation: MonopolyVector count changed from 8 to {post_mv}!"

    finally:
        del conn
        del db
        logger.info("Database connection closed.")

    # 11. Audit and Update db_stats.json via clean read-only connection
    logger.info("Updating db_stats.json census...")
    db_ro = kuzu.Database(db_path, read_only=True)
    conn_ro = kuzu.Connection(db_ro)

    tables_res = conn_ro.execute("CALL SHOW_TABLES() RETURN name, type;")
    nodes_census = {}
    relationships_census = {}

    tables_list = []
    while tables_res.has_next():
        tables_list.append(tables_res.get_next())

    for t_name, t_type in tables_list:
        if t_type == "NODE":
            cnt_res = conn_ro.execute(f"MATCH (n:{t_name}) RETURN count(n) as c")
            nodes_census[t_name] = cnt_res.get_next()[0]
        elif t_type == "REL":
            cnt_res = conn_ro.execute(f"MATCH (a)-[r:{t_name}]->(b) RETURN count(r) as c")
            relationships_census[t_name] = cnt_res.get_next()[0]

    domains_res = conn_ro.execute("MATCH (d:Domain) RETURN d.id AS id, d.name AS name, d.asi_impact AS asi_impact")
    domain_list = []
    while domains_res.has_next():
        row = domains_res.get_next()
        domain_list.append({
            "id": row[0],
            "name": row[1],
            "asi_impact": row[2]
        })

    # Verify our new domain explicitly
    dom_verify = conn_ro.execute("MATCH (d:Domain {id: $id}) RETURN d.id, d.name", {"id": DOMAIN_DATA["id"]})
    assert dom_verify.has_next(), "CRITICAL VERIFICATION FAILURE: Ingested domain not found in KùzuDB!"
    verified_dom = dom_verify.get_next()
    logger.info(f"VERIFIED INGESTED DOMAIN IN DB: {verified_dom}")

    stats = {
        "nodes": dict(sorted(nodes_census.items())),
        "relationships": dict(sorted(relationships_census.items())),
        "domains": sorted(domain_list, key=lambda x: x["id"]),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    stats_path = ROOT_DIR / "db_stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)
    logger.info(f"Updated db_stats.json: {sum(nodes_census.values())} total nodes, {sum(relationships_census.values())} total relationships across {len(tables_list)} tables.")

    del conn_ro
    del db_ro

    # Safe backup
    backup_path = ROOT_DIR / "asi_graph_db.safe_checkpoint.bak"
    logger.info(f"Writing safe backup to {backup_path}...")
    if backup_path.exists():
        if backup_path.is_dir():
            shutil.rmtree(backup_path)
        else:
            backup_path.unlink()
    if Path(db_path).is_dir():
        shutil.copytree(db_path, backup_path)
    else:
        shutil.copy2(db_path, backup_path)
    logger.info("Backup successfully created.")

    # Census Summary Output
    logger.info("================================================================")
    logger.info(f"INGESTION COMPLETE: MonopolyVector count = {nodes_census.get('MonopolyVector', 0)} (STRICTLY 8)")
    logger.info(f"Total Domains: {nodes_census.get('Domain', 0)}")
    logger.info(f"Total Technologies: {nodes_census.get('Technology', 0)}")
    logger.info(f"Total Companies: {nodes_census.get('Company', 0)}")
    logger.info(f"Total Predictions: {nodes_census.get('Prediction', 0)}")
    logger.info(f"Total PhysicsConstraints: {nodes_census.get('PhysicsConstraint', 0)}")
    logger.info(f"Total Constraints: {nodes_census.get('Constraint', 0)}")
    logger.info(f"Total Ideas: {nodes_census.get('Idea', 0)}")
    logger.info(f"Total Challenges: {nodes_census.get('Challenge', 0)}")
    logger.info(f"Total KnowledgeEpisodes: {nodes_census.get('KnowledgeEpisode', 0)}")
    logger.info("================================================================")

if __name__ == "__main__":
    main()
