#!./.venv313/bin/python
"""Ingestion Script: Ambient Sensor Meshes, Cryptographic Hardware & Sovereign Edge AI Agents (Late 2026).

Adds to ./asi_graph_db via GraphEngine:
- 1 Domain: dom_ambient_crypto_hardware
- 6 Technologies
- 4 Companies
- 3 Predictions
- 4 PhysicsConstraints
- 2 Ideas
- 2 Challenges
- 1 KnowledgeEpisode
- Complete Synaptic Mesh Relationships:
    - TECH_IN_DOMAIN
    - COMP_IN_DOMAIN
    - PRED_IN_DOMAIN
    - BELONGS_TO (Idea -> Domain)
    - COMP_BUILDS_TECH
    - CONSTRAINS (PhysicsConstraint -> Technology)
    - DEPENDS_ON (Technology -> Technology)
    - CHALLENGES (Challenge -> Idea)

Executes with full write access, runs CHECKPOINT, and verifies node counts.
"""

import sys
import os
import json
import asyncio
import logging
from pathlib import Path

ROOT_DIR = Path(".")
sys.path.insert(0, str(ROOT_DIR))

from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-ambient-crypto")

DOMAIN_DATA = {
    "id": "dom_ambient_crypto_hardware",
    "name": "Ambient Sensor Meshes, Cryptographic Hardware & Sovereign Edge AI Agents",
    "current_state_2026": "Sub-100mW edge NPUs (Ambiq SPOT 22nm, Syntiant NDP200, Arm Ethos-U85), duty-cycled 60 GHz FMCW radar cardiopulmonary tracking at 1.2-3.2mW, SRAM PUF fuzzy extractors, and air-gapped local SLM execution on unified memory architectures.",
    "physical_constraints": json.dumps([
        "Sub-threshold CMOS PVT corner inversion",
        "SRAM PUF aging & negative bias temperature instability (NBTI)",
        "FMCW radar phase ambiguities & acoustic ultrasonic intermodulation",
        "LPDDR5x unified memory bandwidth saturation"
    ]),
    "capital_constraints": json.dumps([
        "22nm/12nm ULL foundry mask tapeouts ($5M-$15M)",
        "Cleanroom micro-machined MEMS sensor packaging",
        "RF anechoic testing & FCC/ETSI UWB certification",
        "Secure enclave silicon formal verification"
    ]),
    "key_players": json.dumps([
        "Ambiq Micro", "Syntiant Corp", "Texas Instruments", "NXP Semiconductors",
        "Apple Hardware Technologies", "Hailo AI", "Intrinsic ID", "Qorvo", "Irreducible"
    ]),
    "prediction_2030": "Sub-2mW non-optical radar-acoustic ambient sensor meshes displace 80% of consumer indoor cameras; zero-knowledge attested C2PA sensor feeds become mandatory.",
    "prediction_2035": "Fully autonomous ambient cognitive environments maintaining lifelong sovereign memory graphs locally without external cloud telemetry.",
    "prediction_2040": "Global decentralized peer-to-peer cryptographic agent swarms operating over air-gapped Reticulum mesh networks, establishing verifiable sovereign post-cloud computing.",
    "asi_impact": "ASI design loops synthesize end-to-end custom ultra-low-power silicon, co-designing analog in-memory compute arrays and formal ZK circuits directly from high-level agent specifications.",
    "opportunity_windows": json.dumps([
        "Zero-telemetry ambient healthcare and cardiopulmonary vital tracking",
        "Non-optical physical security for high-confidentiality facilities",
        "Sovereign local personal intelligence vaults running on desktop unified silicon",
        "Hardware-attested verifiable media and sensor provenance"
    ]),
    "dead_zones": json.dumps([
        "Invasive indoor optical cameras subject to regulatory bans",
        "Cloud-dependent smart home hubs with recurring subscription overhead and data leakage",
        "Unprotected plaintext DRAM buses vulnerable to physical probing"
    ])
}

TECHNOLOGIES = [
    {
        "id": "tech_sub100mw_edge_npu",
        "name": "Sub-100mW Edge NPU Silicon",
        "domain": "dom_ambient_crypto_hardware",
        "trl": 8,
        "description": "Near-threshold and sub-threshold CMOS neural processing units (Ambiq SPOT 22nm, Syntiant Core 2, Arm Ethos-U85) executing wake-word, acoustic classification, and scene understanding at 1-50mW.",
        "physical_bottleneck": "Sub-threshold swing limit (60 mV/decade at 300K) and PVT corner delay degradation at low temperatures.",
        "capital_bottleneck": "Specialized low-leakage 22nm/12nm mask costs ($5M-$15M) and compiler toolchain development.",
        "when_mature": "2026-2028",
        "who_owns_it": "Ambiq, Syntiant, Arm, Hailo, Apple, Qualcomm",
        "opportunity_gap": "Elimination of cloud token round-trips for always-on environmental audio-visual awareness.",
        "asi_acceleration": "Automated neural architecture search (NAS) generating optimal ternary/binary topologies tailored to analog crossbar physical properties."
    },
    {
        "id": "tech_fmcw_vital_radar",
        "name": "60 GHz FMCW Contactless Vital Radar",
        "domain": "dom_ambient_crypto_hardware",
        "trl": 8,
        "description": "Single-chip 57-64 GHz FMCW radar (TI IWRL6432) tracking sub-millimeter chest wall deflections (0.1-0.5mm) for respiration and heart rate monitoring at 1.2-3.2mW duty-cycled average power.",
        "physical_bottleneck": "RF free-space path loss at 60 GHz (Friis transmission equation) and atmospheric oxygen absorption attenuation (15 dB/km).",
        "capital_bottleneck": "RF calibration infrastructure, integrated package-on-antenna (AoP) testing.",
        "when_mature": "2026-2027",
        "who_owns_it": "Texas Instruments, Infineon, Novelda, STMicroelectronics",
        "opportunity_gap": "Non-contact medical telemetry and camera-free elderly/home health monitoring with zero privacy invasion.",
        "asi_acceleration": "Self-calibrating multi-channel beamsteering and adaptive Bayesian phase-unwrapping filters."
    },
    {
        "id": "tech_uwb_spatial_mesh",
        "name": "IEEE 802.15.4z/4ab UWB Spatial Mesh",
        "domain": "dom_ambient_crypto_hardware",
        "trl": 9,
        "description": "Ultra-wideband pulse-radio positioning using Scrambled Timestamp Sequences (STS), Double-Sided Two-Way Ranging (DS-TWR), and Angle-of-Arrival (AoA) for sub-2cm indoor localization.",
        "physical_bottleneck": "Multipath pulse dispersion, non-line-of-sight (NLOS) dielectric phase retardations.",
        "capital_bottleneck": "Multi-antenna RF board layout tuning, FiRa consortium interoperability compliance.",
        "when_mature": "2026-2027",
        "who_owns_it": "NXP Semiconductors, Apple, Qorvo, STMicroelectronics",
        "opportunity_gap": "Centimeter-accurate context anchoring for spatial personal agents without optical tracking.",
        "asi_acceleration": "Automated multipath deconvolution and pulse shape synthesis via real-time neural channel estimation."
    },
    {
        "id": "tech_sram_puf_fuzzy_extractor",
        "name": "SRAM PUF with Fuzzy Extractor Root-of-Trust",
        "domain": "dom_ambient_crypto_hardware",
        "trl": 9,
        "description": "Silicon physical unclonable functions derived from transistor threshold voltage mismatch (Pelgrom's Law), stabilized via concatenated BCH/Reed-Muller fuzzy extractors to generate 256-bit keys without non-volatile memory.",
        "physical_bottleneck": "Negative Bias Temperature Instability (NBTI) aging and thermal bit error rate increases (>12% at 125C).",
        "capital_bottleneck": "Silicon characterization across temperature chambers (-40C to 125C), NIST SP 800-90B entropy certification.",
        "when_mature": "2026-2027",
        "who_owns_it": "Intrinsic ID, PUFsecurity, eMemory, Apple, NXP",
        "opportunity_gap": "Zero-flash persistent root-of-trust immune to physical memory dumping and reverse engineering.",
        "asi_acceleration": "Machine learning resistance proofs and automated optimal syndrome-code search."
    },
    {
        "id": "tech_zk_sensor_attestation",
        "name": "Zero-Knowledge Hardware Sensor Attestation",
        "domain": "dom_ambient_crypto_hardware",
        "trl": 7,
        "description": "Client-side ZK-STARK proof circuits (Binius / Plonky3 over binary tower fields) validating hardware enclave signatures and sensor threshold properties without leaking raw biometric time series.",
        "physical_bottleneck": "Prover RAM footprint and arithmetic circuit execution latency on embedded host cores.",
        "capital_bottleneck": "Specialized zkVM audit costs, integration with C2PA v2.0 content credentials standards.",
        "when_mature": "2027-2029",
        "who_owns_it": "Irreducible (Binius), Polygon Zero, RISC Zero, Succinct Labs, Future OS",
        "opportunity_gap": "Verifiable zero-leakage attestation for legal, insurance, medical, and sovereign proof of real-world physical events.",
        "asi_acceleration": "Automated translation of hardware sensor register contracts into optimized multilinear sumcheck circuits."
    },
    {
        "id": "tech_sovereign_edge_slm",
        "name": "Sovereign Air-Gapped Edge SLM Runtime",
        "domain": "dom_ambient_crypto_hardware",
        "trl": 8,
        "description": "Quantized 1B-7B parameter language models (INT4, BitNet b1.58 ternary) executing locally on Apple M-series / Snapdragon X Elite unified memory under strict packet filter air-gaps.",
        "physical_bottleneck": "LPDDR5x memory bandwidth limits (120-136 GB/s), bounding token generation rates.",
        "capital_bottleneck": "High-efficiency post-training quantization, synthetic distillation datasets.",
        "when_mature": "2026-2027",
        "who_owns_it": "Apple, Meta (Llama), Microsoft (Phi), Alibaba (Qwen), Ollama / llama.cpp / MLX ecosystem",
        "opportunity_gap": "Zero-marginal-cost, 100% confidential personal intelligence executing without cloud subscriptions or telemetry leakage.",
        "asi_acceleration": "Self-distillation and local LoRA memory consolidation loops operating continuously during idle compute windows."
    }
]

COMPANIES = [
    {
        "id": "comp_ambiq_micro",
        "name": "Ambiq Micro",
        "domain": "dom_ambient_crypto_hardware",
        "vision": "Enable edge AI across billions of battery-operated devices using Subthreshold Power Optimized Technology (SPOT).",
        "infrastructure_layer": "Sub-threshold CMOS edge microcontroller silicon",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Proprietary sub-threshold circuit patents and low-leakage library IP",
        "founder_leverage": "Off-the-shelf ultra-efficient development kits for building ambient sensing nodes",
        "terafab_relationship": "Foundry customer for TSMC 22nm ULL / 12nm",
        "capital_path": "Venture backed, pre-IPO / public commercial expansion",
        "asi_survival": "High - physical silicon patents and power efficiency moats survive algorithmic transitions",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_syntiant",
        "name": "Syntiant Corp",
        "domain": "dom_ambient_crypto_hardware",
        "vision": "Ultra-low-power deep learning neural decision processors for always-on voice and vision.",
        "infrastructure_layer": "Sub-milliwatt edge neural decision silicon",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Custom dataflow in-memory computing architecture and acoustic neural IP",
        "founder_leverage": "Direct integration into sub-milliwatt wearable and ambient microphone arrays",
        "terafab_relationship": "Fabless semiconductor designer utilizing tier-1 foundries",
        "capital_path": "Venture backed by Amazon Alexa Fund, Intel Capital, M12",
        "asi_survival": "High - foundational low-power acoustic front-end for autonomous embodiment",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_intrinsic_id",
        "name": "Intrinsic ID",
        "domain": "dom_ambient_crypto_hardware",
        "vision": "Universal cryptographic root-of-trust from physical unclonable functions for all connected silicon.",
        "infrastructure_layer": "SRAM PUF hardware IP and fuzzy extractor security",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Foundational SRAM PUF and helper data algorithm patent portfolio",
        "founder_leverage": "Cryptographic security primitives enabling zero-flash key storage",
        "terafab_relationship": "IP licensing across all major semiconductor foundries",
        "capital_path": "Privately held profitable commercial semiconductor IP vendor",
        "asi_survival": "Extremely High - silicon identity is physically unclonable regardless of software compute capability",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_irreducible",
        "name": "Irreducible (Binius Labs)",
        "domain": "dom_ambient_crypto_hardware",
        "vision": "Next-generation SNARK/STARK proof systems over binary tower fields for high-speed client attestation.",
        "infrastructure_layer": "Zero-knowledge proving software and FPGA/ASIC acceleration",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Proprietary mathematical algorithms for binary tower sumcheck protocols",
        "founder_leverage": "Enables sub-150ms client ZK proofs on standard consumer laptop/phone silicon",
        "terafab_relationship": "Pure software / crypto research layer interfacing with commodity silicon",
        "capital_path": "Frontier crypto-native research funding",
        "asi_survival": "High - mathematical verification layer required for sovereign ASI alignment",
        "created_at": "2026-10-31"
    }
]

PREDICTIONS = [
    {
        "id": "pred_ambient_radar_displacement_2028",
        "claim": "By end of 2028, non-optical 60GHz FMCW radar and spatial acoustic sensor meshes will displace optical cameras in over 60% of new residential smart-home monitoring shipments.",
        "domain": "dom_ambient_crypto_hardware",
        "confidence": 0.88,
        "timeframe": "2026-2028",
        "evidence_for": "EU AI Act restrictions on biometric surveillance, sub-2mW single-chip radar economics (TI IWRL6432), consumer privacy backlash against cloud camera leaks.",
        "evidence_against": "Incumbent smart-camera manufacturer lock-in, consumer familiarity with video feeds.",
        "resolved": False,
        "resolution": "Pending 2028 market census",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_zk_sensor_provenance_mandate_2030",
        "claim": "By 2030, at least two G7 nations or the European Union will mandate hardware enclave-anchored cryptographic provenance (C2PA v2.0 with ZK attestation) for commercial biometric and IoT evidence.",
        "domain": "dom_ambient_crypto_hardware",
        "confidence": 0.82,
        "timeframe": "2026-2030",
        "evidence_for": "Proliferation of generative AI deepfakes and audio clones forcing legal courts and insurance underwriters to demand cryptographic hardware attestation.",
        "evidence_against": "Regulatory inertia and standardization fragmentation.",
        "resolved": False,
        "resolution": "Pending regulatory enactment",
        "resolution_date": "2030-06-30",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_airgapped_slm_parity_2027",
        "claim": "By late 2027, 3B-parameter ternary/INT4 SLMs executing locally on constrained local memory desktop hardware will achieve parity with late-2024 GPT-4 on structured reasoning and tool execution benchmarks.",
        "domain": "dom_ambient_crypto_hardware",
        "confidence": 0.91,
        "timeframe": "2026-2027",
        "evidence_for": "BitNet b1.58 scaling laws, high-quality synthetic distillation curricula, and execution runtimes optimized for unified memory (MLX/llama.cpp).",
        "evidence_against": "Knowledge breadth constraints in sub-3B parameter budgets.",
        "resolved": False,
        "resolution": "Pending late-2027 benchmark evaluation",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    }
]

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_subthreshold_pvt_inversion",
        "constraint_name": "Sub-Threshold CMOS PVT Inversion Delay Barrier",
        "domain": "dom_ambient_crypto_hardware",
        "law": "Sub-threshold drain current exponential thermal and voltage dependency (I_sub = I_0 * exp((V_gs - V_th)/(n k_B T / q)))",
        "current_limit": "12x gate delay expansion as operating temperature drops from 85C to -20C at V_dd = 0.4V",
        "theoretical_limit": "Sub-threshold swing physical limit: ln(10) * (k_B T / q) ~ 60 mV/decade at 300K",
        "gap_opportunity": "Dynamic closed-loop adaptive body biasing (ABB) and predictive thermal voltage boost regulation"
    },
    {
        "id": "phys_fmcw_phase_ambiguity",
        "constraint_name": "FMCW Radar Phase Ambiguity & Wavelength Nyquist Limit",
        "domain": "dom_ambient_crypto_hardware",
        "law": "Phase wrapping interval Delta phi in [-pi, +pi], corresponding to radial displacement Delta x <= lambda / 4",
        "current_limit": "At 60 GHz (lambda = 5.0 mm), max unambiguous one-frame chest displacement is 1.25 mm",
        "theoretical_limit": "Nyquist spatial sampling criterion: spatial displacement between consecutive chirps must not exceed lambda / 4",
        "gap_opportunity": "High-rate slow-time chirp clustering (100 Hz frame interleaving) and Extended Kalman Filter phase unwrapping"
    },
    {
        "id": "phys_sram_puf_nbti_drift",
        "constraint_name": "SRAM PUF Negative Bias Temperature Instability (NBTI) Entropy Degradation",
        "domain": "dom_ambient_crypto_hardware",
        "law": "Reaction-diffusion model of interface trap generation: Delta V_th(t) propto exp(-E_a / k_B T) * t^n",
        "current_limit": "Raw bit error rate (BER) increases from 4.5% to >14% after 5 years of continuous thermal cycling",
        "theoretical_limit": "Fuzzy extractor error-correction bound: (n - k) >= 2t * log2(n) for block length n, correcting t errors",
        "gap_opportunity": "Concatenated soft-decision Reed-Muller RM(1,5) + BCH(255, 71, 29) code syndromes with adaptive reliability ranking"
    },
    {
        "id": "phys_unified_memory_bandwidth_wall",
        "constraint_name": "Unified Memory Bandwidth Token Generation Wall",
        "domain": "dom_ambient_crypto_hardware",
        "law": "Memory bandwidth saturation bound: Token throughput R = Bandwidth / (Model_Size * Bytes_per_Param)",
        "current_limit": "120 GB/s on baseline Apple M4 / Snapdragon X Elite limits 7B FP16 models to 8.5 tokens/sec",
        "theoretical_limit": "LPDDR5x pin count and thermal dissipation limit per package: ~150 GB/s per 128-bit memory bus",
        "gap_opportunity": "INT4 and BitNet 1.58-bit ternary quantization compressing weight transport by 75-85%, unlocking >65 tok/s on entry silicon"
    }
]

IDEAS = [
    {
        "id": "idea_ambient_confidential_stack",
        "title": "Confidential Ambient Intelligence & Verifiable Sensing Stack",
        "domain": "dom_ambient_crypto_hardware",
        "description": "Co-designed non-optical radar-acoustic ambient sensor mesh with silicon PUF root-of-trust and client-side zk-STARK attestation, eliminating cloud surveillance.",
        "stage": "prototyping",
        "first_principles_basis": "Information-theoretic zero-knowledge proofs and electromagnetic micro-Doppler phase tracking.",
        "assumptions": "SRAM PUF min-entropy stability and sub-100mW NPU market adoption.",
        "kill_conditions": "Laser fault injection breaking PUF un-clonability without affordable optical countermeasures.",
        "physical_bottleneck": "Near-threshold CMOS gate delay variations across temperature extremes.",
        "infrastructure_layer": "Hardware edge silicon and client cryptographic OS",
        "asi_survival_score": 0.94,
        "capital_required": "$5M-$20M",
        "timeline_to_revenue": "2027-2029",
        "moat_type": "Hardware-software co-design patents & binary tower field proving libraries",
        "created_at": "2026-10-31"
    },
    {
        "id": "idea_sovereign_local_agent_vault",
        "title": "Sovereign Air-Gapped Local Agent Memory Vault",
        "domain": "dom_ambient_crypto_hardware",
        "description": "constrained local memory personal agent executing quantized SLMs and encrypted KùzuDB memory graphs with zero cloud telemetry egress.",
        "stage": "commercial_deployment",
        "first_principles_basis": "Memory-bandwidth bounded auto-regressive decoding and packet-filtered local IPC isolation.",
        "assumptions": "Consumer desktop silicon retains sufficient unified memory bandwidth (>=120 GB/s).",
        "kill_conditions": "Hyperscalers locking down OS kernels to mandate telemetry reporting.",
        "physical_bottleneck": "Unified memory capacity constraints (constrained local memory budget).",
        "infrastructure_layer": "Personal computing OS and local neural runtime",
        "asi_survival_score": 0.96,
        "capital_required": "$500k-$2M",
        "timeline_to_revenue": "2026-2027",
        "moat_type": "Air-gapped architecture and open-weight local memory consolidation algorithms",
        "created_at": "2026-10-31"
    }
]

CHALLENGES = [
    {
        "id": "chal_ambient_puf_laser_fault_injection",
        "target": "idea_ambient_confidential_stack",
        "challenge_type": "destruction_argument",
        "steel_man": "Backside infrared laser fault injection (BSI LFI) can selectively heat or inject charge carriers into specific cross-coupled transistors during the power-up ramp, forcing predetermined bistable states and cloning the PUF key.",
        "destruction_argument": "Physical unclonability is defeated if an adversary with a $100k failure-analysis station can inject optical carriers through the silicon substrate.",
        "severity": 8,
        "survival_condition": "Deploy optical active top/bottom metal shields, randomize the internal power-on ramp timing with hardware jitter, and incorporate localized photodiode tamper-sensors."
    },
    {
        "id": "chal_radar_synthetic_doppler_spoofing",
        "target": "idea_ambient_confidential_stack",
        "challenge_type": "steel_man",
        "steel_man": "An active RF repeater operating in the 60 GHz band can intercept FMCW chirps and re-emit them with phase-modulated delay, fabricating fraudulent vital signs or concealing living human presence from the sensor mesh.",
        "destruction_argument": "If non-optical security meshes rely on deterministic chirps, adversaries can spoof ambient presence and blind building surveillance without detection.",
        "severity": 7,
        "survival_condition": "Mandate cryptographic chirp-frequency hopping driven by on-chip CSPRNGs and dual-polarization phase cross-correlation."
    }
]

KNOWLEDGE_EPISODE = {
    "id": "ep_report97_ambient_crypto_hardware",
    "source": "REPORT_97_Ambient_Sensor_Meshes_Cryptographic_Edge_Hardware_Late2026.md",
    "content_summary": "First-principles technical treatise on sub-100mW edge NPUs, FMCW vital sign radar, SRAM PUF fuzzy extractors, ZK sensor attestation, and local developer workstation sovereign agent memory vaults.",
    "domain": "dom_ambient_crypto_hardware",
    "key_entities": json.dumps(["Ambiq", "Syntiant", "TI IWRL6432", "NXP SR150", "Apple SEP", "Binius", "KùzuDB", "Llama-3.2"]),
    "key_insights": json.dumps([
        "Edge SLM speed is strictly memory-bandwidth bounded, not compute bounded",
        "60GHz radar phase detects 0.1mm chest deflections at 1.5mW average power",
        "Binius binary tower STARKs achieve <145ms proofs on Apple M4 silicon",
        "SRAM PUF fuzzy extractors yield 256-bit zero-flash root keys with <2^-80 error"
    ]),
    "contradicts": json.dumps(["Cloud AI surveillance necessity", "Optical camera requirement for ambient awareness"]),
    "supports": json.dumps(["Sovereign edge personal computing", "Post-quantum zero-knowledge verifiable OS"]),
    "ingested_at": "2026-10-31"
}


async def main():
    logger.info("Initializing GraphEngine with read_only=False...")
    engine = GraphEngine(read_only=False)
    if not engine.is_connected:
        logger.error("Failed to connect to KùzuDB.")
        sys.exit(1)

    try:
        # 1. Ingest Domain
        logger.info("1. Ingesting Domain...")
        check = await engine.cypher("MATCH (d:Domain) WHERE d.id = $id RETURN d.id", {"id": DOMAIN_DATA["id"]})
        if not check:
            await engine.add_node("Domain", DOMAIN_DATA)
            logger.info(f"  + Created Domain: {DOMAIN_DATA['id']}")
        else:
            logger.info(f"  = Domain already exists: {DOMAIN_DATA['id']}")

        # 2. Ingest Technologies
        logger.info("2. Ingesting Technologies...")
        for tech in TECHNOLOGIES:
            check = await engine.cypher("MATCH (t:Technology) WHERE t.id = $id RETURN t.id", {"id": tech["id"]})
            if not check:
                await engine.add_node("Technology", tech)
                logger.info(f"  + Created Technology: {tech['id']}")
            else:
                logger.info(f"  = Technology already exists: {tech['id']}")

        # 3. Ingest Companies
        logger.info("3. Ingesting Companies...")
        for comp in COMPANIES:
            check = await engine.cypher("MATCH (c:Company) WHERE c.id = $id RETURN c.id", {"id": comp["id"]})
            if not check:
                await engine.add_node("Company", comp)
                logger.info(f"  + Created Company: {comp['id']}")
            else:
                logger.info(f"  = Company already exists: {comp['id']}")

        # 4. Ingest Predictions
        logger.info("4. Ingesting Predictions...")
        for pred in PREDICTIONS:
            check = await engine.cypher("MATCH (p:Prediction) WHERE p.id = $id RETURN p.id", {"id": pred["id"]})
            if not check:
                await engine.add_node("Prediction", pred)
                logger.info(f"  + Created Prediction: {pred['id']}")
            else:
                logger.info(f"  = Prediction already exists: {pred['id']}")

        # 5. Ingest PhysicsConstraints
        logger.info("5. Ingesting PhysicsConstraints...")
        for pc in PHYSICS_CONSTRAINTS:
            check = await engine.cypher("MATCH (p:PhysicsConstraint) WHERE p.id = $id RETURN p.id", {"id": pc["id"]})
            if not check:
                await engine.add_node("PhysicsConstraint", pc)
                logger.info(f"  + Created PhysicsConstraint: {pc['id']}")
            else:
                logger.info(f"  = PhysicsConstraint already exists: {pc['id']}")

        # 6. Ingest Ideas
        logger.info("6. Ingesting Ideas...")
        for idea in IDEAS:
            check = await engine.cypher("MATCH (i:Idea) WHERE i.id = $id RETURN i.id", {"id": idea["id"]})
            if not check:
                await engine.add_node("Idea", idea)
                logger.info(f"  + Created Idea: {idea['id']}")
            else:
                logger.info(f"  = Idea already exists: {idea['id']}")

        # 7. Ingest Challenges
        logger.info("7. Ingesting Challenges...")
        for chal in CHALLENGES:
            check = await engine.cypher("MATCH (c:Challenge) WHERE c.id = $id RETURN c.id", {"id": chal["id"]})
            if not check:
                await engine.add_node("Challenge", chal)
                logger.info(f"  + Created Challenge: {chal['id']}")
            else:
                logger.info(f"  = Challenge already exists: {chal['id']}")

        # 8. Ingest KnowledgeEpisode
        logger.info("8. Ingesting KnowledgeEpisode...")
        check = await engine.cypher("MATCH (k:KnowledgeEpisode) WHERE k.id = $id RETURN k.id", {"id": KNOWLEDGE_EPISODE["id"]})
        if not check:
            await engine.add_node("KnowledgeEpisode", KNOWLEDGE_EPISODE)
            logger.info(f"  + Created KnowledgeEpisode: {KNOWLEDGE_EPISODE['id']}")
        else:
            logger.info(f"  = KnowledgeEpisode already exists: {KNOWLEDGE_EPISODE['id']}")

        # 9. Wiring Relationships
        logger.info("9. Wiring Synaptic Mesh Relationships...")

        # A. TECH_IN_DOMAIN: (Technology) -> (Domain)
        for tech in TECHNOLOGIES:
            await engine.add_relationship("Technology", tech["id"], "TECH_IN_DOMAIN", "Domain", DOMAIN_DATA["id"])
            logger.info(f"  ~ Wired TECH_IN_DOMAIN: {tech['id']} -> {DOMAIN_DATA['id']}")

        # B. COMP_IN_DOMAIN: (Company) -> (Domain)
        for comp in COMPANIES:
            await engine.add_relationship("Company", comp["id"], "COMP_IN_DOMAIN", "Domain", DOMAIN_DATA["id"])
            logger.info(f"  ~ Wired COMP_IN_DOMAIN: {comp['id']} -> {DOMAIN_DATA['id']}")

        # C. PRED_IN_DOMAIN: (Prediction) -> (Domain)
        for pred in PREDICTIONS:
            await engine.add_relationship("Prediction", pred["id"], "PRED_IN_DOMAIN", "Domain", DOMAIN_DATA["id"])
            logger.info(f"  ~ Wired PRED_IN_DOMAIN: {pred['id']} -> {DOMAIN_DATA['id']}")

        # D. BELONGS_TO: (Idea) -> (Domain)
        for idea in IDEAS:
            await engine.add_relationship("Idea", idea["id"], "BELONGS_TO", "Domain", DOMAIN_DATA["id"])
            logger.info(f"  ~ Wired BELONGS_TO: {idea['id']} -> {DOMAIN_DATA['id']}")

        # E. COMP_BUILDS_TECH: (Company) -> (Technology)
        build_pairs = [
            ("comp_ambiq_micro", "tech_sub100mw_edge_npu"),
            ("comp_syntiant", "tech_sub100mw_edge_npu"),
            ("comp_intrinsic_id", "tech_sram_puf_fuzzy_extractor"),
            ("comp_irreducible", "tech_zk_sensor_attestation")
        ]
        for c_id, t_id in build_pairs:
            await engine.add_relationship("Company", c_id, "COMP_BUILDS_TECH", "Technology", t_id)
            logger.info(f"  ~ Wired COMP_BUILDS_TECH: {c_id} -> {t_id}")

        # F. CONSTRAINS: (PhysicsConstraint) -> (Technology)
        constrain_pairs = [
            ("phys_subthreshold_pvt_inversion", "tech_sub100mw_edge_npu"),
            ("phys_fmcw_phase_ambiguity", "tech_fmcw_vital_radar"),
            ("phys_sram_puf_nbti_drift", "tech_sram_puf_fuzzy_extractor"),
            ("phys_unified_memory_bandwidth_wall", "tech_sovereign_edge_slm")
        ]
        for p_id, t_id in constrain_pairs:
            await engine.add_relationship("PhysicsConstraint", p_id, "CONSTRAINS", "Technology", t_id)
            logger.info(f"  ~ Wired CONSTRAINS: {p_id} -> {t_id}")

        # G. DEPENDS_ON: (Technology) -> (Technology)
        dep_pairs = [
            ("tech_sovereign_edge_slm", "tech_sram_puf_fuzzy_extractor"),
            ("tech_zk_sensor_attestation", "tech_sram_puf_fuzzy_extractor"),
            ("tech_zk_sensor_attestation", "tech_fmcw_vital_radar")
        ]
        for src_t, dst_t in dep_pairs:
            await engine.add_relationship("Technology", src_t, "DEPENDS_ON", "Technology", dst_t)
            logger.info(f"  ~ Wired DEPENDS_ON: {src_t} -> {dst_t}")

        # H. CHALLENGES: (Challenge) -> (Idea)
        for chal in CHALLENGES:
            await engine.add_relationship("Challenge", chal["id"], "CHALLENGES", "Idea", chal["target"])
            logger.info(f"  ~ Wired CHALLENGES: {chal['id']} -> {chal['target']}")

        # 10. Run CHECKPOINT to persist WAL
        logger.info("Executing CHECKPOINT...")
        await engine.cypher("CHECKPOINT;")

        # 11. Verification and Census
        logger.info("Verifying Ingested Nodes...")
        stats = await engine.get_stats()
        dom_check = await engine.cypher("MATCH (d:Domain {id: $id}) RETURN d.id, d.name", {"id": DOMAIN_DATA["id"]})
        tech_check = await engine.cypher("MATCH (t:Technology)-[:TECH_IN_DOMAIN]->(d:Domain {id: $id}) RETURN count(t) as c", {"id": DOMAIN_DATA["id"]})
        comp_check = await engine.cypher("MATCH (c:Company)-[:COMP_IN_DOMAIN]->(d:Domain {id: $id}) RETURN count(c) as c", {"id": DOMAIN_DATA["id"]})
        pred_check = await engine.cypher("MATCH (p:Prediction)-[:PRED_IN_DOMAIN]->(d:Domain {id: $id}) RETURN count(p) as c", {"id": DOMAIN_DATA["id"]})

        logger.info("=================================================================")
        logger.info("INGESTION SUCCESS REPORT:")
        logger.info(f"Domain verified: {dom_check[0] if dom_check else 'MISSING'}")
        logger.info(f"Technologies in domain: {tech_check[0]['c'] if tech_check else 0}")
        logger.info(f"Companies in domain: {comp_check[0]['c'] if comp_check else 0}")
        logger.info(f"Predictions in domain: {pred_check[0]['c'] if pred_check else 0}")
        logger.info("Global Node Stats:")
        for k, v in sorted(stats.items()):
            logger.info(f"  {k}: {v}")
        logger.info("=================================================================")

    finally:
        engine.close()
        logger.info("Engine connection closed cleanly.")


if __name__ == "__main__":
    asyncio.run(main())
