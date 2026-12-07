#!/usr/bin/env python3
"""Ingestion Script: Report 109 - High-Temperature Superconducting (HTS) Magnets (REBCO) & Compact Commercial Fusion Tokamaks / Stellarators (Late 2026).

Directly connects to ./asi_graph_db in read_write mode with exponential backoff.
Adds:
- 1 Domain: dom_hts_compact_fusion
- 6 Technologies:
    * tech_20t_rebco_tape_winding_jointless_splice
    * tech_pulsed_magneto_inertial_d3he_compression
    * tech_3d_nonplanar_hts_stellarator_coils
    * tech_direct_inductive_faraday_energy_recapture
    * tech_capillary_liquid_lithium_divertor
    * tech_compact_tungsten_carbide_neutron_shielding
- 5 Companies:
    * comp_commonwealth_fusion_systems
    * comp_helion_energy
    * comp_type_one_energy
    * comp_tokamak_energy
    * comp_fujikura_hts
- 4 Predictions (with concrete resolution dates):
    * pred_sparc_q_greater_than_one_2028 (2028-12-31)
    * pred_helion_orion_commercial_delivery_2029 (2029-12-31)
    * pred_global_rebco_cost_sub_30_2027 (2027-12-31)
    * pred_type_one_infinity_one_first_plasma_2029 (2029-06-30)
- 4 PhysicsConstraints:
    * phys_lawson_criterion_net_electricity_q_eng
    * phys_lorentz_magnetic_hoop_stress_20t
    * phys_plasma_mhd_kink_ballooning_troyon_limit
    * phys_hts_slow_quench_propagation_nzpv
- 3 Constraints:
    * HTS REBCO Quench Localization and Delamination Wall
    * Scrape-Off Layer Extreme Heat Flux (>20 MW/m²)
    * D-T 14.1 MeV Neutron Lattice Displacement Damage (dpa)
- 2 Ideas:
    * idea_aetherix_direct_drive_plasma_pulse_generator
    * idea_sovereign_compact_tokamak_gigawatt_compute
- 3 Challenges:
    * chal_hts_neutron_dpa_critical_current_degradation
    * chal_eich_sol_heat_flux_divertor_melting
    * chal_pulsed_frc_rotational_flute_instability
- 1 KnowledgeEpisode:
    * ep_report109_hts_commercial_fusion_late2026
- Relationships:
    * TECH_IN_DOMAIN (Technology -> Domain)
    * COMP_IN_DOMAIN (Company -> Domain)
    * PRED_IN_DOMAIN (Prediction -> Domain)
    * BELONGS_TO (Idea -> Domain)
    * COMP_BUILDS_TECH (Company -> Technology)
    * DEPENDS_ON (Technology -> Technology)
    * CONSTRAINS (PhysicsConstraint -> Technology)
    * CHALLENGES (Challenge -> Idea)
    * ENABLES (Technology -> MonopolyVector: vec_smr_power)
    * PART_OF (Idea -> MonopolyVector: vec_smr_power)
    * SOLVES (Technology -> Constraint)
    * SUPPORTS_MONOPOLY (Monopoly -> Technology)

Strictly verifies that MonopolyVector count remains EXACTLY 8.
"""

import sys
import os
import json
import time
import logging
import shutil
from pathlib import Path
from datetime import datetime, timezone
import kuzu

ROOT_DIR = Path(".")
DB_PATH = ROOT_DIR / "asi_graph_db"

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report109-fusion")

DOMAIN_DATA = {
    "id": "dom_hts_compact_fusion",
    "name": "High-Temperature Superconducting (HTS) Magnets (REBCO) & Compact Commercial Fusion Tokamaks / Stellarators",
    "current_state_2026": "2G-HTS REBCO (Rare-Earth Barium Copper Oxide) coated conductor industrialization exceeds 10,000 km/year, enabling 20+ Tesla magnetic fields at 15-20K. CFS completes SPARC 20T TF magnet installation in Devens MA targeting Q > 10; Helion Polaris validates 150 million °C D-T/D-D pulses and initiates D-3He compression with direct inductive Faraday energy recovery; Type One Energy advances Infinity One 3D non-planar HTS stellarator; Tokamak Energy tests Demo4 HTS spherical coils.",
    "physical_constraints": "Lorentz hoop stress (sigma = B^2 / 2*mu0) exceeding 750 MPa on coil casings; Eich Scrape-Off Layer heat flux width (lambda_q ~ B_pol^-1.19) driving unmitigated parallel heat flux >1.5 GW/m²; slow Normal Zone Propagation Velocity (v_NZPV ~ 1 mm/s) causing catastrophic local quench hot spots; fast neutron (14.1 MeV) displacement damage degrading REBCO critical current density.",
    "capital_constraints": "MOCVD/IBAD vacuum roll-to-roll thin film deposition reactor CapEx ($18-24 month machine lead times); precision cryogenic Inconel 718 structural forging; high-purity heavy rare earth (Gd, Y) chemical refining; high-voltage fast pulse capacitor bank supply chains.",
    "key_players": "Commonwealth Fusion Systems (CFS), Helion Energy, Type One Energy, Tokamak Energy, Fujikura Ltd., Shanghai Superconductor Technology (SST), SuperPower (Furukawa), MIT PSFC, Aetherix Fusion Power.",
    "prediction_2030": "At least two private commercial fusion facilities (CFS SPARC/ARC and Helion Orion) demonstrate net electricity generation (Q_eng > 1), inaugurating the commercial deployment of off-grid fusion power for industrial compute.",
    "prediction_2035": "Modular compact fusion cores (100-300 MWe) based on 20T REBCO magnets achieve levelized cost of electricity (LCOE) below $40/MWh, capturing over 25% of new hyperscaler datacenter power procurement globally.",
    "prediction_2040": "Factory-manufactured 3D non-planar HTS stellarators and direct-drive pulsed FRC reactors provide the foundational decentralized energy grid for terrestrial and orbital sovereign superintelligence clusters.",
    "asi_impact": "Foundational — breaks the terrestrial Energy Wall by providing gigawatt-scale, zero-carbon, non-intermittent, decentralized baseload power directly adjacent to sovereign AI compute enclaves, bypassing multi-year public grid interconnect queues.",
    "opportunity_windows": "Direct Faraday inductive energy conversion to datacenter HVDC busbars, non-insulated self-protecting REBCO coil winding topologies, capillary porous liquid lithium divertor armor, and roll-to-roll MOCVD artificial pinning center synthesis.",
    "dead_zones": "Low-temperature superconducting (LTS Nb3Sn/NbTi) civil-works monolithic tokamaks (ITER architecture); water-cooled solid copper magnets for steady-state baseload power; single-null solid tungsten divertors in compact 20T geometry without impurity radiative detachment."
}

TECHNOLOGIES = [
    {
        "id": "tech_20t_rebco_tape_winding_jointless_splice",
        "name": "20+ Tesla REBCO Coated Conductor Magnet Winding, VIPER Stacks & Sub-nΩ Splices",
        "domain": "dom_hts_compact_fusion",
        "trl": 7,
        "description": "High-temperature superconducting magnet fabrication utilizing biaxially textured 2G-HTS REBCO (YBCO/GdBCO) tape with artificial pinning centers (BaZrO3/BaHfO3 nanorods), operating at 15-20K in supercritical helium. Bundled into twisted stacked-tape VIPER cables supporting >40 kA operating current, generating 20.5T peak field on coil with demountable joint resistance <1 nΩ under 750 MPa mechanical casing wedging.",
        "physical_bottleneck": "Transverse c-axis tensile cleavage strength limit (sigma_peel < 30 MPa); slow quench normal zone propagation velocity (v_NZPV ~ 1 mm/s) causing undetected localized hot-spot burn-through.",
        "capital_bottleneck": "Reel-to-roll IBAD and MOCVD vacuum reactor manufacturing capacity; multi-kilometer Hastelloy C-276 ultra-smooth foil rolling lines.",
        "when_mature": "2027",
        "who_owns_it": "Commonwealth Fusion Systems / MIT PSFC / Fujikura / SuperPower",
        "opportunity_gap": "Collapses required fusion core volume by 40x (V ~ B^-4), shrinking net-energy tokamak major radius from 6.2m down to 1.85m.",
        "asi_acceleration": "Foundational — enables compact, factory-fabricated net-energy fusion reactors capable of powering sovereign compute clusters."
    },
    {
        "id": "tech_pulsed_magneto_inertial_d3he_compression",
        "name": "Pulsed Magneto-Inertial High-Beta FRC Compression & Supersonic Plasma Colliders",
        "domain": "dom_hts_compact_fusion",
        "trl": 6,
        "description": "Pulsed magneto-inertial fusion technology forming two counter-propagating Field-Reversed Configuration (FRC) plasmoids via theta-pinch coils, accelerating them inductively to >300 km/s, colliding them into a single merged high-beta (beta ~ 0.2-0.9) plasmoid, and compressing them via fast pulsed magnetic fields to >15 Tesla, reaching ion temperatures >150 million °C (>15 keV) in Deuterium-Helium-3 fuel mixtures.",
        "physical_bottleneck": "Rotational flute (n=2) and internal tilt instabilities during rapid magnetic compression; flux dissipation through resistive vessel walls.",
        "capital_bottleneck": "High-voltage fast-discharge low-inductance pulsed capacitor bank manufacturing and solid-state IGBT/thyristor switch arrays.",
        "when_mature": "2028",
        "who_owns_it": "Helion Energy",
        "opportunity_gap": "Eliminates steam turbine cycles entirely by burning predominantly aneutronic D-3He and harnessing direct plasma expansion work.",
        "asi_acceleration": "High — provides an ultracompact, low-neutron, direct-to-electric power module suitable for rapid deployment at server farms."
    },
    {
        "id": "tech_3d_nonplanar_hts_stellarator_coils",
        "name": "3D Non-Planar HTS Coils & Quasi-Isodynamic Disruption-Free Stellarators",
        "domain": "dom_hts_compact_fusion",
        "trl": 6,
        "description": "Modular 3D non-planar magnetic field coil geometry wound with flexible 2G-HTS REBCO conductors onto precision additive-manufactured structural shells. Produces an optimized quasi-isodynamic / quasi-axisymmetric magnetic confinement field that eliminates plasma current disruptions (Ip = 0) and operates in intrinsically steady-state conditions without external RF/neutral-beam current drive power.",
        "physical_bottleneck": "Multi-axis compound bending strain limits in REBCO tape; high-tolerance complex 3D coil winding metrology (<1 mm spatial deviation over 3m coils).",
        "capital_bottleneck": "Large-scale 5-axis robotic winding cells and high-strength cryogenic structural casting/printing tooling.",
        "when_mature": "2029",
        "who_owns_it": "Type One Energy Group / Max Planck IPP Heritage",
        "opportunity_gap": "Completely removes the risk of catastrophic tokamak current quench disruptions, runaway electron beams, and recirculating current-drive power penalties.",
        "asi_acceleration": "High — unlocks true 95%+ operational availability for uninterrupted baseload datacenter power."
    },
    {
        "id": "tech_direct_inductive_faraday_energy_recapture",
        "name": "Direct Inductive Faraday Plasma Expansion Energy Recapture (>85% Efficiency)",
        "domain": "dom_hts_compact_fusion",
        "trl": 6,
        "description": "Electromagnetic energy recovery system exploiting Faraday's Law of Induction (E = -dPhi/dt) where fusion plasma expansion pushes back against confining solenoidal magnetic fields. High-temperature charged particles do P*dV work on the magnetic flux, inducing high-voltage back-EMF directly into compression coils and returning electrical energy to capacitor banks and HVDC busbars with >85% round-trip conversion efficiency.",
        "physical_bottleneck": "Capacitive and inductive switching losses during high-frequency microsecond recovery pulses; plasma-wall neutral gas drag during expansion.",
        "capital_bottleneck": "Custom multi-megawatt solid-state bidirectional power conditioning hardware and wide-bandgap SiC/GaN fast converters.",
        "when_mature": "2028",
        "who_owns_it": "Helion Energy / Aetherix Fusion Power",
        "opportunity_gap": "Bypasses the entire Rankine/Brayton thermal cycle, cutting plant physical footprint by 70% and CapEx by 60%.",
        "asi_acceleration": "Foundational — permits direct coupling of fusion pulse energy to DC datacenter compute busbars."
    },
    {
        "id": "tech_capillary_liquid_lithium_divertor",
        "name": "Capillary Porous Liquid Lithium Divertor & Self-Healing Vapor Shield (>25 MW/m²)",
        "domain": "dom_hts_compact_fusion",
        "trl": 6,
        "description": "Plasma-facing heat exhaust component employing refractory tungsten/molybdenum capillary porous structures (pore radius 10-30 µm) continuously wetted with liquid lithium at 250-400°C. Exploits capillary action for passive, pump-free replenishment and evaporative lithium vapor shielding under transient ELMs, tolerating sustained heat fluxes >25 MW/m² while eliminating solid tungsten melting, recrystallization, and helium bubble fuzz.",
        "physical_bottleneck": "MHD drag on flowing liquid metal; maintaining stable wetting without lithium droplet splashing into the core plasma during transients.",
        "capital_bottleneck": "Ultra-pure chemical handling of molten lithium and tritium extraction loop processing equipment.",
        "when_mature": "2028",
        "who_owns_it": "Tokamak Energy / Princeton Plasma Physics Laboratory (PPPL) / Type One Energy",
        "opportunity_gap": "Solves the extreme Eich Scrape-Off Layer heat concentration bottleneck (lambda_q < 0.5 mm) in compact high-field fusion reactors.",
        "asi_acceleration": "Critical — prevents catastrophic divertor target burnout in high-duty-cycle commercial reactors."
    },
    {
        "id": "tech_compact_tungsten_carbide_neutron_shielding",
        "name": "High-Density Tungsten Carbide & Borated Stainless Steel Compact Neutron Shielding",
        "domain": "dom_hts_compact_fusion",
        "trl": 7,
        "description": "Sub-meter composite radiation shield positioned between the vacuum vessel and high-field HTS toroidal field coils. Utilizes dense sintered tungsten carbide (WC, density 15.6 g/cm³), borated water/hydride moderators, and low-activation austenitic steel to attenuate 14.1 MeV D-T fast neutron fluxes by six orders of magnitude over a 60-75 cm radial envelope, keeping REBCO lattice displacement damage below 0.05 dpa over a 10-year operational campaign.",
        "physical_bottleneck": "Radial build competition between shielding thickness, central solenoid flux capacity, and plasma minor radius; decay gamma heating in superconducting coils.",
        "capital_bottleneck": "Refractory tungsten powder metallurgy supply chains and precision EDM machining of complex curved shield sectors.",
        "when_mature": "2027",
        "who_owns_it": "Commonwealth Fusion Systems / Tokamak Energy / Plansee",
        "opportunity_gap": "Protects fragile REBCO perovskite lattice from critical current degradation without expanding machine major radius.",
        "asi_acceleration": "Moderate — guarantees multi-year continuous magnet longevity under full commercial D-T fusion burn."
    }
]

COMPANIES = [
    {
        "id": "comp_commonwealth_fusion_systems",
        "name": "Commonwealth Fusion Systems (CFS)",
        "domain": "dom_hts_compact_fusion",
        "vision": "Commercializing clean, limitless fusion power by combining high-field 20-Tesla REBCO superconducting magnets with proven tokamak plasma physics, demonstrating net energy on SPARC and deploying the 460 MWth ARC commercial power plant.",
        "infrastructure_layer": "Primary Nuclear Energy Generation & 2G-HTS Magnet Infrastructure",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "VIPER high-current HTS cable patent fortress, 20T TF magnet assembly validation, multi-thousand-km REBCO procurement contracts, and exclusive MIT PSFC technology licensing",
        "founder_leverage": "Tier-1 target for off-grid power purchase agreements and compute cluster co-location; primary benchmark for compact tokamak magnetics.",
        "terafab_relationship": "Terrestrial baseload provider for foundational semiconductor fab cleanrooms; technology baseline for high-field orbital plasma containment.",
        "capital_path": "Over $2 billion in venture and institutional capital (Breakthrough Energy Ventures, Temasek, Tiger Global, Eni) advancing SPARC assembly in Devens, MA.",
        "asi_survival": "Foundational — provides the dense, high-Q fusion power required to break the terrestrial energy ceiling for planetary AI compute.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_helion_energy",
        "name": "Helion Energy",
        "domain": "dom_hts_compact_fusion",
        "vision": "Building the world's first commercial fusion power plant utilizing pulsed magneto-inertial FRC compression and direct inductive Faraday electricity recovery, burning aneutronic Deuterium-Helium-3 fuel.",
        "infrastructure_layer": "Direct-Drive Electromagnetic Power Generation & Pulsed Plasma Infrastructure",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "Proprietary FRC formation, collision, and magnetic compression physics, in-situ D-D Helium-3 fuel breeding loop, and direct inductive energy recapture patents",
        "founder_leverage": "Strategic partner for direct-drive datacenter power topology; executed landmark 50 MWe fusion power purchase agreement with Microsoft.",
        "terafab_relationship": "Direct technological analog for high-efficiency pulsed electromagnetic launch and direct plasma energy conversion systems in orbit.",
        "capital_path": "$570 million Series E with $1.7 billion in milestone-based commitments led by Sam Altman; operating Polaris in Everett, WA.",
        "asi_survival": "Absolute — provides the highest-efficiency direct DC power path to feed gigawatt-scale sovereign compute clusters without steam plants.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_type_one_energy",
        "name": "Type One Energy Group",
        "domain": "dom_hts_compact_fusion",
        "vision": "Deploying optimized 3D non-planar HTS stellarators (Project Infinity) to deliver disruption-free, steady-state baseload fusion electricity without plasma current recirculating power penalties.",
        "infrastructure_layer": "Steady-State Stellarator Energy Generation & 3D Magnetics",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "Advanced quasi-isodynamic stellarator magnetic design algorithms, modular 3D non-planar HTS coil winding IP, and TVA Bull Run site license",
        "founder_leverage": "Exemplifies disruption-free continuous baseload architecture; key counter-party for long-term uninterrupted server farm power.",
        "terafab_relationship": "Stellarator non-planar magnetic field design principles translate directly into complex magnetic shielding geometries for deep-space habitats.",
        "capital_path": "$200+ million Series B co-led by Breakthrough Energy Ventures and Clutterbuck Capital, building Infinity One at TVA Bull Run site in Tennessee.",
        "asi_survival": "High — guarantees 95%+ operational uptime for critical AI inference infrastructure without tokamak disruption risks.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_tokamak_energy",
        "name": "Tokamak Energy",
        "domain": "dom_hts_compact_fusion",
        "vision": "Pioneering commercial fusion through compact spherical tokamaks (ST40, ST-E1) combining tight aspect ratio physics with high-field REBCO superconducting magnets developed via TE Magnetics.",
        "infrastructure_layer": "Spherical Tokamak & Commercial HTS Magnetics Subsystems",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "World-record spherical tokamak ion temperatures (>100M °C in ST40), Demo4 extreme-field REBCO pancake coil validation, and TE Magnetics commercial arm",
        "founder_leverage": "Specialist supplier and physics benchmark for high-field spherical center-post engineering and liquid metal divertor test campaigns.",
        "terafab_relationship": "Compact spherical magnet geometries provide lightweight, high-flux coils for spaceborne magnetoplasmadynamic thrusters.",
        "capital_path": "Over $250 million private and UK/US government funding; commercializing HTS magnet modules via TE Magnetics.",
        "asi_survival": "High — provides an alternate high-beta compact geometry with self-sustaining bootstrap current.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_fujikura_hts",
        "name": "Fujikura Ltd. (Superconductor Division)",
        "domain": "dom_hts_compact_fusion",
        "vision": "Mass-manufacturing industrial-grade 2G-HTS REBCO coated conductors with world-leading mechanical strength and in-field critical current performance for commercial fusion and power grids.",
        "infrastructure_layer": "Raw Superconducting Metallurgy & Precision Thin Film Manufacturing",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "Proprietary roll-to-roll IBAD-MgO buffer and PLD GdBCO thin-film deposition lines yielding >1,200 MPa tensile strength coated conductor tapes",
        "founder_leverage": "Primary supply chain vendor for 2G-HTS tape; monitor CapEx expansions to identify conductor pricing bottoms for Aetherix hardware procurement.",
        "terafab_relationship": "Critical supplier of superconducting tape for high-energy orbital magnetic shielding and mass-driver accelerators.",
        "capital_path": "Public Japanese conglomerate (TYO: 5803); deployed ¥5.6 billion in 2026 to scale HTS capacity toward 8,000 km/year.",
        "asi_survival": "High — upstream metallurgical supplier upon which the entire magnetic confinement fusion revolution depends.",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

PREDICTIONS = [
    {
        "id": "pred_sparc_q_greater_than_one_2028",
        "claim": "By 2028-12-31, Commonwealth Fusion Systems' SPARC tokamak will achieve net fusion energy gain (Q > 1, targeting Q >= 9-11 with >100 MWth fusion output) during Deuterium-Tritium operations.",
        "domain": "dom_hts_compact_fusion",
        "confidence": 0.88,
        "timeframe": "2028-12-31",
        "evidence_for": "18 production-grade 20T TF coils manufactured and validated; tokamak assembly over 80% complete in Devens, MA; robust empirical support for high-field IPB98(y,2) confinement scaling.",
        "evidence_against": "Divertor Scrape-Off Layer heat exhaust melting during high-power flattop; unexpected edge localized mode (ELM) impurity flaking; cryostat vacuum leaks.",
        "resolved": False,
        "resolution": "Pending 2028 D-T campaign results.",
        "resolution_date": "2028-12-31",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "pred_helion_orion_commercial_delivery_2029",
        "claim": "By 2029-12-31, Helion Energy will commission the Orion commercial demonstration plant and export at least 10 MWe of net electricity to a dedicated datacenter or grid node under its Microsoft PPA.",
        "domain": "dom_hts_compact_fusion",
        "confidence": 0.75,
        "timeframe": "2029-12-31",
        "evidence_for": "Polaris prototype validated 150 million °C D-T operations in early 2026; direct Faraday inductive recapture bypasses steam turbine balance-of-plant construction delays.",
        "evidence_against": "Transition to D-3He requires significantly higher ignition Lawson parameters; internal FRC rotational and tilt instabilities at multi-megawatt pulse repetition rates; in-situ He-3 breeding yield delays.",
        "resolved": False,
        "resolution": "Pending 2029 Orion commissioning.",
        "resolution_date": "2029-12-31",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "pred_global_rebco_cost_sub_30_2027",
        "claim": "By 2027-12-31, global commercial 2G-HTS REBCO coated conductor pricing will drop below $30/kA-m (measured at 77K self-field, corresponding to <$60/kA-m at 20K, 20T) as global production capacity crosses 15,000 km/year.",
        "domain": "dom_hts_compact_fusion",
        "confidence": 0.92,
        "timeframe": "2027-12-31",
        "evidence_for": "Shanghai Superconductor Phase II online and Phase III filed; Fujikura ¥5.6B capacity expansion; wide-web slitting automation reducing per-meter precursor waste.",
        "evidence_against": "Rare earth (Gadolinium/Yttrium) supply disruptions or export quotas; specialized Hastelloy C-276 cold-rolling precision bottlenecks.",
        "resolved": False,
        "resolution": "Pending late 2027 conductor price survey.",
        "resolution_date": "2027-12-31",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "pred_type_one_infinity_one_first_plasma_2029",
        "claim": "By 2029-06-30, Type One Energy will complete construction and achieve first plasma on the Infinity One stellarator at the TVA Bull Run site, validating 3D non-planar HTS coil steady-state confinement.",
        "domain": "dom_hts_compact_fusion",
        "confidence": 0.81,
        "timeframe": "2029-06-30",
        "evidence_for": "Series B fully funded ($200M); Tennessee fusion-specific byproduct material license granted; proven quasi-isodynamic physics baseline from W7-X.",
        "evidence_against": "Manufacturing tolerances on 3D non-planar HTS coils exceed 1 mm error thresholds; supply chain delays on cryogenic vacuum vessels.",
        "resolved": False,
        "resolution": "Pending 2029 first plasma milestone.",
        "resolution_date": "2029-06-30",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_lawson_criterion_net_electricity_q_eng",
        "constraint_name": "Lawson Triple Product Criterion for Net Electricity (Q_eng > 1)",
        "domain": "dom_hts_compact_fusion",
        "law": "The Lawson triple product must satisfy n_e * T_i * tau_E >= 3e21 keV*s*m^-3 for D-T ignition. For net electrical power generation, engineering breakeven requires Q_eng = P_elec_gross / P_elec_recirculating > 1.0, where P_elec_gross = eta_thermal * (P_fusion + P_heat) and P_elec_recirculating = P_heat / eta_inj + P_cryo + P_pumps + P_balance.",
        "current_limit": "SPARC design target Q = 10 (thermal); JET record Q ~ 0.33; ST40 achieved T_i > 8.6 keV but low triple product.",
        "theoretical_limit": "Self-sustaining thermonuclear ignition where Q -> infinity, eliminating auxiliary heating recirculating power entirely.",
        "gap_opportunity": "High-field REBCO magnets boost confinement tau_E and plasma current density, crossing the Lawson threshold within a compact 1.85m core."
    },
    {
        "id": "phys_lorentz_magnetic_hoop_stress_20t",
        "constraint_name": "Lorentz Force Magnetic Hoop Stress Scaling (sigma = B^2 / 2*mu0)",
        "domain": "dom_hts_compact_fusion",
        "law": "Magnetic pressure scales quadratically with field strength: p_mag = B^2 / (2*mu0). At 20.0 Tesla, p_mag = 159.15 MPa. In a toroidal coil of radius r_c with structural casing thickness t_s, the resulting tensile hoop stress is sigma_hoop = (B^2 / 2*mu0) * (r_c / t_s), generating casing loads exceeding 750 MPa.",
        "current_limit": "Cryogenic structural limits of Inconel 718 (yield strength ~1,400 MPa at 20K) and 316LN stainless steel (yield strength ~1,000 MPa at 20K).",
        "theoretical_limit": "Theoretical interatomic cohesive tensile limit of structural superalloys (~3-5 GPa).",
        "gap_opportunity": "Precision D-shaped bending-free coil profiles and high-modulus cryogenic steel tie-plates distribute tension uniformly, allowing safe containment of 20T fields."
    },
    {
        "id": "phys_plasma_mhd_kink_ballooning_troyon_limit",
        "constraint_name": "Plasma Magnetohydrodynamic (MHD) Troyon Beta & Kink Disruption Limits",
        "domain": "dom_hts_compact_fusion",
        "law": "Tokamak plasma pressure is bounded by the Troyon normalized beta limit beta_N = beta_T * (a*B0 / Ip) <= 2.8 - 3.5. External kink instabilities mandate safety factor q_95 >= 3.0, and density is capped by the Greenwald limit n_G = Ip / (pi*a^2). Violations trigger catastrophic sub-millisecond major current quench disruptions.",
        "current_limit": "Conventional tokamaks limited to beta_T ~ 3-5%; spherical tokamaks achieve beta_T ~ 15-25% but face center-post space constraints.",
        "theoretical_limit": "Infinite-aspect-ratio optimized quasi-isodynamic stellarators with zero net plasma current (Ip = 0), completely eliminating current-driven disruptions.",
        "gap_opportunity": "Transitioning to 3D non-planar HTS stellarator coils (Type One) bypasses current-driven disruptions, while 20T fields permit higher absolute density under the Greenwald cap."
    },
    {
        "id": "phys_hts_slow_quench_propagation_nzpv",
        "constraint_name": "HTS Extremely Slow Normal Zone Propagation Velocity (v_NZPV ~ 1 mm/s)",
        "domain": "dom_hts_compact_fusion",
        "law": "Normal Zone Propagation Velocity scales inversely with volumetric heat capacity: v_NZPV ~ (J / C_p) * sqrt(k*rho / (T_c - T_op)). Because C_p at 20K is 50-100x higher than at 4.2K, v_NZPV in REBCO is 0.5-5.0 mm/s (compared to 1-20 m/s in LTS), preventing rapid quench detection and triggering localized burn-through before voltage drops trigger dump breakers.",
        "current_limit": "Conventional voltage-threshold quench detection fails to detect normal zones before local hot spots exceed 800°C and delaminate tape.",
        "theoretical_limit": "Intrinsic non-insulated (NI) or metal-insulated (MI) self-protecting turn-to-turn bypass conduction with fiber-optic distributed acoustic/thermal sensing.",
        "gap_opportunity": "Non-insulated winding topologies allow current to bypass resistive defects autonomously through coil turn contact resistance, preventing thermal runaway."
    }
]

CONSTRAINTS = [
    {
        "name": "HTS REBCO Quench Localization and Delamination Wall",
        "domain": "dom_hts_compact_fusion"
    },
    {
        "name": "Scrape-Off Layer Extreme Heat Flux (>20 MW/m²)",
        "domain": "dom_hts_compact_fusion"
    },
    {
        "name": "D-T 14.1 MeV Neutron Lattice Displacement Damage (dpa)",
        "domain": "dom_hts_compact_fusion"
    }
]

IDEAS = [
    {
        "id": "idea_aetherix_direct_drive_plasma_pulse_generator",
        "title": "Aetherix Direct-Drive Fusion Plasma Pulse to Sovereign Compute Busbar Topology",
        "domain": "dom_hts_compact_fusion",
        "description": "Direct electrical integration of a pulsed D-3He magneto-inertial FRC compression core with datacenter power architecture. Uses Faraday inductive recapture coils to deliver ±10 kV direct DC pulses into a solid-state supercapacitor buffer, stepping down directly to 48V/380V server rack busbars with >82% system net efficiency, completely eliminating the steam turbine hall, condenser cooling towers, and grid interconnect switchyards.",
        "stage": "Architecture Formulation & First-Principles Circuit Simulation",
        "first_principles_basis": "Faraday's Law E = -dPhi/dt; plasma expansion P*dV work converts directly to electrical potential against compression magnetic fields without intermediate thermodynamic Carnot heat cycles.",
        "assumptions": "Stable FRC formation at multi-hertz pulse repetition rates; low-neutron D-3He fuel cycle achieves engineering Q_eng > 1.",
        "kill_conditions": "Failure of FRC plasma to maintain closed field lines during high-frequency expansion; severe internal rotational mode tearing before expansion completes.",
        "physical_bottleneck": "Fast high-voltage solid-state SiC/GaN bidirectional switching latency and dielectric breakdown under microsecond pulsed dV/dt.",
        "infrastructure_layer": "Direct Datacenter Power Generation & Pulsed Electromagnetic Power Delivery",
        "asi_survival_score": 9.8,
        "capital_required": "$35M for sub-scale 10 MW pulsed test bench and high-voltage DC busbar converter prototype.",
        "timeline_to_revenue": "4 years (2030 deployment with pilot compute pods).",
        "moat_type": "FUA Patent Fortress on direct inductive pulse-to-datacenter DC-DC step-down conversion and supercapacitor buffer balancing topologies.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_sovereign_compact_tokamak_gigawatt_compute",
        "title": "Modular 200 MWe 20T REBCO Tokamak Modules for Off-Grid Hyperscaler AI Parks",
        "domain": "dom_hts_compact_fusion",
        "description": "Standardized, factory-fabricated 200 MWe high-field compact tokamak power units utilizing 20T REBCO magnets and liquid FLiBe blankets driving supercritical CO2 Brayton turbines. Sited directly on private sovereign land adjacent to 1-gigawatt AI training clusters, completely bypassing public utility interconnect queues, environmental transmission battles, and geopolitical energy supply disruption.",
        "stage": "Concept Design & Supply Chain Modeling",
        "first_principles_basis": "Fusion power density scales as B^4; 20T fields permit 200 MWe generation within an acre footprint, operating from kilograms of deuterium per year with zero operational CO2 emissions.",
        "assumptions": "SPARC validates Q > 10 in 2028; commercial REBCO tape cost falls below $20/kA-m by 2029; FLiBe tritium breeding ratio TBR > 1.10 achieved.",
        "kill_conditions": "Severe regulatory delays under NRC Part 30/50 fusion frameworks; inability to secure initial startup tritium inventories before self-breeding commences.",
        "infrastructure_layer": "Dedicated Sovereign AI Compute Energy Generation & Micro-Grid Infrastructure",
        "asi_survival_score": 9.5,
        "capital_required": "$400M per module after first-of-a-kind Nth-of-a-kind cost deflation.",
        "timeline_to_revenue": "5 years (2031 first power delivery).",
        "moat_type": "Sovereign land siting rights, proprietary FLiBe closed-loop thermal integration, and long-term REBCO supply procurement monopolies.",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

CHALLENGES = [
    {
        "id": "chal_hts_neutron_dpa_critical_current_degradation",
        "target": "idea_sovereign_compact_tokamak_gigawatt_compute",
        "challenge_type": "Materials Physics & Radiation Damage",
        "steel_man": "Continuous 14.1 MeV D-T neutron irradiation at fluences exceeding 3e22 n/m² creates atomic cascade displacement damage (dpa > 0.05) in the REBCO perovskite lattice, destroying superconducting transition temperature Tc, suppressing critical current Jc to zero, and embrittling the copper stabilizer. Shielding the inner TF coil leg requires >70 cm of dense tungsten carbide, which expands the tokamak central bore, destroys compactness, and forces major radius expansion that negates the 20T power density advantage.",
        "destruction_argument": "High-field tokamaks cannot remain compact while providing 10-year radiation lifetime for inner REBCO coils under D-T fusion conditions.",
        "severity": 9,
        "survival_condition": "Deploy demountable TF coil joints allowing periodic 3-5 year robotic cassette replacement of inner magnet legs, combined with optimized tungsten-boride high-density shields and in-situ 100°C thermal annealing to heal point defects."
    },
    {
        "id": "chal_eich_sol_heat_flux_divertor_melting",
        "target": "idea_sovereign_compact_tokamak_gigawatt_compute",
        "challenge_type": "Thermal Engineering & Plasma-Wall Interactions",
        "steel_man": "According to the Eich empirical scaling law, the Scrape-Off Layer heat exhaust width scales inversely with poloidal field (lambda_q ~ B_pol^-1.19). In a 20T compact tokamak with B_pol ~ 2.0 T, the SOL narrows to less than 0.35 mm, channeling >30 MW of core heat into parallel heat fluxes exceeding 1.5 GW/m². Even with grazing-angle geometry and magnetic flux expansion, peak surface loads exceed 25 MW/m², causing instant recrystallization, melting, and runaway high-Z tungsten sputtering that quenches the core plasma.",
        "destruction_argument": "Thermal exhaust physics physically prevents steady-state operation of compact high-field tokamaks regardless of magnet performance.",
        "severity": 9,
        "survival_condition": "Enforce 90%+ radiative divertor detachment using active feedback argon/nitrogen impurity seeding, coupled with self-replenishing capillary porous liquid lithium armor that provides vapor shielding during transient heat spikes."
    },
    {
        "id": "chal_pulsed_frc_rotational_flute_instability",
        "target": "idea_aetherix_direct_drive_plasma_pulse_generator",
        "challenge_type": "Plasma Physics & Magnetohydrodynamics",
        "steel_man": "High-beta Field-Reversed Configurations (FRCs) are intrinsically susceptible to the n=2 rotational flute instability driven by end-shorting ion spin-up, as well as the internal tilt mode. During the fast microsecond magnetic compression stage to 15 Tesla, these MHD instabilities grow faster than the compression timescale, tearing the closed magnetic boundary, dumping plasma energy into the coil walls, and quenching ion temperatures before D-3He ignition parameters can be attained.",
        "destruction_argument": "Pulsed FRC plasmas cannot survive the rapid magnetic compression required for direct Faraday inductive net energy gain.",
        "severity": 8,
        "survival_condition": "Implement multi-pole quadrupole magnetic stabilization fields and axial neutral beam ion injection to provide kinetic rotational stabilization, ensuring plasma stability throughout the compression and expansion stroke."
    }
]

KNOWLEDGE_EPISODE = {
    "id": "ep_report109_hts_commercial_fusion_late2026",
    "source": "./docs/reports/REPORT_109_HTS_Magnets_Commercial_Fusion_Late2026.md",
    "content_summary": "Exhaustive first-principles engineering monograph detailing late-2026 breakthroughs in 2G-HTS REBCO coated conductors (20+ Tesla at 15-20K), compact commercial tokamaks (CFS SPARC/ARC), pulsed magneto-inertial D-3He FRC systems with direct Faraday electricity recovery (Helion Polaris/Orion), 3D non-planar HTS stellarators (Type One Infinity One), and capillary porous liquid lithium divertors. Establishes the physical scaling laws (V ~ B^-4, Eich SOL width, Lorentz hoop stress) and integrates compact fusion as the sovereign baseload energy foundation for off-grid gigawatt ASI compute clusters.",
    "domain": "dom_hts_compact_fusion",
    "key_entities": "REBCO, Commonwealth Fusion Systems, SPARC, ARC, Helion Energy, Polaris, Type One Energy, Infinity One, Tokamak Energy, ST40, Fujikura, Shanghai Superconductor, VIPER Cable, Eich SOL Scaling, Lawson Criterion, Liquid Lithium Divertor, Aetherix Fusion Power, Operator Canonical Architecture.",
    "key_insights": "The 20-Tesla REBCO magnet revolution collapses commercial fusion core volume by 40x relative to low-temperature superconducting devices like ITER. Operating at 15-20K slashes cryogenic electrical refrigeration power by 5x over 4.2K liquid helium. Helion's pulsed FRC direct inductive recovery enables direct DC power extraction with >85% efficiency, bypassing the steam turbine entirely. For Founder Operator's sovereign compute roadmap, modular compact fusion breaks the 5-7 year utility grid queue, establishing an unbreachable energy moat for autonomous intelligence.",
    "contradicts": "Assumptions that fusion power requires multi-decade $30B+ civil works projects; assumptions that commercial fusion must rely on steam Rankine/Brayton thermal cycles; assumptions that tokamaks cannot protect high-field HTS coils from quench without large voltage drops.",
    "supports": "Aetherix energy infrastructure monopoly vector (vec_smr_power); autonomous sovereign off-grid compute viability; Operator's transition from algorithmic agent networks to physical thermodynamic energy assets.",
    "ingested_at": datetime.now(timezone.utc).isoformat()
}

def connect_with_retry(max_attempts=100, delay=0.2):
    for attempt in range(max_attempts):
        try:
            db = kuzu.Database(str(DB_PATH), read_only=False)
            conn = kuzu.Connection(db)
            return db, conn
        except Exception as e:
            if "lock" in str(e).lower() or "operation not permitted" in str(e).lower():
                time.sleep(delay)
            else:
                raise e
    raise TimeoutError(f"Could not acquire read-write lock on {DB_PATH} after {max_attempts} attempts.")

def main():
    logger.info("Opening read-write connection to KuzuDB with lock acquisition...")
    db, conn = connect_with_retry()
    logger.info("Successfully acquired write lock!")

    try:
        # Pre-check MonopolyVector count
        res = conn.execute("MATCH (m:MonopolyVector) RETURN count(m) AS c")
        pre_mv_count = res.get_next()[0]
        logger.info(f"PRE-CHECK: MonopolyVector count is {pre_mv_count} (must be strictly 8).")
        assert pre_mv_count == 8, f"Pre-check failed: MonopolyVector count is {pre_mv_count}, expected 8!"

        # 1. Ingest Domain
        logger.info("1. Ingesting Domain...")
        res = conn.execute("MATCH (d:Domain) WHERE d.id = $id RETURN d.id", {"id": DOMAIN_DATA["id"]})
        if not res.has_next():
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
        logger.info("2. Ingesting Technologies...")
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
            res = conn.execute("MATCH (t:Technology) WHERE t.id = $id RETURN t.id", {"id": tech["id"]})
            if not res.has_next():
                conn.execute(q_tech, tech)
                logger.info(f"  + Created Technology: {tech['id']}")
            else:
                logger.info(f"  = Technology already exists: {tech['id']}")

        # 3. Ingest Companies
        logger.info("3. Ingesting Companies...")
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
            res = conn.execute("MATCH (c:Company) WHERE c.id = $id RETURN c.id", {"id": comp["id"]})
            if not res.has_next():
                conn.execute(q_comp, comp)
                logger.info(f"  + Created Company: {comp['id']}")
            else:
                logger.info(f"  = Company already exists: {comp['id']}")

        # 4. Ingest Predictions
        logger.info("4. Ingesting Predictions...")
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
            res = conn.execute("MATCH (p:Prediction) WHERE p.id = $id RETURN p.id", {"id": pred["id"]})
            if not res.has_next():
                conn.execute(q_pred, pred)
                logger.info(f"  + Created Prediction: {pred['id']}")
            else:
                logger.info(f"  = Prediction already exists: {pred['id']}")

        # 5. Ingest PhysicsConstraints
        logger.info("5. Ingesting PhysicsConstraints...")
        q_pc = """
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
            res = conn.execute("MATCH (p:PhysicsConstraint) WHERE p.id = $id RETURN p.id", {"id": pc["id"]})
            if not res.has_next():
                conn.execute(q_pc, pc)
                logger.info(f"  + Created PhysicsConstraint: {pc['id']}")
            else:
                logger.info(f"  = PhysicsConstraint already exists: {pc['id']}")

        # 6. Ingest Constraints
        logger.info("6. Ingesting Constraints...")
        q_c = """
        CREATE (co:Constraint {
            name: $name,
            domain: $domain
        })
        """
        for c in CONSTRAINTS:
            res = conn.execute("MATCH (co:Constraint) WHERE co.name = $name RETURN co.name", {"name": c["name"]})
            if not res.has_next():
                conn.execute(q_c, c)
                logger.info(f"  + Created Constraint: {c['name']}")
            else:
                logger.info(f"  = Constraint already exists: {c['name']}")

        # 7. Ingest Ideas
        logger.info("7. Ingesting Ideas...")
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
            res = conn.execute("MATCH (i:Idea) WHERE i.id = $id RETURN i.id", {"id": idea["id"]})
            if not res.has_next():
                conn.execute(q_idea, idea)
                logger.info(f"  + Created Idea: {idea['id']}")
            else:
                logger.info(f"  = Idea already exists: {idea['id']}")

        # 8. Ingest Challenges
        logger.info("8. Ingesting Challenges...")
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
            res = conn.execute("MATCH (ch:Challenge) WHERE ch.id = $id RETURN ch.id", {"id": chal["id"]})
            if not res.has_next():
                conn.execute(q_chal, chal)
                logger.info(f"  + Created Challenge: {chal['id']}")
            else:
                logger.info(f"  = Challenge already exists: {chal['id']}")

        # 9. Ingest KnowledgeEpisode
        logger.info("9. Ingesting KnowledgeEpisode...")
        res = conn.execute("MATCH (k:KnowledgeEpisode) WHERE k.id = $id RETURN k.id", {"id": KNOWLEDGE_EPISODE["id"]})
        if not res.has_next():
            q_ke = """
            CREATE (k:KnowledgeEpisode {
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
            conn.execute(q_ke, KNOWLEDGE_EPISODE)
            logger.info(f"  + Created KnowledgeEpisode: {KNOWLEDGE_EPISODE['id']}")
        else:
            logger.info(f"  = KnowledgeEpisode already exists: {KNOWLEDGE_EPISODE['id']}")

        # 10. Wire Relationships
        logger.info("10. Wiring Relationships...")

        def safe_rel(query, params, desc):
            try:
                conn.execute(query, params)
                logger.info(f"  ~ Wired: {desc}")
            except Exception as e:
                logger.warning(f"  ! Rel failed {desc}: {e}")

        # A. TECH_IN_DOMAIN: Technology -> Domain
        for tech in TECHNOLOGIES:
            chk = conn.execute("MATCH (t:Technology)-[:TECH_IN_DOMAIN]->(d:Domain) WHERE t.id = $t_id AND d.id = $d_id RETURN count(*)", {"t_id": tech["id"], "d_id": DOMAIN_DATA["id"]})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (t:Technology), (d:Domain) WHERE t.id = $t_id AND d.id = $d_id CREATE (t)-[:TECH_IN_DOMAIN]->(d)", {"t_id": tech["id"], "d_id": DOMAIN_DATA["id"]}, f"TECH_IN_DOMAIN: {tech['id']} -> {DOMAIN_DATA['id']}")

        # B. COMP_IN_DOMAIN: Company -> Domain
        for comp in COMPANIES:
            chk = conn.execute("MATCH (c:Company)-[:COMP_IN_DOMAIN]->(d:Domain) WHERE c.id = $c_id AND d.id = $d_id RETURN count(*)", {"c_id": comp["id"], "d_id": DOMAIN_DATA["id"]})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (c:Company), (d:Domain) WHERE c.id = $c_id AND d.id = $d_id CREATE (c)-[:COMP_IN_DOMAIN]->(d)", {"c_id": comp["id"], "d_id": DOMAIN_DATA["id"]}, f"COMP_IN_DOMAIN: {comp['id']} -> {DOMAIN_DATA['id']}")
        # Also comp_aetherix_ultron
        chk = conn.execute("MATCH (c:Company)-[:COMP_IN_DOMAIN]->(d:Domain) WHERE c.id = 'comp_aetherix_ultron' AND d.id = $d_id RETURN count(*)", {"d_id": DOMAIN_DATA["id"]})
        if chk.get_next()[0] == 0:
            safe_rel("MATCH (c:Company), (d:Domain) WHERE c.id = 'comp_aetherix_ultron' AND d.id = $d_id CREATE (c)-[:COMP_IN_DOMAIN]->(d)", {"d_id": DOMAIN_DATA["id"]}, f"COMP_IN_DOMAIN: comp_aetherix_ultron -> {DOMAIN_DATA['id']}")

        # C. PRED_IN_DOMAIN: Prediction -> Domain
        for pred in PREDICTIONS:
            chk = conn.execute("MATCH (p:Prediction)-[:PRED_IN_DOMAIN]->(d:Domain) WHERE p.id = $p_id AND d.id = $d_id RETURN count(*)", {"p_id": pred["id"], "d_id": DOMAIN_DATA["id"]})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (p:Prediction), (d:Domain) WHERE p.id = $p_id AND d.id = $d_id CREATE (p)-[:PRED_IN_DOMAIN]->(d)", {"p_id": pred["id"], "d_id": DOMAIN_DATA["id"]}, f"PRED_IN_DOMAIN: {pred['id']} -> {DOMAIN_DATA['id']}")

        # D. BELONGS_TO: Idea -> Domain
        for idea in IDEAS:
            chk = conn.execute("MATCH (i:Idea)-[:BELONGS_TO]->(d:Domain) WHERE i.id = $i_id AND d.id = $d_id RETURN count(*)", {"i_id": idea["id"], "d_id": DOMAIN_DATA["id"]})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (i:Idea), (d:Domain) WHERE i.id = $i_id AND d.id = $d_id CREATE (i)-[:BELONGS_TO]->(d)", {"i_id": idea["id"], "d_id": DOMAIN_DATA["id"]}, f"BELONGS_TO: {idea['id']} -> {DOMAIN_DATA['id']}")

        # E. COMP_BUILDS_TECH: Company -> Technology
        comp_tech_pairs = [
            ("comp_commonwealth_fusion_systems", "tech_20t_rebco_tape_winding_jointless_splice"),
            ("comp_commonwealth_fusion_systems", "tech_compact_tungsten_carbide_neutron_shielding"),
            ("comp_helion_energy", "tech_pulsed_magneto_inertial_d3he_compression"),
            ("comp_helion_energy", "tech_direct_inductive_faraday_energy_recapture"),
            ("comp_type_one_energy", "tech_3d_nonplanar_hts_stellarator_coils"),
            ("comp_type_one_energy", "tech_capillary_liquid_lithium_divertor"),
            ("comp_tokamak_energy", "tech_20t_rebco_tape_winding_jointless_splice"),
            ("comp_tokamak_energy", "tech_capillary_liquid_lithium_divertor"),
            ("comp_fujikura_hts", "tech_20t_rebco_tape_winding_jointless_splice")
        ]
        for c_id, t_id in comp_tech_pairs:
            chk = conn.execute("MATCH (c:Company)-[:COMP_BUILDS_TECH]->(t:Technology) WHERE c.id = $c_id AND t.id = $t_id RETURN count(*)", {"c_id": c_id, "t_id": t_id})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (c:Company), (t:Technology) WHERE c.id = $c_id AND t.id = $t_id CREATE (c)-[:COMP_BUILDS_TECH]->(t)", {"c_id": c_id, "t_id": t_id}, f"COMP_BUILDS_TECH: {c_id} -> {t_id}")

        # F. DEPENDS_ON: Technology -> Technology
        tech_deps = [
            ("tech_3d_nonplanar_hts_stellarator_coils", "tech_20t_rebco_tape_winding_jointless_splice"),
            ("tech_direct_inductive_faraday_energy_recapture", "tech_pulsed_magneto_inertial_d3he_compression"),
            ("tech_capillary_liquid_lithium_divertor", "tech_compact_tungsten_carbide_neutron_shielding"),
            ("tech_20t_rebco_tape_winding_jointless_splice", "tech_compact_tungsten_carbide_neutron_shielding")
        ]
        for src, dst in tech_deps:
            chk = conn.execute("MATCH (t1:Technology)-[:DEPENDS_ON]->(t2:Technology) WHERE t1.id = $src AND t2.id = $dst RETURN count(*)", {"src": src, "dst": dst})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (t1:Technology), (t2:Technology) WHERE t1.id = $src AND t2.id = $dst CREATE (t1)-[:DEPENDS_ON]->(t2)", {"src": src, "dst": dst}, f"DEPENDS_ON: {src} -> {dst}")

        # G. CONSTRAINS: PhysicsConstraint -> Technology
        phys_constraints_pairs = [
            ("phys_lawson_criterion_net_electricity_q_eng", "tech_20t_rebco_tape_winding_jointless_splice"),
            ("phys_lawson_criterion_net_electricity_q_eng", "tech_pulsed_magneto_inertial_d3he_compression"),
            ("phys_lorentz_magnetic_hoop_stress_20t", "tech_20t_rebco_tape_winding_jointless_splice"),
            ("phys_lorentz_magnetic_hoop_stress_20t", "tech_3d_nonplanar_hts_stellarator_coils"),
            ("phys_plasma_mhd_kink_ballooning_troyon_limit", "tech_3d_nonplanar_hts_stellarator_coils"),
            ("phys_plasma_mhd_kink_ballooning_troyon_limit", "tech_pulsed_magneto_inertial_d3he_compression"),
            ("phys_hts_slow_quench_propagation_nzpv", "tech_20t_rebco_tape_winding_jointless_splice")
        ]
        for pc_id, t_id in phys_constraints_pairs:
            chk = conn.execute("MATCH (p:PhysicsConstraint)-[:CONSTRAINS]->(t:Technology) WHERE p.id = $pc_id AND t.id = $t_id RETURN count(*)", {"pc_id": pc_id, "t_id": t_id})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (p:PhysicsConstraint), (t:Technology) WHERE p.id = $pc_id AND t.id = $t_id CREATE (p)-[:CONSTRAINS]->(t)", {"pc_id": pc_id, "t_id": t_id}, f"CONSTRAINS: {pc_id} -> {t_id}")

        # H. CHALLENGES: Challenge -> Idea
        for chal in CHALLENGES:
            chk = conn.execute("MATCH (ch:Challenge)-[:CHALLENGES]->(i:Idea) WHERE ch.id = $ch_id AND i.id = $i_id RETURN count(*)", {"ch_id": chal["id"], "i_id": chal["target"]})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (ch:Challenge), (i:Idea) WHERE ch.id = $ch_id AND i.id = $i_id CREATE (ch)-[:CHALLENGES]->(i)", {"ch_id": chal["id"], "i_id": chal["target"]}, f"CHALLENGES: {chal['id']} -> {chal['target']}")

        # I. ENABLES: Technology -> MonopolyVector (vec_smr_power)
        for tech in TECHNOLOGIES:
            chk = conn.execute("MATCH (t:Technology)-[:ENABLES]->(mv:MonopolyVector) WHERE t.id = $t_id AND mv.id = 'vec_smr_power' RETURN count(*)", {"t_id": tech["id"]})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (t:Technology), (mv:MonopolyVector) WHERE t.id = $t_id AND mv.id = 'vec_smr_power' CREATE (t)-[:ENABLES]->(mv)", {"t_id": tech["id"]}, f"ENABLES: {tech['id']} -> vec_smr_power")

        # J. PART_OF: Idea -> MonopolyVector (vec_smr_power)
        for idea in IDEAS:
            chk = conn.execute("MATCH (i:Idea)-[:PART_OF]->(mv:MonopolyVector) WHERE i.id = $i_id AND mv.id = 'vec_smr_power' RETURN count(*)", {"i_id": idea["id"]})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (i:Idea), (mv:MonopolyVector) WHERE i.id = $i_id AND mv.id = 'vec_smr_power' CREATE (i)-[:PART_OF]->(mv)", {"i_id": idea["id"]}, f"PART_OF: {idea['id']} -> vec_smr_power")

        # K. SOLVES: Technology -> Constraint
        solves_pairs = [
            ("tech_20t_rebco_tape_winding_jointless_splice", "HTS REBCO Quench Localization and Delamination Wall"),
            ("tech_capillary_liquid_lithium_divertor", "Scrape-Off Layer Extreme Heat Flux (>20 MW/m²)"),
            ("tech_compact_tungsten_carbide_neutron_shielding", "D-T 14.1 MeV Neutron Lattice Displacement Damage (dpa)")
        ]
        for t_id, c_name in solves_pairs:
            chk = conn.execute("MATCH (t:Technology)-[:SOLVES]->(c:Constraint) WHERE t.id = $t_id AND c.name = $c_name RETURN count(*)", {"t_id": t_id, "c_name": c_name})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (t:Technology), (c:Constraint) WHERE t.id = $t_id AND c.name = $c_name CREATE (t)-[:SOLVES]->(c)", {"t_id": t_id, "c_name": c_name}, f"SOLVES: {t_id} -> {c_name}")

        # L. SUPPORTS_MONOPOLY: Monopoly -> Technology
        monopoly_tech_pairs = [
            ("Supercritical CO2 Brayton Heat Exchangers", "tech_20t_rebco_tape_winding_jointless_splice"),
            ("Cryogenic Zero-Boil-Off Fluid Management", "tech_20t_rebco_tape_winding_jointless_splice"),
            ("Cryogenic Zero-Boil-Off Fluid Management", "tech_3d_nonplanar_hts_stellarator_coils"),
            ("MHD Pump Controllers for Gallium", "tech_capillary_liquid_lithium_divertor")
        ]
        for m_name, t_id in monopoly_tech_pairs:
            chk = conn.execute("MATCH (m:Monopoly)-[:SUPPORTS_MONOPOLY]->(t:Technology) WHERE m.name = $m_name AND t.id = $t_id RETURN count(*)", {"m_name": m_name, "t_id": t_id})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (m:Monopoly), (t:Technology) WHERE m.name = $m_name AND t.id = $t_id CREATE (m)-[:SUPPORTS_MONOPOLY]->(t)", {"m_name": m_name, "t_id": t_id}, f"SUPPORTS_MONOPOLY: {m_name} -> {t_id}")

        # CHECKPOINT
        logger.info("Executing CHECKPOINT...")
        conn.execute("CHECKPOINT;")
        logger.info("CHECKPOINT completed successfully.")

        # Post-check MonopolyVector count
        res = conn.execute("MATCH (m:MonopolyVector) RETURN count(m) AS c")
        post_mv_count = res.get_next()[0]
        logger.info(f"POST-CHECK: MonopolyVector count is {post_mv_count} (must be strictly 8).")
        assert post_mv_count == 8, f"Violation: MonopolyVector count changed from 8 to {post_mv_count}!"

        # Census
        logger.info("Performing final database census...")
        nodes_census = {}
        relationships_census = {}

        res = conn.execute("CALL SHOW_TABLES() RETURN name, type")
        tables = []
        while res.has_next():
            tables.append(res.get_next())

        for name, typ in tables:
            if typ == "NODE":
                count_res = conn.execute(f"MATCH (n:{name}) RETURN count(n) AS c")
                nodes_census[name] = count_res.get_next()[0]
            elif typ == "REL":
                count_res = conn.execute(f"MATCH (a)-[r:{name}]->(b) RETURN count(r) AS c")
                relationships_census[name] = count_res.get_next()[0]

        dom_res = conn.execute("MATCH (d:Domain) RETURN d.id, d.name, d.asi_impact")
        domains_list = []
        while dom_res.has_next():
            row = dom_res.get_next()
            domains_list.append({
                "id": row[0],
                "name": row[1],
                "asi_impact": row[2]
            })

        stats = {
            "nodes": dict(sorted(nodes_census.items())),
            "relationships": dict(sorted(relationships_census.items())),
            "domains": sorted(domains_list, key=lambda x: x["id"]),
            "updated_at": datetime.now(timezone.utc).isoformat()
        }

        stats_path = ROOT_DIR / "db_stats.json"
        with open(stats_path, "w") as f:
            json.dump(stats, f, indent=2)
        logger.info(f"Updated db_stats.json: {sum(nodes_census.values())} total nodes, {sum(relationships_census.values())} total relationships across {len(tables)} tables.")

    finally:
        del conn
        del db
        logger.info("Database closed.")

    # Safe backup
    backup_path = ROOT_DIR / "asi_graph_db.safe_checkpoint.bak"
    logger.info(f"Writing safe backup to {backup_path}...")
    if backup_path.exists():
        if backup_path.is_dir():
            shutil.rmtree(backup_path)
        else:
            backup_path.unlink()
    if DB_PATH.is_dir():
        shutil.copytree(DB_PATH, backup_path)
    else:
        shutil.copy2(DB_PATH, backup_path)
    logger.info("Backup successfully created.")

    # Summary Output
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
