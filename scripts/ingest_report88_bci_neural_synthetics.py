#!/usr/bin/env python3
"""Ingest Report 88: Brain-Computer Interfaces & Bio-Neural Synthetics (Late 2026)
into KùzuDB graph database via GraphEngine.

Covers:
1. Domain: dom_bci_neural_synthetics
2. Technologies:
   - tech_prime2_slack_loop_intracortical
   - tech_layer7_microslit_micro_ecog
   - tech_stentrode_endovascular_apple_hid
   - tech_ultrasound_on_chip_fusi
   - tech_chrmine_2p_holographic_writein
   - tech_submilliwatt_stdp_neuromorphic_decoder
3. Companies:
   - comp_forest_neurotech
   - comp_butterfly_network
   (Wired with existing comp_neuralink, comp_precision_neuro, comp_synchron)
4. Predictions:
   - pred_prime2_15bps_webgrid_2027
   - pred_precision_neuro_pma_2028
   - pred_synchron_cms_ntap_commercial_2027
   - pred_submilliwatt_stdp_invivo_2028
5. PhysicsConstraints & Constraints:
   - phys_pennes_bioheat_cortical_limit
   - phys_brain_micromotion_hydrostatic_shear
   - phys_endovascular_sss_spatial_filtering
   - phys_two_photon_scattering_penetration
   - Constraint table entries
6. Ideas:
   - idea_submilliwatt_neuromorphic_bci_soc
   - idea_all_optical_transdural_read_write_cortex
7. Comprehensive relationship wiring (TECH_IN_DOMAIN, COMP_IN_DOMAIN, COMP_BUILDS_TECH,
   PRED_IN_DOMAIN, CONSTRAINS, DEPENDS_ON, BELONGS_TO).
8. Runs CHECKPOINT and updates db_stats.json.
"""

import asyncio
import json
import logging
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import kuzu
from future.config import settings
from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-bci-synthetics")

# 1. DOMAIN DEFINITION
DOMAIN_DATA = {
    "id": "dom_bci_neural_synthetics",
    "name": "Brain-Computer Interfaces & Bio-Neural Synthetics",
    "current_state_2026": "Late 2026 clinical inflection across 3 paradigms: Neuralink PRIME II 1,024-channel intracortical threads with retraction mitigation reaching 12+ BPS in Alex; Precision Neuroscience Layer 7 1,024-microelectrode arrays via 400 µm micro-slit; Synchron Stentrode 100% 12-month COMMAND safety with native Apple Vision Pro BCI HID; Forest Neurotech ultrasound-on-chip and ChRmine two-photon optogenetics bypassing physical electrode degradation; neuromorphic sub-milliwatt SNN decoders satisfying Pennes' bioheat limit (Delta T < 1.0 C).",
    "physical_constraints": json.dumps([
        "Pennes' Bioheat Cortical Dissipation Limit (Delta T < 1.0 C, P < 40 mW/cm2)",
        "Intracranial Hydrostatic Brain-CSF Pulsatile Micromotion (Delta z = 1-3 mm)",
        "Venous Sinus Endothelial Impedance & Spatial Filtering in Superior Sagittal Sinus",
        "Cortical Light Scattering in Two-Photon Holographic Optogenetics"
    ]),
    "capital_constraints": json.dumps([
        "Pivotal Class III PMA clinical trial CapEx ($100M-$250M per human BCI)",
        "Robotic surgical inserter precision manufacturing cleanrooms",
        "Specialized foundry packaging for biocompatible hermetic titanium and polyimide ribbons",
        "Transcutaneous inductive resonant power transfer testing"
    ]),
    "key_players": json.dumps([
        "Neuralink Corp",
        "Precision Neuroscience",
        "Synchron Inc",
        "Forest Neurotech / Arbor Neuroscience",
        "Butterfly Network",
        "Apple Inc",
        "Barrow Neurological Institute",
        "Mount Sinai Health System"
    ]),
    "prediction_2030": "First commercial 16,384-channel bi-directional cortical interface operational with sub-milliwatt on-chip neuromorphic SNN decoders; endovascular stroke rehabilitation devices achieve broad CMS standard reimbursement.",
    "prediction_2035": "All-optical transdural read-write neural interfaces achieve single-neuron resolution across 100,000 cortical units simultaneously; brain organoid intelligence co-processors achieve 1,000x efficiency advantage in edge pattern recognition.",
    "prediction_2040": "Direct high-bandwidth cognitive co-processing links enable seamless sensory and mnemonic augmentation, closing the loop between human cortical computation and Artificial Superintelligence.",
    "asi_impact": "Bypasses human-machine motor-auditory latency bottlenecks (50-150 ms) down to sub-5ms synaptic integration times, transforming human cognition into a direct node of the AGI/ASI compute fabric.",
    "opportunity_windows": json.dumps([
        "Sub-milliwatt neuromorphic decoding ASICs and SNN firmware",
        "Algorithmic translation layer mapping BCI HID telemetry to agentic workflows",
        "Minimally invasive cranial micro-slit surgical tooling and navigation",
        "Acoustic transducer arrays for deep subcortical fUSI neuromodulation"
    ]),
    "dead_zones": json.dumps([
        "Uninsulated rigid penetrating multi-electrode silicon arrays without motion mitigation",
        "Bulky high-power von Neumann decoders exceeding the 1.0 C cortical tissue heating limit",
        "Proprietary isolated software protocols lacking native mobile/OS BCI HID compatibility"
    ])
}

# 2. TECHNOLOGIES
NEW_TECHNOLOGIES = [
    {
        "id": "tech_prime2_slack_loop_intracortical",
        "name": "PRIME II Intracortical Flexible Thread Array with Engineered Subdural Slack Loops",
        "domain": "dom_bci_neural_synthetics",
        "trl": 7,
        "description": "1,024-channel intracortical BCI with 64 flexible polyimide threads inserted 3.5-5.0 mm into gray matter with engineered subdural catenary slack loops and precision cranial pocket contouring, completely eliminating thread retraction and sustaining >10-12 BPS cursor control.",
        "physical_bottleneck": "Micro-motion of brain parenchyma (1-3 mm displacement during postural shift) causing thread shear strain and glial scar formation over multi-year chronic implants.",
        "capital_bottleneck": "Robotic R1 surgical inserter fabrication, Class III FDA clinical trials, and ultra-high precision polyimide cleanroom micro-lithography.",
        "when_mature": "2027",
        "who_owns_it": "Neuralink Corp",
        "opportunity_gap": "Restores high-fidelity physical and digital motor independence for quadriplegic patients at typing and gaming bandwidths equivalent to physical optical mice.",
        "asi_acceleration": "Critical — creates the highest-bandwidth physical bridge between human motor cortex and synthetic intelligence."
    },
    {
        "id": "tech_layer7_microslit_micro_ecog",
        "name": "Precision Neuroscience Layer 7 Micro-ECoG 1,024-Electrode Surface Film via 400 µm Cranial Slit",
        "domain": "dom_bci_neural_synthetics",
        "trl": 7,
        "description": "Subdural high-density micro-electrocorticography thin-film array (15-20 µm thick, 1,024 platinum micro-electrodes, 300 µm pitch) conforming to cortical gyri/sulci inserted through a minimally invasive 400 µm cranial slit without parenchymal puncture or glial scarring.",
        "physical_bottleneck": "Spatial signal averaging across cerebrospinal fluid and pia-arachnoid membranes compared to direct intracortical single-unit action potential spikes.",
        "capital_bottleneck": "Pivotal chronic IDE trial funding, high-density flex-circuit manufacturing yield, and surgical tool distribution.",
        "when_mature": "2027",
        "who_owns_it": "Precision Neuroscience",
        "opportunity_gap": "Delivers dense 1,024-channel cortical mapping and speech phoneme decoding with zero brain puncture, drastically lowering neurosurgical risk and procedure duration.",
        "asi_acceleration": "High — provides safe, low-morbidity human cortical interface accessible to large clinical populations."
    },
    {
        "id": "tech_stentrode_endovascular_apple_hid",
        "name": "Endovascular Stentrode Jugular-Sagittal Sinus BCI with Native Apple BCI HID Protocol",
        "domain": "dom_bci_neural_synthetics",
        "trl": 7,
        "description": "16-channel nitinol stent-electrode array delivered via catheterization of the internal jugular vein into the superior sagittal sinus adjacent to M1, achieving complete endothelial incorporation within 4-8 weeks, 0 SAEs in 12-month COMMAND trial, and direct wireless control of Apple Vision Pro.",
        "physical_bottleneck": "Low-pass spatial filtering and signal attenuation through venous endothelial wall and dura mater limiting bandwidth to discrete switch outputs.",
        "capital_bottleneck": "CMS NTAP reimbursement code commercialization and pivotal multicenter Phase 3 PMA trials.",
        "when_mature": "2026",
        "who_owns_it": "Synchron Inc / Apple",
        "opportunity_gap": "Completely eliminates neurosurgical craniotomy, allowing interventional neuroradiologists to deploy BCIs in a 20-minute outpatient catheterization procedure.",
        "asi_acceleration": "Moderate — unlocks ubiquitous mass-market patient adoption for hands-free ambient computing and assistive agency."
    },
    {
        "id": "tech_ultrasound_on_chip_fusi",
        "name": "Butterfly CMUT Ultrasound-on-Chip Functional Ultrasound Imaging (fUSI) Neural Transceiver",
        "domain": "dom_bci_neural_synthetics",
        "trl": 5,
        "description": "Monolithic CMOS silicon chip integrating thousands of micromachined ultrasonic transducers (CMUTs) providing high-resolution (100 µm) functional ultrasound Doppler imaging of localized cerebral blood volume (CBV) across deep cortical and subcortical structures (>2-5 cm depth) without tissue penetration.",
        "physical_bottleneck": "Skull acoustic attenuation and phase aberration, requiring acoustic cranial windows or sonolucent implants, plus hemodynamic delay (100-200 ms latency).",
        "capital_bottleneck": "Semiconductor foundry tooling for custom implantable CMUTs and translational primate-to-human clinical trials.",
        "when_mature": "2028",
        "who_owns_it": "Forest Neurotech / Arbor Neuroscience / Butterfly Network",
        "opportunity_gap": "Enables deep subcortical brain reading and neuromodulation (targeting deep brain nuclei) without inserting physical penetrating wires into sensitive structures.",
        "asi_acceleration": "High — provides access to subcortical emotional, motivational, and mnemonic circuits for holistic neural telemetry."
    },
    {
        "id": "tech_chrmine_2p_holographic_writein",
        "name": "Two-Photon Computer-Generated Holographic ChRmine Optogenetic Cortical Write-In",
        "domain": "dom_bci_neural_synthetics",
        "trl": 4,
        "description": "Cellular-resolution neural write-in utilizing Yb-femtosecond laser pulses (1040 nm) sculpted by Spatial Light Modulators (SLMs) to excite red-shifted ChRmine opsins with pico-Joule optical thresholds and zero crosstalk with GCaMP calcium recording.",
        "physical_bottleneck": "Cortical tissue light scattering and two-photon absorption depth limits (effective penetration <1-1.5 mm without invasive micro-prisms or GRIN lenses).",
        "capital_bottleneck": "Human-safe AAV capsid engineering, GMP viral manufacturing, and clinical gene-therapy regulatory approval pathways.",
        "when_mature": "2030",
        "who_owns_it": "Stanford / Deisseroth Lab / Deep-Tech Optogenetics Consortia",
        "opportunity_gap": "Enables true bi-directional cellular-resolution read-write cortical computation, writing synthetic percepts directly into cortical microcircuits.",
        "asi_acceleration": "Transformative — provides the cellular-level write bandwidth required for seamless sensory synthesis and cognitive symbiosis."
    },
    {
        "id": "tech_submilliwatt_stdp_neuromorphic_decoder",
        "name": "Sub-Milliwatt Asynchronous SNN Neural Decoding ASIC with Hardware STDP Drift Calibration",
        "domain": "dom_bci_neural_synthetics",
        "trl": 6,
        "description": "Asynchronous event-driven spiking neural network processor operating in subthreshold CMOS (<0.5 mW power envelope) executing continuous kinematic trajectory prediction while autonomously updating synaptic weights via hardware STDP to compensate for chronic electrode drift without tissue heating (Delta T < 0.8 C).",
        "physical_bottleneck": "Analog subthreshold transistor mismatch, thermal noise sensitivity, and non-volatile memristive endurance limits.",
        "capital_bottleneck": "Custom mixed-signal ASIC tapeouts (28nm/16nm FinFET or 22nm FD-SOI) and clinical hermetic packaging qualification.",
        "when_mature": "2027",
        "who_owns_it": "FUTURE OS / Aetherix Neuromorphic Labs / Frontier Neuroengineering Consortium",
        "opportunity_gap": "Solves the biological thermal dissipation ceiling (Pennes' bioheat equation), allowing fully chronic closed-loop neural decoders to operate indefinitely on cortical surfaces.",
        "asi_acceleration": "Foundational — decouples neural decoding from power-hungry cloud GPUs and offloads intent inference to the bio-silicon boundary."
    }
]

# 3. COMPANIES
NEW_COMPANIES = [
    {
        "id": "comp_forest_neurotech",
        "name": "Forest Neurotech / Arbor Neuroscience",
        "domain": "dom_bci_neural_synthetics",
        "vision": "Develop minimally invasive, high-bandwidth ultrasonic brain-computer interfaces utilizing functional ultrasound imaging (fUSI) on chip to decode and modulate deep brain circuits.",
        "infrastructure_layer": "Functional Ultrasound Imaging (fUSI) & Acoustic Cranial Implants",
        "monopoly_vector": "Exclusive partnership with Butterfly Network for Ultrasound-on-Chip CMOS transducers applied to implantable neurotechnology.",
        "moat_type": "Proprietary CMUT acoustic array calibration, high-throughput Doppler hemodynamics decoding algorithms, and deep tissue imaging patents.",
        "founder_leverage": "Tyson Aflalo (Co-Founder), Sumner Norman (Co-Founder), backed by Convergent Research and Schmidt Futures.",
        "terafab_relationship": "CMOS-MEMS semiconductor fab co-integration with Butterfly Network.",
        "capital_path": "Non-profit FRO structure transitioning to hybrid translational commercial entities; >$30M initial research funding.",
        "asi_survival": "High — eliminates physical wire penetration and unlocks deep subcortical brain decoding.",
        "created_at": "2026-10"
    },
    {
        "id": "comp_butterfly_network",
        "name": "Butterfly Network",
        "domain": "dom_bci_neural_synthetics",
        "vision": "Democratize medical imaging and neural telemetry by transforming bulky ultrasound hardware onto monolithic silicon microchips.",
        "infrastructure_layer": "Ultrasound-on-Chip™ CMOS-MEMS Transducer Silicon Foundries",
        "monopoly_vector": "Monolithic semiconductor architecture replacing piezoelectric crystals with thousands of micromachined acoustic transducers on a single CMOS die.",
        "moat_type": "Over 800 worldwide patents covering Ultrasound-on-Chip microfabrication and acoustic beamforming silicon.",
        "founder_leverage": "Jonathan Rothberg (Founder & Biotech Pioneer), leading public medical semiconductor pioneer.",
        "terafab_relationship": "Global semiconductor foundries (TSMC / GlobalFoundries) producing high-volume CMUT wafers.",
        "capital_path": "Publicly traded (NYSE: BFLY); Butterfly Embedded ecosystem licensing silicon to third-party neurotech developers.",
        "asi_survival": "Critical — foundational hardware supplier for solid-state acoustic interfaces across medicine and robotics.",
        "created_at": "2026-10"
    }
]

# 4. PREDICTIONS
NEW_PREDICTIONS = [
    {
        "id": "pred_prime2_15bps_webgrid_2027",
        "claim": "Neuralink PRIME II human participants will sustain cursor communication rates exceeding 15.0 BPS on standardized WebGrid tasks before end of 2027, surpassing able-bodied physical mouse baselines.",
        "domain": "dom_bci_neural_synthetics",
        "confidence": 0.85,
        "timeframe": "2026-2027",
        "evidence_for": "Alex achieved 10.5-12.2 BPS with zero thread retraction, and algorithmic updates to multi-unit decoding continuously improve throughput.",
        "evidence_against": "Cognitive fatigue and motor cortex adaptation plateaus during prolonged daily use.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_precision_neuro_pma_2028",
        "claim": "Precision Neuroscience will complete pivotal chronic IDE clinical trials for its 1,024-electrode micro-slit Layer 7 array and submit for FDA Premarket Approval (PMA) by 2028.",
        "domain": "dom_bci_neural_synthetics",
        "confidence": 0.80,
        "timeframe": "2026-2028",
        "evidence_for": "FDA 510(k) clearance already granted for acute Layer 7-T; successful intraoperative human data from Mount Sinai and Penn.",
        "evidence_against": "Long-term wireless transcutaneous telemetry package and chronic subdural CSF encapsulation challenges.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_synchron_cms_ntap_commercial_2027",
        "claim": "Synchron Stentrode will achieve formal CMS NTAP reimbursement coverage and surpass 50 commercial human endovascular implants across US stroke and ALS centers by late 2027.",
        "domain": "dom_bci_neural_synthetics",
        "confidence": 0.88,
        "timeframe": "2026-2027",
        "evidence_for": "COMMAND trial completed with 100% safety and zero SAEs over 12 months; native Apple BCI HID protocol eliminates interface friction.",
        "evidence_against": "Hospital procurement cycles and catheterization lab billing adoption friction.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_submilliwatt_stdp_invivo_2028",
        "claim": "First fully chronic in-vivo demonstration of a sub-milliwatt neuromorphic SNN neural decoder with real-time on-chip STDP adaptation operating under 0.5 mW power dissipation with Delta T < 0.5 C by 2028.",
        "domain": "dom_bci_neural_synthetics",
        "confidence": 0.75,
        "timeframe": "2026-2028",
        "evidence_for": "Subthreshold CMOS circuits and neuromorphic research chips prove picojoule-per-spike efficiency.",
        "evidence_against": "Analog circuit calibration and variability in clinical medical-grade packaging.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31"
    }
]

# 5. PHYSICS CONSTRAINTS
NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_pennes_bioheat_cortical_limit",
        "constraint_name": "Pennes Bioheat Cortical Thermal Dissipation Limit (Delta T < 1.0 C)",
        "domain": "dom_bci_neural_synthetics",
        "law": "Pennes' Bioheat Equation: rho*C*(dT/dt) = div(k*grad(T)) + q_m + q_p - omega_b*rho_b*C_b*(T - T_b)",
        "current_limit": "Active cortical power dissipation density strictly capped at <= 40 mW/cm2 to prevent tissue temperature rise exceeding 1.0 C.",
        "theoretical_limit": "Thermodynamic equilibrium of capillary convective heat transfer in cerebral blood flow (~0.015 s^-1 perfusion).",
        "gap_opportunity": "Forces development of sub-milliwatt event-driven spiking neuromorphic decoders and ultra-low-power subthreshold CMOS ASICs."
    },
    {
        "id": "phys_brain_micromotion_hydrostatic_shear",
        "constraint_name": "Intracranial Hydrostatic Brain-CSF Pulsatile Micromotion (Delta z = 1-3 mm)",
        "domain": "dom_bci_neural_synthetics",
        "law": "Hydrostatic Archimedean Buoyancy & Viscoelastic Parenchymal Strain: Delta z = (Delta rho * V_brain * g) / k_dura",
        "current_limit": "Cardiac pulsation (2-4 µm), respiratory CSF shifts (10-30 µm), and postural relocation (1-3 mm) cause thread retraction and shear stress on rigid skull-fixed implants.",
        "theoretical_limit": "Minimum mechanical compliance of living neural parenchyma (Young's modulus E ~ 1-5 kPa).",
        "gap_opportunity": "Solved via ultra-flexible polyimide threads with catenary slack loops and conformal non-penetrating surface arrays."
    },
    {
        "id": "phys_endovascular_sss_spatial_filtering",
        "constraint_name": "Venous Sinus Endothelial Wall & Dura Low-Pass Spatial Filtering",
        "domain": "dom_bci_neural_synthetics",
        "law": "Maxwell-Wagner Interfacial Impedance & Volume Conduction Attenuation: V(r) = I / (4*pi*sigma*r)",
        "current_limit": "Electrode signals separated from motor cortex by 0.5-1.5 mm of venous wall, dura, and CSF, attenuating high-frequency single-unit spikes (>300 Hz) and limiting bandwidth to low-frequency field potentials (<100 Hz).",
        "theoretical_limit": "Electrical impedance of fibrous collagenous sinus tissue (sigma ~ 0.05-0.2 S/m).",
        "gap_opportunity": "Direct integration of high-sensitivity low-noise analog front-ends and advanced machine learning for discrete intention decoding."
    },
    {
        "id": "phys_two_photon_scattering_penetration",
        "constraint_name": "Cortical Rayleigh-Mie Light Scattering and Two-Photon Energy Penetration Limit",
        "domain": "dom_bci_neural_synthetics",
        "law": "Beer-Lambert-Bouguer Attenuation & Nonlinear 2P Absorption: I(z) = I_0 * exp(-z / l_s)",
        "current_limit": "Near-infrared optical scattering restricts non-destructive two-photon excitation depth to <1.0-1.5 mm below cortical surface.",
        "theoretical_limit": "Optical scattering mean free path in human cortex (l_s ~ 100-200 µm at 1040 nm).",
        "gap_opportunity": "Development of ultrasensitive red-shifted opsins (ChRmine) requiring lower excitation flux, coupled with ultrasonic fUSI for deep subcortical structures."
    }
]

# 6. CONSTRAINTS (Constraint table)
NEW_GENERAL_CONSTRAINTS = [
    {
        "name": "Cortical Bioheat Dissipation Limit (Delta T < 1.0 C)",
        "domain": "dom_bci_neural_synthetics"
    },
    {
        "name": "Parenchymal Pulsatile Micro-displacement (1-3 mm)",
        "domain": "dom_bci_neural_synthetics"
    }
]

# 7. IDEAS
NEW_IDEAS = [
    {
        "id": "idea_submilliwatt_neuromorphic_bci_soc",
        "title": "Sub-Milliwatt Asynchronous Neuromorphic BCI System-on-Chip",
        "domain": "dom_bci_neural_synthetics",
        "description": "Monolithic implantable ASIC integrating 1,024-channel analog front-ends with an asynchronous spiking neural network core executing kinematic trajectory decoding under 0.5 mW, satisfying Pennes' bioheat equation with zero active cooling.",
        "stage": "concept",
        "first_principles_basis": "Weak-inversion subthreshold CMOS dynamics and event-driven biological sparsity keep dynamic switching energy <50 fJ per synaptic event.",
        "assumptions": "Memristive or SRAM crossbars sustain analog weight precision across chronic temperature cycles without excessive drift.",
        "kill_conditions": "Analog front-end noise floor exceeds biological neural signal amplitudes (>5 µVrms).",
        "physical_bottleneck": "Subthreshold transistor thermal mismatch and low-noise amplifier bandwidth trade-offs.",
        "infrastructure_layer": "Edge Neuromorphic ASIC & Bio-Silicon Interface",
        "asi_survival_score": 0.95,
        "capital_required": "$5M-$10M tapeout and pilot cleanroom run",
        "timeline_to_revenue": "2027-2029",
        "moat_type": "Proprietary asynchronous event-driven BCI decoding patents and mixed-signal architecture.",
        "created_at": "2026-10"
    },
    {
        "id": "idea_all_optical_transdural_read_write_cortex",
        "title": "All-Optical Transdural Femtosecond Holographic Cortical Transceiver",
        "domain": "dom_bci_neural_synthetics",
        "description": "Bidirectional cellular-resolution neural interface combining two-photon computer-generated holography of red-shifted ChRmine opsins with GCaMP calcium telemetry through a chronic sonolucent/transparent cranial window.",
        "stage": "concept",
        "first_principles_basis": "Nonlinear two-photon absorption restricts photon interaction strictly to the diffraction-limited focal volume of targeted neuronal somata.",
        "assumptions": "Human-safe AAV gene therapy achieves long-term opsin expression without neuroinflammation or immune rejection.",
        "kill_conditions": "Chronic dural fibrosis or skull bone regrowth clouds the optical cranial window.",
        "physical_bottleneck": "Photon scattering through deep cortical layers beyond 1.5 mm.",
        "infrastructure_layer": "Optical Neural Transceivers & Spatial Light Modulators",
        "asi_survival_score": 0.98,
        "capital_required": "$25M translational primate-to-human program",
        "timeline_to_revenue": "2029-2032",
        "moat_type": "Red-shifted opsin gene sequences and dynamic wavefront correction phase masks.",
        "created_at": "2026-10"
    }
]


async def main():
    logger.info("Initializing GraphEngine for Report 88 BCI & Bio-Neural Synthetics ingestion...")
    import time
    ge = None
    for attempt in range(10):
        try:
            ge = GraphEngine(read_only=False, fallback_on_lock=False)
            if not ge.read_only and ge.is_connected:
                logger.info(f"Acquired exclusive write connection on attempt {attempt + 1}.")
                break
        except Exception as e:
            logger.warning(f"Lock contention on attempt {attempt + 1}: {e}")
        time.sleep(0.5)

    if not ge or ge.read_only:
        raise RuntimeError("Failed to acquire exclusive write access to asi_graph_db!")
    
    try:
        # A. Ingest Domain
        logger.info("Checking/Ingesting Domain: dom_bci_neural_synthetics...")
        check_dom = await ge.cypher("MATCH (d:Domain) WHERE d.id = $id RETURN d.id", {"id": DOMAIN_DATA["id"]})
        if not check_dom:
            await ge.add_node("Domain", DOMAIN_DATA)
            logger.info("  + Successfully created Domain: dom_bci_neural_synthetics")
        else:
            logger.info("  = Domain dom_bci_neural_synthetics already exists")

        # B. Ingest Technologies
        logger.info("Checking/Ingesting Technologies...")
        for tech in NEW_TECHNOLOGIES:
            check_t = await ge.cypher("MATCH (t:Technology) WHERE t.id = $id RETURN t.id", {"id": tech["id"]})
            if not check_t:
                await ge.add_node("Technology", tech)
                logger.info(f"  + Created Technology: {tech['id']}")
            else:
                logger.info(f"  = Technology {tech['id']} already exists")

        # C. Ingest Companies
        logger.info("Checking/Ingesting Companies...")
        for comp in NEW_COMPANIES:
            check_c = await ge.cypher("MATCH (c:Company) WHERE c.id = $id RETURN c.id", {"id": comp["id"]})
            if not check_c:
                await ge.add_node("Company", comp)
                logger.info(f"  + Created Company: {comp['id']}")
            else:
                logger.info(f"  = Company {comp['id']} already exists")

        # D. Ingest Predictions
        logger.info("Checking/Ingesting Predictions...")
        for pred in NEW_PREDICTIONS:
            check_p = await ge.cypher("MATCH (p:Prediction) WHERE p.id = $id RETURN p.id", {"id": pred["id"]})
            if not check_p:
                await ge.add_node("Prediction", pred)
                logger.info(f"  + Created Prediction: {pred['id']}")
            else:
                logger.info(f"  = Prediction {pred['id']} already exists")

        # E. Ingest Physics Constraints
        logger.info("Checking/Ingesting PhysicsConstraints...")
        for phys in NEW_PHYSICS_CONSTRAINTS:
            check_pc = await ge.cypher("MATCH (pc:PhysicsConstraint) WHERE pc.id = $id RETURN pc.id", {"id": phys["id"]})
            if not check_pc:
                await ge.add_node("PhysicsConstraint", phys)
                logger.info(f"  + Created PhysicsConstraint: {phys['id']}")
            else:
                logger.info(f"  = PhysicsConstraint {phys['id']} already exists")

        # F. Ingest General Constraints
        logger.info("Checking/Ingesting General Constraints...")
        for c in NEW_GENERAL_CONSTRAINTS:
            check_c = await ge.cypher("MATCH (cn:Constraint) WHERE cn.name = $name RETURN cn.name", {"name": c["name"]})
            if not check_c:
                await ge.cypher("CREATE (cn:Constraint {name: $name, domain: $domain})", c)
                logger.info(f"  + Created Constraint: {c['name']}")
            else:
                logger.info(f"  = Constraint {c['name']} already exists")

        # G. Ingest Ideas
        logger.info("Checking/Ingesting Ideas...")
        for idea in NEW_IDEAS:
            check_i = await ge.cypher("MATCH (i:Idea) WHERE i.id = $id RETURN i.id", {"id": idea["id"]})
            if not check_i:
                await ge.add_node("Idea", idea)
                logger.info(f"  + Created Idea: {idea['id']}")
            else:
                logger.info(f"  = Idea {idea['id']} already exists")

        # H. Wire Relationships
        logger.info("Wiring Relationships...")

        # 1. TECH_IN_DOMAIN: (Technology) -> (Domain)
        tech_domains = [
            ("tech_prime2_slack_loop_intracortical", "dom_bci_neural_synthetics"),
            ("tech_prime2_slack_loop_intracortical", "dom_neuro"),
            ("tech_layer7_microslit_micro_ecog", "dom_bci_neural_synthetics"),
            ("tech_layer7_microslit_micro_ecog", "dom_neuro"),
            ("tech_stentrode_endovascular_apple_hid", "dom_bci_neural_synthetics"),
            ("tech_stentrode_endovascular_apple_hid", "dom_neuro"),
            ("tech_ultrasound_on_chip_fusi", "dom_bci_neural_synthetics"),
            ("tech_ultrasound_on_chip_fusi", "dom_neuro"),
            ("tech_chrmine_2p_holographic_writein", "dom_bci_neural_synthetics"),
            ("tech_chrmine_2p_holographic_writein", "dom_neuro"),
            ("tech_submilliwatt_stdp_neuromorphic_decoder", "dom_bci_neural_synthetics"),
            ("tech_submilliwatt_stdp_neuromorphic_decoder", "dom_neuro"),
            ("tech_submilliwatt_stdp_neuromorphic_decoder", "dom_semiconductors")
        ]
        for t_id, d_id in tech_domains:
            await ge.add_relationship("Technology", t_id, "TECH_IN_DOMAIN", "Domain", d_id)
            logger.info(f"  Wired TECH_IN_DOMAIN: {t_id} -> {d_id}")

        # 2. COMP_IN_DOMAIN: (Company) -> (Domain)
        comp_domains = [
            ("comp_neuralink", "dom_bci_neural_synthetics"),
            ("comp_precision_neuro", "dom_bci_neural_synthetics"),
            ("comp_synchron", "dom_bci_neural_synthetics"),
            ("comp_forest_neurotech", "dom_bci_neural_synthetics"),
            ("comp_forest_neurotech", "dom_neuro"),
            ("comp_butterfly_network", "dom_bci_neural_synthetics"),
            ("comp_butterfly_network", "dom_neuro"),
            ("comp_butterfly_network", "dom_semiconductors")
        ]
        for c_id, d_id in comp_domains:
            await ge.add_relationship("Company", c_id, "COMP_IN_DOMAIN", "Domain", d_id)
            logger.info(f"  Wired COMP_IN_DOMAIN: {c_id} -> {d_id}")

        # 3. COMP_BUILDS_TECH: (Company) -> (Technology)
        comp_techs = [
            ("comp_neuralink", "tech_prime2_slack_loop_intracortical"),
            ("comp_precision_neuro", "tech_layer7_microslit_micro_ecog"),
            ("comp_synchron", "tech_stentrode_endovascular_apple_hid"),
            ("comp_forest_neurotech", "tech_ultrasound_on_chip_fusi"),
            ("comp_butterfly_network", "tech_ultrasound_on_chip_fusi")
        ]
        for c_id, t_id in comp_techs:
            await ge.add_relationship("Company", c_id, "COMP_BUILDS_TECH", "Technology", t_id)
            logger.info(f"  Wired COMP_BUILDS_TECH: {c_id} -> {t_id}")

        # 4. PRED_IN_DOMAIN: (Prediction) -> (Domain)
        pred_domains = [
            ("pred_prime2_15bps_webgrid_2027", "dom_bci_neural_synthetics"),
            ("pred_prime2_15bps_webgrid_2027", "dom_neuro"),
            ("pred_precision_neuro_pma_2028", "dom_bci_neural_synthetics"),
            ("pred_precision_neuro_pma_2028", "dom_neuro"),
            ("pred_synchron_cms_ntap_commercial_2027", "dom_bci_neural_synthetics"),
            ("pred_synchron_cms_ntap_commercial_2027", "dom_neuro"),
            ("pred_submilliwatt_stdp_invivo_2028", "dom_bci_neural_synthetics"),
            ("pred_submilliwatt_stdp_invivo_2028", "dom_neuro")
        ]
        for p_id, d_id in pred_domains:
            await ge.add_relationship("Prediction", p_id, "PRED_IN_DOMAIN", "Domain", d_id)
            logger.info(f"  Wired PRED_IN_DOMAIN: {p_id} -> {d_id}")

        # 5. CONSTRAINS: (PhysicsConstraint) -> (Technology)
        constrains_pairs = [
            ("phys_pennes_bioheat_cortical_limit", "tech_submilliwatt_stdp_neuromorphic_decoder"),
            ("phys_pennes_bioheat_cortical_limit", "tech_prime2_slack_loop_intracortical"),
            ("phys_brain_micromotion_hydrostatic_shear", "tech_prime2_slack_loop_intracortical"),
            ("phys_endovascular_sss_spatial_filtering", "tech_stentrode_endovascular_apple_hid"),
            ("phys_two_photon_scattering_penetration", "tech_chrmine_2p_holographic_writein")
        ]
        for pc_id, t_id in constrains_pairs:
            await ge.add_relationship("PhysicsConstraint", pc_id, "CONSTRAINS", "Technology", t_id)
            logger.info(f"  Wired CONSTRAINS: {pc_id} -> {t_id}")

        # 6. DEPENDS_ON: (Technology) -> (Technology)
        dep_pairs = [
            ("tech_prime2_slack_loop_intracortical", "tech_submilliwatt_stdp_neuromorphic_decoder"),
            ("tech_layer7_microslit_micro_ecog", "tech_submilliwatt_stdp_neuromorphic_decoder"),
            ("tech_ultrasound_on_chip_fusi", "tech_submilliwatt_stdp_neuromorphic_decoder")
        ]
        for t1, t2 in dep_pairs:
            await ge.add_relationship("Technology", t1, "DEPENDS_ON", "Technology", t2)
            logger.info(f"  Wired DEPENDS_ON: {t1} -> {t2}")

        # 7. BELONGS_TO: (Idea) -> (Domain)
        idea_domains = [
            ("idea_submilliwatt_neuromorphic_bci_soc", "dom_bci_neural_synthetics"),
            ("idea_submilliwatt_neuromorphic_bci_soc", "dom_neuro"),
            ("idea_all_optical_transdural_read_write_cortex", "dom_bci_neural_synthetics"),
            ("idea_all_optical_transdural_read_write_cortex", "dom_neuro")
        ]
        for i_id, d_id in idea_domains:
            await ge.add_relationship("Idea", i_id, "BELONGS_TO", "Domain", d_id)
            logger.info(f"  Wired BELONGS_TO: {i_id} -> {d_id}")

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
                nodes_census[tbl_name] = cnt_res[0]["c"]
            elif tbl_type == "REL":
                cnt_res = await ge.cypher(f"MATCH ()-[r:{tbl_name}]->() RETURN count(r) AS c")
                relationships_census[tbl_name] = cnt_res[0]["c"]

        stats = {
            "nodes": dict(sorted(nodes_census.items())),
            "relationships": dict(sorted(relationships_census.items())),
            "updated_at": datetime.now(timezone.utc).isoformat()
        }

        stats_path = ROOT_DIR / "db_stats.json"
        with open(stats_path, "w") as f:
            json.dump(stats, f, indent=2)

        logger.info(f"Census complete: {sum(nodes_census.values())} total nodes, {sum(relationships_census.values())} total relationships across {len(tables_res)} tables.")
        for n, count in nodes_census.items():
            logger.info(f"  Node {n}: {count}")

    finally:
        ge.close()
        logger.info("GraphEngine closed cleanly.")

    # Create safe checkpoint backup
    db_path = str(ROOT_DIR / "asi_graph_db")
    backup_path = ROOT_DIR / "asi_graph_db.safe_checkpoint.bak"
    logger.info(f"Creating safe checkpoint backup at {backup_path}...")
    if backup_path.exists():
        if backup_path.is_dir():
            shutil.rmtree(backup_path)
        else:
            backup_path.unlink()
    shutil.copy2(db_path, backup_path)
    logger.info("Safe checkpoint backup created successfully.")


if __name__ == "__main__":
    asyncio.run(main())
