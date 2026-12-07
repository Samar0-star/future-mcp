#!/usr/bin/env python3
"""Ingest Wave 12 Frontier Deep Tech Intelligence into KùzuDB.

Covers Domains:
1. Advanced Nuclear SMRs, Restarts & Utility-Scale EGS Geothermal (REPORT 59)
2. Frontier AI Architectural Shift, Test-Time Scaling & September 2026 Releases (REPORT 60)
3. Angstrom Silicon (TSMC A16 SPR), High-NA EUV & Co-Packaged Optics (REPORT 61)
4. Medical Sector Generative Biology, Epigenetic Reprogramming & Neural BCI (REPORT 62)
5. Physical Computation Bounds, Bostrom Simulation & Matrioshka Brains (REPORT 63)
6. Embodied Humanoid Dexterity & 22-DoF Actuator Engineering (REPORT 64)
7. Space Industrialization, Starship Operations & Off-World Orbital Compute (REPORT 65)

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
logger = logging.getLogger("ingest-wave12-frontier")

NEW_TECHNOLOGIES = [
    {
        "id": "tech_smr_kairos_flibe_triso_fhr",
        "name": "Fluoride Salt-Cooled High-Temperature Reactor (Kairos Power FHR)",
        "domain": "dom_smr_nuclear",
        "trl": 7,
        "description": "Low-pressure liquid Flibe molten salt cooled high-temperature reactor utilizing ceramic TRISO pebble bed fuel, delivering 500 MW of walk-away safe carbon-free baseload electricity to Google under a landmark master agreement with commercial operation starting in 2030.",
        "physical_bottleneck": "High-temperature molten fluoride salt corrosion of structural nickel superalloys and beryllium toxicity containment in Flibe coolant.",
        "capital_bottleneck": "HALEU fuel enrichment availability and high upfront licensing/capital costs ($4,000-$6,000 per kW).",
        "when_mature": "2030",
        "who_owns_it": "Kairos Power / Google",
        "opportunity_gap": "High-temperature industrial process heat combined with direct supercritical CO2 Brayton power conversion.",
        "asi_acceleration": "Critical — provides meltdown-proof dedicated baseload power for gigawatt-scale hyperscaler AI clusters."
    },
    {
        "id": "tech_smr_xenergy_xe100_htgr",
        "name": "Xe-100 High-Temperature Gas-Cooled Reactor (X-energy HTGR)",
        "domain": "dom_smr_nuclear",
        "trl": 7,
        "description": "80 MWe helium gas-cooled high-temperature pebble-bed reactor utilizing TRISO-X fuel, backed by Amazon's $500M financing to deploy 5 GW of nuclear capacity by 2039 with an initial 320 MW four-reactor project in Washington with Energy Northwest.",
        "physical_bottleneck": "Helium leak management at high pressure (7 MPa) and reactor graphite moderator dust abrasion/lifespan.",
        "capital_bottleneck": "TRISO-X commercial fuel fabrication facility commissioning and NRC Part 52/50 licensing timelines.",
        "when_mature": "2029",
        "who_owns_it": "X-energy / Amazon / Energy Northwest",
        "opportunity_gap": "Modular 4-pack reactor layout optimizing capital deployment and rapid load-following for AI data centers.",
        "asi_acceleration": "High — enables Amazon AWS to bypass regional transmission interconnection queues with behind-the-meter nuclear power."
    },
    {
        "id": "tech_constellation_tmi1_nuclear_restart",
        "name": "Three Mile Island Unit 1 Crane Clean Energy Center Restart",
        "domain": "dom_energy",
        "trl": 8,
        "description": "835 MW pressurized water reactor restart on Three Mile Island under a 20-year Microsoft PPA, backed by $1.6B Constellation capital and a $1B DOE Title 17 loan guarantee, establishing the fastest route to gigawatt carbon-free baseload.",
        "physical_bottleneck": "Main power transformer refurbishment, steam generator tube eddy-current integrity verification, and cooling tower refurbishment.",
        "capital_bottleneck": "$1.6B private restart CapEx and NRC operating license re-authorization process.",
        "when_mature": "2027",
        "who_owns_it": "Constellation Energy / Microsoft",
        "opportunity_gap": "Reactivating dormant gigawatt-scale commercial nuclear assets across North America for dedicated AI campuses.",
        "asi_acceleration": "Immediate — brings 835 MW of firm 24/7 carbon-free electricity online for Microsoft AI clusters by mid-2027."
    },
    {
        "id": "tech_egs_fervo_cape_station_geothermal",
        "name": "Fervo Energy Cape Station Enhanced Geothermal System (EGS)",
        "domain": "dom_geothermal",
        "trl": 8,
        "description": "Utility-scale 400 MW enhanced geothermal system in Beaver County Utah delivering First Power on September 24, 2026 (100 MW Phase 1) under a 396 MW PPA with Google, utilizing horizontal oilfield drilling and multi-stage stimulation in deep igneous granite (>400°F).",
        "physical_bottleneck": "Downhole polycrystalline diamond compact (PDC) drill bit degradation and mud motor survivability in 220°C abrasive crystalline granite.",
        "capital_bottleneck": "Wellfield completion CapEx ($4.8M per well) and transmission interconnection infrastructure.",
        "when_mature": "2026",
        "who_owns_it": "Fervo Energy / Google",
        "opportunity_gap": "Subsurface horizontal multi-lateral heat exchangers scaling 24/7 firm geothermal anywhere on Earth.",
        "asi_acceleration": "Transformative — unlocks 24/7 firm baseload power with zero carbon emissions and small surface footprint."
    },
    {
        "id": "tech_test_time_compute_mcts_prm",
        "name": "Test-Time Search Compute Scaling & Process Reward Models",
        "domain": "dom_ai",
        "trl": 8,
        "description": "Inference-time search scaling paradigms utilizing Process Reward Models (PRMs) and Monte Carlo Tree Search (MCTS) over latent reasoning tokens, proving that 100x test-time compute can substitute for >14x pre-training parameter scale (Snell et al. 2024).",
        "physical_bottleneck": "Inference server memory bandwidth (HBM capacity) and latency bounds for real-time interactive search.",
        "capital_bottleneck": "Inference cluster CapEx and token generation FLOPs during multi-candidate beam exploration.",
        "when_mature": "2025",
        "who_owns_it": "OpenAI / Google DeepMind / Anthropic",
        "opportunity_gap": "Automated recursive self-improvement through formal theorem verification (Lean 4) and step-level PRM scoring.",
        "asi_acceleration": "Exponential — breaks the pre-training data wall, allowing AI reasoning capability to scale via compute search."
    },
    {
        "id": "tech_tsmc_a16_super_power_rail",
        "name": "TSMC A16 Super Power Rail Backside Power Delivery (BSPDN)",
        "domain": "dom_semiconductors",
        "trl": 7,
        "description": "1.6nm class semiconductor process featuring direct source/drain backside contacts (Super Power Rail), reducing IR drop by 30-40%, shrinking standard cell tracks to 4.5T/4T, and providing 8-10% speed gain and 15-20% power reduction without High-NA EUV.",
        "physical_bottleneck": "Wafer thinning (<500 nm remaining silicon), extreme wafer warpage, and nanometer-scale backside-to-frontside lithographic overlay alignment.",
        "capital_bottleneck": "Wafer bonding and chemical-mechanical planarization (CMP) equipment costs.",
        "when_mature": "2026",
        "who_owns_it": "TSMC / Apple / NVIDIA / AMD",
        "opportunity_gap": "Complete signal/power BEOL decoupling allowing 100% frontside routing freedom for AI accelerator core logic.",
        "asi_acceleration": "Critical — powers next-generation Blackwell-Ultra, Rubin, and custom hyperscaler ASIC silicon."
    },
    {
        "id": "tech_intel_18a_ribbonfet_powervia",
        "name": "Intel 18A RibbonFET GAA Transistors & PowerVia BSPDN",
        "domain": "dom_semiconductors",
        "trl": 8,
        "description": "Sub-2nm manufacturing process combining four stacked horizontal silicon nanoribbons (RibbonFET) with PowerVia backside power delivery, entering mass production in 2025-2026 for Panther Lake and Clearwater Forest Xeon processors.",
        "physical_bottleneck": "Nanosheet release etch selectivity, inner spacer dielectric uniformity, and thermal boundary dissipation in 3D stacked channels.",
        "capital_bottleneck": "ASML EUV and High-NA EXE:5000 tool integration CapEx at Intel Hillsboro and Magdeburg fabs.",
        "when_mature": "2025",
        "who_owns_it": "Intel Foundry / Microsoft / Amazon AWS",
        "opportunity_gap": "Regaining process leadership in advanced packaging and sovereign North American logic fabrication.",
        "asi_acceleration": "High — provides dual-foundry competition against TSMC for frontier AI accelerator supply chains."
    },
    {
        "id": "tech_cpo_ayar_labs_teraphy_coupe",
        "name": "Ayar Labs TeraPHY Optical I/O & TSMC COUPE 3D Packaging",
        "domain": "dom_semiconductors",
        "trl": 7,
        "description": "Silicon photonics optical I/O chiplet delivering 8 Tbps bidirectional bandwidth at <1 pJ/bit via micro-ring resonators and external multi-wavelength continuous-wave laser sources, heterogeneous integrated via TSMC COUPE Cu-Cu hybrid bonding.",
        "physical_bottleneck": "Micro-ring resonator thermal wavelength drift (dlambda/dT ~ 0.1 nm/K) requiring active micro-heater thermal control loops.",
        "capital_bottleneck": "Automated high-precision sub-micron optical fiber pigtail attach and testing yield at volume packaging.",
        "when_mature": "2026",
        "who_owns_it": "Ayar Labs / TSMC / NVIDIA / AMD / Intel Capital",
        "opportunity_gap": "Replacing power-hungry electrical SerDes with optical chiplets to build million-accelerator unified AI fabrics.",
        "asi_acceleration": "Foundational — breaks the 224 Gbps copper impedance wall, dropping interconnect power by 5x-10x."
    },
    {
        "id": "tech_broadcom_tomahawk6_davisson_cpo",
        "name": "Broadcom Tomahawk 6-Davisson 102.4 Tbps Optical Switch",
        "domain": "dom_semiconductors",
        "trl": 7,
        "description": "Monolithic 102.4 Tbps networking switch ASIC co-packaged with sixteen 6.4 Tbps optical engines using field-replaceable external laser modules (ELMs), reducing optical transceiver power by 70% in hyperscaler AI clusters.",
        "physical_bottleneck": "Direct-drive analog front-end linearity and electro-optical cross-talk under dense 512-lane 200G PAM4 switching.",
        "capital_bottleneck": "Multi-reticle substrate packaging yield and specialized optical testing infrastructure.",
        "when_mature": "2026",
        "who_owns_it": "Broadcom / Google / Meta",
        "opportunity_gap": "Flattening 3-tier spine-leaf datacenter networks into single-tier non-blocking optical fabrics for 100k+ GPU clusters.",
        "asi_acceleration": "High — eliminates latency and bandwidth chokepoints in distributed tensor-parallel AI training."
    },
    {
        "id": "tech_hbm4_2048bit_hybrid_bonding",
        "name": "HBM4 2048-Bit Memory with Direct Cu-Cu Hybrid Bonding",
        "domain": "dom_semiconductors",
        "trl": 7,
        "description": "Next-generation High Bandwidth Memory featuring a 2048-bit wide interface, 16-high DRAM die stacks, direct copper-copper hybrid bonding (<1.5 fF parasitic capacitance), and a logic base die manufactured on TSMC N3/N5 nodes.",
        "physical_bottleneck": "Die-to-wafer direct Cu-Cu hybrid bonding defectivity (<0.01 defects/cm2) and 16-high mechanical warpage control.",
        "capital_bottleneck": "Advanced foundry base die wafer costs ($20,000+ per N3 wafer) and hybrid bonding tool fleets.",
        "when_mature": "2026",
        "who_owns_it": "SK Hynix / Samsung Electronics / TSMC / Micron",
        "opportunity_gap": "Integrating processing-in-memory (PIM) matrix math units directly into the TSMC N3/N5 base die beneath the DRAM stack.",
        "asi_acceleration": "Critical — scales on-package memory bandwidth beyond 25 TB/s per GPU, sustaining next-gen AI models."
    },
    {
        "id": "tech_epigenetic_osk_partial_reprogramming",
        "name": "In Vivo OSK Partial Epigenetic Reprogramming (Life Bio ER-100)",
        "domain": "dom_longevity",
        "trl": 6,
        "description": "AAV2-delivered Yamanaka transcription factors (OCT4, SOX2, KLF4 without oncogenic c-Myc) activating TET1/2 DNA demethylases to safely reverse epigenetic age by 50-75% in human retinal ganglion cells, with first human clinical trial dosed in June 2026.",
        "physical_bottleneck": "Tight transcriptional control to prevent cellular dedifferentiation and off-target retroviral/AAV immunogenicity.",
        "capital_bottleneck": "Expensive Phase 1/2 clinical trials ($50M-$100M) and specialized AAV capsid biomanufacturing.",
        "when_mature": "2026",
        "who_owns_it": "Life Biosciences / Harvard Medical School (Sinclair Lab)",
        "opportunity_gap": "Systemic systemic epigenetic reset via lipid nanoparticle (LNP) delivered modified mRNA or small molecules.",
        "asi_acceleration": "Revolutionary — marks humanity's first validated clinical reversal of biological age in human tissue."
    },
    {
        "id": "tech_in_vivo_base_editing_pcsk9",
        "name": "In Vivo Adenine Base Editing (Verve Therapeutics VERVE-101/102)",
        "domain": "dom_ai_biology",
        "trl": 7,
        "description": "Precision in vivo base editing using lipid nanoparticles delivering mRNA for an adenine base editor and guide RNA to convert a single A*T to G*C base pair in the PCSK9 gene in liver hepatocytes, permanently reducing LDL cholesterol by 55-70%.",
        "physical_bottleneck": "Off-target DNA deamination and transient liver transaminase elevation during lipid nanoparticle clearance.",
        "capital_bottleneck": "Pivotal global Phase 3 clinical trial execution across cardiovascular patient cohorts.",
        "when_mature": "2025",
        "who_owns_it": "Verve Therapeutics / Eli Lilly",
        "opportunity_gap": "One-time curative in vivo editing for complex polygenic chronic human diseases.",
        "asi_acceleration": "High — validates single-base curative in vivo gene therapy without double-strand DNA breaks."
    },
    {
        "id": "tech_neuralink_n1_telepathy_blindsight",
        "name": "Neuralink N1 Telepathy & Blindsight Intracortical BCI",
        "domain": "dom_neuro",
        "trl": 7,
        "description": "Fully implantable 1,024-channel intracortical brain-computer interface across 64 ultra-fine flexible polymer threads inserted via surgical robot, enabling high-bandwidth thought-to-cursor control and FDA Breakthrough Device Blindsight visual cortical stimulation.",
        "physical_bottleneck": "Chronic glial scar encapsulation, biocompatible hermetic enclosure sealing, and micromotion-induced neural shear.",
        "capital_bottleneck": "Neurosurgical robotic clinical validation and long-term multi-year human trial monitoring.",
        "when_mature": "2024",
        "who_owns_it": "Neuralink",
        "opportunity_gap": "High-bandwidth bidirectional neural telemetry connecting biological cognition with external AI foundation models.",
        "asi_acceleration": "Direct — represents the primary physical bridge for biological-to-digital cognitive synthesis."
    },
    {
        "id": "tech_optimus_gen3_22dof_tendon_hand",
        "name": "Tesla Optimus Gen 3 22-DoF Tendon-Driven Dexterous Hand",
        "domain": "dom_robotics",
        "trl": 7,
        "description": "Humanoid robotic hand featuring 22 Degrees of Freedom per hand (44 bimanual) powered by 50 total actuators located in the forearm driving finger articulation via Dyneema tendon cables, powered by onboard AI5 3nm inference silicon for 15,000-unit Gigafactory deployment.",
        "physical_bottleneck": "Tendon friction hysteresis, cable fatigue life under 100,000+ grasping cycles, and tactile sensor compliance.",
        "capital_bottleneck": "High-volume precision micro-actuator and harmonic gearbox manufacturing ramp.",
        "when_mature": "2026",
        "who_owns_it": "Tesla",
        "opportunity_gap": "Human-level tool use and sub-millimeter dexterity in automotive assembly and unconstrained physical labor.",
        "asi_acceleration": "Transformative — unlocks the physical actuation layer of the 4 Hard Currencies at Gigafactory scale."
    },
    {
        "id": "tech_figure03_helix_tactile_palm_vla",
        "name": "Figure 03 Tactile Palm Vision-Language-Action Architecture",
        "domain": "dom_robotics",
        "trl": 7,
        "description": "Third-generation humanoid robot featuring 3-gram sensitive tactile fingertip sensors, palm-integrated cameras for occlusion bypass, and the Helix VLA foundation model, with 350+ units deployed at BMW Spartanburg assembly lines.",
        "physical_bottleneck": "Multi-rate control gap: bridging 1 kHz Cartesian impedance stabilization with 10-20 Hz neural VLA inference.",
        "capital_bottleneck": "Fleet deployment capital and real-world teleoperation / imitation learning data acquisition.",
        "when_mature": "2026",
        "who_owns_it": "Figure AI / OpenAI / BMW",
        "opportunity_gap": "End-to-end visuomotor diffusion policies running continuous sub-millimeter sheet metal and wire harness handling.",
        "asi_acceleration": "High — proves commercial enterprise humanoid deployment in mission-critical manufacturing."
    },
    {
        "id": "tech_starship_orbital_depot_rtbc_refuel",
        "name": "Starship LEO Propellant Depot & RTBC Zero Boil-Off",
        "domain": "dom_space",
        "trl": 7,
        "description": "In-space orbital cryogenic propellant transfer depot transferring ~1,119 tonnes of LOX/CH4 across 8-12 Starship tanker flights, utilizing Reverse Turbo-Brayton Cycle active cryocooling to achieve 100% Zero Boil-Off (ZBO) for Artemis HLS and Mars transit.",
        "physical_bottleneck": "Microgravity fluid settling (Bond number Bo << 1) and cryogen vapor cavitation during high-rate transfer.",
        "capital_bottleneck": "Launch cadence of multiple Starship flights from Starbase and Cape Canaveral Mechazilla towers.",
        "when_mature": "2025",
        "who_owns_it": "SpaceX / NASA",
        "opportunity_gap": "Eliminating Earth's gravity well penalty, allowing deep-space exploration ships to depart fully fueled.",
        "asi_acceleration": "Foundational — unlocks the physical mass-transport bridge for cis-lunar and interplanetary industrialization."
    },
    {
        "id": "tech_spacex_starmind_orbital_compute",
        "name": "SpaceX Starmind 1M Satellite Orbital AI Constellation",
        "domain": "dom_space",
        "trl": 6,
        "description": "FCC-filed mega-constellation (SAT-LOA-20260108-00016) of up to 1,000,000 satellites in 500-2,000 km dawn-dusk SSO orbits, deploying 120-150 kW compute payloads per satellite, rejecting waste heat into 2.7K CMB vacuum via planar radiators with zero water use.",
        "physical_bottleneck": "Radiator surface area scaling (P ~ T^4) and orbital collision avoidance at ultra-high constellation density.",
        "capital_bottleneck": "Starship launch cadence to orbit (deploying 35-45 satellites per launch) and satellite manufacturing volume.",
        "when_mature": "2028",
        "who_owns_it": "SpaceX",
        "opportunity_gap": "Decoupling AI compute scaling from terrestrial power grid interconnect queues, water cooling, and local zoning.",
        "asi_acceleration": "Exponential — enables multi-gigawatt to terawatt scale distributed AI supercomputing in space."
    },
    {
        "id": "tech_lunar_mre_frozen_skull_metallurgy",
        "name": "Lunar Molten Regolith Electrolysis (MRE) Frozen-Skull Reactor",
        "domain": "dom_space_resources",
        "trl": 6,
        "description": "Direct electrochemical extraction of oxygen (410-440 kg/t), silicon (200-220 kg/t), aluminum (130-150 kg/t), and iron (40-60 kg/t) from raw lunar regolith at 1,650°C in an auto-crucible frozen-skull reactor using inert iridium/cermet anodes with zero chemical reagents.",
        "physical_bottleneck": "High-temperature corrosion of inert anode materials and cathode reduction efficiency in heterogeneous melts.",
        "capital_bottleneck": "Deployment of nuclear surface power (Fission Surface Power 40-100 kWe) on the lunar South Pole.",
        "when_mature": "2028",
        "who_owns_it": "NASA / ESA / Blue Origin / SpaceX",
        "opportunity_gap": "Propellantless in-situ production of rocket oxidizer and solar panel raw materials directly on the Moon.",
        "asi_acceleration": "Critical — provides the foundational metallurgy for off-world self-replicating industrial bases."
    },
    {
        "id": "tech_matrioshka_brain_computronium",
        "name": "Matrioshka Brain Concentric Dyson Shell Computronium",
        "domain": "dom_adjacent",
        "trl": 3,
        "description": "Kardashev Type II megastructure computing engine consisting of nested Dyson spheres harvesting 3.8e26 W solar output across successive thermal gradients at 99.73% Carnot efficiency, delivering ~10^43 operations per second at physical thermodynamic limits.",
        "physical_bottleneck": "Dyson shell gravitational orbital stability, photon radiation pressure balancing, and astronomical heat radiation dissipation.",
        "capital_bottleneck": "Dismantling inner solar system planets (Mercury, Asteroid Belt) to construct billions of square kilometers of computronium.",
        "when_mature": "2100",
        "who_owns_it": "Post-Biological Solar Civilization",
        "opportunity_gap": "Simulating trillions of complete physical universes or mind-uploads within fundamental thermodynamic laws.",
        "asi_acceleration": "Ultimate — represents the physical upper ceiling of information processing in a stellar system."
    }
]

NEW_KNOWLEDGE_EPISODES = [
    {
        "id": "know_constellation_tmi1_microsoft_835mw_restart",
        "source": "Constellation Energy & Microsoft SEC Filings (Sept 2024 / 2026)",
        "content_summary": "Constellation Energy executed a 20-year, 835 MW Power Purchase Agreement with Microsoft to restart Three Mile Island Unit 1 (Crane Clean Energy Center) by mid-2027, backed by $1.6B restart CapEx and $1B DOE loan guarantee, proving commercial nuclear restarts are the fastest route to gigawatt carbon-free AI baseload.",
        "domain": "dom_energy",
        "key_entities": "Constellation Energy, Microsoft, Three Mile Island Unit 1, Crane Clean Energy Center, PJM, DOE Loan Programs Office",
        "key_insights": "Nuclear restarts bypass 5-7 year interconnect queues, delivering dedicated 24/7 firm power at fixed long-term pricing for frontier AI.",
        "contradicts": "Assumptions that retired nuclear plants are permanently uneconomic and cannot be revitalized.",
        "supports": "Energy as the indispensable hard currency for frontier AI clusters.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_kairos_google_500mw_smr_deal",
        "source": "Google Cloud & Kairos Power Master Agreement Disclosures (Oct 2024 / 2026)",
        "content_summary": "Google signed a master agreement with Kairos Power to procure 500 MW of nuclear electricity from 6-7 Fluoride Salt-Cooled High-Temperature Reactors (FHR) using TRISO pebble-bed fuel, with the first reactor coming online by 2030 and full fleet deployment by 2035.",
        "domain": "dom_smr_nuclear",
        "key_entities": "Google, Kairos Power, FHR, TRISO Fuel, Flibe Molten Salt, Clean Baseload",
        "key_insights": "Hyperscalers are directly financing and pre-ordering next-generation advanced non-light-water nuclear fleets to power AI expansion.",
        "contradicts": "Belief that hyperscalers would only purchase wind/solar energy certificates rather than direct nuclear reactor fleets.",
        "supports": "Decentralized SMR monopoly vector and clean baseload infrastructure lock-in.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_fervo_cape_station_first_power_2026",
        "source": "Fervo Energy & Utah Energy Development Commission (Sept 24, 2026)",
        "content_summary": "Fervo Energy achieved 'First Power' at its 400 MW Cape Station Enhanced Geothermal project in Beaver County Utah, delivering 100 MW in Phase 1 to Google under a 396 MW PPA, cutting 7,500 ft granite lateral drilling times from 70 days to 21 days and slashing well costs by 70% ($4.8M/well).",
        "domain": "dom_geothermal",
        "key_entities": "Fervo Energy, Google, Cape Station, EGS Geothermal, Horizontal Granite Drilling, Utah",
        "key_insights": "Adapting oil and gas horizontal multi-stage fracturing into deep hot crystalline granite unlocks 24/7 geothermal everywhere.",
        "contradicts": "Geothermal is geographically confined only to volcanic hot springs like Iceland or California geysers.",
        "supports": "The Geothermal Renaissance and terrestrial clean firm baseload scalability.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_frontier_models_september_2026_tsunami",
        "source": "Frontier AI Lab Benchmark Audits & METR Releases (Sept 22-27, 2026)",
        "content_summary": "September 2026 model release wave: OpenAI released GPT-6 Astra, Sol & Luna (50% price cut, formal math/code reasoning); Anthropic released Claude Opus 5.5 and Claude Mythos 5.1; Google DeepMind released Gemini 3.8 Flash & Flash Cyber ($0.58/task automated RSI); DeepSeek released V4.1-Flash with MLA KV-cache dropping costs to $0.145/1M tokens.",
        "domain": "dom_ai",
        "key_entities": "OpenAI GPT-6 Sol/Luna/Astra, Anthropic Claude Opus 5.5 / Mythos 5.1, Google DeepMind Gemini 3.8 Flash, DeepSeek V4.1-Flash",
        "key_insights": "Software code generation and baseline reasoning have hyper-deflated to near zero marginal cost, destroying traditional SaaS equity moats.",
        "contradicts": "Predictions that frontier AI progress would hit a severe plateau in late 2026.",
        "supports": "The 4 Hard Currencies thesis and local sovereign verification imperatives.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_test_time_compute_scaling_laws_snell",
        "source": "Snell et al. 2024 / DeepMind arXiv:2408.03314; Lightman et al. PRM",
        "content_summary": "Snell et al. demonstrated that scaling inference-time test compute optimally via PRMs and search (MCTS/beam search) can be more compute-efficient than scaling pre-trained parameters by >14x, establishing the second scaling law of modern artificial intelligence.",
        "domain": "dom_ai",
        "key_entities": "Charlie Snell, DeepMind, Test-Time Compute Scaling, Process Reward Models, MCTS, Pre-training Data Wall",
        "key_insights": "Pre-training scaling hits data wall limits; compute scaling continues via test-time reasoning search and formal verification.",
        "contradicts": "The belief that parameter count and pre-training web tokens are the only dimensions of LLM intelligence scaling.",
        "supports": "Formal Lean 4 verification and autonomous reasoning agent architectures.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_tsmc_a16_spr_mass_production_q4_2026",
        "source": "TSMC Technology Symposium & IEDM Technical Papers (2025-2026)",
        "content_summary": "TSMC confirmed A16 (1.6nm) with Super Power Rail (SPR) backside power delivery enters volume mass production in late 2026, delivering 8-10% speed improvement, 15-20% power reduction, and 1.10x logic density gain utilizing mature 0.33 NA EUV multi-patterning.",
        "domain": "dom_semiconductors",
        "key_entities": "TSMC A16, Super Power Rail, BSPDN, N2P, Low-NA EUV, Nanosheet GAAFET",
        "key_insights": "Direct backside contact to nanosheet source/drain regions eliminates 30-40% of IR drop while bypassing High-NA half-field reticle stitching penalties.",
        "contradicts": "Claims that High-NA EUV was strictly mandatory for sub-2nm node volume production.",
        "supports": "Advanced semiconductor packaging and backside power monopoly dynamics.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_asml_high_na_euv_anamorphic_half_field_stitching",
        "source": "ASML SPIE Advanced Lithography & High-NA Whitepapers (2024-2026)",
        "content_summary": "ASML Twinscan EXE:5000/5200 High-NA EUV (0.55 NA) halves reticle field size to 26mm x 16.5mm (429 mm2) due to 4x/8x anamorphic magnification, requiring stitching for large HPC/AI dies and collapsing depth of focus to ~20 nm, mandating thin Metal Oxide Resists.",
        "domain": "dom_semiconductors",
        "key_entities": "ASML, EXE:5000, High-NA EUV, Anamorphic Magnification, Reticle Stitching, Metal Oxide Resists",
        "key_insights": "High-NA introduces severe optical trade-offs (half-field stitching, DoF collapse) that favor modular chiplet disaggregation.",
        "contradicts": "High-NA EUV would seamlessly replace standard EUV without requiring redesign of monolithic chip reticles.",
        "supports": "Advanced packaging (CoWoS, EMIB) and chiplet architectures as structural bottlenecks.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_cpo_teraphy_energy_scaling_advantage",
        "source": "Ayar Labs, TSMC COUPE Technical Papers & Broadcom Tomahawk 6 Audits",
        "content_summary": "Co-Packaged Optics (CPO) and silicon photonics chiplets (Ayar Labs TeraPHY, Broadcom Davisson) reduce interconnect energy from 5-10 pJ/bit (electrical copper at 200G SerDes) down to <1 pJ/bit (<0.5 pJ/bit target), breaking the thermal wall for multi-hundred-thousand GPU clusters.",
        "domain": "dom_semiconductors",
        "key_entities": "Ayar Labs TeraPHY, TSMC COUPE, Broadcom Tomahawk 6, CPO, Silicon Photonics, Energy-Per-Bit",
        "key_insights": "Copper transport is physically bounded at 1.5 meters at 200G PAM4 due to skin effect and dielectric attenuation; optics is reach-invariant.",
        "contradicts": "Belief that copper cables and active electrical cables (AEC) can scale indefinitely across megawatt AI clusters.",
        "supports": "Co-packaged optical transceiver monopoly vector.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_life_bio_er100_first_in_human_dosed_2026",
        "source": "Life Biosciences FDA IND Clearances & ClinicalTrial.gov Disclosures (2026)",
        "content_summary": "Life Biosciences cleared FDA IND and dosed the first human patient in June 2026 with ER-100 (AAV2-delivered OSK partial epigenetic reprogramming) for optic neuropathies, establishing the first clinical human trial of cellular rejuvenation via active TET1/2 DNA demethylation.",
        "domain": "dom_longevity",
        "key_entities": "Life Biosciences, ER-100, OSK Factors, TET1/2 Demethylation, Glaucoma, NAION, Epigenetic Clocks",
        "key_insights": "Aging is proven clinically in humans to be an information loss problem reversible via epigenetic reset without oncogenesis.",
        "contradicts": "Aging is an immutable thermodynamic breakdown of somatic hardware that cannot be enzymatically reversed.",
        "supports": "Longevity Escape Velocity crossover window mathematically modeled at 2034-2038.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_tesla_optimus_gen3_15k_unit_ramp",
        "source": "Tesla Q2/Q3 2026 Earnings Calls & Autonomous Factory Disclosures",
        "content_summary": "Tesla commenced internal deployment ramp of 15,000 Optimus Gen 3 humanoid robots across Gigafactory Texas, Nevada, and Fremont, featuring 22-DoF tendon-driven hands, forearm actuators, and AI5 inference compute for battery pack assembly and parts conveyance.",
        "domain": "dom_robotics",
        "key_entities": "Tesla Optimus Gen 3, 22-DoF Hand, AI5 Silicon, Gigafactory Texas, Humanoid Labor Ramp",
        "key_insights": "Commercial humanoid robots achieve factory cost crossover when hands move drive motors into the forearm and run end-to-end VLA models.",
        "contradicts": "Humanoids are decade-away lab curiosities incapable of real automotive assembly work.",
        "supports": "Embodied physical robotics as the ultimate scalable currency of labor.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_starship_flight5_booster12_mechazilla_catch",
        "source": "SpaceX Flight 5 Mission Operations & Telemetry Data (October 13, 2024)",
        "content_summary": "SpaceX successfully caught the 250-tonne Super Heavy booster (Booster 12) out of mid-air using the Mechazilla launch tower chopstick arms at Starbase Texas on Flight 5, eliminating landing legs, saving 15-20 tonnes of dry structure, and demonstrating full rapid launch system reusability.",
        "domain": "dom_space",
        "key_entities": "SpaceX, Starship Flight 5, Booster 12, Mechazilla Chopsticks, Starbase Texas, Raptor 3",
        "key_insights": "Tower-catch recovery fundamentally collapses rocket dry mass and re-flight refurbishment time toward aircraft-like operations.",
        "contradicts": "Rockets must carry heavy passive mechanical landing legs and take days/weeks to inspect on downrange barges.",
        "supports": "Starship payload costs dropping below $100/kg to Low Earth Orbit.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_margolus_levitin_bremermann_computation_bounds",
        "source": "Margolus & Levitin (1998) Physica D; Bremermann (1962); Lloyd (2000) Nature",
        "content_summary": "The ultimate physical envelope of computation is governed by the Margolus-Levitin theorem (6.0e33 ops/s/Joule), Bremermann's limit (1.36e50 bits/s/kg), Landauer's thermodynamic erasure bound (kT ln 2), and the Bekenstein holographic bound (2.57e69 bits/m2).",
        "domain": "dom_adjacent",
        "key_entities": "Margolus-Levitin Theorem, Bremermann Limit, Landauer Principle, Bekenstein Bound, Seth Lloyd, Computronium",
        "key_insights": "Information is strictly physical; civilizational compute scaling is bounded by mass, energy dissipation, and surface area entropy.",
        "contradicts": "Computation is an abstract mathematical concept divorced from thermodynamics and general relativity.",
        "supports": "Matrioshka Brain computronium scaling and universe simulation physics.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    }
]

NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_margolus_levitin_quantum_speed_limit",
        "constraint_name": "Margolus-Levitin Quantum State Transition Rate Limit",
        "domain": "dom_adjacent",
        "law": "Margolus-Levitin Theorem: nu_max <= 2 * E / (pi * hbar) ~ 6.0 * 10^33 operations / sec / Joule",
        "current_limit": "Modern CMOS silicon operates at ~10^12 operations per Joule (1 picojoule per operation), 21 orders of magnitude below the theoretical quantum ceiling.",
        "theoretical_limit": "No physical quantum system can evolve between orthogonal states faster than pi * hbar / (2 * E).",
        "gap_opportunity": "Reversible quantum computing, superconducting logic, and ultimate computronium architectures."
    },
    {
        "id": "phys_bremermann_mass_computation_limit",
        "constraint_name": "Bremermann Mass-Energy Information Processing Limit",
        "domain": "dom_adjacent",
        "law": "Bremermann's Limit: Rate <= c^2 / h ~ 1.36 * 10^50 bits / sec / kilogram",
        "current_limit": "Terrestrial computing hardware processes ~10^16 bits/sec/kg.",
        "theoretical_limit": "Ultimate limit on information transmission derived from Heisenberg uncertainty principle and Einstein mass-energy equivalence.",
        "gap_opportunity": "Astrophysical black hole computers and dense degenerate matter processors."
    },
    {
        "id": "phys_landauer_erasure_thermodynamic_limit",
        "constraint_name": "Landauer Minimum Bit Erasure Dissipation Limit",
        "domain": "dom_adjacent",
        "law": "Landauer's Principle: Delta Q >= k_B * T * ln(2) ~ 2.87 * 10^-21 Joules at 300 K",
        "current_limit": "CMOS logic gates dissipate ~10^-15 to 10^-17 Joules per switching event, ~1,000x above Landauer.",
        "theoretical_limit": "Thermodynamic irreversibility mandates non-zero entropy generation whenever a bit of information is erased.",
        "gap_opportunity": "Adiabatic and dissipationless ballistic reversible logic architectures."
    },
    {
        "id": "phys_bekenstein_holographic_bound",
        "constraint_name": "Bekenstein Maximum Information Entropy Surface Bound",
        "domain": "dom_adjacent",
        "law": "Bekenstein Bound: I <= A / (4 * l_P^2 * ln 2) ~ 2.57 * 10^69 bits / m^2",
        "current_limit": "Solid-state memory stores ~10^15 bits / m^2.",
        "theoretical_limit": "Information content in any finite spatial region is bounded by the black hole event horizon surface area in Planck units.",
        "gap_opportunity": "Holographic information encoding and Matrioshka Brain dense shell layouts."
    },
    {
        "id": "phys_copper_skin_effect_224gbps_attenuation",
        "constraint_name": "Copper Skin Effect & Dielectric Loss Barrier at 224 Gbps",
        "domain": "dom_semiconductors",
        "law": "Skin Depth delta = sqrt(rho / (pi * f * mu0)); Attenuation alpha ~ sqrt(f) + f * tan(delta)",
        "current_limit": "At 53 GHz (200G PAM4 Nyquist), copper trace attenuation exceeds 30-45 dB/m, capping physical reach to <1.5 meters and burning 5-10 pJ/bit.",
        "theoretical_limit": "Conductor surface roughness and dielectric dissipation factor tan(delta) structurally prevent long copper reach.",
        "gap_opportunity": "Co-Packaged Optics (CPO) and silicon photonics direct laser drive bypassing copper SerDes entirely."
    },
    {
        "id": "phys_space_vacuum_blackbody_radiative_rejection",
        "constraint_name": "Stefan-Boltzmann Deep Space Radiative Thermal Rejection",
        "domain": "dom_space",
        "law": "Stefan-Boltzmann Law: P_rad = 2 * epsilon * sigma * A * (T_rad^4 - T_space^4)",
        "current_limit": "At 325 K (52°C) cold-plate temperature radiating into 2.7K CMB, heat flux is limited to ~1,164 W/m^2.",
        "theoretical_limit": "Absence of conduction/convection in vacuum requires vast surface area radiators scaling inversely with T^4.",
        "gap_opportunity": "Deployable planar composite radiators, liquid droplet radiators, and high-temperature silicon carbide electronics."
    },
    {
        "id": "phys_tsmc_a16_mayadas_shatzkes_resistivity_surge",
        "constraint_name": "Mayadas-Shatzkes Electron Scattering Resistivity Surge",
        "domain": "dom_semiconductors",
        "law": "Mayadas-Shatzkes Model: rho / rho0 = 1 + 3/4*(1-p)*(lambda/w) + grain boundary scattering",
        "current_limit": "At sub-15nm copper interconnect line widths, resistivity spikes >6-8x bulk copper, causing catastrophic IR drop in frontside power rails.",
        "theoretical_limit": "Electron mean free path in Cu (39 nm at 300K) causes unavoidable surface and grain boundary reflection.",
        "gap_opportunity": "Super Power Rail (SPR) backside power delivery with thick backside metal layers and ruthenium/molybdenum contacts."
    },
    {
        "id": "phys_microgravity_bond_number_capillary_limit",
        "constraint_name": "Microgravity Capillary Surface Tension Dominance",
        "domain": "dom_space",
        "law": "Bond Number: Bo = rho * g * L^2 / sigma_st << 1 in microgravity",
        "current_limit": "Liquid cryogenic fuels in orbit adhere to tank walls while vapor pockets form voids, risking pump cavitation during engine restart.",
        "theoretical_limit": "Under 10^-6 g, surface tension completely dominates hydrostatic pressure gradients.",
        "gap_opportunity": "Capillary propellant management devices (PMDs), acoustic bubble trapping (MUTT), and RCS ullage acceleration burns."
    }
]

NEW_RESOURCE_NODES = [
    {
        "id": "res_haleu_uranium_235_enrichment",
        "name": "High-Assay Low-Enriched Uranium (HALEU 19.75% U-235)",
        "type": "Nuclear Fuel Precursor",
        "why_scarce": "Required for advanced SMRs (TRISO fuel for Kairos and X-energy); domestic Western enrichment capacity currently severely limited outside Russia (Tenex).",
        "current_controller": "Centrus Energy, Urenco, Rosatom/Tenex, US DOE",
        "access_path": "DOE HALEU Availability Program allocations and long-term commercial enrichment contracts.",
        "value_2040": "The non-negotiable chemical fuel bottleneck for the multi-gigawatt advanced nuclear AI baseload transition ($50B+)."
    },
    {
        "id": "res_deep_granite_hot_dry_rock_utah",
        "name": "Beaver County Deep Crystalline Granite Formations (>400°F)",
        "type": "Geothermal Reservoir",
        "why_scarce": "Precambrian crystalline granite at 8,000-12,000 ft depths exhibiting ultra-low natural permeability requiring multi-stage hydraulic fracturing.",
        "current_controller": "Fervo Energy / Bureau of Land Management (BLM) Leaseholds",
        "access_path": "Mineral and geothermal exploration rights leases, state water appropriations, and directional drilling permits.",
        "value_2040": "Prime physical resource base for hundreds of gigawatts of clean 24/7 firm geothermal baseload electricity across the Western US."
    },
    {
        "id": "res_high_na_euv_anamorphic_masks",
        "name": "High-NA EUV Anamorphic Photomasks & Low-Thermal Pellicles",
        "type": "Lithography Consumable",
        "why_scarce": "Requires 4x/8x anamorphic reticle patterning, carbon-nanotube pellicles withstanding >400W EUV flux without thermal sagging, and sub-nanometer overlay.",
        "current_controller": "ASML, Photronics, Toppan Photomask, Dai Nippon Printing (DNP)",
        "access_path": "Direct merchant mask shop long-term allocation contracts.",
        "value_2040": "Critical tooling chokepoint for sub-14A (1.4nm) leading-edge monolithic silicon and disaggregated chiplet production."
    },
    {
        "id": "res_uhmwpe_high_tensile_tendon_fibers",
        "name": "Ultra-High-Molecular-Weight Polyethylene (Dyneema Tendons)",
        "type": "Advanced Synthetic Polymer",
        "why_scarce": "Tensile strength up to 15x stronger than steel by weight with ultra-low elongation and high fatigue life under continuous millions of bending cycles in robotic fingers.",
        "current_controller": "Avient Corporation (Dyneema), Honeywell (Spectra)",
        "access_path": "Direct industrial supply contracts for precision braided micro-tendon cords.",
        "value_2040": "Indispensable mechanical transmission component for 100M+ humanoid robotic dexterous hands worldwide."
    },
    {
        "id": "res_lunar_south_pole_psr_water_ice",
        "name": "Lunar South Pole Permanently Shadowed Regions (Shackleton PSRs)",
        "type": "Off-World Volatile Depot",
        "why_scarce": "Water ice trapped in 40-90K ultra-cold impact crater floors with zero sublimation erosion over billions of years; limited to high-latitude polar rim locations.",
        "current_controller": "International Cis-Lunar Commons / Artemis Accords Signatories",
        "access_path": "Autonomous thermal sublimation mining tents and rover-based condenser cold traps.",
        "value_2040": "The lifeblood of cis-lunar industrialization, providing LOX/LH2 rocket propellant and life support water at $0 Earth-launch-mass cost."
    },
    {
        "id": "res_iridium_cermet_inert_anodes",
        "name": "Iridium & Conductive Cermet High-Temperature Inert Anodes",
        "type": "Electrochemical Metallurgy Tooling",
        "why_scarce": "Must withstand continuous 1,650°C molten silicate/oxide regolith baths without dissolving or releasing oxygen contamination.",
        "current_controller": "Heraeus, Johnson Matthey, Specialized Metallurgy Laboratories",
        "access_path": "Strategic precious metals stockpiling and refractory ceramic synthesis.",
        "value_2040": "The physical catalyst enabling planetary-scale molten regolith electrolysis on the Moon and Mars."
    },
    {
        "id": "res_asml_monopoly_lithography_scanners",
        "name": "ASML Twinscan EUV & High-NA EXE Scanner Production Lines",
        "type": "Semiconductor Capital Equipment",
        "why_scarce": "100% global monopoly on commercial EUV lithography systems; annual production limited to ~50-60 low-NA and ~5-10 high-NA tools.",
        "current_controller": "ASML Holding N.V. (Veldhoven, Netherlands)",
        "access_path": "Multi-year advance purchase orders ($200M-$400M per tool) and sovereign export control clearances.",
        "value_2040": "The singular physical gatekeeper of human advanced silicon computation ($500B+)."
    },
    {
        "id": "res_o_band_distributed_feedback_lasers",
        "name": "High-Power Multi-Wavelength O-Band Continuous-Wave DFB Lasers",
        "type": "Optoelectronic Light Source",
        "why_scarce": "Indium phosphide (InP) high-wall-plug-efficiency lasers maintaining narrow linewidth across 8-16 wavelengths for dense WDM CPO architectures.",
        "current_controller": "Lumentum, Coherent, Ayar Labs SuperNova, Broadcom",
        "access_path": "Commercial optoelectronic foundry agreements and packaged laser module supply lines.",
        "value_2040": "The optical power supply energizing millions of co-packaged optical switch and GPU chiplets."
    }
]

NEW_COMPANIES = [
    {
        "id": "comp_constellation_energy_nuclear",
        "name": "Constellation Energy",
        "domain": "dom_energy",
        "vision": "Repowering American clean commercial nuclear baseload for artificial intelligence infrastructure.",
        "infrastructure_layer": "Terrestrial Commercial Nuclear Generation",
        "monopoly_vector": "vec_1",
        "moat_type": "Nuclear operating licenses, existing plant footprint, and long-term utility PPAs.",
        "founder_leverage": "High — capital redeployment into dormant gigawatt nuclear units with guaranteed customer take-or-pay contracts.",
        "terafab_relationship": "Powers the regional grid supplying semiconductor cleanrooms and AI datacenter campuses.",
        "capital_path": "Public capital markets, $1B DOE loan guarantees, and long-term hyperscaler revenue locks.",
        "asi_survival": "High — produces the firm carbon-free electricity that powers physical AGI infrastructure.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_kairos_power_fhr",
        "name": "Kairos Power",
        "domain": "dom_smr_nuclear",
        "vision": "Commercializing walk-away safe fluoride salt-cooled high-temperature reactors for corporate clean baseload.",
        "infrastructure_layer": "Advanced SMR Nuclear Infrastructure",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "Flibe molten salt IP, TRISO fuel qualification, and 500 MW master deployment agreement with Google.",
        "founder_leverage": "High — engineering leadership in low-pressure high-temperature thermal hydraulics.",
        "terafab_relationship": "Direct power supplier for next-generation AI datacenter microgrids.",
        "capital_path": "DOE Advanced Reactor Demonstration Program (ARDP), venture funding, and Google milestone contracts.",
        "asi_survival": "High — provides modular meltdown-proof nuclear power.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_xenergy_htgr",
        "name": "X-energy",
        "domain": "dom_smr_nuclear",
        "vision": "Deploying modular high-temperature gas-cooled reactors and commercial TRISO fuel fabrication.",
        "infrastructure_layer": "Pebble-Bed HTGR & Nuclear Fuel Fabrication",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "TRISO-X fuel fabrication facility IP and 5 GW development pipeline backed by Amazon.",
        "founder_leverage": "High — proprietary pebble fuel manufacturing and modular reactor architecture.",
        "terafab_relationship": "Co-locates behind-the-meter nuclear power directly with hyperscaler cloud regions.",
        "capital_path": "$500M Amazon-led financing round and DOE ARDP cost-share grants.",
        "asi_survival": "High — secures independent nuclear fuel and power generation capacity.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_fervo_energy_egs",
        "name": "Fervo Energy",
        "domain": "dom_geothermal",
        "vision": "Unlocking 24/7 carbon-free geothermal electricity at oil-and-gas scale via horizontal multi-stage stimulation.",
        "infrastructure_layer": "Utility-Scale Enhanced Geothermal Baseload",
        "monopoly_vector": "vec_1",
        "moat_type": "Subsurface horizontal fracturing IP, proprietary downhole drilling datasets, and 400 MW Cape Station asset.",
        "founder_leverage": "High — translating Permian drilling velocity and hydraulic fracturing curves into basement granite.",
        "terafab_relationship": "Supplies 24/7 firm geothermal baseload to Google datacenters.",
        "capital_path": "Venture equity (Breakthrough Energy, DCVC), project finance, and commercial PPAs.",
        "asi_survival": "High — zero-carbon non-intermittent baseload independent of weather or fuel supply chains.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_ayar_labs_photonics",
        "name": "Ayar Labs",
        "domain": "dom_semiconductors",
        "vision": "Breaking the computing interconnect wall with in-package optical I/O chiplets and laser sources.",
        "infrastructure_layer": "Co-Packaged Optics & Silicon Photonics",
        "monopoly_vector": "vec_cpo_optical_interconnect",
        "moat_type": "TeraPHY optical chiplet patents, micro-ring resonator IP, and TSMC COUPE packaging integration.",
        "founder_leverage": "High — pioneering academic IP from MIT, UC Berkeley, and CU Boulder commercialized at scale.",
        "terafab_relationship": "Fabricates optical I/O engines integrated onto leading-edge TSMC AI packages.",
        "capital_path": "$650M in total equity financing from Neuberger Berman, NVIDIA, AMD, and Intel Capital ($5B+ valuation).",
        "asi_survival": "Critical — supplies the optical networking PHYs required for million-GPU clusters.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_life_biosciences_longevity",
        "name": "Life Biosciences",
        "domain": "dom_longevity",
        "vision": "Developing therapeutics to reverse cellular aging and restore biological function via in vivo partial reprogramming.",
        "infrastructure_layer": "Epigenetic Reprogramming & Cellular Rejuvenation",
        "monopoly_vector": "vec_1",
        "moat_type": "OSK gene therapy patents, exclusive Harvard licenses (Sinclair lab), and first-in-human clinical IND.",
        "founder_leverage": "High — world-first clinical proof of active epigenetic demethylation in human patients.",
        "terafab_relationship": "Applies high-throughput biological screening and molecular telemetry.",
        "capital_path": "Institutional biotech venture capital and corporate pharmaceutical partnerships.",
        "asi_survival": "Transformative — unlocks the clinical pathway toward human Longevity Escape Velocity.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_retro_biosciences_autophagy",
        "name": "Retro Biosciences",
        "domain": "dom_longevity",
        "vision": "Extending healthy human lifespan by 10 years through autophagy enhancement, cellular reprogramming, and plasma therapeutics.",
        "infrastructure_layer": "Preventive Molecular Longevity Therapeutics",
        "monopoly_vector": "vec_1",
        "moat_type": "$180M initial backing from Sam Altman ($1.8B valuation), RTR242 Phase 1 clinical assets, and automated wet labs.",
        "founder_leverage": "High — agile biotech execution pairing machine learning with high-throughput cellular screening.",
        "terafab_relationship": "Utilizes automated robotic laboratories and deep transcriptomic profiling.",
        "capital_path": "Sam Altman founder capital and top-tier longevity venture syndicates.",
        "asi_survival": "High — foundational player in biological preservation and longevity escape velocity.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_figure_ai_robotics",
        "name": "Figure AI",
        "domain": "dom_robotics",
        "vision": "Deploying autonomous humanoid robots into industrial manufacturing and human environments.",
        "infrastructure_layer": "Embodied Physical Humanoid Robotics",
        "monopoly_vector": "vec_2",
        "moat_type": "Figure 03 hardware IP, custom tactile sensors, Helix VLA model, and commercial BMW deployment agreement.",
        "founder_leverage": "High — rapid iteration from founding to 350+ commercial humanoid units deployed in automotive plants.",
        "terafab_relationship": "Deploys humanoid robots into semiconductor packaging and electronic manufacturing facilities.",
        "capital_path": "$675M Series B at $2.6B valuation from OpenAI, Microsoft, NVIDIA, and Parkway Venture Capital.",
        "asi_survival": "High — anchors the physical labor and robotic actuation layer of the post-software economy.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_evolutionaryscale_biology",
        "name": "EvolutionaryScale",
        "domain": "dom_ai_biology",
        "vision": "Simulating and generating biological molecules from first principles via frontier multimodal foundation models.",
        "infrastructure_layer": "Generative Biological Foundation Models",
        "monopoly_vector": "vec_1",
        "moat_type": "ESM3 98B parameter model architecture, proprietary biological tokenizers, and de novo protein synthesis IP.",
        "founder_leverage": "High — former Meta FAIR protein team commercializing frontier biological generative models.",
        "terafab_relationship": "Designs novel synthetic enzymes and binding proteins for microfluidic and molecular applications.",
        "capital_path": "$142M seed round led by Nat Friedman, Daniel Gross, and Lux Capital.",
        "asi_survival": "High — accelerates synthetic biology and therapeutic design by orders of magnitude.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "comp_verve_therapeutics_editing",
        "name": "Verve Therapeutics",
        "domain": "dom_ai_biology",
        "vision": "Transforming the treatment of cardiovascular disease from chronic management to single-course in vivo gene editing cures.",
        "infrastructure_layer": "In Vivo Precision Base Editing",
        "monopoly_vector": "vec_1",
        "moat_type": "Lipid nanoparticle liver-homing delivery IP, adenine base editor licenses (Beam Therapeutics), and clinical PCSK9 data.",
        "founder_leverage": "High — pioneering human in vivo base editing clinical translation.",
        "terafab_relationship": "Relies on advanced automated bio-synthesis and lipid nanoparticle microfluidic assembly.",
        "capital_path": "Public equity markets and global commercialization partnership with Eli Lilly.",
        "asi_survival": "High — eliminates humanity's leading cause of mortality via permanent genomic editing.",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

NEW_IDEAS = [
    {
        "id": "idea_smr_geothermal_hybrid_datacenter_campus",
        "title": "SMR & EGS Geothermal Hybrid Autonomous AI Datacenter Island",
        "domain": "dom_energy",
        "description": "Multi-gigawatt off-grid datacenter campus combining modular pebble-bed nuclear reactors with deep horizontal geothermal wellfields to guarantee 99.999% baseload availability with zero grid queue dependence.",
        "stage": "architectural_blueprint",
        "first_principles_basis": "Thermodynamic firm power decoupling from public transmission grid queues.",
        "assumptions": "NRC licensing allows behind-the-meter colocation; horizontal drilling costs remain <$5M/well.",
        "kill_conditions": "Regulatory ban on private behind-the-meter nuclear reactor deployment.",
        "physical_bottleneck": "Turbine manufacturing order backlogs and geothermal reservoir hydraulic connectivity.",
        "infrastructure_layer": "Private Physical Power & Compute Campus",
        "asi_survival_score": 9.4,
        "capital_required": "$3B - $5B",
        "timeline_to_revenue": "2028-2032",
        "moat_type": "Geothermal mineral rights, private SMR fuel supply, and dedicated gigawatt compute.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_test_time_compute_formal_theorem_proving_engine",
        "title": "Lean 4 Formal Cryptographic Verification & Test-Time Search Engine",
        "domain": "dom_ai",
        "description": "Autonomous mathematical and software synthesis engine executing MCTS over latent reasoning tokens coupled with real-time Lean 4 formal kernel verification to guarantee zero-hallucination correctness.",
        "stage": "prototype_validation",
        "first_principles_basis": "Mathematical correctness is binary and formally verifiable via dependent type theory.",
        "assumptions": "Process reward models can accurately evaluate intermediate mathematical tactic steps.",
        "kill_conditions": "Combinatorial state explosion in proof search space exceeding compute budget.",
        "physical_bottleneck": "Inference server memory bandwidth during multi-branch beam search.",
        "infrastructure_layer": "Formal Cognitive Verification Layer",
        "asi_survival_score": 9.8,
        "capital_required": "$50M",
        "timeline_to_revenue": "2026-2027",
        "moat_type": "Formal verification proof database and verified theorem repository.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_cpo_monolithic_optical_switch_fabric",
        "title": "Monolithic Co-Packaged Optical Interconnect Fabric for Million-GPU Clusters",
        "domain": "dom_semiconductors",
        "description": "Heterogeneous 3D optical switch fabric replacing copper interconnects with sub-micron micro-ring resonator optical chiplets to drop intra-cluster networking power below 0.8 pJ/bit.",
        "stage": "engineering_prototype",
        "first_principles_basis": "Silica fiber attenuation is reach-invariant at 0.35 dB/km, while copper attenuates at >30 dB/m at 53 GHz.",
        "assumptions": "Micro-ring thermal stabilization circuits consume <10% of total transceiver energy.",
        "kill_conditions": "Laser failure rates exceeding acceptable MTBF in unserviceable co-packaged switch cavities.",
        "physical_bottleneck": "Automated sub-micron optical fiber pigtail alignment and bonding yield.",
        "infrastructure_layer": "Exascale Optical Networking Hardware",
        "asi_survival_score": 9.2,
        "capital_required": "$250M",
        "timeline_to_revenue": "2026-2028",
        "moat_type": "Silicon photonics packaging patents and TSMC COUPE hybrid bonding process locks.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_in_vivo_retinal_reprogramming_neuropathy_cure",
        "title": "AAV-Delivered Partial Epigenetic Reprogramming for Optic Neuropathies",
        "domain": "dom_longevity",
        "description": "Clinical therapy delivering OSK transcription factors into retinal ganglion cells to reverse epigenetic age and restore visual acuity in human patients blinded by glaucoma or ischemic optic neuropathy.",
        "stage": "clinical_phase_1",
        "first_principles_basis": "Epigenetic DNA methylation drift is an active enzymatic process reversible via TET1/2 hydroxylases.",
        "assumptions": "Absence of c-Myc completely eliminates teratoma risk in terminally differentiated human neurons.",
        "kill_conditions": "Immune rejection of AAV capsid or oncogenic transformation of non-neuronal retinal cells.",
        "physical_bottleneck": "Capsid tropism efficiency and precise transcriptional promoter control.",
        "infrastructure_layer": "Clinical Epigenetic Rejuvenation Therapeutics",
        "asi_survival_score": 8.9,
        "capital_required": "$150M",
        "timeline_to_revenue": "2027-2029",
        "moat_type": "FDA orphan drug exclusivity and composition-of-matter reprogramming patents.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_embodied_humanoid_factory_parts_sequencer",
        "title": "Autonomous Humanoid Parts Sequencing & Dexterous Wiring Cell",
        "domain": "dom_robotics",
        "description": "Industrial manufacturing cell combining 22-DoF tendon-driven humanoid robots with tactile palm vision-language-action policies to perform sub-millimeter automotive wire harness routing and fragile connector insertion.",
        "stage": "commercial_deployment",
        "first_principles_basis": "Slender tendon-driven fingers with high-rate impedance control bypass human dexterity bottlenecks.",
        "assumptions": "VLA diffusion policies generalize across variable wire flex and sheet metal manufacturing tolerances.",
        "kill_conditions": "Hardware MTBF < 500 hours or failure to achieve sub-second insertion cycle times.",
        "physical_bottleneck": "Tendon friction hysteresis and multi-camera real-time visual-tactile latency.",
        "infrastructure_layer": "Autonomous Industrial Robotic Labor",
        "asi_survival_score": 9.5,
        "capital_required": "$100M",
        "timeline_to_revenue": "2026-2027",
        "moat_type": "Proprietary tactile manipulation datasets and factory integration software.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_orbital_datacenter_sso_constellation",
        "title": "Starmind Dawn-Dusk SSO Mega-Constellation Orbital Supercomputing",
        "domain": "dom_space",
        "description": "Constellation of 1,000,000 sun-synchronous satellites carrying 150 kW compute payloads, utilizing 100% continuous solar illumination and 2.7K deep space vacuum radiative cooling to bypass Earth grid and water limits.",
        "stage": "regulatory_filing",
        "first_principles_basis": "Continuous solar insolation in dawn-dusk SSO eliminates battery mass; space vacuum provides infinite blackbody sink.",
        "assumptions": "Starship launch costs drop to <$100/kg; radiation-hardened 3nm silicon yields survive 5+ years in LEO.",
        "kill_conditions": "Severe space debris cascade (Kessler syndrome) in 500-1,000 km orbital shells.",
        "physical_bottleneck": "Planar radiative cooling surface area and inter-satellite optical tracking latency.",
        "infrastructure_layer": "Off-World Autonomous Supercomputing",
        "asi_survival_score": 9.9,
        "capital_required": "$10B+",
        "timeline_to_revenue": "2028-2035",
        "moat_type": "FCC orbital spectrum/slot allocations and Starship heavy-lift launch monopoly.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_lunar_mre_solar_panel_oxygen_foundry",
        "title": "Lunar South Pole Molten Regolith Electrolysis Foundry",
        "domain": "dom_space_resources",
        "description": "Autonomous robotic plant extracting metallurgical-grade silicon, aluminum, iron, and oxygen from raw lunar regolith inside a 1,650°C frozen-skull reactor powered by a surface nuclear micro-reactor.",
        "stage": "laboratory_prototype",
        "first_principles_basis": "Electrochemical reduction of metal oxides at high temperature requires zero chemical consumables.",
        "assumptions": "Inert iridium/cermet anodes achieve >5,000 hours of continuous operating life without catastrophic dissolution.",
        "kill_conditions": "Electrode fouling by trace refractory volatiles or reactor thermal freeze-up during power interruptions.",
        "physical_bottleneck": "High-temperature corrosion of anode materials and abrasive regolith handling.",
        "infrastructure_layer": "Extraterrestrial Metallurgy & Propellant Infrastructure",
        "asi_survival_score": 9.7,
        "capital_required": "$500M",
        "timeline_to_revenue": "2029-2034",
        "moat_type": "Proprietary high-temperature frozen-skull reactor designs and lunar mining claims.",
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "idea_matrioshka_brain_computronium_swarm",
        "title": "Stellar-Scale Matrioshka Brain Concentric Computronium Swarm",
        "domain": "dom_adjacent",
        "description": "Theoretical civilizational megastructure disassembling inner system celestial bodies into concentric Dyson shells that process information at thermodynamic Carnot limits, extracting 3.8e26 W solar output.",
        "stage": "theoretical_physics",
        "first_principles_basis": "Thermodynamics of computation: cascading waste heat through successive cooler shells achieves 99.73% Carnot efficiency.",
        "assumptions": "Post-biological intelligence requires planetary-scale computronium to run universal simulations.",
        "kill_conditions": "Fundamental physics reveals faster non-local information processing bypassing spacetime limits.",
        "physical_bottleneck": "Stellar photon pressure orbital balance and planetary-scale material disassembly.",
        "infrastructure_layer": "Kardashev Type II Civilizational Core",
        "asi_survival_score": 10.0,
        "capital_required": "Civilizational Scale ($10^20+)",
        "timeline_to_revenue": "2100+",
        "moat_type": "Total sovereign stellar energy capture.",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

NEW_CHALLENGES = [
    {
        "id": "chal_attack_on_intermittent_renewable_baseload_datacenter_myth",
        "target": "idea_smr_geothermal_hybrid_datacenter_campus",
        "challenge_type": "Thermodynamic & Grid Reality Attack",
        "steel_man": "Renewables combined with 4-hour battery storage can theoretically meet annual average energy consumption at lower levelized cost of energy (LCOE).",
        "destruction_argument": "AI datacenter accelerators demand 99.999% continuous baseload with sub-second voltage stability. Multi-day dunkelflaute (wind/solar drought) events require millions of tons of battery reserves costing billions and consuming impossible land footprints, rendering intermittent renewables incapable of independently powering multi-gigawatt AI training campuses.",
        "severity": "Lethal to Pure-Renewable Assumptions",
        "survival_condition": "Deployment of firm 24/7 baseload generation: Advanced SMR nuclear, enhanced geothermal (EGS), or combined-cycle natural gas."
    },
    {
        "id": "chal_attack_on_pure_pretraining_scaling_law_chinchilla_wall",
        "target": "idea_test_time_compute_formal_theorem_proving_engine",
        "challenge_type": "Information Theoretic Data Wall Attack",
        "steel_man": "Scaling pre-training parameters and synthetic data will autonomously discover all mathematical and cognitive capabilities.",
        "destruction_argument": "Pure pre-training scaling has hit the Chinchilla token barrier and synthetic model collapse (Shumailov et al. Nature). Training on recursive model outputs causes irreversible variance collapse and cognitive hallucinations unless constrained by test-time search and external formal verification (Lean 4/PRMs).",
        "severity": "Lethal to Pure Pre-Training Paradigms",
        "survival_condition": "Transitioning compute allocation to test-time search, Process Reward Models, and formal mathematical proof kernels."
    },
    {
        "id": "chal_attack_on_copper_interconnect_224gbps_impedance_wall",
        "target": "idea_cpo_monolithic_optical_switch_fabric",
        "challenge_type": "Electromagnetic Skin Effect Barrier Attack",
        "steel_man": "Advanced copper twinaxial cables and active electrical cables (AEC) with DSP re-timers can maintain electrical links at 224 Gbps SerDes.",
        "destruction_argument": "At 53 GHz Nyquist frequencies, skin effect and dielectric losses in premium PCB substrates exceed 30-45 dB/meter. Copper reach is physically crushed to under 1.5 meters, consuming 5-10 pJ/bit and creating an insurmountable thermal wall in multi-rack GPU clusters.",
        "severity": "Lethal to Multi-Rack Copper Architectures",
        "survival_condition": "Co-Packaged Optics (CPO) and silicon photonics chiplets dropping interconnect power to <1 pJ/bit."
    },
    {
        "id": "chal_attack_on_epigenetic_dedifferentiation_teratoma_formation",
        "target": "idea_in_vivo_retinal_reprogramming_neuropathy_cure",
        "challenge_type": "Oncogenic & Somatic Dedifferentiation Attack",
        "steel_man": "Cellular reprogramming causes somatic cells to lose their identity and form fatal teratomas in vivo.",
        "destruction_argument": "Uncontrolled overexpression of the classical 4 Yamanaka factors (specifically oncogenic c-Myc) drives pluripotent dedifferentiation and rapid teratoma tumorigenesis.",
        "severity": "Lethal to Uncontrolled Reprogramming",
        "survival_condition": "Exclusion of c-Myc (using OSK only), dosage control, and transient induction that halts reprogramming before somatic identity markers are silenced."
    },
    {
        "id": "chal_attack_on_humanoid_direct_drive_finger_weight_bottleneck",
        "target": "idea_embodied_humanoid_factory_parts_sequencer",
        "challenge_type": "Inertia & Thermal Mechanical Attack",
        "steel_man": "Placing direct-drive electric micro-motors inside each finger joint provides simple mechanical construction without complex tendon routing.",
        "destruction_argument": "Housing 20+ motors, gearboxes, and encoders inside the fingers balloons distal hand mass beyond 1.5 kg, resulting in extreme rotational inertia, slow reaction speeds, bulky sausage-like fingers incapable of tight assembly, and rapid motor overheating in enclosed finger cavities.",
        "severity": "Lethal to Motor-in-Finger Humanoid Designs",
        "survival_condition": "Relocating all drive actuators into the forearm cavity and transmitting power via high-tensile Dyneema tendon cables."
    },
    {
        "id": "chal_attack_on_passive_cryogenic_boiloff_depot_collapse",
        "target": "idea_orbital_datacenter_sso_constellation",
        "challenge_type": "Cryogenic Thermodynamics Attack",
        "steel_man": "Passive multi-layer insulation (MLI) alone is sufficient to store hundreds of tons of liquid methane and oxygen in orbit.",
        "destruction_argument": "Even with 80 layers of MLI, solar radiation, Earth albedo, and thermal conduction deliver over 500 W of continuous heat into the tanks, boiling off more than 150 kg of propellant daily (>15 tonnes per quarter), completely draining orbital depots prior to deep-space mission departure.",
        "severity": "Lethal to Passive Orbital Cryogenic Storage",
        "survival_condition": "Active Reverse Turbo-Brayton Cycle (RTBC) cryocoolers powered by solar arrays providing 100% Zero Boil-Off (ZBO)."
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

            # Connect RES_IN_DOMAIN
            # Lookup domain based on resource
            res_domain_map = {
                "res_haleu_uranium_235_enrichment": "dom_smr_nuclear",
                "res_deep_granite_hot_dry_rock_utah": "dom_geothermal",
                "res_high_na_euv_anamorphic_masks": "dom_semiconductors",
                "res_uhmwpe_high_tensile_tendon_fibers": "dom_robotics",
                "res_lunar_south_pole_psr_water_ice": "dom_space_resources",
                "res_iridium_cermet_inert_anodes": "dom_space_resources",
                "res_asml_monopoly_lithography_scanners": "dom_semiconductors",
                "res_o_band_distributed_feedback_lasers": "dom_semiconductors"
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

            # Connect COMP_IN_DOMAIN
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

        # 8. Wire Mesh Relationships Safely
        logger.info("Wiring synaptic mesh relationships...")

        # A. CONSTRAINS: (PhysicsConstraint) -> (Technology)
        con_pairs = [
            ("phys_margolus_levitin_quantum_speed_limit", "tech_matrioshka_brain_computronium"),
            ("phys_bremermann_mass_computation_limit", "tech_matrioshka_brain_computronium"),
            ("phys_landauer_erasure_thermodynamic_limit", "tech_tsmc_a16_super_power_rail"),
            ("phys_bekenstein_holographic_bound", "tech_matrioshka_brain_computronium"),
            ("phys_copper_skin_effect_224gbps_attenuation", "tech_broadcom_tomahawk6_davisson_cpo"),
            ("phys_space_vacuum_blackbody_radiative_rejection", "tech_spacex_starmind_orbital_compute"),
            ("phys_tsmc_a16_mayadas_shatzkes_resistivity_surge", "tech_tsmc_a16_super_power_rail"),
            ("phys_microgravity_bond_number_capillary_limit", "tech_starship_orbital_depot_rtbc_refuel")
        ]
        for src, dst in con_pairs:
            rel_c = "MATCH (p:PhysicsConstraint {id: $src})-[:CONSTRAINS]->(t:Technology {id: $dst}) RETURN p.id"
            if not await engine.cypher(rel_c, {"src": src, "dst": dst}):
                q = "MATCH (p:PhysicsConstraint {id: $src}), (t:Technology {id: $dst}) CREATE (p)-[:CONSTRAINS]->(t)"
                await engine.cypher(q, {"src": src, "dst": dst})
                logger.info(f"Wired CONSTRAINS: {src} -> {dst}")

        # B. COMP_BUILDS_TECH: (Company) -> (Technology)
        build_pairs = [
            ("comp_constellation_energy_nuclear", "tech_constellation_tmi1_nuclear_restart"),
            ("comp_kairos_power_fhr", "tech_smr_kairos_flibe_triso_fhr"),
            ("comp_xenergy_htgr", "tech_smr_xenergy_xe100_htgr"),
            ("comp_fervo_energy_egs", "tech_egs_fervo_cape_station_geothermal"),
            ("comp_ayar_labs_photonics", "tech_cpo_ayar_labs_teraphy_coupe"),
            ("comp_life_biosciences_longevity", "tech_epigenetic_osk_partial_reprogramming"),
            ("comp_retro_biosciences_autophagy", "tech_epigenetic_osk_partial_reprogramming"),
            ("comp_figure_ai_robotics", "tech_figure03_helix_tactile_palm_vla"),
            ("comp_evolutionaryscale_biology", "tech_in_vivo_base_editing_pcsk9"),
            ("comp_verve_therapeutics_editing", "tech_in_vivo_base_editing_pcsk9")
        ]
        for comp, tech in build_pairs:
            rel_c = "MATCH (c:Company {id: $comp})-[:COMP_BUILDS_TECH]->(t:Technology {id: $tech}) RETURN c.id"
            if not await engine.cypher(rel_c, {"comp": comp, "tech": tech}):
                q = "MATCH (c:Company {id: $comp}), (t:Technology {id: $tech}) CREATE (c)-[:COMP_BUILDS_TECH]->(t)"
                await engine.cypher(q, {"comp": comp, "tech": tech})
                logger.info(f"Wired COMP_BUILDS_TECH: {comp} -> {tech}")

        # C. PART_OF: (Idea) -> (MonopolyVector)
        part_pairs = [
            ("idea_smr_geothermal_hybrid_datacenter_campus", "vec_smr_power"),
            ("idea_test_time_compute_formal_theorem_proving_engine", "vec_1"),
            ("idea_cpo_monolithic_optical_switch_fabric", "vec_cpo_optical_interconnect"),
            ("idea_in_vivo_retinal_reprogramming_neuropathy_cure", "vec_1"),
            ("idea_embodied_humanoid_factory_parts_sequencer", "vec_2"),
            ("idea_orbital_datacenter_sso_constellation", "vec_orbital_thermal"),
            ("idea_lunar_mre_solar_panel_oxygen_foundry", "vec_orbital_thermal"),
            ("idea_matrioshka_brain_computronium_swarm", "vec_orbital_thermal")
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
            ("tech_smr_kairos_flibe_triso_fhr", "vec_smr_power"),
            ("tech_egs_fervo_cape_station_geothermal", "vec_1"),
            ("tech_cpo_ayar_labs_teraphy_coupe", "vec_cpo_optical_interconnect"),
            ("tech_optimus_gen3_22dof_tendon_hand", "vec_2"),
            ("tech_figure03_helix_tactile_palm_vla", "vec_robotic_mesh"),
            ("tech_spacex_starmind_orbital_compute", "vec_orbital_thermal")
        ]
        for tech, vec in enable_pairs:
            rel_c = "MATCH (t:Technology {id: $tech})-[:ENABLES]->(v:MonopolyVector {id: $vec}) RETURN t.id"
            if not await engine.cypher(rel_c, {"tech": tech, "vec": vec}):
                q = "MATCH (t:Technology {id: $tech}), (v:MonopolyVector {id: $vec}) CREATE (t)-[:ENABLES]->(v)"
                await engine.cypher(q, {"tech": tech, "vec": vec})
                logger.info(f"Wired ENABLES: {tech} -> {vec}")

        # F. DEPENDS_ON: (Technology) -> (Technology)
        dep_pairs = [
            ("tech_tsmc_a16_super_power_rail", "tech_hbm4_2048bit_hybrid_bonding"),
            ("tech_cpo_ayar_labs_teraphy_coupe", "tech_broadcom_tomahawk6_davisson_cpo"),
            ("tech_spacex_starmind_orbital_compute", "tech_starship_orbital_depot_rtbc_refuel"),
            ("tech_lunar_mre_frozen_skull_metallurgy", "tech_starship_orbital_depot_rtbc_refuel")
        ]
        for t1, t2 in dep_pairs:
            rel_c = "MATCH (a:Technology {id: $t1})-[:DEPENDS_ON]->(b:Technology {id: $t2}) RETURN a.id"
            if not await engine.cypher(rel_c, {"t1": t1, "t2": t2}):
                q = "MATCH (a:Technology {id: $t1}), (b:Technology {id: $t2}) CREATE (a)-[:DEPENDS_ON]->(b)"
                await engine.cypher(q, {"t1": t1, "t2": t2})
                logger.info(f"Wired DEPENDS_ON: {t1} -> {t2}")

        # G. SUPPORTS: (Idea) -> (MentalModel)
        support_pairs = [
            ("idea_smr_geothermal_hybrid_datacenter_campus", "mm_4bd4ce7a0c09"),
            ("idea_test_time_compute_formal_theorem_proving_engine", "mm_e95eaeea1748"),
            ("idea_cpo_monolithic_optical_switch_fabric", "mm_eae7fb6f5d26"),
            ("idea_in_vivo_retinal_reprogramming_neuropathy_cure", "mm_7497cd87ea92"),
            ("idea_embodied_humanoid_factory_parts_sequencer", "mm_e86039e146c1"),
            ("idea_orbital_datacenter_sso_constellation", "mm_4bd4ce7a0c09"),
            ("idea_lunar_mre_solar_panel_oxygen_foundry", "mm_326afa804cc6"),
            ("idea_matrioshka_brain_computronium_swarm", "mm_e95eaeea1748")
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
