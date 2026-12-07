#!/usr/bin/env python3
"""Ingestion Script: Report 98 - Closed-Loop Galinstan Liquid-Metal Thermal Architecture & MHD Pumps (Late 2026).

Directly connects to ./asi_graph_db in read_write mode with exponential backoff.
Adds:
- 1 Domain: dom_liquid_metal_mhd_thermal
- 6 Technologies:
    * tech_galinstan_eutectic_thermal_coolant
    * tech_solid_state_mhd_pump
    * tech_ald_tan_w_lme_barrier
    * tech_manifold_microchannel_lorentz_mixing
    * tech_orbital_liquid_droplet_radiator
    * tech_sub_ppm_inert_chemical_passivation
- 3 Companies:
    * comp_aetherix_orbital_thermal
    * comp_coollaboratory_thermal
    * comp_materion_advanced_materials
- 3 Predictions:
    * pred_galinstan_mhd_datacenter_adoption_2028
    * pred_orbital_ldr_flight_demonstration_2029
    * pred_ald_tan_packaging_standard_2027
- 4 PhysicsConstraints:
    * phys_stefan_boltzmann_vacuum_radiation
    * phys_gallium_aluminum_liquid_metal_embrittlement
    * phys_cuga2_intermetallic_parabolic_growth
    * phys_hartmann_flow_mhd_drag_penalty
- 3 Constraints:
    * Silicon Hot-Spot Heat Flux Wall (>1000 W/cm²)
    * Gallium Liquid Metal Embrittlement and Intermetallic Degradation
    * Mechanical Impeller Cavitation and Rotary Seal MTBF Failure
- 2 Ideas:
    * idea_aetherix_monolithic_mhd_manifold_cooler
    * idea_aetherix_orbital_ldr_magnetic_sump
- 3 Challenges:
    * chal_galinstan_cuga2_microchannel_choking
    * chal_space_vacuum_droplet_splatter_loss
    * chal_mhd_conduction_electrode_overpotential
- 1 KnowledgeEpisode:
    * ep_report98_galinstan_mhd_thermal_late2026
- Relationships:
    * TECH_IN_DOMAIN (Technology -> Domain)
    * COMP_IN_DOMAIN (Company -> Domain)
    * PRED_IN_DOMAIN (Prediction -> Domain)
    * BELONGS_TO (Idea -> Domain)
    * COMP_BUILDS_TECH (Company -> Technology)
    * DEPENDS_ON (Technology -> Technology)
    * CONSTRAINS (PhysicsConstraint -> Technology)
    * CHALLENGES (Challenge -> Idea)
    * ENABLES (Technology -> MonopolyVector: vec_orbital_thermal)
    * PART_OF (Idea -> MonopolyVector: vec_orbital_thermal)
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
logger = logging.getLogger("ingest-report98-direct")

DOMAIN_DATA = {
    "id": "dom_liquid_metal_mhd_thermal",
    "name": "Closed-Loop Liquid-Metal Thermal Architecture, MHD Pumps & Extreme Compute Packaging",
    "current_state_2026": "Galinstan eutectic alloy (68.5% Ga, 21.5% In, 10% Sn) validated at >1,200 W/cm² heat flux; solid-state conduction and induction MHD pumps eliminate moving parts and cavitation with MTBF >100,000 hrs; ALD TaN (35nm) completely suppresses CuGa2 intermetallics and Aluminum LME; Liquid Droplet Radiators (LDR) unlock compact gigawatt orbital compute (Terafab) via T^4 Stefan-Boltzmann scaling.",
    "physical_constraints": "Stefan-Boltzmann T^4 radiation limit in vacuum; Gallium intergranular penetration / Liquid Metal Embrittlement (LME) in Al; CuGa2/Cu9Ga4 intermetallic formation in Cu; Hartmann boundary layer suppression (Ha = B*L*sqrt(sigma/mu)) and MHD pressure drop; Ga2O3 Bingham plastic oxidation skin (tau_y ~ 0.1-0.5 N/m).",
    "capital_constraints": "ALD conformal reactor tooling CapEx for high-volume semiconductor packaging; refractory Tungsten/Tantalum micromachining; NdFeB N52 Halbach array manufacturing; space launch mass budgets for megawatt thermal radiators.",
    "key_players": "Aetherix Orbital Thermal, TSMC Advanced Packaging, Nvidia Thermal Architecture Group, Coollaboratory, Materion, U.S. NASA Glenn Research Center, European Space Agency (ESA), SpaceX Starcloud.",
    "prediction_2030": "Closed-loop Galinstan cooling with integrated solid-state MHD pumps becomes standard packaging architecture for all tier-1 AI accelerators dissipating >2 kW per socket.",
    "prediction_2035": "Direct vacuum-exposed Liquid Droplet Radiators (LDR) with magnetic focusing become universal thermal architecture for off-world orbital datacenters >10 MWe.",
    "prediction_2040": "Solid-state MHD liquid metal thermal fabrics achieve 10,000 W/cm² dissipation across 3D monolithic diamond-semiconductor stacks in terrestrial and orbital hyperscalers.",
    "asi_impact": "Foundational — eliminates the thermal dissipation ceiling (>1000 W/cm²) and mechanical pump failure modes, enabling 100x compute density scaling on Earth and megawatt-scale orbital AI clusters in space.",
    "opportunity_windows": "ALD TaN/W direct-die conformal diffusion barriers, monolithic in-package Halbach MHD pumps, non-splattering magnetic liquid droplet radiator sumps, and chemical de-oxidation passivants.",
    "dead_zones": "Uncoated bare copper microchannel cold plates contacting gallium; structural aluminum liquid-metal loops; dielectric immersion cooling beyond 200 W/cm²; mechanical impeller pumps in high-differential-pressure microchannels."
}

TECHNOLOGIES = [
    {
        "id": "tech_galinstan_eutectic_thermal_coolant",
        "name": "Eutectic GaInSn (68.5% Ga, 21.5% In, 10% Sn) Liquid Metal Coolant (k=16.5 W/m·K, sigma=3.46e6 S/m)",
        "domain": "dom_liquid_metal_mhd_thermal",
        "trl": 7,
        "description": "Ternary eutectic alloy with melting point -19°C, boiling point >1300°C, thermal conductivity 16.5 W/m·K (28x water), electrical conductivity 3.46x10^6 S/m, dynamic viscosity 2.4 mPa·s, and Prandtl number Pr=0.043. Provides molecular conduction dominance in boundary layers without vapor locking or cavitation.",
        "physical_bottleneck": "Surface oxidation into Ga2O3 skin at >1 ppm O2 creating Bingham plastic yield stress; low volumetric heat capacity relative to water requiring higher mass flow rates.",
        "capital_bottleneck": "Global Gallium and Indium refining supply chain volatility under export control quotas.",
        "when_mature": "2027",
        "who_owns_it": "Coollaboratory / Materion / Indium Corporation / Aetherix Orbital Thermal",
        "opportunity_gap": "Collapses convective thermal resistance by 5x-10x, enabling steady-state operation at >1,200 W/cm² hot-spot fluxes.",
        "asi_acceleration": "Foundational — eliminates the thermodynamic bottleneck restricting wafer-scale engines and 3D CoWoS reticle packaging."
    },
    {
        "id": "tech_solid_state_mhd_pump",
        "name": "Solid-State Magnetohydrodynamic (MHD) Electromagnetic Conduction & Induction Pumps (Lorentz Force F=J x B)",
        "domain": "dom_liquid_metal_mhd_thermal",
        "trl": 6,
        "description": "Hermetic electromagnetic pump generating Lorentz body force f_L = J x B across liquid metal channels using NdFeB N52 Halbach arrays (B=1.45T) and refractory W/Ta electrodes or AC traveling-wave induction stators. Delivers >2.5 bar pressure head at >4 L/min with zero moving parts, zero seals, zero acoustic noise, and MTBF >100,000 hours.",
        "physical_bottleneck": "Hartmann velocity flattening and boundary layer electromagnetic drag penalty; internal Joule heating losses in conduction mode; back-EMF velocity saturation.",
        "capital_bottleneck": "Precision micro-machined ceramic pump conduits and NdFeB Halbach array assembly fixtures.",
        "when_mature": "2027",
        "who_owns_it": "Aetherix Orbital Thermal / Argonne National Laboratory Heritage / DARPA MTO",
        "opportunity_gap": "Replaces failure-prone mechanical centrifugal pumps with immortal solid-state electromagnetic fluid propulsion.",
        "asi_acceleration": "Critical — guarantees >11-year maintenance-free thermal reliability for autonomous sovereign compute nodes."
    },
    {
        "id": "tech_ald_tan_w_lme_barrier",
        "name": "Atomic Layer Deposition (ALD) Amorphous TaN & Refractory Tungsten Metallurgical LME Diffusion Barrier",
        "domain": "dom_liquid_metal_mhd_thermal",
        "trl": 6,
        "description": "Ultra-conformal, pinhole-free 25-40 nm amorphous tantalum nitride (TaN) and 15 nm refractory tungsten (W) nanolaminates deposited via ALD on microchannel cold plates. Completely prevents Gallium intergranular liquid metal embrittlement (LME) and arrests CuGa2 / Cu9Ga4 intermetallic compound formation up to 600°C.",
        "physical_bottleneck": "Thermal expansion coefficient (CTE) mismatch stress during thermal shock shut-in cycles; step coverage uniformity in ultra-high aspect ratio (>15:1) micro-trenches.",
        "capital_bottleneck": "High-throughput 300mm wafer ALD cluster tool CapEx (ASM International, Tokyo Electron).",
        "when_mature": "2027",
        "who_owns_it": "Aetherix Orbital Thermal (Patented FUA Claims) / TSMC Advanced Packaging",
        "opportunity_gap": "Unlocks the use of high-conductivity copper and direct-die silicon with liquid metal without metallurgical dissolution.",
        "asi_acceleration": "High — provides the indispensable chemical interface allowing Galinstan to touch advanced silicon packaging."
    },
    {
        "id": "tech_manifold_microchannel_lorentz_mixing",
        "name": "Manifold Microchannel (MMC) Cooler with Lorentz Secondary Vortex Mixing (>1000 W/cm² Heat Flux)",
        "domain": "dom_liquid_metal_mhd_thermal",
        "trl": 6,
        "description": "Hierarchical manifold architecture with alternating vertical inlet/outlet plenums reducing fluid flow lengths from 30mm to <800 µm, slashing hydraulic pressure drop by >85%. Integrates diamond micro-pin fins and alternating transverse magnetic field gradients that generate Dean-like Lorentz secondary mixing vortices, yielding convective heat transfer coefficients h > 185,000 W/m²·K.",
        "physical_bottleneck": "MHD drag scaling in narrow channels; high-aspect-ratio (AR > 8:1) microchannel lithography and deep reactive-ion etching (DRIE) tolerances.",
        "capital_bottleneck": "Precision silicon etching and glass/silicon anodic bonding tooling.",
        "when_mature": "2028",
        "who_owns_it": "Aetherix Orbital Thermal / Stanford Microfluidics Heritage",
        "opportunity_gap": "Maintains silicon junction temperatures below 75°C under extreme 1,200 W/cm² localized AI logic hot spots.",
        "asi_acceleration": "Foundational — enables unthrottled sustained clock speeds for multi-kilowatt AI training engines."
    },
    {
        "id": "tech_orbital_liquid_droplet_radiator",
        "name": "Vacuum Liquid Droplet Radiator (LDR) with Magnetic Halbach Droplet Funneling & Zero-Splatter Sump",
        "domain": "dom_liquid_metal_mhd_thermal",
        "trl": 5,
        "description": "Spacecraft vacuum heat rejection system deploying ultrasonic micro-orifice arrays that eject streams of 60-90 µm Galinstan droplets directly into space vacuum. Exploits sub-nanopascal vapor pressure (Pv < 10^-11 Pa @ 400K) for zero evaporative mass loss (<3 kg/30 yrs) and radiative T^4 scaling at 550K, reducing space radiator mass by 93% (<0.4 kg/m²). Droplets are captured via Halbach magnetic gradient funneling into a porous tungsten electromagnetic sump.",
        "physical_bottleneck": "Microgravity droplet stream trajectory divergence under solar photon radiation pressure; non-wetting splatter mitigation at droplet collector entrance.",
        "capital_bottleneck": "Orbital flight qualification rideshares and specialized zero-g vacuum test chamber campaigns.",
        "when_mature": "2029",
        "who_owns_it": "Aetherix Orbital Thermal (Operator Core FUA) / SpaceX Starcloud / NASA Glenn Heritage",
        "opportunity_gap": "Solves the space thermal rejection bottleneck, allowing gigawatt-scale orbital datacenters (Terafab) to shed heat without megaton panel mass.",
        "asi_acceleration": "Absolute — provides the physical prerequisite for off-world autonomous superintelligence megastructures."
    },
    {
        "id": "tech_sub_ppm_inert_chemical_passivation",
        "name": "Hermetic Sub-ppm Argon Purge & Anhydrous Carboxylic Acid In-Situ De-Oxidation System",
        "domain": "dom_liquid_metal_mhd_thermal",
        "trl": 7,
        "description": "Closed-loop fluid conditioning system maintaining loop oxygen concentration <0.1 ppm via hermetic evacuation and argon backfill, coupled with trace vapor-phase anhydrous formic/acetic acid injection that converts surface Ga2O3 skins into soluble carboxylate complexes. Enforces true Newtonian fluid dynamics and zero wall adhesion.",
        "physical_bottleneck": "Long-term seal elastomeric outgassing and micro-permeation of ambient O2 across fittings.",
        "capital_bottleneck": "Ultra-high-vacuum (UHV) metal-to-metal seal packaging and automated leak metrology.",
        "when_mature": "2027",
        "who_owns_it": "Aetherix Orbital Thermal / Swagelok / Edwards Vacuum",
        "opportunity_gap": "Eliminates Bingham plastic clogging and channel wetting hysteresis across decades of closed-loop operation.",
        "asi_acceleration": "High — ensures permanent zero-maintenance runtime for remote and uncrewed datacenter pods."
    }
]

COMPANIES = [
    {
        "id": "comp_aetherix_orbital_thermal",
        "name": "Aetherix Orbital Thermal",
        "domain": "dom_liquid_metal_mhd_thermal",
        "vision": "Engineering the definitive closed-loop liquid-metal thermal architecture, solid-state MHD pumps, and vacuum liquid droplet radiators for gigawatt terrestrial compute pods and off-world Terafab orbital megastructures.",
        "infrastructure_layer": "Thermodynamic Hardware & Orbital Heat Rejection Infrastructure",
        "monopoly_vector": "vec_orbital_thermal",
        "moat_type": "FUA Patent Fortress on ALD TaN/W barriers, monolithic Halbach MHD micro-manifolds, and magnetic LDR collector sumps",
        "founder_leverage": "Operator's foundational deep-tech startup: translates Aetherix software cash flows into physical hardware prototypes and cleanroom patent claims.",
        "terafab_relationship": "Mandatory tier-0 thermal subsystem provider; holds exclusive IP chokepoint on orbital vacuum droplet heat dissipation.",
        "capital_path": "Software cash-flow bootstrapping -> Cleanroom ALD validation -> Dual terrestrial/defense non-dilutive awards -> Hyperscaler licensing royalties.",
        "asi_survival": "Indispensable — provides the physical cooling fabric without which multi-gigawatt planetary and orbital ASI silicon melts.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_coollaboratory_thermal",
        "name": "Coollaboratory / Liquid Metal Technologies",
        "domain": "dom_liquid_metal_mhd_thermal",
        "vision": "Industrial-scale formulation, purification, and hermetic packaging of ultra-high-purity eutectic liquid metal alloys for high-power electronics.",
        "infrastructure_layer": "Specialty Chemical & Liquid Metallurgy Supply Chain",
        "monopoly_vector": "vec_orbital_thermal",
        "moat_type": "Proprietary low-oxide eutectic smelting and automated hermetic syringe filling processes",
        "founder_leverage": "Key supply chain supplier for high-purity Galinstan batches used in Aetherix prototype validation.",
        "terafab_relationship": "Precursor liquid alloy supplier for space-qualified coolant inventory.",
        "capital_path": "Commercial high-performance computing (HPC) thermal interface material revenue.",
        "asi_survival": "Moderate — vulnerable to commoditization if tier-1 foundries vertically integrate Gallium synthesis.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_materion_advanced_materials",
        "name": "Materion Advanced Materials",
        "domain": "dom_liquid_metal_mhd_thermal",
        "vision": "Global leadership in precision refractory metal sputtering targets, ALD precursor chemistry, and clad bimetallic thermal substrates.",
        "infrastructure_layer": "Advanced Semiconductor Metallurgy & Thin Film Materials",
        "monopoly_vector": "vec_orbital_thermal",
        "moat_type": "Ultra-pure Tantalum, Tungsten, and Beryllium refining facilities and global defense certifications",
        "founder_leverage": "Strategic vendor for refractory sputtering targets and ALD precursor sources.",
        "terafab_relationship": "Sub-tier supplier of vacuum-grade tungsten matrices for LDR sumps.",
        "capital_path": "Public enterprise capitalization (NYSE: MTRN) backed by defense and semiconductor revenue.",
        "asi_survival": "High — essential physical metallurgy supplier for high-temperature electronic packaging.",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

PREDICTIONS = [
    {
        "id": "pred_galinstan_mhd_datacenter_adoption_2028",
        "claim": "By 2028, at least one major tier-1 hyperscaler or AI accelerator manufacturer will deploy commercial closed-loop Galinstan liquid metal cooling with MHD pumps for >2 kW packages.",
        "domain": "dom_liquid_metal_mhd_thermal",
        "confidence": 0.88,
        "timeframe": "2028",
        "evidence_for": "Physical failure of pumped water at >1000 W/cm²; rotary pump cavitation MTBF limits; DARPA and hyperscaler lab prototypes passing 10,000-hr benchmarks.",
        "evidence_against": "Conservative data center conservatism; fear of Gallium spills; high CapEx of re-tooling server chassis.",
        "resolved": False,
        "resolution": "Pending 2028 commercial deployments.",
        "resolution_date": "",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "pred_orbital_ldr_flight_demonstration_2029",
        "claim": "By 2029, a commercial or sovereign space mission will successfully flight-validate a vacuum Liquid Droplet Radiator utilizing gallium-based eutectic alloys with zero evaporative mass loss.",
        "domain": "dom_liquid_metal_mhd_thermal",
        "confidence": 0.82,
        "timeframe": "2029",
        "evidence_for": "SpaceX Starcloud megawatt compute requirements; NASA Glenn heritage LDR physics; inability of solid panel radiators to scale within Starship payload volumes.",
        "evidence_against": "Microgravity droplet capture fluid dynamics risks; launch vehicle contamination concerns.",
        "resolved": False,
        "resolution": "Pending 2029 orbital flight test.",
        "resolution_date": "",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "pred_ald_tan_packaging_standard_2027",
        "claim": "By 2027, ALD TaN diffusion barrier deposition will become an industry-standard packaging process step for liquid metal direct-die thermal solutions.",
        "domain": "dom_liquid_metal_mhd_thermal",
        "confidence": 0.91,
        "timeframe": "2027",
        "evidence_for": "100% suppression of CuGa2 intermetallics demonstrated in microelectronics literature; existing 300mm ALD tool base in foundries.",
        "evidence_against": "Potential adoption of non-metallic silicon carbide cold plates that don't react with Gallium.",
        "resolved": False,
        "resolution": "Pending 2027 packaging standards release.",
        "resolution_date": "",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_stefan_boltzmann_vacuum_radiation",
        "constraint_name": "Stefan-Boltzmann Radiative Rejection Scaling P/A = eps * sigma * T^4",
        "domain": "dom_liquid_metal_mhd_thermal",
        "law": "Stefan-Boltzmann Law of Thermal Radiation (P/A = eps * sigma * (T_rad^4 - T_sink^4))",
        "current_limit": "Low-temperature electronics (300K) reject only ~413 W/m² into vacuum, requiring >2,400 m² of radiator area per megawatt of compute.",
        "theoretical_limit": "Radiative flux scales with fourth power of absolute temperature; operating at 550K yields 4,670 W/m² (11.3x area reduction).",
        "gap_opportunity": "High-temperature Galinstan loops operating at 450-600K shrink orbital space radiator mass by over 90%."
    },
    {
        "id": "phys_gallium_aluminum_liquid_metal_embrittlement",
        "constraint_name": "Gallium-Aluminum Liquid Metal Embrittlement (LME) & Intergranular Cohesion Collapse",
        "domain": "dom_liquid_metal_mhd_thermal",
        "law": "Westwood-Kamdar / Rebinder-Likhtman Cohesion Reduction (gamma_eff = gamma_gb - gamma_adsorption)",
        "current_limit": "Gallium atoms penetrate polycrystalline aluminum grain boundaries at 10-50 µm/s, dropping cleavage strength to near zero and disintegrating cold plates within minutes.",
        "theoretical_limit": "Zero intergranular infiltration when structural aluminum is completely eliminated or isolated behind pinhole-free refractory barriers.",
        "gap_opportunity": "Mandatory ALD TaN (35nm) + W claddings completely isolate vulnerable structural metals, preventing LME failure."
    },
    {
        "id": "phys_cuga2_intermetallic_parabolic_growth",
        "constraint_name": "Copper-Gallium Intermetallic Formation (CuGa2/Cu9Ga4) and Dissolution Kinetics",
        "domain": "dom_liquid_metal_mhd_thermal",
        "law": "Parabolic Reaction Diffusion (d_IMC = k0 * exp(-Ea/RT) * sqrt(t))",
        "current_limit": "Bare copper dissolves at 1-5 µm/day into Gallium at 70°C, forming hard, brittle CuGa2 crystals with +18% volume expansion that choke microchannels within 200 hours.",
        "theoretical_limit": "Intermetallic diffusion flux drops to zero when an amorphous diffusion barrier lacking grain boundary paths is introduced.",
        "gap_opportunity": "Amorphous ALD TaN suppresses CuGa2 growth to undetectable levels over 10,000+ hours at 150°C."
    },
    {
        "id": "phys_hartmann_flow_mhd_drag_penalty",
        "constraint_name": "Hartmann Layer Velocity Flattening and Electromagnetic Drag Scaling (Ha = B*L*sqrt(sigma/mu))",
        "domain": "dom_liquid_metal_mhd_thermal",
        "law": "Navier-Stokes Magnetohydrodynamics (grad(P) = mu*del^2(v) + J x B)",
        "current_limit": "High transverse magnetic fields compress boundary layers to delta_Ha = L/Ha, flattening velocity into slug flow and increasing wall shear friction proportionally to Ha.",
        "theoretical_limit": "Optimum Hartmann number balancing forward Lorentz acceleration against electromagnetic wall shear drag.",
        "gap_opportunity": "Manifold microchannel (MMC) short flow paths (<800 µm) mitigate cumulative MHD pressure drop while exploiting Hartmann boundary layer thinning for high heat transfer."
    }
]

CONSTRAINTS = [
    {
        "name": "Silicon Hot-Spot Heat Flux Wall (>1000 W/cm²)",
        "domain": "dom_liquid_metal_mhd_thermal"
    },
    {
        "name": "Gallium Liquid Metal Embrittlement and Intermetallic Degradation",
        "domain": "dom_liquid_metal_mhd_thermal"
    },
    {
        "name": "Mechanical Impeller Cavitation and Rotary Seal MTBF Failure",
        "domain": "dom_liquid_metal_mhd_thermal"
    }
]

IDEAS = [
    {
        "id": "idea_aetherix_monolithic_mhd_manifold_cooler",
        "title": "Aetherix Monolithic Reticle-Scale In-Package MHD Galinstan Cooler",
        "domain": "dom_liquid_metal_mhd_thermal",
        "description": "A direct-die cooling system for CoWoS AI accelerators integrating an ALD TaN-lined manifold microchannel heat sink with an embedded NdFeB Halbach array and tungsten electrodes, providing solid-state Lorentz pumping of Galinstan across >1200 W/cm² hot spots with zero moving parts.",
        "stage": "Architecture & Patent Formulation",
        "first_principles_basis": "Exploits high metallic thermal conductivity (k=16.5 W/m·K) and Lorentz force (f_L = J x B) to collapse convective thermal resistance while eliminating pump cavitation.",
        "assumptions": "ALD TaN barrier achieves pinhole-free conformity across 300mm wafer runs; Halbach array stray field shielded to <20 Gauss near HBM memory buses.",
        "kill_conditions": "Unresolvable microchannel clogging from trace oxidation; excessive electrical power consumption (>5% of package power) in MHD pump.",
        "physical_bottleneck": "Hartmann velocity boundary layer shear stress and contact resistance at tungsten electrodes.",
        "infrastructure_layer": "Semiconductor Packaging & Data Center Thermal Fabric",
        "asi_survival_score": 0.96,
        "capital_required": "$350,000 for cleanroom ALD deposition runs and tabletop 1kW dummy-heater prototype loop",
        "timeline_to_revenue": "24-36 months via IP licensing to tier-1 foundries and AI accelerator makers",
        "moat_type": "Foundational Utility Architecture (FUA) Patent Claims on ALD TaN direct-die packaging and Halbach MHD manifold integration",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_aetherix_orbital_ldr_magnetic_sump",
        "title": "Aetherix Spacecraft Megawatt Liquid Droplet Radiator with Halbach Electromagnetic Capture",
        "domain": "dom_liquid_metal_mhd_thermal",
        "description": "An off-world thermal dissipation platform for orbital datacenters deploying sub-100 µm Galinstan droplet streams into deep space vacuum, radiating at 550K via Stefan-Boltzmann scaling, with zero evaporative mass loss and contactless magnetic gradient funneling into a zero-splatter tungsten sump.",
        "stage": "Concept Formalization & Red-Teaming",
        "first_principles_basis": "Sub-nanopascal Galinstan vapor pressure prevents vacuum flash-boiling; Stefan-Boltzmann T^4 scaling slashes radiator area by 92.5%; Lorentz forces enable contactless droplet manipulation.",
        "assumptions": "Droplet trajectory coherence maintained over 20m flight span in low Earth orbit; solar radiation pressure does not cause excessive droplet deflection.",
        "kill_conditions": "Droplet splatter loss exceeding 0.01% per pass; micrometeoroid plasma discharge destabilizing droplet stream charge.",
        "physical_bottleneck": "Microgravity droplet stream focus and electromagnetic braking dynamics in non-splattering sump.",
        "infrastructure_layer": "Orbital Spacecraft Compute & Power Megastructures",
        "asi_survival_score": 0.98,
        "capital_required": "$1.5M for drop-tower microgravity validation and vacuum chamber test rig",
        "timeline_to_revenue": "36-48 months via defense space contracts and Terafab orbital megaproject integration",
        "moat_type": "FUA Patent Claims on contactless magnetic droplet funneling and Galinstan zero-splatter vacuum radiator sumps",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

CHALLENGES = [
    {
        "id": "chal_galinstan_cuga2_microchannel_choking",
        "target": "idea_aetherix_monolithic_mhd_manifold_cooler",
        "challenge_type": "Materials Science & Interfacial Degradation",
        "steel_man": "If even a single pinhole defect exists in the 35nm ALD TaN barrier layer, liquid Gallium will make contact with underlying Copper, initiating rapid CuGa2 crystal precipitation with +18% volume expansion that will choke 45 µm microchannels and trigger chip blowout within days.",
        "destruction_argument": "High aspect ratio (7.8:1) microchannels have shadowed corners where precursor gas diffusion can be Knudsen-diffusion limited, leading to sub-stoichiometric TaN deposition and microscopic pinhole leaks.",
        "severity": 9,
        "survival_condition": "Implement dual-cycle ALD TaN / Al2O3 nanolaminates with in-situ spectroscopic ellipsometry and helium leak metrology guaranteeing zero-pinhole conformity across 100% of wetted channel area."
    },
    {
        "id": "chal_space_vacuum_droplet_splatter_loss",
        "target": "idea_aetherix_orbital_ldr_magnetic_sump",
        "challenge_type": "Fluid Dynamics & Vacuum Mechanics",
        "steel_man": "Droplets impacting the collector funnel at 20 m/s in zero gravity will shatter into secondary micro-droplets (Weber number We > 50 upon impact), creating a fine metallic aerosol cloud that escapes the spacecraft and coats solar arrays or optical star trackers.",
        "destruction_argument": "High surface tension of Galinstan (0.535 N/m) promotes rebound and splashing upon rigid wall impact; in vacuum, bouncing droplets cannot be stopped by aerodynamic drag.",
        "severity": 9,
        "survival_condition": "Deploy electromagnetic eddy-current braking zones ahead of the sump to decelerate droplets from 20 m/s to <2 m/s before impact, coupled with porous tungsten wetted surfaces where capillary suction absorbs incoming kinetic energy."
    },
    {
        "id": "chal_mhd_conduction_electrode_overpotential",
        "target": "idea_aetherix_monolithic_mhd_manifold_cooler",
        "challenge_type": "Electrochemical & Reliability",
        "steel_man": "Passing 80 Amperes of continuous direct current through tungsten electrodes into liquid Galinstan creates interfacial overpotentials, localized Joule heating, and potential micro-galvanic gas evolution that can nucleate bubbles and destroy microchannel flow.",
        "destruction_argument": "Current densities exceeding 50 A/cm² cause contact degradation, electrode electro-migration, and accelerated interfacial intermetallic diffusion.",
        "severity": 8,
        "survival_condition": "Utilize high-frequency pulsed bipolar DC excitation or transition to zero-contact traveling-wave AC induction MHD stators where current is induced entirely as closed-loop eddy currents inside the fluid without electrodes."
    }
]

KNOWLEDGE_EPISODE = {
    "id": "ep_report98_galinstan_mhd_thermal_late2026",
    "source": "./docs/reports/REPORT_98_Galinstan_Liquid_Metal_MHD_Thermal_Late2026.md",
    "content_summary": "First-principles deep research monograph establishing the late-2026 closed-loop Galinstan liquid metal thermal architecture, solid-state MHD electromagnetic pumps (Lorentz force F=J x B), ALD TaN/W diffusion barriers preventing Liquid Metal Embrittlement (LME) and CuGa2 intermetallics, manifold microchannels dissipating >1200 W/cm², and vacuum Liquid Droplet Radiators (LDR) for gigawatt orbital datacenters (Terafab).",
    "domain": "dom_liquid_metal_mhd_thermal",
    "key_entities": "Galinstan, Magnetohydrodynamics, Hartmann Flow, Liquid Metal Embrittlement, ALD TaN, Tungsten, Manifold Microchannels, Liquid Droplet Radiator, Stefan-Boltzmann Scaling, Aetherix Orbital Thermal, Terafab, Operator Canonical Architecture.",
    "key_insights": "Pumped water and two-phase fluorochemicals physically fail beyond 500 W/cm² and suffer mechanical pump cavitation. Closed-loop Galinstan with solid-state MHD pumps achieves MTBF >100,000 hrs with zero moving parts and cools >1200 W/cm² hot spots. For space compute, Galinstan's sub-nanopascal vapor pressure enables vacuum-exposed droplet radiators at 550K, slashing radiator area by 92.5% and mass by 96%. Operator's patent strategy creates an insurmountable licensing chokepoint on ALD direct-die packaging and in-package MHD manifolds.",
    "contradicts": "Assumptions that single-phase water or dielectric immersion cooling can scale past 1000 W/cm²; assumptions that mechanical pumps are viable for 10-year autonomous datacenter operation; assumptions that space radiators require heavy solid titanium panels.",
    "supports": "Aetherix thermodynamic monopoly vector; Terafab orbital compute viability; Operator's transition from software agent cash flows to physical deep-tech infrastructure monopolies.",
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
            ("comp_aetherix_orbital_thermal", "tech_solid_state_mhd_pump"),
            ("comp_aetherix_orbital_thermal", "tech_ald_tan_w_lme_barrier"),
            ("comp_aetherix_orbital_thermal", "tech_manifold_microchannel_lorentz_mixing"),
            ("comp_aetherix_orbital_thermal", "tech_orbital_liquid_droplet_radiator"),
            ("comp_coollaboratory_thermal", "tech_galinstan_eutectic_thermal_coolant"),
            ("comp_coollaboratory_thermal", "tech_sub_ppm_inert_chemical_passivation"),
            ("comp_materion_advanced_materials", "tech_ald_tan_w_lme_barrier"),
            ("comp_aetherix_ultron", "tech_orbital_liquid_droplet_radiator")
        ]
        for c_id, t_id in comp_tech_pairs:
            chk = conn.execute("MATCH (c:Company)-[:COMP_BUILDS_TECH]->(t:Technology) WHERE c.id = $c_id AND t.id = $t_id RETURN count(*)", {"c_id": c_id, "t_id": t_id})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (c:Company), (t:Technology) WHERE c.id = $c_id AND t.id = $t_id CREATE (c)-[:COMP_BUILDS_TECH]->(t)", {"c_id": c_id, "t_id": t_id}, f"COMP_BUILDS_TECH: {c_id} -> {t_id}")

        # F. DEPENDS_ON: Technology -> Technology
        tech_deps = [
            ("tech_solid_state_mhd_pump", "tech_galinstan_eutectic_thermal_coolant"),
            ("tech_manifold_microchannel_lorentz_mixing", "tech_ald_tan_w_lme_barrier"),
            ("tech_manifold_microchannel_lorentz_mixing", "tech_solid_state_mhd_pump"),
            ("tech_orbital_liquid_droplet_radiator", "tech_galinstan_eutectic_thermal_coolant"),
            ("tech_orbital_liquid_droplet_radiator", "tech_solid_state_mhd_pump"),
            ("tech_solid_state_mhd_pump", "tech_sub_ppm_inert_chemical_passivation")
        ]
        for src, dst in tech_deps:
            chk = conn.execute("MATCH (t1:Technology)-[:DEPENDS_ON]->(t2:Technology) WHERE t1.id = $src AND t2.id = $dst RETURN count(*)", {"src": src, "dst": dst})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (t1:Technology), (t2:Technology) WHERE t1.id = $src AND t2.id = $dst CREATE (t1)-[:DEPENDS_ON]->(t2)", {"src": src, "dst": dst}, f"DEPENDS_ON: {src} -> {dst}")

        # G. CONSTRAINS: PhysicsConstraint -> Technology
        phys_constraints_pairs = [
            ("phys_stefan_boltzmann_vacuum_radiation", "tech_orbital_liquid_droplet_radiator"),
            ("phys_gallium_aluminum_liquid_metal_embrittlement", "tech_ald_tan_w_lme_barrier"),
            ("phys_cuga2_intermetallic_parabolic_growth", "tech_ald_tan_w_lme_barrier"),
            ("phys_hartmann_flow_mhd_drag_penalty", "tech_solid_state_mhd_pump"),
            ("phys_hartmann_flow_mhd_drag_penalty", "tech_manifold_microchannel_lorentz_mixing")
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

        # I. ENABLES: Technology -> MonopolyVector (vec_orbital_thermal)
        enables_pairs = [
            ("tech_galinstan_eutectic_thermal_coolant", "vec_orbital_thermal"),
            ("tech_solid_state_mhd_pump", "vec_orbital_thermal"),
            ("tech_ald_tan_w_lme_barrier", "vec_orbital_thermal"),
            ("tech_manifold_microchannel_lorentz_mixing", "vec_orbital_thermal"),
            ("tech_orbital_liquid_droplet_radiator", "vec_orbital_thermal")
        ]
        for t_id, mv_id in enables_pairs:
            chk = conn.execute("MATCH (t:Technology)-[:ENABLES]->(mv:MonopolyVector) WHERE t.id = $t_id AND mv.id = $mv_id RETURN count(*)", {"t_id": t_id, "mv_id": mv_id})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (t:Technology), (mv:MonopolyVector) WHERE t.id = $t_id AND mv.id = $mv_id CREATE (t)-[:ENABLES]->(mv)", {"t_id": t_id, "mv_id": mv_id}, f"ENABLES: {t_id} -> {mv_id}")

        # J. PART_OF: Idea -> MonopolyVector (vec_orbital_thermal)
        for idea in IDEAS:
            chk = conn.execute("MATCH (i:Idea)-[:PART_OF]->(mv:MonopolyVector) WHERE i.id = $i_id AND mv.id = 'vec_orbital_thermal' RETURN count(*)", {"i_id": idea["id"]})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (i:Idea), (mv:MonopolyVector) WHERE i.id = $i_id AND mv.id = 'vec_orbital_thermal' CREATE (i)-[:PART_OF]->(mv)", {"i_id": idea["id"]}, f"PART_OF: {idea['id']} -> vec_orbital_thermal")

        # K. SOLVES: Technology -> Constraint
        solves_pairs = [
            ("tech_galinstan_eutectic_thermal_coolant", "Silicon Hot-Spot Heat Flux Wall (>1000 W/cm²)"),
            ("tech_manifold_microchannel_lorentz_mixing", "Silicon Hot-Spot Heat Flux Wall (>1000 W/cm²)"),
            ("tech_solid_state_mhd_pump", "Mechanical Impeller Cavitation and Rotary Seal MTBF Failure"),
            ("tech_ald_tan_w_lme_barrier", "Gallium Liquid Metal Embrittlement and Intermetallic Degradation"),
            ("tech_orbital_liquid_droplet_radiator", "Stefan-Boltzmann Radiation")
        ]
        for t_id, c_name in solves_pairs:
            chk = conn.execute("MATCH (t:Technology)-[:SOLVES]->(c:Constraint) WHERE t.id = $t_id AND c.name = $c_name RETURN count(*)", {"t_id": t_id, "c_name": c_name})
            if chk.get_next()[0] == 0:
                safe_rel("MATCH (t:Technology), (c:Constraint) WHERE t.id = $t_id AND c.name = $c_name CREATE (t)-[:SOLVES]->(c)", {"t_id": t_id, "c_name": c_name}, f"SOLVES: {t_id} -> {c_name}")

        # L. SUPPORTS_MONOPOLY: Monopoly -> Technology
        monopoly_tech_pairs = [
            ("MHD Pump Controllers for Gallium", "tech_solid_state_mhd_pump"),
            ("MHD Pump Controllers for Gallium", "tech_manifold_microchannel_lorentz_mixing"),
            ("Orbital Radiator Coating Foundry", "tech_orbital_liquid_droplet_radiator"),
            ("Orbital Radiator Coating Foundry", "tech_ald_tan_w_lme_barrier")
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
