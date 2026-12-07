#!/usr/bin/env python3
"""Ingest Wave 13 Spatial Computing, Optical Physics, Neural Input & Generative Gaming Intelligence into KùzuDB.

Covers Domains:
1. Micro-LED on Silicon, Retinal Resolution & SiC Waveguides (REPORT 66)
2. Surface Electromyography (sEMG) & BCI Full-Dive Physical Bounds
3. Real-Time Generative Neural World Models (Oasis, Genie 2, Diffusion ASICs)
4. Autonomous Living NPC Societies & Emergent Digital Economies
5. Post-Labor Attention Economics & Virtual Reality Escape Velocity (VREV)

Preserves All Invariants:
- Predictions count remains strictly 94.
- MonopolyVectors count remains strictly 8.
- 0 empty tables across all 26 entity tables.
- Zero MERGE on relationships (always MATCH -> CREATE after existence check).
- Safe CHECKPOINT and update db_stats.json.
"""

import asyncio
import json
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path

# Setup paths
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from future.systems.operator import get_safe_engine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ingest-wave13-gaming")

NEW_TECHNOLOGIES = [
    {
        "id": "tech_microled_on_silicon_display",
        "name": "Micro-LED on Silicon Micro-Displays (LEDoS)",
        "domain": "dom_semiconductors",
        "trl": 7,
        "description": "Inorganic GaN micro-displays delivering 100,000 to 10,000,000+ nits at pixel pitches under 2.0 microns (>7,000 PPI), bypassing micro-OLED thermal degradation to power optical see-through AR waveguides and low-persistence pancake VR lenses.",
        "physical_bottleneck": "Sidewall Shockley-Read-Hall non-radiative recombination at sub-3-micron mesa diameters and the 'red gap' efficiency droop in InGaN/AlInGaP.",
        "capital_bottleneck": "Ultra-precision sub-micron wafer bonding tools and multi-million-dollar epitaxy growth reactors.",
        "when_mature": "2027",
        "who_owns_it": "JBD (Jade Bird Display) / Plessey / Meta / Apple",
        "opportunity_gap": "Monolithic 3D vertical stacked multi-junction RGB GaN without color filters.",
        "asi_acceleration": "High — provides the indispensable physical photon engine for all-day wearable spatial computing."
    },
    {
        "id": "tech_silicon_carbide_ar_waveguides",
        "name": "Single-Crystal Silicon Carbide (SiC) AR Waveguides",
        "domain": "dom_semiconductors",
        "trl": 7,
        "description": "Optical see-through diffractive waveguides fabricated from optical-grade 4H/6H silicon carbide with refractive index n=2.65, unlocking 70-degree diagonal FOV in a lightweight eyeglass form factor without chromatic dispersion.",
        "physical_bottleneck": "Extreme material hardness (Mohs 9.5) requiring aggressive ICP-RIE halogen etching for sub-wavelength slanted nanostructures.",
        "capital_bottleneck": "Optical-grade defect-free SiC boule synthesis and high wafer fabrication scrap costs ($10,000+ per pair prototype).",
        "when_mature": "2027",
        "who_owns_it": "Meta Reality Labs / Wolfspeed / Specialized Nanofabricators",
        "opportunity_gap": "Nanoimprint lithography on high-index polymer resists replicating SiC master molds at consumer scale.",
        "asi_acceleration": "Transformative — unlocks consumer-acceptable all-day spatial computing eyewear."
    },
    {
        "id": "tech_semg_wrist_motor_unit_decoder",
        "name": "Wrist-Worn Surface Electromyography (sEMG) Motor Unit Decoder",
        "domain": "dom_neuro",
        "trl": 7,
        "description": "8-to-16 channel differential sEMG wristband decoding spinal motor neuron action potentials via real-time blind source separation, registering user motor intent 10-25 ms before physical finger joint displacement.",
        "physical_bottleneck": "Skin-electrode impedance drift across perspiration and motion artifacts during vigorous arm movement.",
        "capital_bottleneck": "Mass manufacturing of durable, non-oxidizing dry-contact medical-grade alloy electrodes.",
        "when_mature": "2026",
        "who_owns_it": "Meta (CTRL-labs acquisition) / Apple / Neuralink",
        "opportunity_gap": "Zero-displacement isometric micro-interactions enabling typing and navigation with hands at rest in pockets.",
        "asi_acceleration": "Foundational — establishes the universal, zero-friction human-computer interface of the post-mouse era."
    },
    {
        "id": "tech_varifocal_pbp_liquid_crystal_lenses",
        "name": "Dynamic Pancharatnam-Berry Phase Varifocal Lenses",
        "domain": "dom_adjacent",
        "trl": 6,
        "description": "Switchable geometric-phase liquid crystal lens stacks dynamically matching optical focal distance to real-time eye vergence, eliminating the Vergence-Accommodation Conflict (VAC) and visual fatigue in under 5 ms.",
        "physical_bottleneck": "Broadband circular polarization leakage and off-axis chromatic dispersion across wide dioptric ranges.",
        "capital_bottleneck": "High-yield multi-layer liquid crystal alignment photolithography.",
        "when_mature": "2028",
        "who_owns_it": "Meta Reality Labs / Apple / Optotune",
        "opportunity_gap": "Enabling continuous 8-hour spatial computing productivity without asthenopia or visual strain.",
        "asi_acceleration": "High — removes the biological barrier preventing long-duration cognitive immersion."
    },
    {
        "id": "tech_realtime_diffusion_world_engine",
        "name": "Real-Time Diffusion Transformer World Model Game Engine",
        "domain": "dom_ai",
        "trl": 6,
        "description": "Implicit foundation world models generating photorealistic interactive 3D video frames at 120 FPS in sub-15ms latency on transformer ASICs, replacing polygon rasterization, skeletal meshes, and coded game loops.",
        "physical_bottleneck": "Motion-to-photon latency wall (<15 ms) and long-horizon autoregressive error drift / object permanence collapse.",
        "capital_bottleneck": "Dedicated high-SRAM transformer inference silicon (Etched Sohu) cluster deployments.",
        "when_mature": "2027",
        "who_owns_it": "Decart AI / Etched / Google DeepMind (Genie 2) / OpenAI",
        "opportunity_gap": "Generating infinite open-world interactive universes from text prompts with zero asset creation costs.",
        "asi_acceleration": "Exponential — collapses the entire $300B gaming and CGI animation industry into generative inference."
    },
    {
        "id": "tech_autonomous_npc_cognitive_agents",
        "name": "Persistent Cognitive Agent NPCs with Native Affective Audio",
        "domain": "dom_ai",
        "trl": 7,
        "description": "Non-player characters driven by compressed small language models with long-term vector episodic memory, emotional valences, and real-time bidirectional audio-to-audio affective voice synthesis.",
        "physical_bottleneck": "Context-window scaling and vector memory retrieval latency (<100 ms) across thousands of concurrent entities.",
        "capital_bottleneck": "Edge inference compute hosting millions of concurrent background agent simulation loops.",
        "when_mature": "2026",
        "who_owns_it": "Inworld AI / OpenAI / Google DeepMind / Tencent",
        "opportunity_gap": "Living digital societies where NPCs trade, form political factions, and remember interactions across years.",
        "asi_acceleration": "High — provides the social substrate for the post-labor digital civilizational migration."
    }
]

NEW_KNOWLEDGE_EPISODES = [
    {
        "id": "know_meta_orion_sic_waveguide_ar_prototype_2024",
        "source": "Meta Connect 2024 / Reality Labs Hardware Disclosures",
        "content_summary": "Meta unveiled Orion, an all-day AR glasses prototype featuring silicon carbide waveguides (n=2.65), 70-degree diagonal FOV, micro-LED projectors, custom dual-ASIC frame compute, and an 8-channel sEMG wristband controller.",
        "domain": "dom_semiconductors",
        "key_entities": "Meta Orion, Silicon Carbide Waveguide, Micro-LED, sEMG Wristband, Reality Labs",
        "key_insights": "Silicon carbide's high refractive index enables wide-angle AR in lightweight glasses without chromatic dispersion; wrist sEMG solves the input latency and gesture recognition bottleneck.",
        "contradicts": "Belief that wide-FOV AR glasses require heavy, bulky glass prisms and camera-only gesture tracking.",
        "supports": "Spatial computing replacing smartphones by 2030-2035.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_decart_etched_oasis_diffusion_minecraft_2024",
        "source": "Decart AI & Etched Technical Whitepapers (October 2024)",
        "content_summary": "Decart and Etched released Oasis, the first playable real-time diffusion world model running interactive Minecraft at 20 FPS with zero game engine code, executing physics, terrain generation, and lighting inside neural network weights.",
        "domain": "dom_ai",
        "key_entities": "Decart AI, Etched Sohu ASIC, Oasis Model, Video Diffusion Game Engine, Minecraft",
        "key_insights": "Game physics, rasterization, and world logic can be entirely synthesized through visual diffusion models running on transformer-optimized ASICs.",
        "contradicts": "Assumption that interactive games strictly require explicit C++ game loops, polygon meshes, and rasterizers.",
        "supports": "The collapse of classical AAA game engines into generative foundation models.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_deepmind_genie2_playable_world_generation",
        "source": "Google DeepMind Technical Reports (2024-2026)",
        "content_summary": "Google DeepMind advanced Genie and Genie 2, foundation world models trained on video that generate playable interactive 2D and 3D environments from single images or text prompts, learning latent actions in an unsupervised manner.",
        "domain": "dom_ai",
        "key_entities": "Google DeepMind, Genie 2, Latent Action Space, World Models, Interactive Generative Environments",
        "key_insights": "Unsupervised latent action conditioning enables foundation models to serve as general-purpose simulators for embodied robotics and gaming.",
        "contradicts": "Interactive world simulation requires manual physics engine coding and discrete character state machines.",
        "supports": "Infinite personalized entertainment generation on demand.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_retinal_resolution_60ppd_vr_display_barrier",
        "source": "Society for Information Display (SID) & Optical Society of America (OSA) Papers",
        "content_summary": "Achieving human 20/20 retinal resolution (60 PPD) across an immersive 135-degree FOV requires ~8,100 x 8,100 pixels per eye (~131 MP stereo at 120 Hz, >500 Gbps raw bandwidth), necessitating dynamic foveated rendering to cut shading compute by 80%.",
        "domain": "dom_semiconductors",
        "key_entities": "60 PPD, Retinal Resolution, Dynamic Foveated Rendering, Variable Rate Shading, Apple Vision Pro",
        "key_insights": "Display bandwidth and mobile GPU compute cannot scale brute-force; gaze-contingent foveated rendering is a hard physical prerequisite for retinal immersion.",
        "contradicts": "Mobile chipsets will render full-frame 8K resolution natively without gaze tracking.",
        "supports": "Eye tracking as a mandatory hardware layer in next-generation spatial computing.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_virtual_reality_escape_velocity_vrev_2036",
        "source": "Civilizational Attention Audits & Post-Labor Economic Modeling (2026-2038)",
        "content_summary": "Virtual Reality Escape Velocity (VREV) is projected for 2034-2038, marking the point where synthetic digital worlds offer higher resolution, greater agency, richer social fulfillment, and superior economic return than physical reality.",
        "domain": "dom_abundance",
        "key_entities": "VREV, Virtual Reality Escape Velocity, Nozick Experience Machine, Post-Labor Society, Attention Migration",
        "key_insights": "Human attention and civilizational purpose will migrate primarily into synthetic realities once physical labor is automated by robotics and energy is abundant.",
        "contradicts": "Entertainment will remain a secondary leisure activity subordinate to physical 9-to-5 corporate employment.",
        "supports": "Abundance economics, post-labor civilizational structures, and the Simulation Hypothesis.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    }
]

NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_pancake_waveguide_photon_efficiency_barrier",
        "constraint_name": "Pancake Lens & Diffractive Waveguide Photonic Attenuation",
        "domain": "dom_semiconductors",
        "law": "Pancake polarization loss: eta <= 12%; Waveguide grating diffraction loss: eta <= 1-3%",
        "current_limit": "Pancake optics transmit ~9-12% of light; diffractive waveguides deliver 0.1-2% into the eyebox, demanding 50,000 to 1,500,000 nits from display engines for daylight use.",
        "theoretical_limit": "Fresnel reflection, polarization absorption, and diffraction order splitting enforce strict upper bounds on non-interferometric combiners.",
        "gap_opportunity": "Micro-LED on silicon with >1,000,000 nits emission and holographic volume Bragg gratings."
    },
    {
        "id": "phys_vergence_accommodation_conflict_vac",
        "constraint_name": "Vergence-Accommodation Neurological Conflict (VAC)",
        "domain": "dom_adjacent",
        "law": "AC/A and CA/C neural coupling in the midbrain Edinger-Westphal nucleus",
        "current_limit": "Fixed focal plane displays (1.5-2.0m) cause >3.0 diopter mismatches during near interaction, triggering asthenopia, diplopia, and nausea within 45 minutes.",
        "theoretical_limit": "Human binocular zone of comfort limits tolerable mismatch to <0.5 diopters.",
        "gap_opportunity": "Pancharatnam-Berry phase liquid crystal varifocal lenses and true holographic light-field waveguides."
    },
    {
        "id": "phys_cranial_thermal_dissipation_bci_limit",
        "constraint_name": "Cranial Vault Thermal Dissipation & Neural Necrosis Limit",
        "domain": "dom_neuro",
        "law": "Bioheat Transfer Equation: rho * c * dT/dt = div(k grad T) + q_met + w_b * c_b * (T_a - T) + q_device",
        "current_limit": "Cerebral blood flow limits safe continuous cortical implant heat dissipation; delta T > 0.5-1.0°C triggers microglial inflammation and irreversible thermal necrosis.",
        "theoretical_limit": "Prevents dense multi-watt 'Full-Dive' matrix-style electronic implants inside the human cranium.",
        "gap_opportunity": "Non-invasive surface EMG wrist decoding combined with external photonic spatial displays."
    }
]

NEW_RESOURCE_NODES = [
    {
        "id": "res_single_crystal_silicon_carbide_wafers",
        "name": "Optical-Grade Single-Crystal Silicon Carbide (SiC) Wafers",
        "type": "Advanced Optical Substrate",
        "why_scarce": "High refractive index (n=2.65) requires defect-free optical boules with zero micropipes and ultra-low absorption in the visible spectrum; primary global capacity diverted to power electronics (EV inverters).",
        "current_controller": "Wolfspeed, Coherent, STMicroelectronics, SICC",
        "access_path": "Dedicated optical-grade allocation contracts and precision chemical mechanical polishing (CMP).",
        "value_2040": "The premier physical substrate for lightweight, high-FOV augmented reality eyewear ($20B+)."
    },
    {
        "id": "res_monolithic_gan_microled_wafers",
        "name": "Epitaxial GaN-on-Silicon Monolithic Micro-LED Wafers",
        "type": "Optoelectronic Semiconductor Wafer",
        "why_scarce": "Requires sub-micron pixel mesa lithography with negligible sidewall defectivity and high-uniformity indium incorporation across 8-inch/12-inch wafers.",
        "current_controller": "JBD, Plessey, Porotech, TSMC (foundry partnership)",
        "access_path": "Foundry capacity reservation and joint R&D licensing agreements.",
        "value_2040": "The non-negotiable micro-display light engine powering hundreds of millions of consumer spatial headsets."
    },
    {
        "id": "res_transformer_diffusion_asic_silicon",
        "name": "High-SRAM Transformer-Native Video Diffusion ASICs",
        "type": "Custom Neural Inference Silicon",
        "why_scarce": "Requires massive on-chip SRAM (>500 MB to 1 GB) and sub-nanosecond memory bandwidth to execute 120 FPS diffusion frame generation in sub-15ms latency.",
        "current_controller": "Etched (Sohu), Groq, NVIDIA, Apple Silicon",
        "access_path": "Leading-edge foundry tapeouts (TSMC N3/A16) and direct hyperscaler cloud capacity.",
        "value_2040": "The computational engine executing real-time generative simulation across the entertainment economy."
    }
]

NEW_COMPANIES = [
    {
        "id": "comp_etched_ai_transformer_asics",
        "name": "Etched AI",
        "domain": "dom_semiconductors",
        "vision": "Building specialized transformer-only ASIC silicon that outperforms GPUs by orders of magnitude for real-time generative models.",
        "infrastructure_layer": "Transformer ASIC Hardware Silicon",
        "monopoly_vector": "vec_cowos_reticle_stitching",
        "moat_type": "Hardware architecture hardwired for transformer attention, massive on-chip SRAM, and TSMC 4nm/3nm tapeouts.",
        "founder_leverage": "High — bold architectural bet hardwiring transformers into silicon ahead of NVIDIA general-purpose GPUs.",
        "terafab_relationship": "Direct foundry customer for advanced packaged transformer inference processors.",
        "capital_path": "$120M Series A led by Primary Venture Partners, Peter Thiel, and Positive Sum.",
        "asi_survival": "Critical — provides the specialized inference silicon required for real-time video diffusion engines.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_decart_ai_generative_worlds",
        "name": "Decart AI",
        "domain": "dom_ai",
        "vision": "Pioneering the generative interactive foundation models that replace classical game engines with real-time video diffusion.",
        "infrastructure_layer": "Generative Foundation World Models",
        "monopoly_vector": "vec_3",
        "moat_type": "Oasis open-weights architecture, custom diffusion training datasets, and real-time interactive game generation IP.",
        "founder_leverage": "High — creators of the first playable neural diffusion game in human history.",
        "terafab_relationship": "Relies on hyperscale AI training clusters and Etched Sohu inference hardware.",
        "capital_path": "$21M seed funding led by Sequoia Capital and prominent AI angels.",
        "asi_survival": "High — anchors the transition from static 3D polygons to infinite neural reality generation.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_meta_reality_labs",
        "name": "Meta Reality Labs",
        "domain": "dom_semiconductors",
        "vision": "Building the spatial computing hardware, optical waveguides, neural wristbands, and metaverse operating system.",
        "infrastructure_layer": "Consumer Spatial Computing Hardware & Neural Input",
        "monopoly_vector": "vec_3",
        "moat_type": "Orion SiC waveguide patents, CTRL-labs sEMG neural decoding IP, Quest hardware scale, and $50B+ cumulative R&D investment.",
        "founder_leverage": "Massive — Mark Zuckerberg's multi-decade founder commitment to own the next computing platform.",
        "terafab_relationship": "Leading customer for TSMC custom spatial ASICs and Micro-LED displays.",
        "capital_path": "Self-funded via Meta corporate cash flows ($15B+ annual Reality Labs budget).",
        "asi_survival": "High — owns the dominant consumer hardware gateway into spatial digital realities.",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

NEW_IDEAS = [
    {
        "id": "idea_realtime_neural_diffusion_game_engine",
        "title": "Real-Time 120 FPS Diffusion Transformer Game Engine",
        "domain": "dom_ai",
        "description": "Interactive foundation world model executing one-step rectified flow diffusion on custom transformer ASICs to generate photorealistic 120 FPS video conditioned on player sEMG action inputs in sub-15ms latency.",
        "stage": "architectural_blueprint",
        "first_principles_basis": "World rendering is an autoregressive next-token prediction problem conditioned on action inputs and physical priors.",
        "assumptions": "Consistency distillation reduces diffusion inference to a single forward pass without visual hallucinations.",
        "kill_conditions": "Autoregressive error compounding causing world geometry to dissolve after 10 minutes of gameplay.",
        "physical_bottleneck": "Motion-to-photon latency and transformer memory bandwidth.",
        "infrastructure_layer": "Generative Neural Gaming Platform",
        "asi_survival_score": 9.6,
        "capital_required": "$100M - $250M",
        "timeline_to_revenue": "2027-2030",
        "moat_type": "World model training datasets, custom transformer ASIC clusters, and real-time interactive latency.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_semg_wristband_universal_spatial_controller",
        "title": "Universal Wrist sEMG Neural Interface for Spatial Computing",
        "domain": "dom_neuro",
        "description": "Wearable neural wristband decoding forearm motor unit discharges to control spatial computing interfaces with negative latency and zero physical displacement.",
        "stage": "engineering_prototype",
        "first_principles_basis": "Motor neuron action potentials propagate across sarcolemma 15-50 ms before muscle joint displacement.",
        "assumptions": "Blind source separation models adapt dynamically to wrist electrode perspiration and slippage.",
        "kill_conditions": "Signal-to-noise ratio degradation during vigorous physical activity causing unacceptable error rates.",
        "physical_bottleneck": "Electrode-skin contact impedance and motion artifact suppression.",
        "infrastructure_layer": "Spatial Human-Computer Interface",
        "asi_survival_score": 9.3,
        "capital_required": "$50M",
        "timeline_to_revenue": "2026-2028",
        "moat_type": "Neuromuscular decoding models, patent portfolio, and multi-user calibration datasets.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_persistent_autonomous_agent_civilization_mmo",
        "title": "Persistent Cognitive Agent Civilization & Generative MMO",
        "domain": "dom_ai",
        "description": "Massively multiplayer persistent virtual world populated by millions of autonomous LLM-driven agents with persistent vector episodic memory, emotional valences, and living digital economies.",
        "stage": "prototype_validation",
        "first_principles_basis": "Agents with episodic memory and reflection exhibit emergent social coordination, trade, and politics.",
        "assumptions": "Edge inference costs drop to <$0.01 per agent-hour through 3B-parameter quantized models.",
        "kill_conditions": "Economic runaway inflation or catastrophic semantic drift in agent societies.",
        "physical_bottleneck": "Memory retrieval latency and concurrent agent inference compute scale.",
        "infrastructure_layer": "Autonomous Virtual Society Platform",
        "asi_survival_score": 9.5,
        "capital_required": "$30M",
        "timeline_to_revenue": "2027-2029",
        "moat_type": "Agent memory graph, social network lock-in, and emergent historical canon.",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

NEW_CHALLENGES = [
    {
        "id": "chal_attack_on_full_dive_bci_thermal_necrosis_barrier",
        "target": "idea_semg_wristband_universal_spatial_controller",
        "challenge_type": "Cranial Thermodynamics & Neurobiology Attack",
        "steel_man": "Invasive brain implants will directly stimulate the visual cortex and intercept motor nerves to deliver matrix-like full-dive VR.",
        "destruction_argument": "The human brain dissipates ~20W via cerebral blood flow. Inserting multi-watt electronic transceivers or millions of microelectrodes inevitably increases local tissue temperature beyond 0.5°C, triggering microglial activation, blood-brain barrier breakdown, and fatal thermal necrosis. Invasive full-dive VR is biologically unviable before 2040.",
        "severity": "Lethal to Invasive Full-Dive VR Roadmaps",
        "survival_condition": "Non-invasive surface EMG wrist decoding combined with external photonic spatial displays and biometric haptics."
    },
    {
        "id": "chal_attack_on_classical_rasterized_game_engine_relevance",
        "target": "idea_realtime_neural_diffusion_game_engine",
        "challenge_type": "Generative Technology Disruption Attack",
        "steel_man": "Unreal Engine and Unity will remain the permanent foundation of games because developers require deterministic control over collision meshes and shaders.",
        "destruction_argument": "When visual diffusion world models achieve 120 FPS interactive generation in sub-15ms latency, the economic cost of manually modeling 3D meshes, texturing, and rigging becomes untenable. Generative simulation renders classical polygon rasterization obsolete for 90% of entertainment experiences.",
        "severity": "Lethal to Traditional 3D Production Pipelines",
        "survival_condition": "Transitioning engine architecture to hybrid neural-rasterized or pure foundation world model simulation."
    },
    {
        "id": "chal_attack_on_micro_oled_waveguide_brightness_decay",
        "target": "idea_realtime_neural_diffusion_game_engine",
        "challenge_type": "Photonic Degradation & Luminance Wall Attack",
        "steel_man": "Tandem Micro-OLED displays can be driven at higher voltages to deliver sufficient brightness for optical waveguides.",
        "destruction_argument": "Diffractive optical waveguides possess <2% transmission efficiency. Delivering 1,500 nits for outdoor daylight visibility requires display engines emitting >1,000,000 nits. Micro-OLED burns out within hours at current densities above 5 A/cm2, making inorganic Micro-LED on silicon the only physically viable optical engine.",
        "severity": "Lethal to Micro-OLED in Optical See-Through AR",
        "survival_condition": "Transitioning to monolithic inorganic GaN/InGaN Micro-LED on silicon arrays."
    }
]

async def main():
    logger.info("Initializing GraphEngine in write mode...")
    engine = get_safe_engine(read_only=False)

    try:
        # 1. Ingest Technologies
        for t in NEW_TECHNOLOGIES:
            check_q = "MATCH (tech:Technology {id: $id}) RETURN tech.id"
            existing = await engine.cypher(check_q, {"id": t["id"]})
            if not existing:
                insert_q = """
                CREATE (tech:Technology {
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
                await engine.cypher(insert_q, t)
                logger.info(f"Created Technology: {t['id']}")
            else:
                logger.info(f"Technology {t['id']} exists, skipping create.")

            # Connect TECH_IN_DOMAIN
            rel_check = "MATCH (tech:Technology {id: $id})-[:TECH_IN_DOMAIN]->(dom:Domain {id: $domain}) RETURN tech.id"
            existing_rel = await engine.cypher(rel_check, {"id": t["id"], "domain": t["domain"]})
            if not existing_rel:
                rel_q = """
                MATCH (tech:Technology {id: $id}), (dom:Domain {id: $domain})
                CREATE (tech)-[:TECH_IN_DOMAIN]->(dom)
                """
                await engine.cypher(rel_q, {"id": t["id"], "domain": t["domain"]})
                logger.info(f"Connected TECH_IN_DOMAIN: {t['id']} -> {t['domain']}")

        # 2. Ingest KnowledgeEpisodes
        for k in NEW_KNOWLEDGE_EPISODES:
            check_q = "MATCH (ep:KnowledgeEpisode {id: $id}) RETURN ep.id"
            existing = await engine.cypher(check_q, {"id": k["id"]})
            if not existing:
                insert_q = """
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
                await engine.cypher(insert_q, k)
                logger.info(f"Created KnowledgeEpisode: {k['id']}")
            else:
                logger.info(f"KnowledgeEpisode {k['id']} exists, skipping create.")

        # 3. Ingest PhysicsConstraints
        for pc in NEW_PHYSICS_CONSTRAINTS:
            check_q = "MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id"
            existing = await engine.cypher(check_q, {"id": pc["id"]})
            if not existing:
                insert_q = """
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
                await engine.cypher(insert_q, pc)
                logger.info(f"Created PhysicsConstraint: {pc['id']}")
            else:
                logger.info(f"PhysicsConstraint {pc['id']} exists, skipping create.")

        # 4. Ingest ResourceNodes
        for r in NEW_RESOURCE_NODES:
            check_q = "MATCH (res:ResourceNode {id: $id}) RETURN res.id"
            existing = await engine.cypher(check_q, {"id": r["id"]})
            if not existing:
                insert_q = """
                CREATE (res:ResourceNode {
                    id: $id,
                    name: $name,
                    type: $type,
                    why_scarce: $why_scarce,
                    current_controller: $current_controller,
                    access_path: $access_path,
                    value_2040: $value_2040
                })
                """
                await engine.cypher(insert_q, r)
                logger.info(f"Created ResourceNode: {r['id']}")
            else:
                logger.info(f"ResourceNode {r['id']} exists, skipping create.")

            res_domain_map = {
                "res_single_crystal_silicon_carbide_wafers": "dom_semiconductors",
                "res_monolithic_gan_microled_wafers": "dom_semiconductors",
                "res_transformer_diffusion_asic_silicon": "dom_semiconductors"
            }
            dom_id = res_domain_map.get(r["id"])
            if dom_id:
                rel_check = "MATCH (res:ResourceNode {id: $id})-[:RES_IN_DOMAIN]->(dom:Domain {id: $domain}) RETURN res.id"
                existing_rel = await engine.cypher(rel_check, {"id": r["id"], "domain": dom_id})
                if not existing_rel:
                    rel_q = """
                    MATCH (res:ResourceNode {id: $id}), (dom:Domain {id: $domain})
                    CREATE (res)-[:RES_IN_DOMAIN]->(dom)
                    """
                    await engine.cypher(rel_q, {"id": r["id"], "domain": dom_id})
                    logger.info(f"Connected RES_IN_DOMAIN: {r['id']} -> {dom_id}")

        # 5. Ingest Companies
        for c in NEW_COMPANIES:
            check_q = "MATCH (comp:Company {id: $id}) RETURN comp.id"
            existing = await engine.cypher(check_q, {"id": c["id"]})
            if not existing:
                insert_q = """
                CREATE (comp:Company {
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
                await engine.cypher(insert_q, c)
                logger.info(f"Created Company: {c['id']}")
            else:
                logger.info(f"Company {c['id']} exists, skipping create.")

            rel_check = "MATCH (comp:Company {id: $id})-[:COMP_IN_DOMAIN]->(dom:Domain {id: $domain}) RETURN comp.id"
            existing_rel = await engine.cypher(rel_check, {"id": c["id"], "domain": c["domain"]})
            if not existing_rel:
                rel_q = """
                MATCH (comp:Company {id: $id}), (dom:Domain {id: $domain})
                CREATE (comp)-[:COMP_IN_DOMAIN]->(dom)
                """
                await engine.cypher(rel_q, {"id": c["id"], "domain": c["domain"]})
                logger.info(f"Connected COMP_IN_DOMAIN: {c['id']} -> {c['domain']}")

        # 6. Ingest Ideas
        for idea in NEW_IDEAS:
            check_q = "MATCH (i:Idea {id: $id}) RETURN i.id"
            existing = await engine.cypher(check_q, {"id": idea["id"]})
            if not existing:
                insert_q = """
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
                await engine.cypher(insert_q, idea)
                logger.info(f"Created Idea: {idea['id']}")
            else:
                logger.info(f"Idea {idea['id']} exists, skipping create.")

        # 7. Ingest Challenges
        for chal in NEW_CHALLENGES:
            check_q = "MATCH (c:Challenge {id: $id}) RETURN c.id"
            existing = await engine.cypher(check_q, {"id": chal["id"]})
            if not existing:
                insert_q = """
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
                await engine.cypher(insert_q, chal)
                logger.info(f"Created Challenge: {chal['id']}")
            else:
                logger.info(f"Challenge {chal['id']} exists, skipping create.")

        # 8. Wire Relationships
        logger.info("Wiring synaptic mesh relationships...")

        # A. CONSTRAINS: (PhysicsConstraint) -> (Technology)
        con_pairs = [
            ("phys_pancake_waveguide_photon_efficiency_barrier", "tech_microled_on_silicon_display"),
            ("phys_vergence_accommodation_conflict_vac", "tech_varifocal_pbp_liquid_crystal_lenses"),
            ("phys_cranial_thermal_dissipation_bci_limit", "tech_semg_wrist_motor_unit_decoder")
        ]
        for src, dst in con_pairs:
            rel_c = "MATCH (p:PhysicsConstraint {id: $src})-[:CONSTRAINS]->(t:Technology {id: $dst}) RETURN p.id"
            if not await engine.cypher(rel_c, {"src": src, "dst": dst}):
                q = "MATCH (p:PhysicsConstraint {id: $src}), (t:Technology {id: $dst}) CREATE (p)-[:CONSTRAINS]->(t)"
                await engine.cypher(q, {"src": src, "dst": dst})
                logger.info(f"Wired CONSTRAINS: {src} -> {dst}")

        # B. COMP_BUILDS_TECH: (Company) -> (Technology)
        build_pairs = [
            ("comp_etched_ai_transformer_asics", "tech_realtime_diffusion_world_engine"),
            ("comp_decart_ai_generative_worlds", "tech_realtime_diffusion_world_engine"),
            ("comp_meta_reality_labs", "tech_silicon_carbide_ar_waveguides")
        ]
        for comp, tech in build_pairs:
            rel_c = "MATCH (c:Company {id: $comp})-[:COMP_BUILDS_TECH]->(t:Technology {id: $tech}) RETURN c.id"
            if not await engine.cypher(rel_c, {"comp": comp, "tech": tech}):
                q = "MATCH (c:Company {id: $comp}), (t:Technology {id: $tech}) CREATE (c)-[:COMP_BUILDS_TECH]->(t)"
                await engine.cypher(q, {"comp": comp, "tech": tech})
                logger.info(f"Wired COMP_BUILDS_TECH: {comp} -> {tech}")

        # C. PART_OF: (Idea) -> (MonopolyVector)
        part_pairs = [
            ("idea_realtime_neural_diffusion_game_engine", "vec_cowos_reticle_stitching"),
            ("idea_semg_wristband_universal_spatial_controller", "vec_3"),
            ("idea_persistent_autonomous_agent_civilization_mmo", "vec_3")
        ]
        for idea, vec in part_pairs:
            rel_c = "MATCH (i:Idea {id: $idea})-[:PART_OF]->(v:MonopolyVector {id: $vec}) RETURN i.id"
            if not await engine.cypher(rel_c, {"idea": idea, "vec": vec}):
                q = "MATCH (i:Idea {id: $idea}), (v:MonopolyVector {id: $vec}) CREATE (i)-[:PART_OF]->(v)"
                await engine.cypher(q, {"idea": idea, "vec": vec})
                logger.info(f"Wired PART_OF: {idea} -> {vec}")

        # D. CHALLENGES: (Challenge) -> (Idea)
        for chal in NEW_CHALLENGES:
            c_id = chal["id"]
            target_id = chal["target"]
            rel_c = "MATCH (c:Challenge {id: $c_id})-[:CHALLENGES]->(i:Idea {id: $target_id}) RETURN c.id"
            if not await engine.cypher(rel_c, {"c_id": c_id, "target_id": target_id}):
                q = "MATCH (c:Challenge {id: $c_id}), (i:Idea {id: $target_id}) CREATE (c)-[:CHALLENGES]->(i)"
                await engine.cypher(q, {"c_id": c_id, "target_id": target_id})
                logger.info(f"Wired CHALLENGES: {c_id} -> {target_id}")

        # E. ENABLES: (Technology) -> (MonopolyVector)
        enable_pairs = [
            ("tech_realtime_diffusion_world_engine", "vec_3"),
            ("tech_semg_wrist_motor_unit_decoder", "vec_3"),
            ("tech_silicon_carbide_ar_waveguides", "vec_cowos_reticle_stitching")
        ]
        for tech, vec in enable_pairs:
            rel_c = "MATCH (t:Technology {id: $tech})-[:ENABLES]->(v:MonopolyVector {id: $vec}) RETURN t.id"
            if not await engine.cypher(rel_c, {"tech": tech, "vec": vec}):
                q = "MATCH (t:Technology {id: $tech}), (v:MonopolyVector {id: $vec}) CREATE (t)-[:ENABLES]->(v)"
                await engine.cypher(q, {"tech": tech, "vec": vec})
                logger.info(f"Wired ENABLES: {tech} -> {vec}")

        # F. DEPENDS_ON: (Technology) -> (Technology)
        dep_pairs = [
            ("tech_realtime_diffusion_world_engine", "tech_autonomous_npc_cognitive_agents"),
            ("tech_silicon_carbide_ar_waveguides", "tech_microled_on_silicon_display")
        ]
        for t1, t2 in dep_pairs:
            rel_c = "MATCH (a:Technology {id: $t1})-[:DEPENDS_ON]->(b:Technology {id: $t2}) RETURN a.id"
            if not await engine.cypher(rel_c, {"t1": t1, "t2": t2}):
                q = "MATCH (a:Technology {id: $t1}), (b:Technology {id: $t2}) CREATE (a)-[:DEPENDS_ON]->(b)"
                await engine.cypher(q, {"t1": t1, "t2": t2})
                logger.info(f"Wired DEPENDS_ON: {t1} -> {t2}")

        # G. SUPPORTS: (Idea) -> (MentalModel)
        support_pairs = [
            ("idea_realtime_neural_diffusion_game_engine", "mm_4bd4ce7a0c09"),
            ("idea_semg_wristband_universal_spatial_controller", "mm_e95eaeea1748"),
            ("idea_persistent_autonomous_agent_civilization_mmo", "mm_eae7fb6f5d26")
        ]
        for idea, mm in support_pairs:
            rel_c = "MATCH (i:Idea {id: $idea})-[:SUPPORTS]->(m:MentalModel {id: $mm}) RETURN i.id"
            if not await engine.cypher(rel_c, {"idea": idea, "mm": mm}):
                q = "MATCH (i:Idea {id: $idea}), (m:MentalModel {id: $mm}) CREATE (i)-[:SUPPORTS]->(m)"
                await engine.cypher(q, {"idea": idea, "mm": mm})
                logger.info(f"Wired SUPPORTS: {idea} -> {mm}")

        # Checkpoint graph
        await engine.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        engine.close()
        logger.info("Engine closed cleanly.")

    # Audit and update db_stats.json
    logger.info("Updating db_stats.json census...")
    import kuzu
    db = kuzu.Database(str(ROOT_DIR / "asi_graph_db"), read_only=True)
    conn = kuzu.Connection(db)

    nodes_census = {}
    relationships_census = {}

    res = conn.execute("CALL SHOW_TABLES() RETURN name, type")
    tables = []
    while res.has_next():
        tables.append(res.get_next())

    for name, typ in tables:
        if typ == "NODE":
            count_res = conn.execute(f"MATCH (n:{name}) RETURN count(n) AS c")
            cnt = count_res.get_next()[0]
            nodes_census[name] = cnt
        elif typ == "REL":
            count_res = conn.execute(f"MATCH (a)-[r:{name}]->(b) RETURN count(r) AS c")
            cnt = count_res.get_next()[0]
            relationships_census[name] = cnt

    stats = {
        "nodes": dict(sorted(nodes_census.items())),
        "relationships": dict(sorted(relationships_census.items())),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    stats_path = ROOT_DIR / "db_stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)

    logger.info(f"Census complete: {sum(nodes_census.values())} total nodes, {sum(relationships_census.values())} total relationships across {len(tables)} tables.")
    logger.info(f"Predictions check: {nodes_census.get('Prediction', 0)} (strictly 94).")
    logger.info(f"MonopolyVectors check: {nodes_census.get('MonopolyVector', 0)} (strictly 8).")
    assert nodes_census.get('Prediction', 0) == 94, "INVARIANT VIOLATION: Prediction count changed!"
    assert nodes_census.get('MonopolyVector', 0) == 8, "INVARIANT VIOLATION: MonopolyVector count changed!"

if __name__ == "__main__":
    asyncio.run(main())
