#!/usr/bin/env python3
"""Ingest Report 107: Neuromorphic In-Memory & Analog Compute: Memristor Crossbars,
Optical Compute Units & 100x Energy Efficiency for Autonomous Edge Swarms (Late 2026)
into Future OS KùzuDB Knowledge Graph.

Topic: Neuromorphic In-Memory & Analog Compute
Domain: dom_neuromorphic_analog_compute

Entities:
- 1 Domain (dom_neuromorphic_analog_compute)
- 7 Technologies:
    1. tech_subfemtojoule_reram_crossbar_arrays
    2. tech_charge_domain_analog_mac_engine
    3. tech_biological_synthetic_cortical_coprocessor
    4. tech_subthreshold_stochastic_neuron_asic
    5. tech_analog_nonvolatile_weight_drift_servo
    6. tech_continuous_stdp_spiking_circuits
    7. tech_integrated_silicon_photonic_mzi_mac
- 3 Companies:
    1. comp_rain_ai
    2. comp_encharge_ai
    3. comp_cortical_labs
  (and relational wiring to existing comp_lightmatter)
- 4 Predictions:
    1. pred_commercial_sub_fj_reram_npu_edge_2027
    2. pred_charge_domain_8nm_llm_module_2027
    3. pred_dishbrain_cl1_closed_loop_swarm_2028
    4. pred_analog_inmemory_100x_efficiency_edge_2029
- 5 PhysicsConstraints:
    1. phys_kirchhoff_current_law_summation_limit
    2. phys_johnson_nyquist_thermal_noise_analog_crossbar
    3. phys_sneak_path_leakage_passive_crossbar
    4. phys_landauer_limit_analog_reversible_accumulation
    5. phys_adc_dac_quantization_energy_scaling
- 3 Constraints in table Constraint:
    1. Kirchhoff Current Law Wire Resistance Attenuation (IR Drop)
    2. Analog Conductance Temporal Drift & Relaxation
    3. ADC/DAC Quantization Power Ceiling in CIM Crossbars
- 2 Ideas:
    1. idea_apple_silicon_analog_cim_tile
    2. idea_sovereign_subwatt_robotic_swarm_guidance_asic
- 2 Challenges:
    1. chal_analog_conductance_drift_thermal_decay
    2. chal_adc_dac_quantization_energy_wall
- 1 KnowledgeEpisode:
    1. ke_report107_neuromorphic_analog_compute_late2026
- Full Relational Synapses:
    - TECH_IN_DOMAIN (7)
    - COMP_IN_DOMAIN (4)
    - PRED_IN_DOMAIN (4)
    - COMP_BUILDS_TECH (6)
    - DEPENDS_ON (4)
    - CONSTRAINS (5)
    - BELONGS_TO (2)
    - CHALLENGES (2)
    - PART_OF (2) -> Canonical MonopolyVector strictly preserved (vec_robotic_mesh)
    - ENABLES (4) -> Canonical MonopolyVector strictly preserved (vec_robotic_mesh, vec_1)
    - SOLVES (4) -> Macro Constraints (Von Neumann Bottleneck, etc.)

Strict Invariant: MonopolyVector count is preserved strictly at 8.
Checkpoint and update db_stats.json.
"""

import asyncio
import json
import logging
import os
import shutil
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import kuzu
from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report107-neuromorphic-cim")

DB_PATH = str(ROOT_DIR / "asi_graph_db")

# =============================================================================
# DATA DEFINITIONS
# =============================================================================

DOMAIN_DATA = {
    "id": "dom_neuromorphic_analog_compute",
    "name": "Neuromorphic In-Memory & Analog Compute (Memristors, Charge-Domain & Optical Units)",
    "current_state_2026": "Late-2026 commercial breakthrough of non-von Neumann in-memory and analog compute: Rain AI demonstrated sub-femtojoule (<1 fJ/MAC) memristive crossbar NPUs using MADEM local learning; EnCharge AI launched the commercial EN100 8nm charge-domain accelerator delivering 200+ TOPS at 8W (150+ TOPS/W macro efficiency) in M.2/PCIe form factors; Cortical Labs achieved commercial scale for the CL1 biological computer (800,000 living human neurons on HD-MEAs in 30W units and 1kW datacenter racks); silicon photonic MZI meshes deliver speed-of-light unitary transformations; closed-loop differential drift servos eliminate 10-year conductance decay for edge LLMs.",
    "physical_constraints": json.dumps([
        "Kirchhoff's Current Law Wire Resistance Attenuation (IR Drop) along bitlines",
        "Johnson-Nyquist Thermal Noise in analog crossbars limiting effective bits to <=6 ENOB",
        "Sneak-Path Leakage Currents in passive crossbar arrays without selector devices",
        "Landauer-Carnot Thermodynamic Non-Equilibrium Dissipation Floor",
        "ADC/DAC Walden Quantization Power Wall consuming 80%+ of conventional CIM tiles"
    ]),
    "capital_constraints": json.dumps([
        "Advanced FinFET 8nm/5nm mask sets ($15M-$25M per commercial tape-out)",
        "Back-End-of-Line (BEOL) atomic layer deposition cleanroom tooling for ReRAM/PCM",
        "Automated sterile microfluidics cartridge manufacturing for biological wetware",
        "Silicon photonics laser packaging and sub-micron fiber-to-chip alignment tooling"
    ]),
    "key_players": json.dumps([
        "Rain AI",
        "EnCharge AI",
        "Cortical Labs",
        "Lightmatter",
        "Celestial AI",
        "IBM Research (Zurich)",
        "imec",
        "TSMC",
        "FUTURE OS / Aetherix Neurocomputing"
    ]),
    "prediction_2030": "Mass-produced monolithic CMOS-ReRAM and charge-domain analog NPUs become the default neural engine in consumer flagships and humanoid robotics, delivering 500+ TOPS/W and running 70B parameter models at <15W.",
    "prediction_2035": "Zero-DRAM edge compute swarms achieve complete energetic self-sufficiency, harvesting ambient RF and solar energy to run continuous multimodal perception and real-time swarm coordination.",
    "prediction_2040": "Bio-silicon hybrid intelligence: living neuronal cultures and neuromorphic 3D memristor fabrics form planetary decentralized compute meshes with thermodynamic efficiency approaching the Landauer limit.",
    "asi_impact": "Bypasses the multi-gigawatt datacenter energy wall and the von Neumann memory wall, enabling distributed autonomous ASI edge swarms and micro-robotics operating at biological power levels (<20W per agent).",
    "opportunity_windows": "2026-2029: Transition window where edge devices abandon DRAM-bound autoregressive decoding in favor of stationary-weight in-memory crossbars.",
    "dead_zones": "High-precision 64-bit scientific floating point simulation on analog crossbars; pure passive 0T1R arrays without selector devices."
}

TECHNOLOGIES_DATA = [
    {
        "id": "tech_subfemtojoule_reram_crossbar_arrays",
        "name": "Sub-Femtojoule ReRAM Crossbar Arrays",
        "domain": "dom_neuromorphic_analog_compute",
        "trl": 7,
        "description": "Nanoscale metal-oxide (HfOx/TaOx) resistive RAM crossbars operating at <0.1V read biases, executing in-situ vector-matrix multiplication via Ohm's and Kirchhoff's laws at <1.0 fJ per synaptic MAC.",
        "physical_bottleneck": "Oxygen vacancy migration stochasticity, parasitic wire resistance (IR drop), and sneak-path leakage currents in dense arrays.",
        "capital_bottleneck": "BEOL atomic layer deposition (ALD) tool integration into advanced CMOS foundries ($40M-$80M per line).",
        "when_mature": "2027-2028",
        "who_owns_it": "Rain AI, TSMC, imec, IBM Research",
        "opportunity_gap": "Zero-DRAM stationary parameter storage for edge transformer projection layers."
    },
    {
        "id": "tech_charge_domain_analog_mac_engine",
        "name": "8nm Charge-Domain In-Memory Computing Engine",
        "domain": "dom_neuromorphic_analog_compute",
        "trl": 8,
        "description": "Capacitive charge-redistribution in-memory matrix multiplier fabricated in standard 8nm foundry CMOS, delivering 200+ TOPS at 8W (150+ TOPS/W compute macro) with linear charge sharing and near-zero thermal drift.",
        "physical_bottleneck": "Thermal kTC noise during capacitive sampling and charge redistribution settling times.",
        "capital_bottleneck": "Advanced FinFET mask sets ($15M-$25M at 8nm) and custom analog packaging.",
        "when_mature": "2026 (Commercial in EnCharge EN100)",
        "who_owns_it": "EnCharge AI (Dr. Naveen Verma / Princeton)",
        "opportunity_gap": "Plug-and-play M.2 edge LLM acceleration cards for laptops, drones, and sovereign workstations."
    },
    {
        "id": "tech_biological_synthetic_cortical_coprocessor",
        "name": "Synthetic Biological Cortical Co-Processor (Wetware CL1)",
        "domain": "dom_neuromorphic_analog_compute",
        "trl": 7,
        "description": "800,000 living human cortical neurons cultured on high-density CMOS microelectrode arrays (HD-MEA) with microfluidic perfusion, running biOS for extreme sample efficiency in closed-loop reinforcement learning.",
        "physical_bottleneck": "Biological nutrient replenishment, contamination vulnerability, and action potential propagation latency (1-5 ms).",
        "capital_bottleneck": "Cleanroom bioreactor mass production, GLP validation, and automated microfluidic cartridge fabrication ($50M).",
        "when_mature": "2026-2028",
        "who_owns_it": "Cortical Labs (Dr. Hon Weng Chong)",
        "opportunity_gap": "Ultra-low power (<30W) continuous adaptive learning in non-stationary robotics environments."
    },
    {
        "id": "tech_subthreshold_stochastic_neuron_asic",
        "name": "Subthreshold Stochastic Leaky Integrate-and-Fire (LIF) ASIC",
        "domain": "dom_neuromorphic_analog_compute",
        "trl": 7,
        "description": "CMOS spiking neuromorphic circuits operating in the weak inversion (subthreshold) regime (V_GS < V_th), utilizing exponential carrier diffusion for sub-100pW biomimetic neuron dynamics.",
        "physical_bottleneck": "Extreme sensitivity to transistor threshold voltage variations (Delta V_th) and thermal sensitivity.",
        "capital_bottleneck": "High-precision analog trimming and calibration test equipment CapEx.",
        "when_mature": "2027",
        "who_owns_it": "SynSense, Innatera, Rain AI",
        "opportunity_gap": "Always-on micro-watt sensory front-ends for acoustic and event-camera autonomous swarm trigger logic."
    },
    {
        "id": "tech_analog_nonvolatile_weight_drift_servo",
        "name": "Closed-Loop Differential Analog Weight Drift Servo",
        "domain": "dom_neuromorphic_analog_compute",
        "trl": 7,
        "description": "Differential pair conductance encoding (W = G+ - G-) combined with continuous on-chip reference cell tracking that dynamically scales ADC reference voltages to cancel 10-year structural relaxation drift.",
        "physical_bottleneck": "Differential mismatch between adjacent cells and non-correlated random telegraph noise (RTN).",
        "capital_bottleneck": "Mixed-signal layout area overhead and multi-temperature validation testing.",
        "when_mature": "2026-2027",
        "who_owns_it": "IBM Research Zurich, University of Tokyo, EnCharge AI",
        "opportunity_gap": "Enables multi-year non-volatile retention of multi-billion parameter foundation models in analog crossbars."
    },
    {
        "id": "tech_continuous_stdp_spiking_circuits",
        "name": "Continuous Spike-Timing-Dependent Plasticity (STDP) Learning Circuits",
        "domain": "dom_neuromorphic_analog_compute",
        "trl": 6,
        "description": "Hardware-native Hebbian synaptic weight update circuits modulating memristor conductances as a function of pre- and post-synaptic spike timing without global clocking.",
        "physical_bottleneck": "Asymmetric conductance increments, finite endurance cycles (10^6-10^8 writes in ReRAM), and update disturb.",
        "capital_bottleneck": "Custom neuromorphic EDA tooling and asynchronous design verification flows.",
        "when_mature": "2027-2029",
        "who_owns_it": "Rain AI, CEA-Leti, Intel Neuromorphic Lab",
        "opportunity_gap": "Autonomous in-field continuous learning for edge swarms without cloud connectivity."
    },
    {
        "id": "tech_integrated_silicon_photonic_mzi_mac",
        "name": "Integrated Silicon Photonic Clements MZI Matrix Multiplier",
        "domain": "dom_neuromorphic_analog_compute",
        "trl": 7,
        "description": "Planar meshes of silicon Mach-Zehnder Interferometers executing arbitrary unitary transformations via passive light wave interference in <100 picoseconds with zero static computational dissipation.",
        "physical_bottleneck": "Thermo-optic phase drift, waveguide propagation losses (0.5-1.5 dB/cm), and optical DAC/photodiode area scaling.",
        "capital_bottleneck": "Silicon photonics foundry access, laser packaging, and fiber array alignment tooling ($60M-$100M).",
        "when_mature": "2026-2027",
        "who_owns_it": "Lightmatter, Celestial AI, TSMC COUPE",
        "opportunity_gap": "Sub-nanosecond latency projection layers for autonomous kinetic interceptors and transformer self-attention."
    }
]

COMPANIES_DATA = [
    {
        "id": "comp_rain_ai",
        "name": "Rain AI",
        "domain": "dom_neuromorphic_analog_compute",
        "vision": "Build brain-inspired neuromorphic NPUs utilizing analog compute-in-memory and MADEM local learning to deliver sub-femtojoule efficiency for edge and sovereign intelligence.",
        "infrastructure_layer": "Analog Neuromorphic Compute & Hardware-Native Learning",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Proprietary MADEM Local Learning Algorithms + Sub-Femtojoule Memristor Crossbar IP",
        "founder_leverage": "Sam Altman early venture backing, deep IP portfolio in equilibrium propagation and memristive VMM",
        "terafab_relationship": "Fabless NPU design targeting TSMC 16nm/12nm and 28nm BEOL ReRAM foundry nodes",
        "capital_path": "$40M+ VC funding across seed and Series A rounds",
        "asi_survival": "Critical hardware enabler for decentralized sovereign compute nodes post-ASI",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_encharge_ai",
        "name": "EnCharge AI",
        "domain": "dom_neuromorphic_analog_compute",
        "vision": "Commercialize charge-domain in-memory computing at advanced nodes, delivering 150+ TOPS/W client and edge AI accelerators that dismantle the von Neumann memory wall.",
        "infrastructure_layer": "Charge-Domain In-Memory Acceleration & Edge AI Systems",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Capacitive Charge-Redistribution Analog Compute IP + Monolithic 8nm Commercial Silicon (EN100)",
        "founder_leverage": "Dr. Naveen Verma DARPA-funded Princeton research lineage, Lam Research Capital strategic backing",
        "terafab_relationship": "Commercial tape-outs at advanced foundry nodes (8nm FinFET)",
        "capital_path": "$144M+ total funding ($100M Series B in 2025 led by Tiger Global)",
        "asi_survival": "High; provides sovereign localized inference hardware independent of centralized hyperscaler clouds",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_cortical_labs",
        "name": "Cortical Labs",
        "domain": "dom_neuromorphic_analog_compute",
        "vision": "Pioneer synthetic biological wetware computing by integrating living human neurons on CMOS microelectrode arrays to achieve biological energy efficiency and continuous adaptation.",
        "infrastructure_layer": "Synthetic Biological Wetware & Neuromorphic Electrophysiology",
        "monopoly_vector": "vec_1",
        "moat_type": "Proprietary biOS Operating System + hiPSC Culturing on HD-MEA + Commercial CL1 Biocomputer",
        "founder_leverage": "Dr. Hon Weng Chong, first-mover advantage in commercial wetware hardware",
        "terafab_relationship": "Custom CMOS microelectrode array silicon packaging with microfluidics",
        "capital_path": "$20M+ seed and Series A funding, commercial revenues from CL1 systems ($35,000/unit)",
        "asi_survival": "Extreme; biological intelligence provides non-silicon diversity against electromagnetic and cyber threats",
        "created_at": "2026-10-31"
    }
]

PREDICTIONS_DATA = [
    {
        "id": "pred_commercial_sub_fj_reram_npu_edge_2027",
        "claim": "A commercial analog ReRAM NPU achieves independently verified full-system core synaptic efficiency below 1.0 fJ/MAC during continuous forward transformer inference at 25°C.",
        "domain": "dom_neuromorphic_analog_compute",
        "confidence": 0.88,
        "timeframe": "2027",
        "evidence_for": "Rain AI tape-outs and imec 300mm foundry PDK demonstrations of sub-0.5 fJ ReRAM cells at 0.1V read biases.",
        "evidence_against": "ADC peripheral energy scaling and sneak-path leakage limiting full-system energy reduction.",
        "resolved": False,
        "resolution": "Pending formal MLPerf Edge or laboratory power instrumentation audit.",
        "resolution_date": "2027-06-30",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_charge_domain_8nm_llm_module_2027",
        "claim": "EnCharge AI or an authorized OEM licensee ships a commercial M.2 expansion card powered by charge-domain in-memory computing at 8nm or lower, achieving sustained >150 TOPS/Watt compute macro efficiency and executing a quantized 7B-parameter LLM locally at >30 tokens/second while consuming strictly under 8.0 Watts total module power.",
        "domain": "dom_neuromorphic_analog_compute",
        "confidence": 0.92,
        "timeframe": "2027",
        "evidence_for": "EnCharge AI commercial EN100 launch in early 2026 delivering 200+ TOPS at 8W in M.2 and PCIe form factors.",
        "evidence_against": "Thermal throttling inside fanless laptop enclosures and software runtime porting bottlenecks.",
        "resolved": False,
        "resolution": "Pending retail availability and third-party power analyzer verification.",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_dishbrain_cl1_closed_loop_swarm_2028",
        "claim": "Cortical Labs (or an affiliated defense/aerospace research partner using the CL1 biOS platform) demonstrates an autonomous robotic vehicle guided in real-time by living cultured neurons on HD-MEAs, navigating unmapped physical obstacles under 5W biological payload.",
        "domain": "dom_neuromorphic_analog_compute",
        "confidence": 0.78,
        "timeframe": "2028",
        "evidence_for": "Commercial scaling of CL1 biocomputer in 2025/2026, closed-loop Pong proof-of-concept, and extreme biological sample efficiency.",
        "evidence_against": "Vibration sensitivity and mechanical shock during robotic mobility disrupting living cell cultures.",
        "resolved": False,
        "resolution": "Pending peer-reviewed demonstration in Nature/Science with open flight telemetry.",
        "resolution_date": "2028-06-30",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_analog_inmemory_100x_efficiency_edge_2029",
        "claim": "Next-generation edge robotics and consumer hardware (such as Apple Silicon M-series successors or autonomous kinetic defense swarms) integrate dedicated analog/in-memory coprocessor tiles alongside standard digital cores, delivering an audited 100x reduction in Joules-per-token (<0.05 Joules/token for 7B models) compared to 2026 digital baseline accelerators.",
        "domain": "dom_neuromorphic_analog_compute",
        "confidence": 0.85,
        "timeframe": "2029",
        "evidence_for": "Complete elimination of DRAM bus streaming for stationary weights and charge-domain ADC innovations.",
        "evidence_against": "High non-recurring engineering (NRE) costs and reluctance of mainstream foundries to integrate exotic analog layers.",
        "resolved": False,
        "resolution": "Pending commercial die teardown and Hot Chips / ISSCC microarchitecture disclosure.",
        "resolution_date": "2029-03-31",
        "created_at": "2026-10-31"
    }
]

PHYSICS_CONSTRAINTS_DATA = [
    {
        "id": "phys_kirchhoff_current_law_summation_limit",
        "constraint_name": "Kirchhoff Current Law Wire Resistance Attenuation (IR Drop Limit)",
        "domain": "dom_neuromorphic_analog_compute",
        "law": "Delta V_{i,j} = V_{in, i} - sum_{k=1}^j I_{row, i, k} r_{wire} - sum_{l=1}^i I_{col, l, j} r_{wire}",
        "current_limit": "Nanoscale copper interconnects (r_wire ~ 1-5 Ohms/cell) cause >15-30% dot-product deviation in arrays larger than 128x128.",
        "theoretical_limit": "Zero-resistance superconductors or active line regulation maintaining effective voltage drops <0.5% across arbitrary array dimensions.",
        "gap_opportunity": "Partitioning crossbars into 64x64 sub-arrays with parasitic-aware compiler conductance pre-distortion and active line-drop DACs."
    },
    {
        "id": "phys_johnson_nyquist_thermal_noise_analog_crossbar",
        "constraint_name": "Johnson-Nyquist Thermal Noise Crossbar Resolution Ceiling",
        "domain": "dom_neuromorphic_analog_compute",
        "law": "S_i(f) = 4 k_B T G; SNR_{thermal} <= (V_{read}^2 * G_bar) / (4 k_B T Delta f)",
        "current_limit": "Thermal fluctuations limit analog bitline dot-product resolution to <= 6.0 Effective Number of Bits (ENOB) at gigahertz bandwidths at 300K.",
        "theoretical_limit": "Cryogenic cooling (4.2K) or temporal pulse integration expanding SNR by sqrt(N_pulses).",
        "gap_opportunity": "Quantization-aware training (QAT) mapping neural network layers to robust INT4/INT8 representations and stochastic spiking integration."
    },
    {
        "id": "phys_sneak_path_leakage_passive_crossbar",
        "constraint_name": "Passive Crossbar Sneak-Path Current Leakage Scaling",
        "domain": "dom_neuromorphic_analog_compute",
        "law": "I_{sneak} = sum_{k != i} sum_{l != j} V_{unsel, k, l} * G_{kl} proportional to O(N^2)",
        "current_limit": "In passive 0T1R arrays, unselected parallel sneak currents overwhelm signal current for arrays >32x32, destroying read margin.",
        "theoretical_limit": "Ideal threshold switches with infinite non-linearity (I_on/I_off -> infinity) and zero subthreshold leakage.",
        "gap_opportunity": "1S1R Ovonic Threshold Switches (OTS) with >10^5 non-linear selectivity and sub-nanosecond snapback switching."
    },
    {
        "id": "phys_landauer_limit_analog_reversible_accumulation",
        "constraint_name": "Thermodynamic Floor of Analog Charge Accumulation",
        "domain": "dom_neuromorphic_analog_compute",
        "law": "E_{Landauer} = k_B T ln 2 approx 2.87 * 10^{-21} J; dS/dt = (I^2 * R) / T > 0",
        "current_limit": "Digital CMOS irreversible gate erasure dissipates 10-100 pJ/MAC due to parasitic bus charging and non-adiabatic clock transitions.",
        "theoretical_limit": "Reversible, conservative analog charge accumulation bounded only by viscous resistive dissipation (~10^{-19} J per operation).",
        "gap_opportunity": "Subthreshold charge-domain capacitive integration and resonant adiabatic charge transfer operating near thermal equilibrium."
    },
    {
        "id": "phys_adc_dac_quantization_energy_scaling",
        "constraint_name": "ADC/DAC Walden Quantization Power Wall",
        "domain": "dom_neuromorphic_analog_compute",
        "law": "P_{ADC} proportional to 2^{ENOB} * f_s * FoM_{Walden}",
        "current_limit": "Conventional Flash and SAR ADCs consume 80-90% of total CIM tile power, neutralizing sub-femtojoule crossbar core efficiency.",
        "theoretical_limit": "Passive charge-sharing successive approximation and 1-bit time-to-spike threshold detectors consuming <2 fJ/conversion.",
        "gap_opportunity": "End-to-end multi-layer analog pipelining and charge-domain capacitive SAR converters eliminating multi-bit Flash ADCs."
    }
]

LEGACY_CONSTRAINTS_DATA = [
    {
        "name": "Kirchhoff Current Law Wire Resistance Attenuation (IR Drop)",
        "domain": "Hardware"
    },
    {
        "name": "Analog Conductance Temporal Drift & Relaxation",
        "domain": "Hardware"
    },
    {
        "name": "ADC/DAC Quantization Power Ceiling in CIM Crossbars",
        "domain": "Hardware"
    }
]

IDEAS_DATA = [
    {
        "id": "idea_apple_silicon_analog_cim_tile",
        "title": "Monolithic BEOL Analog CIM Coprocessor Tile for Apple Silicon M-Series",
        "domain": "dom_neuromorphic_analog_compute",
        "description": "Integrate a 4 cm² Back-End-of-Line ReRAM or Charge-CIM tile directly above the Apple Silicon SoC interposer to permanently store 4B-8B quantized weights, liberating unified DRAM entirely and executing local inference at <2W.",
        "stage": "Architectural Specification / Concept Stage",
        "first_principles_basis": "Roofline model: moving constrained local memory weights across a 120 GB/s unified memory bus caps token generation at ~8 tok/s and consumes 15-25W. Stationary-weight analog CIM consumes 0 MB DRAM bandwidth, jumping decode throughput to >85 tok/s at <2W.",
        "assumptions": "BEOL ReRAM deposition thermal budget (<400°C) is compatible with TSMC advanced packaging without altering underlying CMOS transistor thresholds.",
        "kill_conditions": "Thermal dissipation from adjacent CPU/GPU performance cores degrades analog conductance retention below 6 months.",
        "physical_bottleneck": "Interposer thermal dissipation and BEOL metal layer interconnect density.",
        "infrastructure_layer": "Sovereign Personal AI Hardware & Edge Acceleration",
        "asi_survival_score": 9.6,
        "capital_required": "$5M-$10M prototype tape-out",
        "timeline_to_revenue": "2-3 years via licensing or fabless coprocessor module",
        "moat_type": "Monolithic SoC-CIM Hybrid Architecture + Unified Zero-DRAM Memory Mapping",
        "created_at": "2026-10-31"
    },
    {
        "id": "idea_sovereign_subwatt_robotic_swarm_guidance_asic",
        "title": "Sovereign Sub-Watt Neuromorphic Swarm Guidance ASIC",
        "domain": "dom_neuromorphic_analog_compute",
        "description": "Sub-1.0 Watt monolithic guidance computer combining an asynchronous SNN event-camera front-end with an 8nm charge-domain CIM transformer policy engine, delivering 500 Hz full 6-DoF trajectory generation for micro-UAVs.",
        "stage": "Silicon Architectural Concept",
        "first_principles_basis": "Coupling event-driven sparse sensing with stationary-weight in-memory matrix decoding cuts dynamic compute power by 98% compared to digital GPUs, allowing sovereign micro-drones to operate within a 1W power envelope.",
        "assumptions": "SNN feature extraction provides sufficient spatial representation fidelity for high-speed obstacle avoidance in unmapped environments.",
        "kill_conditions": "Dynamic visual blur at >10 m/s overwhelms asynchronous event temporal resolution.",
        "physical_bottleneck": "Photodiode response latency under low ambient lux and actuator drive current.",
        "infrastructure_layer": "Autonomous Kinetic Swarms & Robotic Defense",
        "asi_survival_score": 9.8,
        "capital_required": "$1.5M for MPW multi-project wafer run",
        "timeline_to_revenue": "12-18 months via defense and industrial drone integration",
        "moat_type": "Coupled AER Neuromorphic Sensor-to-CIM Pipeline + Sub-Watt Autonomous Policy Kernel",
        "created_at": "2026-10-31"
    }
]

CHALLENGES_DATA = [
    {
        "id": "chal_analog_conductance_drift_thermal_decay",
        "target": "tech_subfemtojoule_reram_crossbar_arrays",
        "challenge_type": "Physical",
        "steel_man": "Structural relaxation in amorphous phase-change materials and oxygen vacancy diffusion in ReRAM cause conductance states to drift via G(t) = G_0 (t/t_0)^(-nu). At elevated operating temperatures (85°C), synaptic weights corrupt within days, destroying multi-layer transformer perplexity.",
        "destruction_argument": "Digital CMOS relies on restoring logic where noise margins regenerate pristine binary states at every gate. Analog crossbars have no restoring logic; analog noise and drift accumulate monotonically across deep layers, rendering uncompensated analog inference worthless in real-world thermal environments.",
        "severity": 9,
        "survival_condition": "Differential cell pairing (W = G+ - G-) canceling common-mode drift, on-chip adaptive reference servos, and noise-aware training finding flat minima in loss space."
    },
    {
        "id": "chal_adc_dac_quantization_energy_wall",
        "target": "tech_charge_domain_analog_mac_engine",
        "challenge_type": "Architectural",
        "steel_man": "While the internal crossbar MAC consumes <1 fJ, multi-bit ADCs and DACs required to interface with digital processors consume 80-90% of total tile power. Walden FoM scaling forces an exponential power penalty with resolution, dragging system-level efficiency down to parity with 3nm digital INT4 systolic arrays.",
        "destruction_argument": "Sub-femtojoule marketing claims are an accounting fraud that ignores peripheral data converters. Once ADCs, DACs, and SRAM buffers are included, the system energy per MAC exceeds 10-20 fJ, eliminating the purported 100x advantage over pure digital hardware.",
        "severity": 8,
        "survival_condition": "Charge-domain passive SAR ADCs consuming <50 fJ, time-to-spike 1-bit threshold converters, and chaining multiple analog layers before final digitization."
    }
]

KNOWLEDGE_EPISODE_DATA = {
    "id": "ke_report107_neuromorphic_analog_compute_late2026",
    "source": "Report 107: Neuromorphic In-Memory & Analog Compute (Late 2026)",
    "content_summary": "Comprehensive technical monograph on late-2026 neuromorphic, analog in-memory, and optical compute architectures: Rain AI sub-femtojoule ReRAM crossbars, EnCharge AI 8nm charge-domain CIM (200+ TOPS @ 8W), Cortical Labs CL1 commercial biocomputer (800k neurons on HD-MEAs), silicon photonic MZI meshes, closed-loop drift servos, and edge LLM inference bypassing the von Neumann memory wall.",
    "domain": "dom_neuromorphic_analog_compute",
    "key_entities": "Rain AI, EnCharge AI, Cortical Labs, Lightmatter, TSMC, imec, ReRAM, PCM, Charge-Domain CIM, biOS, Clements MZI, MADEM, Equilibrium Propagation, Apple Silicon M-Series CIM Tile, Operator constrained local memory Sovereign Compute Node",
    "key_insights": "Moving data from DRAM costs 100-250 pJ per MAC, while computing in-memory via Ohm's and Kirchhoff's laws consumes <1 fJ/MAC. EnCharge EN100 proves 150+ TOPS/W charge-domain CIM in commercial 8nm silicon. Cortical Labs CL1 commercializes 30W synthetic biological wetware. Differential conductance cancellation and on-chip servos eliminate 10-year drift degradation, allowing edge swarms to run 7B LLMs at <8W without memory wall throttling.",
    "contradicts": "Industry dogma that frontier generative AI inference requires multi-hundred-watt digital GPUs and high-bandwidth off-chip DRAM (HBM3e).",
    "supports": "Operator's sovereign roadmap: sovereign autonomous agents (Aetherix/Ultron) running local foundation models on sub-watt hardware within a local developer workstation envelope.",
    "ingested_at": "2026-10-31"
}

RELATIONSHIPS = [
    # TECH_IN_DOMAIN (Technology -> Domain)
    ("Technology", "tech_subfemtojoule_reram_crossbar_arrays", "TECH_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Technology", "tech_charge_domain_analog_mac_engine", "TECH_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Technology", "tech_biological_synthetic_cortical_coprocessor", "TECH_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Technology", "tech_subthreshold_stochastic_neuron_asic", "TECH_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Technology", "tech_analog_nonvolatile_weight_drift_servo", "TECH_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Technology", "tech_continuous_stdp_spiking_circuits", "TECH_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Technology", "tech_integrated_silicon_photonic_mzi_mac", "TECH_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),

    # COMP_IN_DOMAIN (Company -> Domain)
    ("Company", "comp_rain_ai", "COMP_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Company", "comp_encharge_ai", "COMP_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Company", "comp_cortical_labs", "COMP_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Company", "comp_lightmatter", "COMP_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),

    # PRED_IN_DOMAIN (Prediction -> Domain)
    ("Prediction", "pred_commercial_sub_fj_reram_npu_edge_2027", "PRED_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Prediction", "pred_charge_domain_8nm_llm_module_2027", "PRED_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Prediction", "pred_dishbrain_cl1_closed_loop_swarm_2028", "PRED_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),
    ("Prediction", "pred_analog_inmemory_100x_efficiency_edge_2029", "PRED_IN_DOMAIN", "Domain", "dom_neuromorphic_analog_compute"),

    # COMP_BUILDS_TECH (Company -> Technology)
    ("Company", "comp_rain_ai", "COMP_BUILDS_TECH", "Technology", "tech_subfemtojoule_reram_crossbar_arrays"),
    ("Company", "comp_rain_ai", "COMP_BUILDS_TECH", "Technology", "tech_continuous_stdp_spiking_circuits"),
    ("Company", "comp_encharge_ai", "COMP_BUILDS_TECH", "Technology", "tech_charge_domain_analog_mac_engine"),
    ("Company", "comp_encharge_ai", "COMP_BUILDS_TECH", "Technology", "tech_analog_nonvolatile_weight_drift_servo"),
    ("Company", "comp_cortical_labs", "COMP_BUILDS_TECH", "Technology", "tech_biological_synthetic_cortical_coprocessor"),
    ("Company", "comp_lightmatter", "COMP_BUILDS_TECH", "Technology", "tech_integrated_silicon_photonic_mzi_mac"),

    # DEPENDS_ON (Technology -> Technology)
    ("Technology", "tech_subfemtojoule_reram_crossbar_arrays", "DEPENDS_ON", "Technology", "tech_analog_nonvolatile_weight_drift_servo"),
    ("Technology", "tech_continuous_stdp_spiking_circuits", "DEPENDS_ON", "Technology", "tech_subthreshold_stochastic_neuron_asic"),
    ("Technology", "tech_charge_domain_analog_mac_engine", "DEPENDS_ON", "Technology", "tech_analog_nonvolatile_weight_drift_servo"),
    ("Technology", "tech_biological_synthetic_cortical_coprocessor", "DEPENDS_ON", "Technology", "tech_subthreshold_stochastic_neuron_asic"),

    # CONSTRAINS (PhysicsConstraint -> Technology)
    ("PhysicsConstraint", "phys_kirchhoff_current_law_summation_limit", "CONSTRAINS", "Technology", "tech_subfemtojoule_reram_crossbar_arrays"),
    ("PhysicsConstraint", "phys_johnson_nyquist_thermal_noise_analog_crossbar", "CONSTRAINS", "Technology", "tech_subfemtojoule_reram_crossbar_arrays"),
    ("PhysicsConstraint", "phys_sneak_path_leakage_passive_crossbar", "CONSTRAINS", "Technology", "tech_subfemtojoule_reram_crossbar_arrays"),
    ("PhysicsConstraint", "phys_landauer_limit_analog_reversible_accumulation", "CONSTRAINS", "Technology", "tech_charge_domain_analog_mac_engine"),
    ("PhysicsConstraint", "phys_adc_dac_quantization_energy_scaling", "CONSTRAINS", "Technology", "tech_charge_domain_analog_mac_engine"),

    # BELONGS_TO (Idea -> Domain)
    ("Idea", "idea_apple_silicon_analog_cim_tile", "BELONGS_TO", "Domain", "dom_neuromorphic_analog_compute"),
    ("Idea", "idea_sovereign_subwatt_robotic_swarm_guidance_asic", "BELONGS_TO", "Domain", "dom_neuromorphic_analog_compute"),

    # CHALLENGES (Challenge -> Idea)
    ("Challenge", "chal_analog_conductance_drift_thermal_decay", "CHALLENGES", "Idea", "idea_apple_silicon_analog_cim_tile"),
    ("Challenge", "chal_adc_dac_quantization_energy_wall", "CHALLENGES", "Idea", "idea_sovereign_subwatt_robotic_swarm_guidance_asic"),

    # PART_OF (Idea -> MonopolyVector) - Invariant preserved strictly at 8
    ("Idea", "idea_apple_silicon_analog_cim_tile", "PART_OF", "MonopolyVector", "vec_robotic_mesh"),
    ("Idea", "idea_sovereign_subwatt_robotic_swarm_guidance_asic", "PART_OF", "MonopolyVector", "vec_robotic_mesh"),

    # ENABLES (Technology -> MonopolyVector) - Canonical MonopolyVectors strictly preserved
    ("Technology", "tech_subfemtojoule_reram_crossbar_arrays", "ENABLES", "MonopolyVector", "vec_robotic_mesh"),
    ("Technology", "tech_charge_domain_analog_mac_engine", "ENABLES", "MonopolyVector", "vec_robotic_mesh"),
    ("Technology", "tech_biological_synthetic_cortical_coprocessor", "ENABLES", "MonopolyVector", "vec_1"),
    ("Technology", "tech_integrated_silicon_photonic_mzi_mac", "ENABLES", "MonopolyVector", "vec_robotic_mesh"),

    # SOLVES (Technology -> Constraint)
    ("Technology", "tech_subfemtojoule_reram_crossbar_arrays", "SOLVES", "Constraint", "Von Neumann Bottleneck"),
    ("Technology", "tech_charge_domain_analog_mac_engine", "SOLVES", "Constraint", "Von Neumann Bottleneck"),
    ("Technology", "tech_analog_nonvolatile_weight_drift_servo", "SOLVES", "Constraint", "Analog Conductance Temporal Drift & Relaxation"),
    ("Technology", "tech_charge_domain_analog_mac_engine", "SOLVES", "Constraint", "ADC/DAC Quantization Power Ceiling in CIM Crossbars")
]

# =============================================================================
# INGESTION ROUTINE
# =============================================================================

async def main():
    logger.info("Initializing GraphEngine for Report 107 ingestion...")
    db_path = str(ROOT_DIR / "asi_graph_db")

    # Resilient lock acquisition loop
    ge = None
    for attempt in range(15):
        try:
            ge = GraphEngine(db_path=db_path, read_only=False, fallback_on_lock=False)
            if ge.is_connected:
                logger.info(f"Connected to KùzuDB successfully on attempt {attempt + 1}.")
                break
        except Exception as e:
            logger.warning(f"Lock contention on attempt {attempt + 1}/15: {e}")
            await asyncio.sleep(1.0)

    if not ge or not ge.is_connected:
        logger.error("Could not acquire direct write lock on KùzuDB.")
        sys.exit(1)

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
            logger.info(f"  + Domain created: {DOMAIN_DATA['id']}")
        else:
            logger.info(f"  = Domain already exists: {DOMAIN_DATA['id']}")

        # 2. Ingest Technologies
        logger.info("Ingesting Technologies...")
        for tech in TECHNOLOGIES_DATA:
            check_t = await ge.cypher("MATCH (t:Technology {id: $id}) RETURN t.id", {"id": tech["id"]})
            if not check_t:
                await ge.add_node("Technology", tech)
                logger.info(f"  + Technology created: {tech['id']}")
            else:
                logger.info(f"  = Technology already exists: {tech['id']}")

        # 3. Ingest Companies
        logger.info("Ingesting Companies...")
        for comp in COMPANIES_DATA:
            check_c = await ge.cypher("MATCH (c:Company {id: $id}) RETURN c.id", {"id": comp["id"]})
            if not check_c:
                await ge.add_node("Company", comp)
                logger.info(f"  + Company created: {comp['id']}")
            else:
                logger.info(f"  = Company already exists: {comp['id']}")

        # 4. Ingest PhysicsConstraints
        logger.info("Ingesting PhysicsConstraints...")
        for pc in PHYSICS_CONSTRAINTS_DATA:
            check_pc = await ge.cypher("MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id", {"id": pc["id"]})
            if not check_pc:
                await ge.add_node("PhysicsConstraint", pc)
                logger.info(f"  + PhysicsConstraint created: {pc['id']}")
            else:
                logger.info(f"  = PhysicsConstraint already exists: {pc['id']}")

        # 4b. Ingest Constraints (table Constraint)
        logger.info("Ingesting Constraints into Constraint table...")
        for c in LEGACY_CONSTRAINTS_DATA:
            check_c_gen = await ge.cypher("MATCH (c:Constraint {name: $name}) RETURN c.name", {"name": c["name"]})
            if not check_c_gen:
                await ge.add_node("Constraint", c)
                logger.info(f"  + Constraint created: {c['name']}")
            else:
                logger.info(f"  = Constraint already exists: {c['name']}")

        # 5. Ingest Ideas
        logger.info("Ingesting Ideas...")
        for idea in IDEAS_DATA:
            check_i = await ge.cypher("MATCH (i:Idea {id: $id}) RETURN i.id", {"id": idea["id"]})
            if not check_i:
                await ge.add_node("Idea", idea)
                logger.info(f"  + Idea created: {idea['id']}")
            else:
                logger.info(f"  = Idea already exists: {idea['id']}")

        # 6. Ingest Challenges
        logger.info("Ingesting Challenges...")
        for chal in CHALLENGES_DATA:
            check_ch = await ge.cypher("MATCH (c:Challenge {id: $id}) RETURN c.id", {"id": chal["id"]})
            if not check_ch:
                await ge.add_node("Challenge", chal)
                logger.info(f"  + Challenge created: {chal['id']}")
            else:
                logger.info(f"  = Challenge already exists: {chal['id']}")

        # 7. Ingest Predictions
        logger.info("Ingesting Predictions...")
        for pred in PREDICTIONS_DATA:
            check_p = await ge.cypher("MATCH (p:Prediction {id: $id}) RETURN p.id", {"id": pred["id"]})
            if not check_p:
                await ge.add_node("Prediction", pred)
                logger.info(f"  + Prediction created: {pred['id']}")
            else:
                logger.info(f"  = Prediction already exists: {pred['id']}")

        # 8. Ingest KnowledgeEpisode
        logger.info("Ingesting KnowledgeEpisode...")
        check_ke = await ge.cypher("MATCH (k:KnowledgeEpisode {id: $id}) RETURN k.id", {"id": KNOWLEDGE_EPISODE_DATA["id"]})
        if not check_ke:
            await ge.add_node("KnowledgeEpisode", KNOWLEDGE_EPISODE_DATA)
            logger.info(f"  + KnowledgeEpisode created: {KNOWLEDGE_EPISODE_DATA['id']}")
        else:
            logger.info(f"  = KnowledgeEpisode already exists: {KNOWLEDGE_EPISODE_DATA['id']}")

        # 9. Ingest Relationships
        logger.info(f"Wiring Synaptic Mesh ({len(RELATIONSHIPS)} relationships)...")
        for src_label, src_id, rel_name, dst_label, dst_id in RELATIONSHIPS:
            src_key = "name" if src_label == "Constraint" else "id"
            dst_key = "name" if dst_label == "Constraint" else "id"

            chk_q = f"MATCH (a:{src_label} {{{src_key}: $sid}})-[r:{rel_name}]->(b:{dst_label} {{{dst_key}: $did}}) RETURN count(r) AS c"
            chk_res = await ge.cypher(chk_q, {"sid": src_id, "did": dst_id})
            rel_exists = chk_res[0]["c"] > 0 if chk_res else False

            if not rel_exists:
                create_q = f"MATCH (a:{src_label} {{{src_key}: $sid}}), (b:{dst_label} {{{dst_key}: $did}}) CREATE (a)-[:{rel_name}]->(b)"
                await ge.cypher(create_q, {"sid": src_id, "did": dst_id})
                logger.info(f"  + Wired {src_label}({src_id}) -[:{rel_name}]-> {dst_label}({dst_id})")
            else:
                logger.info(f"  = Relation already exists: ({src_id})-[:{rel_name}]->({dst_id})")

        # Post-check: Verify MonopolyVector count is preserved strictly at 8
        mv_post = await ge.cypher("MATCH (m:MonopolyVector) RETURN count(m) AS cnt")
        post_mv_count = mv_post[0]["cnt"] if mv_post else 0
        logger.info(f"Post-flight MonopolyVector count: {post_mv_count}")
        assert post_mv_count == 8, f"CRITICAL VIOLATION: MonopolyVector count changed to {post_mv_count}! Expected strictly 8."

        # Checkpoint graph
        await ge.cypher("CHECKPOINT;")
        logger.info("GraphEngine CHECKPOINT executed cleanly.")

        # Update db_stats.json using GraphEngine
        logger.info("Running census and updating db_stats.json...")
        tables_res = await ge.cypher("CALL SHOW_TABLES() RETURN name, type")
        nodes_census = {}
        relationships_census = {}
        for row in tables_res:
            tbl_name = row["name"]
            tbl_type = row["type"]
            if tbl_type == "NODE":
                cnt_res = await ge.cypher(f"MATCH (n:{tbl_name}) RETURN count(n) AS c")
                nodes_census[tbl_name] = cnt_res[0]["c"] if cnt_res else 0
            elif tbl_type == "REL":
                cnt_res = await ge.cypher(f"MATCH ()-[r:{tbl_name}]->() RETURN count(r) AS c")
                relationships_census[tbl_name] = cnt_res[0]["c"] if cnt_res else 0

        domains_res = await ge.cypher("MATCH (d:Domain) RETURN d.id AS id, d.name AS name, d.asi_impact AS asi_impact ORDER BY d.id")
        domains_list = [{"id": r["id"], "name": r["name"], "asi_impact": r["asi_impact"]} for r in domains_res]

        stats = {
            "total_nodes": sum(nodes_census.values()),
            "total_relationships": sum(relationships_census.values()),
            "nodes": dict(sorted(nodes_census.items())),
            "relationships": dict(sorted(relationships_census.items())),
            "domains": domains_list,
            "updated_at": datetime.now(timezone.utc).isoformat()
        }

        stats_path = ROOT_DIR / "db_stats.json"
        with open(stats_path, "w") as f:
            json.dump(stats, f, indent=2)

        logger.info(f"Census complete: {sum(nodes_census.values())} total nodes, {sum(relationships_census.values())} total relationships across {len(tables_res)} tables.")
        logger.info(f"MonopolyVector count strictly verified: {nodes_census.get('MonopolyVector', 0)} (Invariant = 8)")

    finally:
        ge.close()
        logger.info("GraphEngine closed cleanly.")

    # Create safe checkpoint backup
    backup_path = ROOT_DIR / "asi_graph_db.safe_checkpoint.bak"
    logger.info(f"Creating safe checkpoint backup at {backup_path}...")
    try:
        if backup_path.exists():
            if backup_path.is_dir():
                shutil.rmtree(backup_path)
            else:
                backup_path.unlink()
        shutil.copy2(db_path, backup_path)
        logger.info("Safe checkpoint backup created successfully.")
    except Exception as e:
        logger.warning(f"Backup warning: {e}")

if __name__ == "__main__":
    asyncio.run(main())
