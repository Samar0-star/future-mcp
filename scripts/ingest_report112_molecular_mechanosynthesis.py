#!/usr/bin/env python3
"""Ingest Report 112: Self-Assembling Molecular Nanotechnology & Mechanosynthesis: Atomically Precise Manufacturing (APM) Foundations (Late 2026) into Future OS KùzuDB.

Domain: dom_molecular_mechanosynthesis_apm
Report: REPORT_112_Molecular_Mechanosynthesis_APM_Late2026.md

Entities:
- 1 Domain (dom_molecular_mechanosynthesis_apm)
- 8 Technologies:
    1. tech_stm_hydrogen_depassivation_lithography
    2. tech_diamondoid_radical_abstraction_tooltips
    3. tech_dna_origami_macromolecular_jigs
    4. tech_carbon_carbon_dimer_mechanosynthesis
    5. tech_uhv_cryogenic_stm_atomic_assembler
    6. tech_sub_angstrom_qplus_ncafm_metrology
    7. tech_convergent_fractal_nanofactory_assembly
    8. tech_pure_c12_isotopic_diamond_coldplate
- 4 Companies:
    1. comp_zyvex_labs
    2. comp_foresight_institute_apm_foundry
    3. comp_atomically_precise_manufacturing_consortium
    4. comp_aetherix_diamondoid
- 4 Predictions:
    1. pred_apm_single_dimer_placement_2027 (2027-12-31)
    2. pred_dna_origami_vacuum_metrology_2029 (2029-06-30)
    3. pred_parallel_hdl_array_1024_tips_2031 (2031-12-31)
    4. pred_monolithic_diamond_coldplate_cowos_2034 (2034-10-31)
- 5 PhysicsConstraints:
    1. phys_heisenberg_uncertainty_atomic_positioning
    2. phys_thermal_vibrational_rms_smearing
    3. phys_van_der_waals_casimir_surface_stiction
    4. phys_bond_steric_strain_energy_limits
    5. phys_uhv_molecular_impingement_radical_poisoning
- 3 Constraints (table Constraint):
    1. Atomic Position Uncertainty Limit
    2. Thermal Vibrational Smearing Threshold
    3. Nanoscale van der Waals Stiction Barrier
- 2 Ideas:
    1. idea_aetherix_diamondoid_coldplate_heat_spreader
    2. idea_sovereign_desktop_atomic_layer_fab
- 2 Challenges:
    1. chal_smalley_fat_sticky_fingers_throughput_asymptote
    2. chal_uhv_vacuum_gas_impingement_radical_poisoning
- 1 KnowledgeEpisode:
    1. ke_report112_molecular_mechanosynthesis_apm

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
logger = logging.getLogger("ingest-report112")

# ==============================================================================
# DATA DEFINITIONS
# ==============================================================================

DOMAIN_DATA = {
    "id": "dom_molecular_mechanosynthesis_apm",
    "name": "Molecular Mechanosynthesis, Atomically Precise Manufacturing & Diamondoid Nanotechnology",
    "current_state_2026": "Zyvex Labs sub-nanometer Hydrogen Depassivation Lithography (HDL) on Si(100)-2x1 with 4-atom pixel digital current pulsing; closed-loop piezo creep and hysteresis compensation (<0.02 nm/hr drift); single-atom phosphorus placement via PH3 dosing; qPlus non-contact AFM chemical bond imaging; Foresight Institute diamond mechanosynthesis roadmaps; and DNA origami 3D nanomechanical breadboards positioned for catalytic moiety alignment.",
    "physical_constraints": json.dumps([
        "Heisenberg Uncertainty Limit in Atomic Positional Accuracy (Delta-x >= hbar / 2 Delta-p)",
        "Thermal Vibrational RMS Displacement Smearing (<u^2>^1/2 = sqrt(3 k_B T / k))",
        "Lennard-Jones van der Waals Surface Stiction and Casimir Adhesion Forces",
        "Bond Steric Strain Energy Limits in Diamondoid Molecular Cages",
        "Kinetic Gas Impingement Rate and Radical Tooltip Poisoning in Vacuum"
    ]),
    "capital_constraints": json.dumps([
        "Cryogenic Ultra-High Vacuum Scanning Probe Lithography Instrumentation CapEx ($1.5M - $5M per system)",
        "Parallel MEMS Multi-Tip Cantilever Array Lithography Scaling",
        "Custom Automated Oligonucleotide Synthesis for Megadalton DNA Scaffolds",
        "Sub-Angstrom Capacitive and Laser Interferometric Metrology Calibration"
    ]),
    "key_players": json.dumps([
        "Zyvex Labs", "Foresight Institute", "Atomically Precise Manufacturing Consortium",
        "Institute for Molecular Manufacturing", "National Institute for Materials Science (NIMS)",
        "Oak Ridge National Laboratory", "IBM Research Zurich", "Aetherix Systems"
    ]),
    "prediction_2030": "Deterministic, single-carbon-dimer (C2) mechanosynthetic placement onto a diamond surface demonstrated in UHV; 128-tip parallel hydrogen depassivation lithography operational with write throughput > 0.1 mm2/hr; stabilized DNA origami vacuum templates validated.",
    "prediction_2035": "1,024-tip parallel diamond mechanosynthesis systems commercially operational; monolithic atomically precise pure 12C diamond cold-plates integrated into 2.5D/3D CoWoS computing interposers with thermal conductivity > 3,200 W/m*K.",
    "prediction_2040": "Convergent assembly nanofactories synthesizing macroscale diamondoid structural composite rods (E > 1,000 GPa) and radiation-hard diamond electronic logic gates from methane and acetylene feedstocks.",
    "asi_impact": "Bypasses the multi-billion-dollar semiconductor gigafab asymptote by enabling bottom-up, atomically flawless computing substrates, single-atom quantum processors, and pure diamondoid thermal heat spreaders directly from desktop mechanosynthetic chambers.",
    "opportunity_windows": json.dumps([
        "Sub-angstrom qPlus AFM frequency-modulation sensor heads and high-stiffness quartz tuning forks",
        "Real-time edge neural inference for piezotube drift, hysteresis, and creep inverse compensation",
        "Isotopically pure 12C diamond cold-plate thermal spreaders for multi-reticle stitched AI packaging",
        "Inorganic-mineralized (silica/alumina) DNA origami 3D breadboards for vacuum catalyst positioning"
    ]),
    "dead_zones": json.dumps([
        "High-NA EUV optical lithography attempting to scale past sub-1nm nodes with stochastic photon noise",
        "Bulk statistical solution synthesis attempting to build complex diamondoid molecular machines",
        "Uncooled room-temperature (300 K) compliant scanning probe arms attempting atomic precision",
        "Macroscopic convective cooling for compute modules exceeding 1 kW/cm2 heat dissipation"
    ])
}

TECHNOLOGIES_DATA = [
    {
        "id": "tech_stm_hydrogen_depassivation_lithography",
        "name": "Scanning Tunneling Hydrogen Depassivation Lithography (STM-HDL)",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "trl": 6,
        "description": "Sub-nanometer vector-guided digital lithography utilizing scanning tunneling tip electron injection to selectively desorb single hydrogen atoms or 4-atom dimer pixels from passivated Si(100)-2x1:H surfaces in UHV.",
        "physical_bottleneck": "Vibrational ladder climbing phonon relaxation lifetime (tau ~ 10-50 ps) bounding low-voltage desorption yield (Y ~ 10^-8 atoms/electron).",
        "capital_bottleneck": "UHV chamber integration and high-bandwidth closed-loop piezo controller CapEx ($1M+).",
        "when_mature": "2027",
        "who_owns_it": "Zyvex Labs, ORNL, UNSW",
        "opportunity_gap": "Automated multi-atom pixel current pulse shaping with real-time piezo creep cancellation.",
        "asi_acceleration": "Superintelligence accelerates real-time neural tip trajectory planning and automatic defect error-correction."
    },
    {
        "id": "tech_diamondoid_radical_abstraction_tooltips",
        "name": "Diamondoid Radical Abstraction & Donation Tooltips (HAbst / HDon)",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "trl": 4,
        "description": "Atomically sharp chemical tooltips comprising ethynyl radicals (Ad-C#C.) or germyl hydrides (Ad-GeH3) mounted on rigid diamondoid adamantane handles to selectively abstract or donate hydrogen atoms with sub-angstrom positional control.",
        "physical_bottleneck": "Radical tooltip chemical deactivation by residual vacuum gas impingement (CO, H2O).",
        "capital_bottleneck": "Specialized organic synthetic precursor synthesis and tip functionalization transfer protocols.",
        "when_mature": "2028",
        "who_owns_it": "Foresight Institute, APM Consortium, Merkle-Freitas Research Team",
        "opportunity_gap": "In-situ field-evaporation tooltip regeneration stations within the UHV chamber.",
        "asi_acceleration": "Automated molecular dynamics DFT potential energy surface calculations for zero-barrier abstraction."
    },
    {
        "id": "tech_dna_origami_macromolecular_jigs",
        "name": "Scaffolded DNA Origami 3D Nanomechanical Positioning Jigs",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "trl": 5,
        "description": "Engineered 3D nucleic acid origami architectures (hexagonal and square bundles) providing 0.34 nm pitch addressability to constrain catalytic moieties, diradical traps, and reactants with sub-nanometer spatial tolerance.",
        "physical_bottleneck": "Structural denaturation in non-aqueous, dry, or vacuum environments.",
        "capital_bottleneck": "Cost of high-throughput custom staple oligonucleotide synthesis libraries.",
        "when_mature": "2029",
        "who_owns_it": "Wyss Institute, Max Planck Institute for Medical Research, Technical University Munich",
        "opportunity_gap": "Conformal silica sol-gel and atomic layer deposition alumina mineralization for vacuum hardening.",
        "asi_acceleration": "Generative neural inverse origami folding models generating ultra-stiff mechanical jigs."
    },
    {
        "id": "tech_carbon_carbon_dimer_mechanosynthesis",
        "name": "Positional Carbon-Carbon Dimer Mechanosynthesis (DCB6 Deposition)",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "trl": 3,
        "description": "Mechanically guided deposition of dicarbon units (C2) onto radical-activated diamond C(100)-2x1 or C(110) surfaces using dual-point cleavable tooltip cages to build diamondoid lattices atom-by-atom.",
        "physical_bottleneck": "Steric strain energy limits in transfer cages and differential bond cleavage selectivity.",
        "capital_bottleneck": "Low-temperature (<4 K) UHV AFM/STM facilities with picometer vibrational isolation.",
        "when_mature": "2030",
        "who_owns_it": "Foresight Institute APM Foundry, NIMS Japan, Aetherix Systems",
        "opportunity_gap": "Closed-loop dicarbon reloading protocols operating continuously in vacuum.",
        "asi_acceleration": "Quantum electronic structure simulation of non-adiabatic radical bond-breaking dynamics."
    },
    {
        "id": "tech_uhv_cryogenic_stm_atomic_assembler",
        "name": "Ultra-High-Vacuum Cryo-STM Atomic Assembler Chambers",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "trl": 5,
        "description": "Integrated mechanosynthetic manufacturing chamber operating at base pressure P < 10^-11 Torr and cryogenic temperatures (4.2 K - 77 K) with pulse-tube refrigeration, non-evaporable getter pumping, and multi-axis capacitive probe gantries.",
        "physical_bottleneck": "Acoustic and seismic mechanical vibration transmission smearing sub-angstrom tool coordinates.",
        "capital_bottleneck": "High CapEx of multi-stage vibration isolation tables and cryo-vacuum hardware.",
        "when_mature": "2028",
        "who_owns_it": "Zyvex Labs, Scienta Omicron, Unisoku, Createc",
        "opportunity_gap": "Compact desktop-scale (15-liter) sovereign UHV cryostat architectures requiring zero liquid helium.",
        "asi_acceleration": "Autonomous edge neural control loops canceling thermal drift and ambient mechanical vibration."
    },
    {
        "id": "tech_sub_angstrom_qplus_ncafm_metrology",
        "name": "Sub-Angstrom Frequency-Modulation qPlus Sensor nc-AFM Metrology",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "trl": 6,
        "description": "Non-contact atomic force microscopy utilizing rigid quartz tuning fork sensors (k ~ 1,800 N/m, f0 ~ 30 kHz) operating at sub-angstrom oscillation amplitudes to measure chemical force gradients (<1 pN) and map covalent bonds without tunnel current.",
        "physical_bottleneck": "Phase-locked loop detector noise and thermal Brownian motion of the sensor prong.",
        "capital_bottleneck": "High-speed FPGA digital demodulation electronics and specialized pre-amplifier circuits.",
        "when_mature": "2027",
        "who_owns_it": "Giessibl Group, Scienta Omicron, IBM Zurich",
        "opportunity_gap": "Real-time chemical identification of individual surface atoms via frequency-shift force distance curves.",
        "asi_acceleration": "Automated machine learning inversion of 3D frequency-shift volumes into true atomic potential landscapes."
    },
    {
        "id": "tech_convergent_fractal_nanofactory_assembly",
        "name": "Drexlerian Convergent Nanofactory Acoustic Assembly Architecture",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "trl": 2,
        "description": "Hierarchical multi-tier convergent manufacturing architecture combining 10^9 nanoscale mechanosynthetic blocks into micro-, milli-, and macro-scale components, powered by gigahertz acoustic stress waves in low-attenuation diamondoid rods.",
        "physical_bottleneck": "Massive parallelization routing, block-to-block alignment tolerance, and acoustic harmonic dissipation.",
        "capital_bottleneck": "Multi-tier MEMS fabrication and micro-robotics infrastructure ($100M+).",
        "when_mature": "2034",
        "who_owns_it": "Institute for Molecular Manufacturing, Foresight Institute",
        "opportunity_gap": "Acoustic power transmission manifolds achieving >99% thermodynamic efficiency at 77 K.",
        "asi_acceleration": "Full-stack architectural simulation of fractal conveyor queues and automated fault isolation."
    },
    {
        "id": "tech_pure_c12_isotopic_diamond_coldplate",
        "name": "Monolithic Isotopically Pure Carbon-12 Single-Crystal Diamond Cold-Plate",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "trl": 4,
        "description": "Atomically precise single-crystal 12C diamond thermal spreaders (>99.999% isotopic purity) bonded at sub-angstrom roughness to advanced multi-reticle packaging, achieving room-temperature thermal conductivity kappa > 3,300 W/m*K.",
        "physical_bottleneck": "Phonon Kapitza boundary thermal resistance across diamond-to-silicon and diamond-to-GaN interfaces.",
        "capital_bottleneck": "Isotopic carbon-12 methane feedstock enrichment and CVD/mechanosynthetic deposition systems.",
        "when_mature": "2031",
        "who_owns_it": "Aetherix Systems, Diamond Foundry, Element Six",
        "opportunity_gap": "Atomically stitched covalent bonding eliminating thermal interface materials in CoWoS packaging.",
        "asi_acceleration": "Predictive atomistic phonon wave-packet simulations optimizing interfacial phonon transmission coefficients."
    }
]

COMPANIES_DATA = [
    {
        "id": "comp_zyvex_labs",
        "name": "Zyvex Labs LLC",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "vision": "Commercialize digital atomic-precision manufacturing tools and scanning tunneling lithography systems for quantum computing and advanced packaging.",
        "infrastructure_layer": "Atomically Precise Scanning Probe Tooling & Lithography",
        "monopoly_vector": "vec_cowos_reticle_stitching",
        "moat_type": "ZyVector Sub-Nanometer Control IP + Digital Hydrogen Depassivation Patents",
        "founder_leverage": "Licensing sub-nanometer vector control systems and multi-atom pixel exposure firmware.",
        "terafab_relationship": "Direct supplier of digital dopant placement and atomic mask lithography to sovereign foundries.",
        "capital_path": "DARPA / DOE contracts, commercial ZyVector tool shipments to quantum computing research consortia.",
        "asi_survival": "High; foundational provider of sub-angstrom physical matter manipulation tooling.",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_foresight_institute_apm_foundry",
        "name": "Foresight Institute APM Foundry",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "vision": "Catalyze the development and deployment of molecular mechanosynthesis, diamondoid nanofactories, and atomically precise hardware compilers.",
        "infrastructure_layer": "Molecular Nanotechnology Architecture & Toolset Standards",
        "monopoly_vector": "vec_orbital_thermal",
        "moat_type": "Diamond Mechanosynthesis IP Portfolio + Global APM Research Network Monopoly",
        "founder_leverage": "Leveraging open-source APM tool designs, molecular machine roadmaps, and Feynman Prize networks.",
        "terafab_relationship": "Architectural roadmap designer for sovereign molecular assembler fabs.",
        "capital_path": "Philanthropic endowment, frontier deep-tech syndicate grants, molecular design royalties.",
        "asi_survival": "Critical; defines the theoretical and experimental milestones for superintelligent hardware bootstrapping.",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_atomically_precise_manufacturing_consortium",
        "name": "Atomically Precise Manufacturing Consortium (APMC)",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "vision": "Unite national labs, universities, and commercial probe microscopy leaders to establish parallel tip mechanosynthetic manufacturing standards.",
        "infrastructure_layer": "Multi-Tip Parallel SPM Metrology & Process Foundry",
        "monopoly_vector": "vec_cowos_reticle_stitching",
        "moat_type": "Multi-Beam & Parallel Cantilever Array Process Monopsony",
        "founder_leverage": "Accessing standardized parallel SPM drivers and open-source UHV hardware designs.",
        "terafab_relationship": "Equipment and process consortium bridging lab-scale SPM to industrial pilot lines.",
        "capital_path": "Public-private partnership funding from US, EU, and Japanese semiconductor roadmaps.",
        "asi_survival": "High; aggregates industrial capacity for parallel tip scaling.",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_aetherix_diamondoid",
        "name": "Aetherix Diamondoid Systems",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "vision": "Deploy sovereign desktop ultra-high vacuum mechanosynthetic assemblers and monolithic pure 12C diamond cold-plates for AI hardware infrastructure.",
        "infrastructure_layer": "Sovereign Desktop APM Hardware & Diamond Heat Spreaders",
        "monopoly_vector": "vec_cowos_reticle_stitching",
        "moat_type": "Edge Neural Inverse Creep Cancellation + Pure 12C Diamond Cold-Plate Integration IP",
        "founder_leverage": "Direct alignment with Founder Operator's compute architecture running local real-time edge control on local developer workstation.",
        "terafab_relationship": "Sovereign hardware stack breaking reliance on external High-NA EUV gigafabs.",
        "capital_path": "Bootstrapped sovereign cash flow, high-margin cold-plate component sales to AI hyperscalers.",
        "asi_survival": "Uncompromised; physical foundation of sovereign Aetherix compute nodes.",
        "created_at": "2026-10-31"
    }
]

PHYSICS_CONSTRAINTS_DATA = [
    {
        "id": "phys_heisenberg_uncertainty_atomic_positioning",
        "constraint_name": "Heisenberg Quantum Position Uncertainty Limit",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "law": "Delta-x * Delta-p >= hbar / 2; for a carbon atom in a diamond lattice (k ~ 450 N/m), zero-point spatial uncertainty is Delta-x0 = sqrt(hbar / (2 m omega)) ~ 0.0042 nm (0.042 Angstroms), which is <3% of the C-C bond length (0.154 nm).",
        "current_limit": "Mechanical probe compliance and macroscopic vibrational coupling inject noise orders of magnitude above the quantum limit.",
        "theoretical_limit": "Quantum zero-point motion strictly permits atomically precise covalent bond placement without quantum wavefunction smearing.",
        "gap_opportunity": "High-stiffness quartz sensors (k > 1,800 N/m) eliminating thermal jump-to-contact instabilities."
    },
    {
        "id": "phys_thermal_vibrational_rms_smearing",
        "constraint_name": "Thermal Vibrational Amplitude & Debye-Waller Factor Smearing",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "law": "<u^2>^1/2 = sqrt(3 k_B T / k); at room temperature (300 K), compliant probe arms (k ~ 1 N/m) exhibit thermal RMS smearing of 0.111 nm (1.11 Angstroms), exceeding atomic placement tolerance.",
        "current_limit": "Room-temperature SPM lithography suffers from stochastic thermal hopping and tip apex atom migration.",
        "theoretical_limit": "Cryogenic operation at 4.2 K suppresses thermal RMS displacement to <0.013 nm (<0.13 Angstroms), locking coordinates into deterministic ground-state wells.",
        "gap_opportunity": "Closed-cycle cryocoolers maintaining 4.2 K base temperatures in compact desktop UHV chambers."
    },
    {
        "id": "phys_van_der_waals_casimir_surface_stiction",
        "constraint_name": "Lennard-Jones van der Waals Surface Stiction & Casimir Boundary",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "law": "F_vdW(d) = A_H * R / (6 d^2); attractive London dispersion forces produce 2-5 nN adhesive pull on nanoscale tips at d ~ 0.3 nm, causing Smalley's 'sticky finger' failure upon retraction.",
        "current_limit": "Non-specific tip-surface adhesion fractures nanoscale structures during mechanical retraction.",
        "theoretical_limit": "Differential bond energetics where covalent bond formation (Delta-H ~ 350 kJ/mol) exceeds dispersion pull (<40 kJ/mol) and cleavable support bonds (300 kJ/mol), enabling clean release.",
        "gap_opportunity": "Hydrogen-passivated diamondoid handles with localized radical apices and engineered cleavable Si-C/Ge-C support bonds."
    },
    {
        "id": "phys_bond_steric_strain_energy_limits",
        "constraint_name": "Bond Steric Strain Energy Limits in Diamondoid Molecular Cages",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "law": "E_strain = 0.5 * sum(k_theta * (theta - theta0)^2); angular distortion below 85 degrees induces steric strain > 1.5 eV/atom, triggering spontaneous homolytic ring-opening and radical isomerization.",
        "current_limit": "Synthesis of hyper-strained polycyclic carbon cages suffers from thermal rearrangement and low yield.",
        "theoretical_limit": "Mechanosynthetic reaction pathways constrained to strain energies <0.6 eV/atom remain kinetically stable indefinitely in UHV.",
        "gap_opportunity": "Computational automated reaction coordinate screening enforcing steric strain limits across all intermediates."
    },
    {
        "id": "phys_uhv_molecular_impingement_radical_poisoning",
        "constraint_name": "Kinetic Vacuum Gas Impingement Rate & Radical Tooltip Poisoning",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "law": "J = P / sqrt(2 * pi * m * k_B * T); at P = 10^-11 Torr, background gas impingement produces 1 monolayer in ~28 hours, poisoning unprotected radical tooltips (C#C.) within tens of minutes.",
        "current_limit": "Standard UHV systems require periodic baking and manual tooltip replacement following contamination.",
        "theoretical_limit": "Cryogenic 4.2 K copper radiation shields achieve local partial pressures P < 10^-14 Torr, extending tooltip working lifetime to >100 days.",
        "gap_opportunity": "In-situ field-evaporation and sacrificial hydrogen-abstraction tooltip regeneration stations."
    }
]

LEGACY_CONSTRAINTS_DATA = [
    {"name": "Atomic Position Uncertainty Limit", "domain": "Quantum Mechanics"},
    {"name": "Thermal Vibrational Smearing Threshold", "domain": "Thermodynamics"},
    {"name": "Nanoscale van der Waals Stiction Barrier", "domain": "Surface Chemistry"}
]

PREDICTIONS_DATA = [
    {
        "id": "pred_apm_single_dimer_placement_2027",
        "claim": "Laboratory demonstration of deterministic, single-carbon-dimer (C2) mechanosynthetic placement onto a diamond surface via scanning probe in ultra-high vacuum with zero atomic defects.",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "confidence": 0.82,
        "timeframe": "2027",
        "evidence_for": "Zyvex Labs 4-atom pixel digital lithography success on silicon; Foresight Institute DFT reaction coordinate simulations; qPlus AFM bond-imaging resolution.",
        "evidence_against": "Complexity of UHV dicarbon source reloading and mechanical tooltip wear.",
        "resolved": False,
        "resolution": "Pending resolution by 2027-12-31.",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_dna_origami_vacuum_metrology_2029",
        "claim": "Structurally stabilized (silica or alumina mineralized) 3D DNA origami nanomechanical breadboard verified to maintain sub-nanometer catalytic addressability under UHV environment (P < 10^-9 Torr).",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "confidence": 0.88,
        "timeframe": "2029",
        "evidence_for": "Successful silica sol-gel replication and low-temperature ALD alumina coating of DNA origami structures; vacuum AFM verification of lattice integrity.",
        "evidence_against": "Dehydration cracking and micro-cantilever damage during solvent removal.",
        "resolved": False,
        "resolution": "Pending resolution by 2029-06-30.",
        "resolution_date": "2029-06-30",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_parallel_hdl_array_1024_tips_2031",
        "claim": "Automated parallel scanning probe system operating >= 1,024 tips simultaneously executing Hydrogen Depassivation Lithography on silicon with write throughput exceeding 1 mm2/hour.",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "confidence": 0.76,
        "timeframe": "2031",
        "evidence_for": "MEMS parallel cantilever array development by APMC and Zyvex Labs; FPGA multi-channel real-time feedback controllers.",
        "evidence_against": "Tip-to-tip height uniformity variation and multi-tip mechanical cross-talk resonance.",
        "resolved": False,
        "resolution": "Pending resolution by 2031-12-31.",
        "resolution_date": "2031-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_monolithic_diamond_coldplate_cowos_2034",
        "claim": "Commercial release of atomically precise, single-crystal 12C diamond cold-plate interposers for advanced packaging (CoWoS/CFET), achieving thermal conductivity kappa > 3,200 W/m*K.",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "confidence": 0.79,
        "timeframe": "2034",
        "evidence_for": "Isotopically purified 12C CVD diamond benchmarks; sub-angstrom diamond surface polishing; elimination of thermal throttling in 50 kW rack compute dies.",
        "evidence_against": "High CapEx of isotopic carbon-12 enrichment and wafer-scale diamond heteroepitaxy defects.",
        "resolved": False,
        "resolution": "Pending resolution by 2034-10-31.",
        "resolution_date": "2034-10-31",
        "created_at": "2026-10-31"
    }
]

IDEAS_DATA = [
    {
        "id": "idea_aetherix_diamondoid_coldplate_heat_spreader",
        "title": "Aetherix Monolithic Pure 12C Diamond Cold-Plate Atomic Precision Heat Spreader",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "description": "Atomically precise, single-crystal isotopically enriched 12C diamond micro-heat spreaders (>99.999% 12C) bonded directly to multi-reticle computing dies with sub-angstrom surface roughness, achieving thermal conductivity kappa > 3,300 W/m*K and eliminating thermal throttling in multi-reticle advanced packaging.",
        "stage": "Engineering Architecture",
        "first_principles_basis": "Callaway phonon transport model proves elimination of 13C mass-difference scattering maximizes phonon mean free path; acoustic mismatch model predicts 72% phonon transmission across atomically stitched Si-Diamond interfaces.",
        "assumptions": "Isotopically enriched 12C methane feedstock scaled; bonding surface roughness Ra < 0.05 nm.",
        "kill_conditions": "Kapitza thermal boundary resistance exceeding 5.0 x 10^-8 m2*K/W due to interfacial oxide contamination.",
        "physical_bottleneck": "Phonon boundary scattering and lattice mismatch acoustic reflection.",
        "infrastructure_layer": "AI Semiconductor Advanced Packaging & Thermal Infrastructure",
        "asi_survival_score": 9.8,
        "capital_required": "$3.5M (prototyping and low-defect bonding instrumentation)",
        "timeline_to_revenue": "4-6 years",
        "moat_type": "Isotopic 12C Diamond Epitaxy IP + Atomically Stitched Packaging Interposer Patents",
        "created_at": "2026-10"
    },
    {
        "id": "idea_sovereign_desktop_atomic_layer_fab",
        "title": "Sovereign Desktop UHV Atomic Layer Mechanosynthetic Prototyping Fab",
        "domain": "dom_molecular_mechanosynthesis_apm",
        "description": "Compact benchtop (15-liter) ultra-high vacuum chamber operating at P < 5 x 10^-11 Torr and 4.2 K closed-cycle cryocooling, controlled by a local local developer workstation workstation running real-time edge neural inference for piezo creep/hysteresis compensation and autonomous digital single-atom logic fabrication.",
        "stage": "Advanced Conceptual Design",
        "first_principles_basis": "Eliminates billion-dollar optical cleanroom gigafab dependencies by executing direct deterministic atom-by-atom digital lithography in a closed vacuum volume.",
        "assumptions": "Quantized real-time neural edge models maintain <2.5 ms feedback latency on M-series unified memory; closed-cycle cryocooling operates without liquid helium.",
        "kill_conditions": "Uncompensated ambient vibrational noise exceeding 0.05 nm amplitude.",
        "physical_bottleneck": "Piezo drift, creep, and hysteresis under high-frequency vector scan transitions.",
        "infrastructure_layer": "Sovereign Decentralized Computing Hardware Infrastructure",
        "asi_survival_score": 9.9,
        "capital_required": "$150k (total bill of materials for desktop UHV chamber and probe gantry)",
        "timeline_to_revenue": "3-5 years",
        "moat_type": "Edge Neural Inverse Creep Compensation Firmware + Compact Cryo-UHV Chamber IP",
        "created_at": "2026-10"
    }
]

CHALLENGES_DATA = [
    {
        "id": "chal_smalley_fat_sticky_fingers_throughput_asymptote",
        "target": "idea_sovereign_desktop_atomic_layer_fab",
        "challenge_type": "Geometric & Throughput Physical Barrier",
        "steel_man": "Richard Smalley's fundamental objection holds that manipulating tools require bulky supporting atoms ('fat fingers') that cannot access crowded lattice sites, while attractive van der Waals forces ('sticky fingers') prevent clean tool retraction without tearing the substrate; single-probe throughput (10^-20 kg/s) requires billions of years for macroscopic synthesis.",
        "destruction_argument": "Quantum chemistry proves the active manipulating 'finger' is a single radical atom (C#C.) atop a rigid diamondoid adamantane cage smaller than the unit cell. Chemical bond formation (350 kJ/mol) vastly exceeds van der Waals dispersion (<40 kJ/mol) and engineered tooltip support bonds (300 kJ/mol), ensuring clean retraction. Throughput is solved via Drexlerian convergent assembly operating 10^9 tips in fractal hierarchy.",
        "severity": 9,
        "survival_condition": "Demonstration of clean single-dimer placement and tool retraction without substrate stiction or dislocation."
    },
    {
        "id": "chal_uhv_vacuum_gas_impingement_radical_poisoning",
        "target": "idea_aetherix_diamondoid_coldplate_heat_spreader",
        "challenge_type": "Chemical Radical Deactivation Failure",
        "steel_man": "Even at UHV pressures of 10^-11 Torr, background gas impingement (CO, H2O, O2) delivers ~3.8 molecules/um2*s, reacting with zero barrier with active tooltip radicals and surface dangling bonds, permanently poisoning the assembler within tens of minutes.",
        "destruction_argument": "Surrounding the mechanosynthetic build zone with 4.2 K copper cryo-shrouds achieves local cryopumping partial pressures P < 10^-14 Torr, extending monolayer impingement times past 100 days; automated in-situ tooltip regeneration stations clean poisoned apices in seconds via pulsed field evaporation.",
        "severity": 8,
        "survival_condition": "Demonstrated tooltip operation in cryo-UHV for >100 hours without loss of chemical abstraction fidelity."
    }
]

KNOWLEDGE_EPISODE_DATA = {
    "id": "ke_report112_molecular_mechanosynthesis_apm",
    "source": "REPORT_112_Molecular_Mechanosynthesis_APM_Late2026.md",
    "content_summary": "Comprehensive first-principles engineering monograph detailing molecular mechanosynthesis, diamondoid lattice elastic mechanics (E > 1,000 GPa, kappa > 3,300 W/m*K), Freitas-Merkle minimal toolsets (HAbst, HDon, DCB6), Zyvex Labs sub-nanometer STM Hydrogen Depassivation Lithography, qPlus sensor sub-angstrom nc-AFM metrology, 3D DNA origami nanomechanical breadboards, fundamental physics constraints (Heisenberg, thermal RMS smearing at 300 K vs 4 K, van der Waals stiction, steric strain), and sovereign desktop APM prototyping architectures.",
    "domain": "dom_molecular_mechanosynthesis_apm",
    "key_entities": json.dumps([
        "Zyvex Labs", "Foresight Institute", "APMC", "Institute for Molecular Manufacturing",
        "Aetherix Systems", "Element Six", "Scienta Omicron"
    ]),
    "key_insights": json.dumps([
        "Conventional semiconductor manufacturing has reached a quantum stochastic ceiling; bottom-up mechanosynthesis bypasses statistical bulk chemistry via deterministic potential energy landscapes.",
        "Diamondoid lattices possess theoretical Young's modulus E > 1,000 GPa and acoustic speeds vs ~ 18,000 m/s, enabling gigahertz nanomechanical logic clocking with low acoustic attenuation.",
        "Freitas-Merkle minimal toolsets utilize exothermic radical abstraction (Delta-H = -135 kJ/mol) and dicarbon dimer placement with low activation barriers (<15 kJ/mol).",
        "Hydrogen Depassivation Lithography on Si(100)-2x1:H achieves sub-nanometer spatial addressability via truncated vibrational ladder climbing and 4-atom pixel digital pulsing.",
        "Thermal RMS vibrational smearing mandates cryogenic operation (4.2 K) or stiff sensors (k > 1,800 N/m) to suppress coordinate smearing below 0.01 nm.",
        "Monolithic pure 12C diamond cold-plates achieve kappa > 3,300 W/m*K, eliminating thermal throttling in multi-reticle stitched CoWoS computing packages."
    ]),
    "contradicts": "Smalley fat/sticky fingers impossibility arguments, high-NA EUV optical lithography scaling beyond sub-1nm nodes, convective cooling sustainability for multi-reticle AI processors.",
    "supports": "Future OS Sovereign Hardware Infrastructure, Desktop UHV Nanofabrication, CoWoS Multi-Reticle Advanced Packaging Monopsony.",
    "ingested_at": "2026-10-31"
}

RELATIONSHIPS = [
    # TECH_IN_DOMAIN (Technology -> Domain)
    ("Technology", "tech_stm_hydrogen_depassivation_lithography", "TECH_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Technology", "tech_diamondoid_radical_abstraction_tooltips", "TECH_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Technology", "tech_dna_origami_macromolecular_jigs", "TECH_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Technology", "tech_carbon_carbon_dimer_mechanosynthesis", "TECH_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Technology", "tech_uhv_cryogenic_stm_atomic_assembler", "TECH_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Technology", "tech_sub_angstrom_qplus_ncafm_metrology", "TECH_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Technology", "tech_convergent_fractal_nanofactory_assembly", "TECH_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Technology", "tech_pure_c12_isotopic_diamond_coldplate", "TECH_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),

    # COMP_IN_DOMAIN (Company -> Domain)
    ("Company", "comp_zyvex_labs", "COMP_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Company", "comp_foresight_institute_apm_foundry", "COMP_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Company", "comp_atomically_precise_manufacturing_consortium", "COMP_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Company", "comp_aetherix_diamondoid", "COMP_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),

    # PRED_IN_DOMAIN (Prediction -> Domain)
    ("Prediction", "pred_apm_single_dimer_placement_2027", "PRED_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Prediction", "pred_dna_origami_vacuum_metrology_2029", "PRED_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Prediction", "pred_parallel_hdl_array_1024_tips_2031", "PRED_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Prediction", "pred_monolithic_diamond_coldplate_cowos_2034", "PRED_IN_DOMAIN", "Domain", "dom_molecular_mechanosynthesis_apm"),

    # COMP_BUILDS_TECH (Company -> Technology)
    ("Company", "comp_zyvex_labs", "COMP_BUILDS_TECH", "Technology", "tech_stm_hydrogen_depassivation_lithography"),
    ("Company", "comp_zyvex_labs", "COMP_BUILDS_TECH", "Technology", "tech_uhv_cryogenic_stm_atomic_assembler"),
    ("Company", "comp_foresight_institute_apm_foundry", "COMP_BUILDS_TECH", "Technology", "tech_diamondoid_radical_abstraction_tooltips"),
    ("Company", "comp_foresight_institute_apm_foundry", "COMP_BUILDS_TECH", "Technology", "tech_convergent_fractal_nanofactory_assembly"),
    ("Company", "comp_atomically_precise_manufacturing_consortium", "COMP_BUILDS_TECH", "Technology", "tech_sub_angstrom_qplus_ncafm_metrology"),
    ("Company", "comp_aetherix_diamondoid", "COMP_BUILDS_TECH", "Technology", "tech_carbon_carbon_dimer_mechanosynthesis"),
    ("Company", "comp_aetherix_diamondoid", "COMP_BUILDS_TECH", "Technology", "tech_pure_c12_isotopic_diamond_coldplate"),

    # DEPENDS_ON (Technology -> Technology)
    ("Technology", "tech_carbon_carbon_dimer_mechanosynthesis", "DEPENDS_ON", "Technology", "tech_diamondoid_radical_abstraction_tooltips"),
    ("Technology", "tech_carbon_carbon_dimer_mechanosynthesis", "DEPENDS_ON", "Technology", "tech_uhv_cryogenic_stm_atomic_assembler"),
    ("Technology", "tech_sub_angstrom_qplus_ncafm_metrology", "DEPENDS_ON", "Technology", "tech_uhv_cryogenic_stm_atomic_assembler"),
    ("Technology", "tech_pure_c12_isotopic_diamond_coldplate", "DEPENDS_ON", "Technology", "tech_carbon_carbon_dimer_mechanosynthesis"),
    ("Technology", "tech_convergent_fractal_nanofactory_assembly", "DEPENDS_ON", "Technology", "tech_carbon_carbon_dimer_mechanosynthesis"),

    # CONSTRAINS (PhysicsConstraint -> Technology)
    ("PhysicsConstraint", "phys_heisenberg_uncertainty_atomic_positioning", "CONSTRAINS", "Technology", "tech_sub_angstrom_qplus_ncafm_metrology"),
    ("PhysicsConstraint", "phys_thermal_vibrational_rms_smearing", "CONSTRAINS", "Technology", "tech_uhv_cryogenic_stm_atomic_assembler"),
    ("PhysicsConstraint", "phys_van_der_waals_casimir_surface_stiction", "CONSTRAINS", "Technology", "tech_diamondoid_radical_abstraction_tooltips"),
    ("PhysicsConstraint", "phys_bond_steric_strain_energy_limits", "CONSTRAINS", "Technology", "tech_carbon_carbon_dimer_mechanosynthesis"),
    ("PhysicsConstraint", "phys_uhv_molecular_impingement_radical_poisoning", "CONSTRAINS", "Technology", "tech_diamondoid_radical_abstraction_tooltips"),

    # BELONGS_TO (Idea -> Domain)
    ("Idea", "idea_aetherix_diamondoid_coldplate_heat_spreader", "BELONGS_TO", "Domain", "dom_molecular_mechanosynthesis_apm"),
    ("Idea", "idea_sovereign_desktop_atomic_layer_fab", "BELONGS_TO", "Domain", "dom_molecular_mechanosynthesis_apm"),

    # CHALLENGES (Challenge -> Idea)
    ("Challenge", "chal_smalley_fat_sticky_fingers_throughput_asymptote", "CHALLENGES", "Idea", "idea_sovereign_desktop_atomic_layer_fab"),
    ("Challenge", "chal_uhv_vacuum_gas_impingement_radical_poisoning", "CHALLENGES", "Idea", "idea_aetherix_diamondoid_coldplate_heat_spreader"),

    # PART_OF (Idea -> MonopolyVector strictly canonical 8)
    ("Idea", "idea_aetherix_diamondoid_coldplate_heat_spreader", "PART_OF", "MonopolyVector", "vec_cowos_reticle_stitching"),
    ("Idea", "idea_sovereign_desktop_atomic_layer_fab", "PART_OF", "MonopolyVector", "vec_orbital_thermal"),

    # ENABLES (Technology -> MonopolyVector strictly canonical 8)
    ("Technology", "tech_pure_c12_isotopic_diamond_coldplate", "ENABLES", "MonopolyVector", "vec_cowos_reticle_stitching"),
    ("Technology", "tech_carbon_carbon_dimer_mechanosynthesis", "ENABLES", "MonopolyVector", "vec_cowos_reticle_stitching"),
    ("Technology", "tech_uhv_cryogenic_stm_atomic_assembler", "ENABLES", "MonopolyVector", "vec_orbital_thermal"),
    ("Technology", "tech_sub_angstrom_qplus_ncafm_metrology", "ENABLES", "MonopolyVector", "vec_cowos_reticle_stitching"),
    ("Technology", "tech_convergent_fractal_nanofactory_assembly", "ENABLES", "MonopolyVector", "vec_orbital_thermal")
]

# ==============================================================================
# INGESTION EXECUTION ENGINE
# ==============================================================================

async def main():
    logger.info("Initializing GraphEngine for Report 112 ingestion...")
    db_path = str(ROOT_DIR / "asi_graph_db")

    ge = None
    for attempt in range(15):
        try:
            ge = GraphEngine(db_path=db_path, read_only=False, fallback_on_lock=False)
            if ge.is_connected and not ge.read_only:
                logger.info(f"Connected to KùzuDB successfully on attempt {attempt + 1}.")
                break
        except Exception as e:
            logger.warning(f"Lock contention, retrying in 1.0s (attempt {attempt + 1}/15): {e}")
            await asyncio.sleep(1.0)

    assert ge is not None and ge.is_connected and not ge.read_only, "Failed to connect to KùzuDB in write mode!"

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
            ("tech_sub_angstrom_qplus_ncafm_metrology", "Atomic Position Uncertainty Limit"),
            ("tech_uhv_cryogenic_stm_atomic_assembler", "Thermal Vibrational Smearing Threshold"),
            ("tech_diamondoid_radical_abstraction_tooltips", "Nanoscale van der Waals Stiction Barrier")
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

    total_nodes = sum(nodes_census.values())
    total_rels = sum(relationships_census.values())

    stats = {
        "total_nodes": total_nodes,
        "total_relationships": total_rels,
        "nodes": dict(sorted(nodes_census.items())),
        "relationships": dict(sorted(relationships_census.items())),
        "domains": domain_list,
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    stats_path = ROOT_DIR / "db_stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)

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
    print("\nSUCCESS: Report 112 Ingested into Future OS KùzuDB.")
    print(json.dumps(result, indent=2))
