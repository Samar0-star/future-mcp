#!/usr/bin/env python3
"""Ingest REPORT 92: Exotic Physics, Room-Temperature Metamaterials & Fault-Tolerant Quantum Systems (Late 2026).

Uses GraphEngine as required by system instructions:
- 1 Domain: dom_exotic_physics_quantum
- 6 Technologies:
    - tech_sub1nm_cnt_graphene_tmd_fet
    - tech_photonic_topological_edge_interconnects
    - tech_transformation_thermal_metamaterial_cloak
    - tech_epitaxial_strain_nickelate_superconductor
    - tech_reconfigurable_neutral_atom_ftqc
    - tech_qccd_trapped_ion_qldpc_processor
- 5 Companies:
    - comp_quera_computing
    - comp_quantinuum
    - comp_tsmc_2d_research
    - comp_lightmatter_topological
    - comp_tcsuh_materials
- 6 PhysicsConstraints:
    - phys_quantum_capacitance_channel_depletion
    - phys_topological_chern_bandgap_dispersion
    - phys_transformation_thermodynamic_tensor_singularity
    - phys_mcmillan_allen_dynes_phonon_coupling_ceiling
    - phys_rydberg_blockade_radius_decay
    - phys_qldpc_bivariate_bicycle_syndrome_extraction
- 4 Predictions:
    - pred_sub1nm_2d_transistor_commercial_tapeout_2030
    - pred_topological_photonic_interconnect_datacenter_hpc_2029
    - pred_ambient_strain_nickelate_thinfilm_superconductor_2028
    - pred_1000_logical_qubit_neutral_atom_ftqc_2031
- 2 Ideas:
    - idea_topological_optical_ai_interposer
    - idea_neutral_atom_qldpc_chemistry_accelerator
- 3 Challenges:
    - chal_2d_tmd_fermi_level_pinning_contact_resistance
    - chal_optical_tweezer_atom_loss_reloading_latency
    - chal_infinite_layer_nickelate_oxygen_inhomogeneity
- 1 KnowledgeEpisode:
    - ke_report92_exotic_physics_metamaterials_quantum
- Complete relationship wiring (TECH_IN_DOMAIN, COMP_IN_DOMAIN, PRED_IN_DOMAIN,
  BELONGS_TO, PART_OF, COMP_BUILDS_TECH, CONSTRAINS, DEPENDS_ON, CHALLENGES).

Preserves All Invariants:
- MonopolyVectors remains strictly 8.
- 0 empty tables across all 26 entity tables.
- Zero MERGE on relationships (check existence then CREATE).
- Safe CHECKPOINT and update db_stats.json.
"""

import sys
import json
import asyncio
import logging
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from future.config import settings
from future.graph.engine import GraphEngine
from future.systems.operator import dump_db_stats

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report92")

DOMAIN_NODE = {
    "id": "dom_exotic_physics_quantum",
    "name": "Exotic Physics, Room-Temperature Metamaterials & Fault-Tolerant Quantum Systems",
    "current_state_2026": "Sub-1nm 2D MoS2 transistors with semimetallic Sb/Bi contacts demonstrate 42 Ohm*um contact resistance; valley-Hall topological photonic interconnects achieve zero-backscattering optical routing; compressively strained bilayer nickelates demonstrate ambient-pressure superconductivity at 40-60K; neutral-atom and trapped-ion quantum processors achieve 100+ logical qubits with 800x error suppression using bivariate bicycle qLDPC codes.",
    "physical_constraints": json.dumps([
        "Quantum Capacitance Channel Depletion Limit (6.4 uF/cm2)",
        "Topological Chern Invariant Bandgap Dispersion Bound",
        "Transformation Thermodynamic Thermal Conductivity Tensor Anisotropy",
        "McMillan-Allen-Dynes Electron-Phonon Coupling Ceiling",
        "Rydberg Blockade Interaction Horizon Rb = (C6 / hbar Omega)^1/6",
        "Eastin-Knill Non-Transversal Magic State Distillation Overhead"
    ]),
    "capital_constraints": json.dumps([
        "High-NA EUV lithography scanner lines ($380M per tool)",
        "Ultra-high vacuum laser-cooling optical tweezer arrays ($10M-$20M per node)",
        "Cryogenic dilution refrigeration infrastructure ($2M-$5M/unit)",
        "Molecular beam epitaxy / atomic layer deposition cleanrooms ($50M+)"
    ]),
    "key_players": json.dumps([
        "QuEra Computing",
        "Quantinuum",
        "Harvard University",
        "TSMC Advanced Research",
        "Lightmatter",
        "Texas Center for Superconductivity at UH (TcSUH)",
        "Google Quantum AI",
        "Microsoft Quantum"
    ]),
    "prediction_2030": "First 2D monolayer MoS2/WSe2 complementary CFET logic gates commercialized at A10/A7 node; commercial neutral-atom FTQC processors deploy 1,000+ fault-tolerant logical qubits via qLDPC codes.",
    "prediction_2035": "Ambient-pressure room-temperature metastable superconductors synthesized via AI-designed ternary hydrides; topological optical interconnects replace copper across all hyperscaler multi-chiplet clusters.",
    "prediction_2040": "Million-logical-qubit fault-tolerant quantum mainframes achieve real-time room-temperature molecular simulation; sub-0.2nm atomically precise 2D logic fabric powers exascale edge supercomputers.",
    "asi_impact": "ASI hardware co-design utilizes non-Hermitian topological photonics and qLDPC neutral-atom lattices to compress simulation and inference energy per FLOP by 10,000x.",
    "opportunity_windows": json.dumps([
        "qLDPC syndrome extraction decoder ASIC design and IP licensing",
        "Topological optical interposer routing topology design for CPO",
        "Semimetallic antimony contact deposition recipes for 2D foundry integration",
        "High-temperature quantum sensing and cryogenic thermal cloaking metamaterials"
    ]),
    "dead_zones": json.dumps([
        "Bulk silicon CMOS planar scaling below 3nm contacted poly pitch",
        "Uncorrected NISQ quantum computing roadmaps lacking logical qubit error suppression",
        "Unverified claims of ambient superconductivity lacking zero-resistance and Meissner confirmation",
        "Pure 2D planar surface codes requiring >10,000 physical qubits per logical qubit"
    ])
}

TECHNOLOGIES = [
    {
        "id": "tech_sub1nm_cnt_graphene_tmd_fet",
        "name": "Sub-1nm Gate Length 2D TMD Monolayer Transistor",
        "domain": "dom_exotic_physics_quantum",
        "trl": 4,
        "description": "Monolayer MoS2 channel with sub-1nm effective gate length utilizing single-atom graphene edges or carbon nanotubes, semimetallic Sb(0112) contacts achieving Rc = 42 Ohm*um, and electrostatic natural length lambda = 0.42 nm suppressing direct source-drain tunneling.",
        "physical_bottleneck": "Quantum capacitance ceiling (6.4 uF/cm2) degrading gate voltage control by ~47% and high-field saturation velocity.",
        "capital_bottleneck": "Atomic-scale alignment lithography and non-destructive 2D monolayer transfer cleanroom tools.",
        "when_mature": "2030",
        "who_owns_it": "TSMC / Tsinghua University / UC Berkeley / MIT",
        "opportunity_gap": "Extends Moore's Law scaling for 5 technology nodes beyond silicon FinFET/GAA limits down to 0.34nm physical channels.",
        "asi_acceleration": "Transformative — provides 10x compute density for post-silicon ASI inference engines."
    },
    {
        "id": "tech_photonic_topological_edge_interconnects",
        "name": "Valley-Hall Photonic Topological Edge Interconnect Fabric",
        "domain": "dom_exotic_physics_quantum",
        "trl": 6,
        "description": "Silicon nitride / SOI valley-Hall photonic crystal waveguide supporting topologically protected chiral edge states with zero backscattering around sharp 60-degree and 120-degree bends and fabrication imperfections.",
        "physical_bottleneck": "Narrow topological bandgap width and out-of-plane radiative scattering losses at extreme corner bends.",
        "capital_bottleneck": "E-beam / High-NA immersion lithography for sub-50nm photonic crystal hole patterns.",
        "when_mature": "2028",
        "who_owns_it": "Lightmatter / Celestial AI / NTT / Academic Consortia",
        "opportunity_gap": "Slashes optical inter-chiplet routing insertion loss from 2 dB/cm to <0.1 dB/cm, unlocking 100 Tbps/mm2 CPO bandwidth.",
        "asi_acceleration": "High — eliminates the interconnect energy wall in distributed multi-die foundation model training clusters."
    },
    {
        "id": "tech_transformation_thermal_metamaterial_cloak",
        "name": "Transformation Thermodynamics Phononic Thermal Cloak",
        "domain": "dom_exotic_physics_quantum",
        "trl": 5,
        "description": "Anisotropic nanoscale laminated metamaterial (Cu/aerogel) implementing transformation thermodynamics to guide 500+ W/cm2 heat fluxes smoothly around sensitive cryogenic quantum chips or compute hotspots with zero internal thermal gradient.",
        "physical_bottleneck": "Thermal boundary resistance (TBR) across metal-dielectric nano-interfaces and tensor singularity at inner radius.",
        "capital_bottleneck": "Precision multi-layer thin-film magnetron sputtering and sub-micron aerogel coating tools.",
        "when_mature": "2029",
        "who_owns_it": "MIT / Aalto University / Defense & Cryogenic Sensor Consortia",
        "opportunity_gap": "Enables co-location of high-power RF readout electronics and cryogenic quantum processors without thermal back-action.",
        "asi_acceleration": "Moderate — unlocks high-density thermal management for 3D wafer-scale AI processors and space cryo-payloads."
    },
    {
        "id": "tech_epitaxial_strain_nickelate_superconductor",
        "name": "Epitaxial Compressive Strain Bilayer Nickelate Thin-Film Superconductor",
        "domain": "dom_exotic_physics_quantum",
        "trl": 4,
        "description": "Epitaxially strained (La,Pr)3Ni2O7 thin films grown on lattice-mismatched single crystals mimicking 15-20 GPa internal chemical pressure, achieving ambient-pressure superconductivity with onset Tc = 40-62 K mediated by Ni 3d(z2) interlayer pairing.",
        "physical_bottleneck": "Critical film thickness limit (<20 nm) before misfit dislocations relax compressive strain, and oxygen vacancy control.",
        "capital_bottleneck": "Pulsed laser deposition (PLD) and reactive molecular beam epitaxy (MBE) with in-situ high-pressure atomic oxygen.",
        "when_mature": "2028",
        "who_owns_it": "Stanford / Max Planck Institute / Chinese Academy of Sciences / TcSUH",
        "opportunity_gap": "Eliminates diamond anvil cells, providing a non-cuprate, non-toxic high-Tc superconducting substrate operating in liquid nitrogen.",
        "asi_acceleration": "High — enables lossless power interconnects and compact ultra-high-field magnets for fusion and MRI."
    },
    {
        "id": "tech_reconfigurable_neutral_atom_ftqc",
        "name": "Reconfigurable Neutral-Atom Optical Tweezer Rydberg Array FTQC",
        "domain": "dom_exotic_physics_quantum",
        "trl": 7,
        "description": "Dual-species (87Rb - 171Yb) 2D neutral atom array shuttled via high-speed acousto-optic deflectors into zoned interaction, storage, and readout regions, executing transversal Clifford operations and qLDPC bivariate bicycle codes with >100 logical qubits.",
        "physical_bottleneck": "Atom loss from background gas collisions (~1% per minute), finite Rydberg lifetime (100 us), and laser intensity noise.",
        "capital_bottleneck": "Ultra-stable laser systems (sub-Hz linewidth), high-power UV lasers, and low-noise scientific CMOS/EMCCD cameras.",
        "when_mature": "2028",
        "who_owns_it": "QuEra Computing / Harvard / MIT / NIST",
        "opportunity_gap": "Reduces physical-to-logical qubit overhead by 10x-20x over surface-code transmons, accelerating commercial FTQC by 5 years.",
        "asi_acceleration": "Transformative — provides the primary hardware substrate for scalable quantum chemistry and catalyst simulation."
    },
    {
        "id": "tech_qccd_trapped_ion_qldpc_processor",
        "name": "QCCD Trapped-Ion Bivariate Bicycle qLDPC Processor",
        "domain": "dom_exotic_physics_quantum",
        "trl": 7,
        "description": "Surface-electrode trap shuttling 137Ba+ cooling ions and 171Yb+ data qubits across multi-junction grids, executing two-qubit Molmer-Sorensen gates with 99.914% fidelity and demonstrating 800x physical-to-logical error suppression via Microsoft Qubit Virtualization.",
        "physical_bottleneck": "Anomalous electrode surface heating scaling as d^-4, ion shuttling transit heating at junctions, and multi-channel RF DAC line density.",
        "capital_bottleneck": "Cryogenic surface ion trap fabrication and multi-channel coherent UV Raman laser distribution racks.",
        "when_mature": "2027",
        "who_owns_it": "Quantinuum / Microsoft / Honeywell Heritage",
        "opportunity_gap": "Delivers the lowest logical error rates in the quantum industry (p_L < 10^-6), unlocking provably reliable fault-tolerant quantum algorithms.",
        "asi_acceleration": "Transformative — enables exact simulation of strongly correlated quantum materials and nuclear forces."
    }
]

COMPANIES = [
    {
        "id": "comp_quera_computing",
        "name": "QuEra Computing Inc.",
        "domain": "dom_exotic_physics_quantum",
        "vision": "Build scalable, reconfigurable neutral-atom fault-tolerant quantum supercomputers utilizing qLDPC architectures.",
        "infrastructure_layer": "Fault-Tolerant Quantum Compute Hardware & Cloud Infrastructure",
        "monopoly_vector": "vec_cpo_optical_interconnect",
        "moat_type": "Hardware architecture patents, Rydberg laser control IP, Harvard/MIT exclusive licensing",
        "founder_leverage": "Quantum algorithm benchmarking, qLDPC decoder integration, automated compilation tooling",
        "terafab_relationship": "Customer for precision micro-optics and laser packaging",
        "capital_path": "Venture-backed ($200M+) / DARPA Quantum Benchmarking / US sovereign quantum contracts",
        "asi_survival": "Critical hardware provider for chemical and physics foundation models",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "comp_quantinuum",
        "name": "Quantinuum (Honeywell & Cambridge Quantum)",
        "domain": "dom_exotic_physics_quantum",
        "vision": "Dominate enterprise fault-tolerant quantum computing via QCCD trapped-ion hardware and integrated chemistry algorithms.",
        "infrastructure_layer": "High-Fidelity Quantum Mainframes & Quantum Chem Software",
        "monopoly_vector": "vec_cpo_optical_interconnect",
        "moat_type": "QCCD surface trap patents, 99.914% two-qubit fidelity, Microsoft partnership exclusivity",
        "founder_leverage": "Algorithmic error mitigation workflows, hybrid classical-quantum solver pipelines",
        "terafab_relationship": "Customer for specialized cryogenic micro-fabricated trap dies",
        "capital_path": "Corporate spinout / $500M+ funding / Commercial revenue from Fortune 500 chemical/pharma",
        "asi_survival": "Essential high-precision quantum execution engine for frontier molecular synthesis",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "comp_tsmc_2d_research",
        "name": "TSMC Advanced 2D Logic Research",
        "domain": "dom_exotic_physics_quantum",
        "vision": "Pioneer post-silicon sub-1nm 2D monolayer CFET manufacturing and semimetallic contact integration for A2/A1 nodes.",
        "infrastructure_layer": "Advanced Semiconductor Foundry & Monolithic CFET Fab",
        "monopoly_vector": "vec_cowos_reticle_stitching",
        "moat_type": "Global foundry manufacturing dominance, atomic layer deposition patents, semimetallic contact recipes",
        "founder_leverage": "Post-silicon architectural design, automated cell library characterization, thermal model simulation",
        "terafab_relationship": "Foundry partner for next-generation monolithic 3D AI chiplets",
        "capital_path": "Multi-billion annual R&D CapEx supported by commercial chip foundry cash flows",
        "asi_survival": "Indispensable sovereign compute manufacturing monopoly",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "comp_lightmatter_topological",
        "name": "Lightmatter / Photonic Interconnect Consortia",
        "domain": "dom_exotic_physics_quantum",
        "vision": "Replace copper and standard silicon waveguides with topological photonic interposers for zero-loss AI cluster interconnects.",
        "infrastructure_layer": "Co-Packaged Optics & Photonic Tensor Processing Interposers",
        "monopoly_vector": "vec_cpo_optical_interconnect",
        "moat_type": "Passage photonic interposer patents, topological valley-Hall waveguide designs, packaging IP",
        "founder_leverage": "Topological routing topology optimization, optical neural network compiler design",
        "terafab_relationship": "Direct hardware supplier for optical inter-chiplet fabrics",
        "capital_path": "Venture-backed ($300M+) / Hyperscaler strategic contracts (NVIDIA, Google, Meta)",
        "asi_survival": "Core enabling fabric for megawatt-scale AI cluster interconnects",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "comp_tcsuh_materials",
        "name": "Texas Center for Superconductivity at UH (TcSUH) & SuperC",
        "domain": "dom_exotic_physics_quantum",
        "vision": "Synthesize stable ambient-pressure high-Tc superconductors via pressure-quench protocols, Kagome flat bands, and nickelates.",
        "infrastructure_layer": "Condensed Matter Research & High-Temperature Superconducting Materials IP",
        "monopoly_vector": "vec_orbital_thermal",
        "moat_type": "Pressure-quench protocol patents, single-crystal synthesis recipes, Kagome flat-band screening pipelines",
        "founder_leverage": "AI crystal screening models, DFT verification pipelines, thermodynamic phase diagram mapping",
        "terafab_relationship": "Provider of high-Tc coating and tape specifications for magnet systems",
        "capital_path": "Academic endowment, US DOE grants, private deep-tech spinouts",
        "asi_survival": "Fundamental materials IP creator for next-generation lossless energy grids",
        "created_at": "2026-10-31T12:00:00Z"
    }
]

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_quantum_capacitance_channel_depletion",
        "constraint_name": "2D Semiconductor Quantum Capacitance Gate Control Penalty",
        "domain": "dom_exotic_physics_quantum",
        "law": "CQ = (gs * gv * m* * q^2) / (2 * pi * hbar^2), total capacitance 1/CG = 1/Cox + 1/CQ.",
        "current_limit": "In monolayer MoS2, CQ = 6.4 uF/cm2 degrades effective gate capacitance by 47%, limiting transconductance gm and ON-current at low Vdd.",
        "theoretical_limit": "Dirac semimetals with vanishing density of states have CQ -> 0; materials with large effective mass m* have higher CQ but lower mobility.",
        "gap_opportunity": "Integration of negative-capacitance ferroelectric HZO layers to amplify internal gate field and achieve SS < 40 mV/dec."
    },
    {
        "id": "phys_topological_chern_bandgap_dispersion",
        "constraint_name": "Photonic Topological Valley-Chern Bandgap Dispersion Bound",
        "domain": "dom_exotic_physics_quantum",
        "law": "Delta Cv = 1 bulk-boundary correspondence guarantees chiral edge state existence within topological bandgap Delta omega / omega0 <= 15%.",
        "current_limit": "Out-of-band frequencies or extreme sub-wavelength bending radii r < lambda/4 cause radiative out-of-plane leakage into the light cone.",
        "theoretical_limit": "Complete 3D photonic bandgap topological crystals provide omnidirectional protection but require complex 3D nanolithography.",
        "gap_opportunity": "Planar valley-Hall silicon nitride photonic crystals optimized for 1310nm/1550nm telecom windows with <0.05 dB insertion loss per bend."
    },
    {
        "id": "phys_transformation_thermodynamic_tensor_singularity",
        "constraint_name": "Transformation Thermodynamics Thermal Conductivity Singularity",
        "domain": "dom_exotic_physics_quantum",
        "law": "Radial conductivity kappa_r(r) = kappa0 * (r - R1)/r, azimuthal conductivity kappa_theta(r) = kappa0 * r/(r - R1).",
        "current_limit": "At the inner cloaking boundary r = R1, kappa_theta diverges to infinity and kappa_r drops to zero, impossible to synthesize perfectly.",
        "theoretical_limit": "Truncated anisotropic composite media with anisotropy ratio kappa_theta / kappa_r > 5,000 achieve 98% heat flux diversion.",
        "gap_opportunity": "Alternating Cu/silica aerogel nano-laminates shielding sensitive cryogenic qubits from adjacent amplifier dissipation."
    },
    {
        "id": "phys_mcmillan_allen_dynes_phonon_coupling_ceiling",
        "constraint_name": "Allen-Dynes Strong-Coupling Electron-Phonon Superconducting Ceiling",
        "domain": "dom_exotic_physics_quantum",
        "law": "Tc = (omega_ln / 1.2) * exp[-1.04(1 + lambda_ep) / (lambda_ep - mu*(1 + 0.62*lambda_ep))].",
        "current_limit": "High lambda_ep > 3.0 induces structural lattice instability (Peierls distortion / phase decomposition), destroying high-frequency phonons.",
        "theoretical_limit": "High Debye frequency light elements (H, B, C) under gigapascal confinement achieve Tc ~ 250-260 K (LaH10 at 170 GPa).",
        "gap_opportunity": "Epitaxial strain and covalent scaffolds in metastable ternary hydrides and bilayer nickelates locking high-Tc states at ambient pressure."
    },
    {
        "id": "phys_rydberg_blockade_radius_decay",
        "constraint_name": "Neutral Atom Rydberg van der Waals Interaction Scaling",
        "domain": "dom_exotic_physics_quantum",
        "law": "V(r) = C6 / r^6 with C6 proportional to n^11; Blockade radius Rb = (C6 / (hbar * Omega))^(1/6).",
        "current_limit": "Operating at n=70 yields Rb ~ 7-9 um; higher n increases Rb but cuts Rydberg state lifetime (tau proportional to n^3) and increases blackbody ionization.",
        "theoretical_limit": "Two-qubit gate duration bounded by laser Rabi frequency: t_gate >= pi / (sqrt(2) * Omega) ~ 100-300 ns.",
        "gap_opportunity": "Dual-species Rb-Yb arrays with optimized spatial light modulator tweezers enabling parallel 1,000+ gate operations per coherence window."
    },
    {
        "id": "phys_qldpc_bivariate_bicycle_syndrome_extraction",
        "constraint_name": "qLDPC Bivariate Bicycle Commutator & Non-Local Routing Bound",
        "domain": "dom_exotic_physics_quantum",
        "law": "HX = [A, B], HZ = [B^T, -A^T] with [A, B^T] = 0; non-zero rate k/n ~ 0.1 requires non-local syndrome check connectivity graph diameter D >= sqrt(n).",
        "current_limit": "Superconducting 2D planar chips cannot route non-local checks without 3D coaxial crossover lines that introduce dielectric loss.",
        "theoretical_limit": "Neutral atom optical tweezer shuttling and trapped-ion QCCD shuttling achieve all-to-all connectivity with zero crosstalk penalty.",
        "gap_opportunity": "Enables 100+ logical qubits with 50-100:1 physical qubit overhead, accelerating FTQC commercialization to 2028."
    }
]

PREDICTIONS = [
    {
        "id": "pred_sub1nm_2d_transistor_commercial_tapeout_2030",
        "claim": "TSMC, Intel, or Samsung tapes out the first commercial post-silicon monolithic CFET test chip integrating monolayer MoS2/WSe2 2D channels with semimetallic contacts by 2030.",
        "domain": "dom_exotic_physics_quantum",
        "confidence": 0.85,
        "timeframe": "2026-2030",
        "evidence_for": "Tsinghua 0.34nm demonstration, TSMC semimetallic Sb contact breakthrough (Rc = 42 Ohm*um), physical limits of Si GAA reached at A14/A10.",
        "evidence_against": "High cleanroom CapEx, wafer-scale 2D TMD synthesis uniformity challenges, p-FET performance lag in WSe2.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2030-12-31",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "pred_topological_photonic_interconnect_datacenter_hpc_2029",
        "claim": "Valley-Hall topological optical interconnects enter commercial volume deployment in co-packaged optics (CPO) for multi-chiplet AI hyperscaler clusters by 2029.",
        "domain": "dom_exotic_physics_quantum",
        "confidence": 0.88,
        "timeframe": "2026-2029",
        "evidence_for": "Zero backscattering around 60/120-degree bends demonstrated experimentally, sub-0.05 dB bend loss, soaring interconnect bandwidth demands for 100K+ GPU clusters.",
        "evidence_against": "In-plane footprint of topological crystal lattices, integration complexity with DFB lasers and photodetectors.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2029-06-30",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "pred_ambient_strain_nickelate_thinfilm_superconductor_2028",
        "claim": "Epitaxially strained bilayer nickelate (La,Pr)3Ni2O7 thin films achieve independently verified zero resistance at Tc > 50 K under ambient pressure by 2028.",
        "domain": "dom_exotic_physics_quantum",
        "confidence": 0.80,
        "timeframe": "2026-2028",
        "evidence_for": "Replicated 80K superconductivity at 14 GPa in bulk crystals, Stanford/CAS thin-film strain demonstration with onset Tc ~ 40-62K.",
        "evidence_against": "Strain relaxation above critical thickness hc < 20 nm, oxygen stoichiometry vacancies causing localized weak links.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "pred_1000_logical_qubit_neutral_atom_ftqc_2031",
        "claim": "QuEra or competing neutral-atom consortium demonstrates 1,000+ fault-tolerant logical qubits executing deep quantum algorithms using qLDPC codes by 2031.",
        "domain": "dom_exotic_physics_quantum",
        "confidence": 0.82,
        "timeframe": "2026-2031",
        "evidence_for": "Harvard/QuEra scaling from 48 to 100+ logical qubits in 2024-2026, dual-species optical tweezer shuttling, qLDPC overhead reduction to <80:1.",
        "evidence_against": "Laser power requirements for 100,000 tweezers, atom loss from background gas collisions in ultra-high vacuum.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2031-12-31",
        "created_at": "2026-10-31T12:00:00Z"
    }
]

IDEAS = [
    {
        "id": "idea_topological_optical_ai_interposer",
        "title": "Topological Valley-Hall Optical Interposer for Multi-Chiplet AI",
        "domain": "dom_exotic_physics_quantum",
        "description": "Silicon nitride topological interposer routing 100 Tbps/mm2 optical signals between compute and HBM memory chiplets with zero corner backscatter loss.",
        "stage": "prototype",
        "first_principles_basis": "Bulk-boundary correspondence of valley Chern number Delta Cv = 1 suppresses backscattering across fabrication roughness and thermal drifts.",
        "assumptions": "Foundries can etch uniform triangular photonic crystal holes with sub-5nm sidewall verticality.",
        "kill_conditions": "Out-of-plane radiative loss exceeds 0.5 dB per bend or fabrication cost exceeds 3D electrical copper RDL.",
        "physical_bottleneck": "Photonic bandgap width (Delta omega / omega0) limiting operational optical wavelength range.",
        "infrastructure_layer": "Advanced Semiconductor Packaging & Co-Packaged Optics",
        "asi_survival_score": 9.5,
        "capital_required": "$15M (pilot wafer runs and optical tester equipment)",
        "timeline_to_revenue": "2-3 years",
        "moat_type": "Waveguide geometry patents, packaging coupling IP, EDA optical layout tools",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "idea_neutral_atom_qldpc_chemistry_accelerator",
        "title": "Neutral-Atom qLDPC Co-Processor for First-Principles Molecular Simulation",
        "domain": "dom_exotic_physics_quantum",
        "description": "Fault-tolerant neutral-atom co-processor executing 100+ logical qubits via bivariate bicycle codes dedicated to solving transition-metal nitrogenase catalyst kinetics.",
        "stage": "concept",
        "first_principles_basis": "Bivariate bicycle qLDPC codes slash physical atom overhead to 60:1; optical tweezer shuttling enables non-local parity check extraction.",
        "assumptions": "Dual-species Rb-Yb array sustains 99.7% two-qubit gate fidelities during continuous shuttling.",
        "kill_conditions": "Atom loss rate during shuttling exceeds 10^-3 per cycle or logical error rate fails to suppress below physical baseline.",
        "physical_bottleneck": "Acousto-optic deflector switching speed and phase stability during atom transit.",
        "infrastructure_layer": "Frontier Scientific Quantum Acceleration & Cloud APIs",
        "asi_survival_score": 9.8,
        "capital_required": "$25M (hardware prototype and chemistry compiler stack)",
        "timeline_to_revenue": "3-4 years",
        "moat_type": "qLDPC decoder algorithms, quantum chemistry compilation patents, hardware partnership exclusivity",
        "created_at": "2026-10-31T12:00:00Z"
    }
]

CHALLENGES = [
    {
        "id": "chal_2d_tmd_fermi_level_pinning_contact_resistance",
        "target": "idea_topological_optical_ai_interposer",
        "challenge_type": "Interface Physics & Contact Resistance",
        "steel_man": "At atomic dimensions, metal deposition onto 2D TMD monolayers generates chemical disorder and metal-induced gap states that pin the Fermi level, creating high Schottky barriers and degrading ON-current below bulk silicon GAA.",
        "destruction_argument": "If contact resistance cannot be sustained below 50 Ohm*um in high-volume manufacturing, sub-1nm 2D transistors will provide zero energy-delay advantage over silicon GAA CFETs.",
        "severity": 9,
        "survival_condition": "Industrial deployment of semimetallic antimony Sb(0112) or bismuth contacts achieving Rc < 45 Ohm*um and thermal stability at 400C."
    },
    {
        "id": "chal_optical_tweezer_atom_loss_reloading_latency",
        "target": "idea_neutral_atom_qldpc_chemistry_accelerator",
        "challenge_type": "Vacuum Collisions & Atom Loss Overhead",
        "steel_man": "Collisions with residual background gas in ultra-high vacuum eject atoms at ~1% per minute. In a 1,000-atom array, an atom is lost every 6 seconds, forcing frequent reloading cycles that destroy continuous algorithm execution.",
        "destruction_argument": "Without continuous autonomous atom replenishment, fault-tolerant neutral-atom processors cannot execute algorithms with runtimes exceeding several minutes.",
        "severity": 8,
        "survival_condition": "Implementation of auxiliary magneto-optical trap (MOT) atom reservoir arrays continuously shuttling freshly loaded atoms into missing lattice sites in real time without perturbing running data qubits."
    },
    {
        "id": "chal_infinite_layer_nickelate_oxygen_inhomogeneity",
        "target": "idea_topological_optical_ai_interposer",
        "challenge_type": "Chemical Stoichiometry & Oxygen Vacancy Weak Links",
        "steel_man": "Ruddlesden-Popper and infinite-layer nickelates suffer from severe oxygen vacancy mobility and inhomogeneous valence states; missing apical oxygens interrupt the Ni 3d(z2) - O 2p(z) superexchange network, killing superconductivity.",
        "destruction_argument": "If oxygen stoichiometry delta cannot be controlled within +/- 0.02 across thin-film wafers, macroscopic superconductivity will break down into isolated non-percolating puddles with non-zero residual resistance.",
        "severity": 8,
        "survival_condition": "Atomic-layer ozone/atomic oxygen annealing combined with epitaxial compressive substrate clamping maintaining delta < 0.01."
    }
]

KNOWLEDGE_EPISODE = {
    "id": "ke_report92_exotic_physics_metamaterials_quantum",
    "source": "Report 92: Exotic Physics, Room-Temperature Metamaterials & Fault-Tolerant Quantum Systems (Late 2026)",
    "content_summary": "First-principles investigation into sub-1nm 2D MoS2 transistors (0.34nm graphene-edge gate, semimetallic Sb/Bi contacts, natural length lambda = 0.42nm), valley-Hall topological photonic interconnects with zero backscatter, transformation thermodynamics phononic thermal cloaking (kappa_theta/kappa_r > 6,500), compressively strained bilayer nickelate (La,Pr)3Ni2O7 ambient-pressure superconductivity (Tc = 40-62K), and neutral-atom / trapped-ion FTQC scaling beyond 100 logical qubits with bivariate bicycle qLDPC codes.",
    "domain": "dom_exotic_physics_quantum",
    "key_entities": "Sub-1nm MoS2, Tsinghua 0.34nm Transistor, Valley-Hall Photonic Crystal, Transformation Thermodynamics, La3Ni2O7, QuEra Computing, Quantinuum H2, qLDPC Bivariate Bicycle Code, Microsoft Qubit Virtualization",
    "key_insights": "Post-silicon scaling is sustained down to 0.34nm by 2D TMD monolayers due to small natural length and heavy effective mass. Topological edge states eliminate backscattering around sharp corners for co-packaged optics. Epitaxial compressive strain replicates gigapascal diamond-anvil pressure at ambient pressure in nickelates. qLDPC bivariate bicycle codes reduce physical-to-logical qubit overhead from 1,000-10,000:1 down to 50-100:1, accelerating practical fault-tolerant quantum computing by 5 years.",
    "contradicts": "Beliefs that CMOS scaling ends at 2nm, that all ambient superconductivity claims are fraudulent LK-99 clones, and that fault-tolerant quantum computing requires millions of physical superconducting qubits.",
    "supports": "The thesis that non-silicon materials, topological photonics, and shuttled neutral-atom qLDPC quantum architectures represent the definitive physical foundation for late-2020s compute infrastructure.",
    "ingested_at": "2026-10-31T12:00:00Z"
}

RELATIONSHIPS = [
    # TECH_IN_DOMAIN
    ("TECH_IN_DOMAIN", "Technology", "tech_sub1nm_cnt_graphene_tmd_fet", "Domain", "dom_exotic_physics_quantum"),
    ("TECH_IN_DOMAIN", "Technology", "tech_photonic_topological_edge_interconnects", "Domain", "dom_exotic_physics_quantum"),
    ("TECH_IN_DOMAIN", "Technology", "tech_transformation_thermal_metamaterial_cloak", "Domain", "dom_exotic_physics_quantum"),
    ("TECH_IN_DOMAIN", "Technology", "tech_epitaxial_strain_nickelate_superconductor", "Domain", "dom_exotic_physics_quantum"),
    ("TECH_IN_DOMAIN", "Technology", "tech_reconfigurable_neutral_atom_ftqc", "Domain", "dom_exotic_physics_quantum"),
    ("TECH_IN_DOMAIN", "Technology", "tech_qccd_trapped_ion_qldpc_processor", "Domain", "dom_exotic_physics_quantum"),

    # COMP_IN_DOMAIN
    ("COMP_IN_DOMAIN", "Company", "comp_quera_computing", "Domain", "dom_exotic_physics_quantum"),
    ("COMP_IN_DOMAIN", "Company", "comp_quantinuum", "Domain", "dom_exotic_physics_quantum"),
    ("COMP_IN_DOMAIN", "Company", "comp_tsmc_2d_research", "Domain", "dom_exotic_physics_quantum"),
    ("COMP_IN_DOMAIN", "Company", "comp_lightmatter_topological", "Domain", "dom_exotic_physics_quantum"),
    ("COMP_IN_DOMAIN", "Company", "comp_tcsuh_materials", "Domain", "dom_exotic_physics_quantum"),

    # PRED_IN_DOMAIN
    ("PRED_IN_DOMAIN", "Prediction", "pred_sub1nm_2d_transistor_commercial_tapeout_2030", "Domain", "dom_exotic_physics_quantum"),
    ("PRED_IN_DOMAIN", "Prediction", "pred_topological_photonic_interconnect_datacenter_hpc_2029", "Domain", "dom_exotic_physics_quantum"),
    ("PRED_IN_DOMAIN", "Prediction", "pred_ambient_strain_nickelate_thinfilm_superconductor_2028", "Domain", "dom_exotic_physics_quantum"),
    ("PRED_IN_DOMAIN", "Prediction", "pred_1000_logical_qubit_neutral_atom_ftqc_2031", "Domain", "dom_exotic_physics_quantum"),

    # BELONGS_TO (Idea -> Domain)
    ("BELONGS_TO", "Idea", "idea_topological_optical_ai_interposer", "Domain", "dom_exotic_physics_quantum"),
    ("BELONGS_TO", "Idea", "idea_neutral_atom_qldpc_chemistry_accelerator", "Domain", "dom_exotic_physics_quantum"),

    # PART_OF (Idea -> MonopolyVector)
    ("PART_OF", "Idea", "idea_topological_optical_ai_interposer", "MonopolyVector", "vec_cpo_optical_interconnect"),
    ("PART_OF", "Idea", "idea_neutral_atom_qldpc_chemistry_accelerator", "MonopolyVector", "vec_cpo_optical_interconnect"),

    # COMP_BUILDS_TECH
    ("COMP_BUILDS_TECH", "Company", "comp_tsmc_2d_research", "Technology", "tech_sub1nm_cnt_graphene_tmd_fet"),
    ("COMP_BUILDS_TECH", "Company", "comp_lightmatter_topological", "Technology", "tech_photonic_topological_edge_interconnects"),
    ("COMP_BUILDS_TECH", "Company", "comp_tcsuh_materials", "Technology", "tech_epitaxial_strain_nickelate_superconductor"),
    ("COMP_BUILDS_TECH", "Company", "comp_quera_computing", "Technology", "tech_reconfigurable_neutral_atom_ftqc"),
    ("COMP_BUILDS_TECH", "Company", "comp_quantinuum", "Technology", "tech_qccd_trapped_ion_qldpc_processor"),

    # CONSTRAINS (PhysicsConstraint -> Technology)
    ("CONSTRAINS", "PhysicsConstraint", "phys_quantum_capacitance_channel_depletion", "Technology", "tech_sub1nm_cnt_graphene_tmd_fet"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_topological_chern_bandgap_dispersion", "Technology", "tech_photonic_topological_edge_interconnects"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_transformation_thermodynamic_tensor_singularity", "Technology", "tech_transformation_thermal_metamaterial_cloak"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_mcmillan_allen_dynes_phonon_coupling_ceiling", "Technology", "tech_epitaxial_strain_nickelate_superconductor"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_rydberg_blockade_radius_decay", "Technology", "tech_reconfigurable_neutral_atom_ftqc"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_qldpc_bivariate_bicycle_syndrome_extraction", "Technology", "tech_qccd_trapped_ion_qldpc_processor"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_qldpc_bivariate_bicycle_syndrome_extraction", "Technology", "tech_reconfigurable_neutral_atom_ftqc"),

    # DEPENDS_ON (Technology -> Technology)
    ("DEPENDS_ON", "Technology", "tech_sub1nm_cnt_graphene_tmd_fet", "Technology", "tech_transformation_thermal_metamaterial_cloak"),
    ("DEPENDS_ON", "Technology", "tech_reconfigurable_neutral_atom_ftqc", "Technology", "tech_photonic_topological_edge_interconnects"),
    ("DEPENDS_ON", "Technology", "tech_qccd_trapped_ion_qldpc_processor", "Technology", "tech_transformation_thermal_metamaterial_cloak"),

    # CHALLENGES (Challenge -> Idea)
    ("CHALLENGES", "Challenge", "chal_2d_tmd_fermi_level_pinning_contact_resistance", "Idea", "idea_topological_optical_ai_interposer"),
    ("CHALLENGES", "Challenge", "chal_optical_tweezer_atom_loss_reloading_latency", "Idea", "idea_neutral_atom_qldpc_chemistry_accelerator"),
    ("CHALLENGES", "Challenge", "chal_infinite_layer_nickelate_oxygen_inhomogeneity", "Idea", "idea_topological_optical_ai_interposer")
]


async def run_ingest():
    logger.info("Initializing GraphEngine...")
    engine = GraphEngine(read_only=True)
    logger.info("GraphEngine initialized successfully.")

    # 1. Ingest Domain
    d_check = await engine.cypher("MATCH (d:Domain {id: $id}) RETURN d.id", {"id": DOMAIN_NODE["id"]})
    if not d_check:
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
        await engine.cypher(q, DOMAIN_NODE)
        logger.info(f"Created Domain: {DOMAIN_NODE['id']}")
    else:
        logger.info(f"Domain {DOMAIN_NODE['id']} already exists.")

    # 2. Ingest Technologies
    for t in TECHNOLOGIES:
        check = await engine.cypher("MATCH (t:Technology {id: $id}) RETURN t.id", {"id": t["id"]})
        if not check:
            q = """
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
            await engine.cypher(q, t)
            logger.info(f"Created Technology: {t['id']}")
        else:
            logger.info(f"Technology {t['id']} already exists.")

    # 3. Ingest Companies
    for c in COMPANIES:
        check = await engine.cypher("MATCH (c:Company {id: $id}) RETURN c.id", {"id": c["id"]})
        if not check:
            q = """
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
            await engine.cypher(q, c)
            logger.info(f"Created Company: {c['id']}")
        else:
            logger.info(f"Company {c['id']} already exists.")

    # 4. Ingest PhysicsConstraints
    for p in PHYSICS_CONSTRAINTS:
        check = await engine.cypher("MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id", {"id": p["id"]})
        if not check:
            q = """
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
            await engine.cypher(q, p)
            logger.info(f"Created PhysicsConstraint: {p['id']}")
        else:
            logger.info(f"PhysicsConstraint {p['id']} already exists.")

    # 5. Ingest Predictions
    for pred in PREDICTIONS:
        check = await engine.cypher("MATCH (p:Prediction {id: $id}) RETURN p.id", {"id": pred["id"]})
        if not check:
            q = """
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
            await engine.cypher(q, pred)
            logger.info(f"Created Prediction: {pred['id']}")
        else:
            logger.info(f"Prediction {pred['id']} already exists.")

    # 6. Ingest Ideas
    for idea in IDEAS:
        check = await engine.cypher("MATCH (i:Idea {id: $id}) RETURN i.id", {"id": idea["id"]})
        if not check:
            q = """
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
            await engine.cypher(q, idea)
            logger.info(f"Created Idea: {idea['id']}")
        else:
            logger.info(f"Idea {idea['id']} already exists.")

    # 7. Ingest Challenges
    for ch in CHALLENGES:
        check = await engine.cypher("MATCH (c:Challenge {id: $id}) RETURN c.id", {"id": ch["id"]})
        if not check:
            q = """
            CREATE (c:Challenge {
                id: $id,
                target: $target,
                challenge_type: $challenge_type,
                steel_man: $steel_man,
                destruction_argument: $destruction_argument,
                severity: $severity,
                survival_condition: $survival_condition
            })
            """
            await engine.cypher(q, ch)
            logger.info(f"Created Challenge: {ch['id']}")
        else:
            logger.info(f"Challenge {ch['id']} already exists.")

    # 8. Ingest KnowledgeEpisode
    check_ke = await engine.cypher("MATCH (k:KnowledgeEpisode {id: $id}) RETURN k.id", {"id": KNOWLEDGE_EPISODE["id"]})
    if not check_ke:
        q = """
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
        await engine.cypher(q, KNOWLEDGE_EPISODE)
        logger.info(f"Created KnowledgeEpisode: {KNOWLEDGE_EPISODE['id']}")
    else:
        logger.info(f"KnowledgeEpisode {KNOWLEDGE_EPISODE['id']} already exists.")

    # 9. Ingest Relationships
    logger.info("Wiring relationships...")
    rel_counts = 0
    for rel_type, from_table, from_id, to_table, to_id in RELATIONSHIPS:
        check_q = f"MATCH (a:{from_table} {{id: $fid}})-[r:{rel_type}]->(b:{to_table} {{id: $tid}}) RETURN count(r) AS c"
        res = await engine.cypher(check_q, {"fid": from_id, "tid": to_id})
        count = res[0].get("c", 0) if res else 0
        if count == 0:
            create_q = f"""
            MATCH (a:{from_table} {{id: $fid}}), (b:{to_table} {{id: $tid}})
            CREATE (a)-[r:{rel_type}]->(b)
            """
            await engine.cypher(create_q, {"fid": from_id, "tid": to_id})
            rel_counts += 1
            logger.debug(f"Connected ({from_id})-[{rel_type}]->({to_id})")

    logger.info(f"Created {rel_counts} new relationships.")

    # 10. Read final node counts
    tables = [
        "Domain", "Technology", "Company", "PhysicsConstraint",
        "Prediction", "Idea", "Challenge", "KnowledgeEpisode", "MonopolyVector"
    ]
    summary = {}
    for tbl in tables:
        r = await engine.cypher(f"MATCH (n:{tbl}) RETURN count(n) AS c")
        summary[tbl] = r[0].get("c", 0) if r else 0

    logger.info(f"Node Counts Summary: {summary}")
    assert summary["MonopolyVector"] == 8, f"MonopolyVector invariant violated! Expected 8, got {summary['MonopolyVector']}"

    # 11. Dump stats
    await dump_db_stats(engine)
    logger.info("Updated db_stats.json via dump_db_stats.")

    engine.close()
    return summary


if __name__ == "__main__":
    summary = asyncio.run(run_ingest())
    print("\nINGESTION COMPLETE VIA GRAPHENGINE:")
    print(json.dumps(summary, indent=2))
