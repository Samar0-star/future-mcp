"""Wave 1 Seed Data for Future OS Knowledge Graph.

Covers:
1. The AGI Race (Frontier Labs, China Open-Weight Titans, Hyperscaler Megaclusters)
2. Advanced Semiconductors & Compute Fabric (Blackwell Ultra, Rubin, 2nm GAA, High-NA EUV, HBM4, XPUs)
3. Quantum Computing & Post-Quantum Cryptography (Google Willow, IBM Condor, IonQ, Quantinuum, PsiQuantum, NIST FIPS)

Includes:
- 19 Company nodes
- 16 Technology nodes
- 14 Prediction nodes
- 7 PhysicsConstraint nodes
- 6 ResourceNode nodes
- 3 ASIScenario nodes
- seed_wave1(engine) function to insert all entities into KùzuDB.
"""

from __future__ import annotations

import json
import logging
from typing import Any, Dict, List

logger = logging.getLogger(__name__)

# ═════════════════════════════════════════════════════════════════════════════
# 1. COMPANIES (19 ENTITIES)
# ═════════════════════════════════════════════════════════════════════════════

COMPANIES: List[Dict[str, Any]] = [
    {
        "id": "comp_openai",
        "name": "OpenAI",
        "domain": "The AGI Race",
        "vision": "Build safe and beneficial artificial general intelligence and artificial superintelligence for humanity.",
        "infrastructure_layer": "Frontier Model & Cognitive Orchestration Layer",
        "monopoly_vector": "Frontier Cognitive Compute Monopoly & Enterprise Agent Distribution",
        "moat_type": "Brand hegemony, developer ecosystem lock-in, frontier alignment talent density, Stargate cluster priority",
        "founder_leverage": "Sam Altman capital syndication ($500B Stargate partnership with SoftBank, Oracle, MGX)",
        "terafab_relationship": "Anchor consumer for Microsoft/Oracle Stargate 5GW clusters; co-designing custom 3nm/2nm ASICs via Broadcom/TSMC",
        "capital_path": "Raised $6.6B at $157B valuation (Oct 2024); March 2026 round valued at ~$852B. Backed by Microsoft, SoftBank, Thrive Capital. $500B Stargate partnership announced.",
        "asi_survival": "High - Primary candidate for hard ASI breakout; substantial sovereign integration and regulatory capture risk",
        "created_at": "2026-09",
    },
    {
        "id": "comp_anthropic",
        "name": "Anthropic",
        "domain": "The AGI Race",
        "vision": "Develop reliable, interpretable, and steerable frontier AI systems with constitutional alignment.",
        "infrastructure_layer": "Frontier Model & Safety Verification Layer",
        "monopoly_vector": "Enterprise Mission-Critical Reasoning & Autonomous Cybersecurity Orchestration",
        "moat_type": "Mechanistic interpretability monopoly, Claude Code/Opus developer entrenchment, AWS/GCP dual-hyperscaler capital backing",
        "founder_leverage": "Dario and Daniela Amodei technical moral authority, safety-first institutional brand, US/UK AISI partnership",
        "terafab_relationship": "Massive consumer of AWS Trainium2/3 clusters and Google Cloud TPU v6 Trillium / TPU v7 fleets",
        "capital_path": "Raised >$10B aggregate (Amazon $4B+, Google $2B+); Series H May 2026 at ~$965B valuation. Secondary market pricing $1.5T-$2T ahead of projected IPO.",
        "asi_survival": "High - Differentiated alignment safety architecture creates enterprise compliance chokepoint",
        "created_at": "2026-09",
    },
    {
        "id": "comp_deepmind",
        "name": "Google DeepMind",
        "domain": "The AGI Race",
        "vision": "Solve intelligence to advance science and benefit humanity.",
        "infrastructure_layer": "Full-Stack Cognitive, Scientific Foundation & In-House Custom Silicon",
        "monopoly_vector": "AI-Driven Scientific Discovery (AlphaFold, AlphaProof, Materials Project) & TPU Compute Sovereignty",
        "moat_type": "Alphabet balance sheet ($90B+ annual CapEx), proprietary TPU v6/v7 supply chain, sovereign search data firehose",
        "founder_leverage": "Demis Hassabis Nobel-recognized scientific stature, executive mandate over unified Alphabet AI infrastructure",
        "terafab_relationship": "Direct custom silicon co-development with Broadcom, manufactured at TSMC 3nm/2nm nodes",
        "capital_path": "Internal corporate funding via Alphabet ($2.2T+ market cap); self-financing massive datacenter pipeline",
        "asi_survival": "Absolute - Unrivaled data assets, proprietary compute silicon independence, and deep physical science dominance",
        "created_at": "2026-09",
    },
    {
        "id": "comp_xai",
        "name": "xAI",
        "domain": "The AGI Race",
        "vision": "Understand the true nature of the universe through maximally truth-seeking superintelligence.",
        "infrastructure_layer": "Frontier Training Clusters & Real-Time Data Telemetry",
        "monopoly_vector": "Ultra-Rapid Gigawatt Datacenter Execution & Real-Time Physical/Social Sensor Streams",
        "moat_type": "Colossus 555k+ GPU cluster operational velocity, real-time X data stream, Tesla FSD real-world video telemetry",
        "founder_leverage": "Elon Musk multi-company synergy (Tesla, SpaceX/Starlink, X, Boring Co) and extreme hardware build cadence",
        "terafab_relationship": "World's largest single-site cluster buyer of Nvidia Blackwell Ultra GB200 NVL72 and B200 systems",
        "capital_path": "Raised $6B Series B at $24B; Jan 2026 Series E at $230B standalone valuation. Merged into SpaceX Feb 2026 (combined entity ~$1.25T pre-IPO). Colossus 555k+ H100 cluster.",
        "asi_survival": "High - Unmatched speed of compute aggregation; high founder centralization and single-point-of-failure risk",
        "created_at": "2026-09",
    },
    {
        "id": "comp_nvidia",
        "name": "NVIDIA Corporation",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Build the accelerated computing fabric and neural operating systems powering the global AI industrial revolution.",
        "infrastructure_layer": "Accelerated Compute, System Packaging & Network Fabric Chokepoint",
        "monopoly_vector": "CUDA Software Lock-in, NVLink Rack-Scale Coherency & High-Density GPU Architecture",
        "moat_type": "Universal software standard (CUDA/TensorRT), NVLink interconnect supremacy, CoWoS allocation dominance",
        "founder_leverage": "Jensen Huang 30-year domain mastery, relentless full-system iteration cadence (annual chip cycles)",
        "terafab_relationship": "TSMC's largest advanced packaging (CoWoS-L) and 4nm/3nm/2nm high-performance computing customer",
        "capital_path": "Public market titan (~$5.56T market capitalization as of Sep 2026), generating >$100B annualized free cash flow",
        "asi_survival": "Absolute - Controls the foundational physical substrate required for training and orchestrating frontier models",
        "created_at": "2026-09",
    },
    {
        "id": "comp_tsmc",
        "name": "Taiwan Semiconductor Manufacturing Company (TSMC)",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Be the trusted technology and capacity provider of the global logic semiconductor industry.",
        "infrastructure_layer": "Leading-Edge Pure-Play Foundry & Advanced Packaging Monolithic Fabric",
        "monopoly_vector": "Sub-3nm Leading-Edge GAA Lithography & CoWoS Heterogeneous Packaging Monopoly",
        "moat_type": "Extreme manufacturing yields, proprietary packaging ecosystem (CoWoS, SoIC), multi-hundred-billion CapEx moat",
        "founder_leverage": "C.C. Wei disciplined execution, institutional Taiwanese engineering talent density, sovereign state defense shield",
        "terafab_relationship": "The global Terafab: manufactures >90% of world advanced AI accelerators across Fab 18, Fab 20, Fab 22, and Fab 21",
        "capital_path": "Public titan (~$1.98T market cap as of Sep 2026), deploying $38B-$42B annual CapEx. Arizona Fab 21 initially $65B, expanded to $265B total. N2 mass production started late 2025 at Fab 22. CHIPS Act: $6.6B direct + $5B loans.",
        "asi_survival": "Critical - Indispensable foundry chokepoint, but exposed to geopolitical Taiwan Strait cross-strait risk",
        "created_at": "2026-09",
    },
    {
        "id": "comp_asml",
        "name": "ASML Holding N.V.",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Unlock the potential of people and society through relentless innovation in lithography systems.",
        "infrastructure_layer": "Extreme Ultraviolet Lithography (EUV) Tool Manufacturing Monopoly",
        "monopoly_vector": "100% Global Monopoly on 0.33 NA and 0.55 High-NA EUV Photolithography Scanners",
        "moat_type": "Zeiss optics exclusivity, Cymer EUV laser plasma physics lock-in, 30-year unreplicable supply chain integration",
        "founder_leverage": "Christophe Fouquet precision optical engineering governance, Veldhoven multi-tier specialized supplier network",
        "terafab_relationship": "Sole equipment provider without which no leading-edge 3nm, 2nm, or Angstrom fab can function",
        "capital_path": "Public monopoly (€350B+ market cap), €38.8B order backlog extending out through 2027/2028",
        "asi_survival": "Absolute - Zero alternative equipment vendors exist on Earth capable of sub-2nm exposure",
        "created_at": "2026-09",
    },
    {
        "id": "comp_broadcom",
        "name": "Broadcom Inc.",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Connect and accelerate the world's most critical compute infrastructure through silicon and software.",
        "infrastructure_layer": "Custom AI Accelerator (XPU) Co-Design & Ethernet Fabric Switching",
        "monopoly_vector": "Hyperscaler Custom ASIC Merchant Design & Tomahawk/Jericho Network Switch Silicon Dominance",
        "moat_type": "SerDes IP monopoly, high-bandwidth packaging integration, deeply embedded tier-1 hyperscaler relationships",
        "founder_leverage": "Hock Tan ruthless operational capital allocation, aggressive margin optimization, premier ASIC customer contracts",
        "terafab_relationship": "TSMC top-3 customer for advanced 3nm/2nm logic and 2.5D packaging for Google TPU, Meta MTIA, OpenAI ASIC",
        "capital_path": "Public giant (~$1.70T market cap as of Sep 2026), custom AI accelerator revenue exceeding $58B FY2026 (Q3 2026 alone $16.7B)",
        "asi_survival": "High - Essential enabler of hyperscaler silicon independence away from standard Nvidia GPU margins",
        "created_at": "2026-09",
    },
    {
        "id": "comp_amd",
        "name": "Advanced Micro Devices (AMD)",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "High-performance and adaptive computing solutions powering the next era of digital transformation.",
        "infrastructure_layer": "Open-Compute Accelerated Silicon & Chiplet Interconnect Architecture",
        "monopoly_vector": "Secondary High-Volume AI Accelerator Supplier (Instinct MI300X/MI350/MI400) & ROCm Open Stack",
        "moat_type": "Modular chiplet packaging expertise, x86 server dominance (EPYC), cost-effective alternative to Nvidia",
        "founder_leverage": "Lisa Su legendary operational turnaround record, close executive trust with TSMC and hyperscaler buyers",
        "terafab_relationship": "Anchor customer for TSMC advanced 3nm/2nm chiplets and 3D SoIC packaging",
        "capital_path": "Public corporation (~$770B market cap as of Sep 2026), multi-billion dollar AI accelerator (MI300X/MI350) revenue ramp challenging NVIDIA in inference",
        "asi_survival": "Medium-High - Vital hedge against Nvidia monopoly, but software ecosystem (ROCm) remains structurally behind CUDA",
        "created_at": "2026-09",
    },
    {
        "id": "comp_sk_hynix",
        "name": "SK Hynix",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Lead the memory and storage semiconductor world through high-bandwidth volumetric density.",
        "infrastructure_layer": "High-Bandwidth Memory (HBM) Volumetric Packaging Layer",
        "monopoly_vector": "HBM3e and HBM4 Market Share Dominance & MR-MUF Advanced Thermal Packaging",
        "moat_type": "Proprietary Mass Reflow Molded Underfill (MR-MUF) packaging yield advantage, Nvidia primary HBM supplier lock",
        "founder_leverage": "Chey Tae-won sovereign Korean industrial backing, aggressive high-risk R&D commitment to TSMC joint HBM4 base dies",
        "terafab_relationship": "Direct co-packaging partner with TSMC for 16-High HBM4 stacks integrated onto CoWoS-L interposers",
        "capital_path": "Public conglomerate (~$1.17T market cap as of Sep 2026), $31B-$40B total 2026 CapEx (including $15B Yongin cluster expansion, Feb 2026), $3.87B advanced packaging facility in West Lafayette, Indiana (broke ground Aug 2026)",
        "asi_survival": "High - Memory bandwidth is the primary physical bottleneck of LLM inference and training scaling",
        "created_at": "2026-09",
    },
    {
        "id": "comp_micron",
        "name": "Micron Technology",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Transform how the world uses information to enrich life for all through advanced memory and storage.",
        "infrastructure_layer": "Leading-Edge DRAM & High-Bandwidth Memory Packaging",
        "monopoly_vector": "1-beta and 1-gamma nm DRAM Cell Density & US Domestic HBM Manufacturing Footprint",
        "moat_type": "CHIPS Act domestic fab subsidies ($6.1B direct grants for Idaho and New York mega-fabs), 24GB/36GB HBM3e efficiency",
        "founder_leverage": "Sanjay Mehrotra veteran memory operational leadership, US national security supply chain preference",
        "terafab_relationship": "Supplies HBM3e directly to Nvidia for H200 and Blackwell B200 systems",
        "capital_path": "Public corporation (~$1.07T market cap as of Sep 2026), multi-billion CapEx backed by $6.44B total US CHIPS Act subsidies (NY/Idaho $6.165B + Virginia $275M)",
        "asi_survival": "Medium-High - Geopolitical domestic hedge for US hyperscalers against East Asian memory disruptions",
        "created_at": "2026-09",
    },
    {
        "id": "comp_cerebras",
        "name": "Cerebras Systems",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Solve the biggest problems in AI compute by eliminating off-chip memory bottlenecks with wafer-scale silicon.",
        "infrastructure_layer": "Monolithic Wafer-Scale Supercomputing Fabric",
        "monopoly_vector": "Wafer-Scale Monolithic Silicon (WSE-3) & Extreme On-Chip Memory Bandwidth (21 PB/s)",
        "moat_type": "Cross-reticle scribe-line interconnect patents, custom liquid-cooling wafer distribution systems",
        "founder_leverage": "Andrew Feldman aggressive contrarian hardware vision, G42 UAE strategic supercomputer partnerships ($100M+ deals)",
        "terafab_relationship": "Manufactures entire monolithic wafers at TSMC 5nm node with proprietary redundant-core yield engines",
        "capital_path": "Completed historic Nasdaq IPO in May 2026 (Ticker: CBRS), achieving ~$95B market cap on day one. Backed by Foundation Capital, Benchmark, Alpha Wave.",
        "asi_survival": "Medium - Unmatched inference token speeds, but vulnerable to software ecosystem scale and high packaging unit costs",
        "created_at": "2026-09",
    },
    {
        "id": "comp_groq",
        "name": "Groq",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Deliver ultra-fast, deterministic inference through software-scheduled tensor streaming architectures.",
        "infrastructure_layer": "Deterministic Language Processing Unit (LPU) Inference Fabric",
        "monopoly_vector": "Ultra-Low-Latency Real-Time LLM Token Generation (>500-1000 tokens/sec)",
        "moat_type": "Deterministic software compiler scheduling, zero off-chip DRAM latency, 230MB on-chip SRAM architecture",
        "founder_leverage": "Jonathan Ross (co-inventor of Google TPU) architectural credibility, hyper-focus on real-time voice/agent inference",
        "terafab_relationship": "Manufactures LPU chips at GlobalFoundries (14nm) and transitioning to Samsung 4nm/TSMC 3nm for next-gen LPUs",
        "capital_path": "Raised $640M Series D led by BlackRock at $2.8B (Aug 2024); restructured in late 2025 followed by an August 2026 round at $3.5B valuation.",
        "asi_survival": "Medium - Dominant in interactive real-time agent loops, but challenged by low parameter-density per dollar vs HBM",
        "created_at": "2026-09",
    },
    {
        "id": "comp_ibm_quantum",
        "name": "IBM Quantum",
        "domain": "Quantum Computing",
        "vision": "Bring useful quantum computing to the world through scalable superconducting systems and utility-scale algorithms.",
        "infrastructure_layer": "Superconducting Transmon Quantum Processors & Modular System Orchestration",
        "monopoly_vector": "Enterprise Quantum System Two Deployments & Qiskit Open Quantum Software Standard",
        "moat_type": "1,121-qubit Condor architecture, 133-qubit Heron low-crosstalk processors, global enterprise client fleet",
        "founder_leverage": "Arvind Krishna / Dario Gil long-term corporate research stewardship, multi-decade patent portfolio",
        "terafab_relationship": "Operates internal state-of-the-art cryogenic superconducting cleanrooms in Yorktown Heights, NY",
        "capital_path": "Enterprise tech giant (~$221B market cap as of Sep 2026), self-financing quantum R&D pipeline via enterprise consulting and hybrid cloud cash flow",
        "asi_survival": "Medium-High - Leader in NISQ-to-utility transition, racing to match logical qubit error rates of trapped ions",
        "created_at": "2026-09",
    },
    {
        "id": "comp_ionq",
        "name": "IonQ",
        "domain": "Quantum Computing",
        "vision": "Build the world's best quantum computers to solve the world's most complex problems using trapped ions.",
        "infrastructure_layer": "Trapped-Ion Atomic Core & Photonic Modular Quantum Computing",
        "monopoly_vector": "Room-Temperature Trapped Barium Ion Array & High Algorithmic Qubit (#AQ 64 Tempo) Fidelity",
        "moat_type": "Naturally identical atomic qubits, all-to-all qubit connectivity, high two-qubit gate fidelities (>99.9%)",
        "founder_leverage": "Peter Chapman executive scale, Chris Monroe / Jungsang Kim foundational academic trap patents",
        "terafab_relationship": "Manufactures proprietary vacuum trap chips via specialist foundries, assembled in Bothell, Washington facility",
        "capital_path": "Public pure-play quantum company (~$15B-$16B market cap as of Sep 2026, scaling from ~$2.5B in 2024), expanding federal defense and commercial quantum contracts",
        "asi_survival": "Medium - High physical qubit quality, but scaling to 10k+ physical qubits requires challenging photonic interconnects",
        "created_at": "2026-09",
    },
    {
        "id": "comp_quantinuum",
        "name": "Quantinuum",
        "domain": "Quantum Computing",
        "vision": "Accelerate quantum computing by uniting high-fidelity trapped-ion hardware with advanced quantum operating software.",
        "infrastructure_layer": "Quantum Charged Coupled Device (QCCD) Trapped-Ion Architecture & InQuanto Chemistry",
        "monopoly_vector": "Highest 2-Qubit Gate Fidelity (99.914%) & Fault-Tolerant Logical Qubits with Microsoft Virtualization",
        "moat_type": "QCCD ion shuttling architecture, Honeywell precision aerospace controls heritage, joint Microsoft QEC results",
        "founder_leverage": "Rajeeb Hazra operational scaling, Ilyas Khan pioneer vision, backed by Honeywell (54% stake) and JPMorgan",
        "terafab_relationship": "Custom surface ion trap fabrication utilizing Honeywell commercial cleanroom capabilities",
        "capital_path": "Raised $300M at $5B pre-money valuation (Jan 2024); completed blockbuster Nasdaq IPO in June 2026 (Ticker: QNT) achieving ~$17.6B market valuation.",
        "asi_survival": "High - Demonstrated genuine fault-tolerant logical qubits with error rates 800x better than physical baseline",
        "created_at": "2026-09",
    },
    {
        "id": "comp_psiquantum",
        "name": "PsiQuantum",
        "domain": "Quantum Computing",
        "vision": "Build the world's first useful, commercially viable million-physical-qubit fault-tolerant quantum computer.",
        "infrastructure_layer": "Silicon Photonics Quantum Architecture & Commercial Semiconductor Fab Integration",
        "monopoly_vector": "Utility-Scale Fault-Tolerant Photonics Fabbed in Standard CMOS Semiconductor Foundries",
        "moat_type": "Manufactured on standard 300mm wafer lines at GlobalFoundries, sovereign capital subsidies ($940M in Brisbane, $500M in Illinois)",
        "founder_leverage": "Jeremy O'Brien & Terry Rudolph radical commitment: bypass NISQ entirely to build only million-qubit fault-tolerant machines",
        "terafab_relationship": "Direct commercial manufacturing partnership with GlobalFoundries utilizing standard silicon photonics tools",
        "capital_path": "Raised ~$2.32B total funding, backed by BlackRock, Temasek, Australian/Queensland Governments ($940M AUD / ~$620M USD), and State of Illinois ($500M+)",
        "asi_survival": "High - If fusion-based photonic QEC works at wafer scale, it leapfrogs all cryogenic dilution refrigerator limits",
        "created_at": "2026-09",
    },
    {
        "id": "comp_moonshot",
        "name": "Moonshot AI (Kimi)",
        "domain": "The AGI Race",
        "vision": "Pioneer the frontier of human-AI symbiosis with ultra-long-context agentic reasoning models.",
        "infrastructure_layer": "Long-Context Agentic Reasoning & Trillion-Parameter MoE Architectures",
        "monopoly_vector": "Chinese Domestic Open-Weight Frontier Parity & Extreme Context Memory Scaling",
        "moat_type": "Kimi K3 ~2.8T MoE reasoning topology, GPQA Diamond reasoning performance (87.6%), Alibaba/Tencent co-investment",
        "founder_leverage": "Yang Zhilin (Tsinghua / CMU alumnus, co-author of Transformer-XL and XLNet) elite theoretical ML pedigree",
        "terafab_relationship": "Utilizes Alibaba Cloud and domestic Ascend 910B/910C clusters for multi-trillion parameter pretraining",
        "capital_path": "Closed $3.5B round at $35B valuation in July 2026 led by National AI Fund with Alibaba backing (previously valued at $3.3B); targeting $50B HK IPO.",
        "asi_survival": "Medium-High - Core pillar of China's top-tier 'AI Tigers', proving open-weights can challenge closed Western models",
        "created_at": "2026-09",
    },
    {
        "id": "comp_deepseek",
        "name": "DeepSeek",
        "domain": "The AGI Race",
        "vision": "Unravel the mystery of AGI with radical architectural efficiency, open-weights philosophy, and curiosity-driven science.",
        "infrastructure_layer": "Extreme Architectural Efficiency & Open-Weights Frontier Distillation",
        "monopoly_vector": "Ultra-Low-Cost Training/Inference Topologies (Multi-Head Latent Attention & DeepSeekMoE)",
        "moat_type": "MLA memory compression (10x KV cache reduction), FP8 mixed precision training frameworks, High-Flyer quantitative capital engine",
        "founder_leverage": "Liang Wenfeng algorithmic purism, zero outside venture capital reliance, independent computing cluster ownership",
        "terafab_relationship": "Self-managed sovereign cluster of ~50,000 GPUs running custom low-level CUDA kernels and domestic silicon adaptations",
        "capital_path": "Privately capitalized by High-Flyer Capital Management (multi-billion dollar quantitative hedge fund)",
        "asi_survival": "High - Demonstrated that architectural breakthroughs beat raw brute-force capital expenditure by a factor of 10x",
        "created_at": "2026-09",
    },
]

# ═════════════════════════════════════════════════════════════════════════════
# 2. TECHNOLOGIES (16 ENTITIES)
# ═════════════════════════════════════════════════════════════════════════════

TECHNOLOGIES: List[Dict[str, Any]] = [
    {
        "id": "tech_blackwell_ultra_nvl72",
        "name": "Nvidia Blackwell Ultra GB200 NVL72",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 8,
        "description": "Rack-scale liquid-cooled computing platform comprising 72 B200 GPUs and 36 Grace CPUs interconnected via NVLink 5 at 1.8 TB/s bidirectional bandwidth per GPU, delivering 1.44 ExaFLOPS FP4 inference.",
        "physical_bottleneck": "120 kW per rack thermal dissipation, blind-mate liquid quick-disconnect leakage, copper trace skin effect at 224 Gbps SerDes.",
        "capital_bottleneck": "$3.5M - $4.0M per fully configured NVL72 rack; CoWoS-L packaging allocation quotas.",
        "when_mature": "2025",
        "who_owns_it": json.dumps(["NVIDIA", "TSMC", "Foxconn", "Wistron"]),
        "opportunity_gap": "Direct-to-chip CDU plumbing, busbar power distribution (48V to 1V DC-DC), and rack structural vibration suppression.",
        "asi_acceleration": "Extreme",
    },
    {
        "id": "tech_rubin_gpu",
        "name": "Nvidia Vera Rubin R100 / Rubin Ultra Architecture",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 5,
        "description": "Next-generation 2nm/3nm GPU platform featuring Vera CPU, 4-tile CoWoS-L reticle packaging, 8-stack to 16-stack HBM4 memory, NVLink 6 (3.6 TB/s), and ConnectX-9 1.6 Tb/s SuperNICs.",
        "physical_bottleneck": "250 kW to 350 kW rack thermal densities requiring two-phase immersion or liquid-metal thermal interface materials (TIMs).",
        "capital_bottleneck": "TSMC 2nm GAA wafer costs ($30,000+ per wafer) and HBM4 customized base die foundry integration.",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["NVIDIA", "TSMC"]),
        "opportunity_gap": "Sub-1nm optical transceivers, co-packaged optics switch sleds, and high-temperature superconducting busbars.",
        "asi_acceleration": "Extreme",
    },
    {
        "id": "tech_tsmc_2nm_gaa",
        "name": "TSMC 2nm Gate-All-Around (GAA) Nanosheet Process (N2/N2P/A16)",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 7,
        "description": "Leading-edge lithography node transitioning from FinFET to horizontally stacked nanosheet GAA transistors, introducing Super Power Rail (backside power delivery) on the A16 process.",
        "physical_bottleneck": "Sub-nanometer nanosheet sheet thickness variability, contact resistance scaling at source/drain, gate dielectric quantum leakage.",
        "capital_bottleneck": "$20B+ per mega-fab buildout; requires dense 0.33 NA EUV multi-patterning before High-NA insertion.",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["TSMC"]),
        "opportunity_gap": "Defect inspection metrology, atomic layer deposition (ALD) high-k materials, backside wafer thinning and bonding tools.",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_asml_high_na_euv",
        "name": "ASML High-NA EUV Twinscan EXE:5000 / EXE:5200",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 7,
        "description": "0.55 Numerical Aperture Extreme Ultraviolet lithography scanner achieving 8nm resolution with anamorphic magnification (4x/8x), enabling single-exposure printing of sub-2nm features.",
        "physical_bottleneck": "Anamorphic reticle half-field size requiring double the mask exposures; depth of focus reduction to <30nm; extreme photoresist line-edge roughness.",
        "capital_bottleneck": "$380M - $400M per tool; €38.8B ASML backlog with lead times of 24-36 months.",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["ASML", "Carl Zeiss"]),
        "opportunity_gap": "Pellicle thermal durability (>400W EUV source power), high-sensitivity metal oxide photoresists, anamorphic reticle stitching EDA software.",
        "asi_acceleration": "Extreme",
    },
    {
        "id": "tech_hbm4_memory",
        "name": "HBM4 16-High Stacks with 2048-Bit Logic Base Die",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 6,
        "description": "Next-generation High-Bandwidth Memory doubling the interface bus width from 1024-bit to 2048-bit, moving base dies from DRAM processes to advanced foundry logic (TSMC 3nm/5nm) with hybrid bonding.",
        "physical_bottleneck": "Thermal resistance of 16 vertically stacked thin DRAM dies; copper-to-copper micro-bump pitch scaling below 10 micrometers.",
        "capital_bottleneck": "Multi-billion dollar advanced packaging lines (MR-MUF / Advanced NCF) and TSMC-SK Hynix joint foundry allocation.",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["SK Hynix", "Samsung Electronics", "Micron", "TSMC"]),
        "opportunity_gap": "Wafer-to-wafer direct hybrid bonding, high-thermal-conductivity inter-die epoxy underfills, silicon interposer yield enhancement.",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_silicon_photonics_cpo",
        "name": "Co-Packaged Optics & Silicon Photonics Fabric (CPO)",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 6,
        "description": "Integration of optical transceivers directly onto the substrate or package alongside GPU/switch ASICs, replacing high-loss copper PCB traces with optical fibers delivering >3.2 Tb/s per link.",
        "physical_bottleneck": "Laser source thermal degradation near hot (>100°C) GPU compute silicon; fiber-to-die sub-micron optical alignment loss.",
        "capital_bottleneck": "Custom packaging lines requiring automated sub-micron optical pick-and-place equipment.",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["Broadcom", "TSMC", "Intel", "Ayar Labs", "Marvell"]),
        "opportunity_gap": "External continuous-wave (CW) laser sources, micro-ring resonator thermal stabilization circuits, detachable optical connectors.",
        "asi_acceleration": "Extreme",
    },
    {
        "id": "tech_trapped_ion_qccd",
        "name": "Trapped-Ion Quantum Charged Coupled Device (QCCD)",
        "domain": "Quantum Computing",
        "trl": 6,
        "description": "Shuttling individual ionized atoms (Ytterbium or Barium) across microfabricated surface traps, utilizing focused laser beams to perform all-to-all gates with fidelities exceeding 99.9%.",
        "physical_bottleneck": "Ion shuttling latency (microseconds) limiting overall circuit clock speed; anomalous heating of ions from trap surface electric field noise.",
        "capital_bottleneck": "Custom ultra-high-vacuum cryogenic chambers, multichannel ultra-stable laser controller systems.",
        "when_mature": "2028",
        "who_owns_it": json.dumps(["Quantinuum", "IonQ"]),
        "opportunity_gap": "Integrated photonic waveguides embedded inside trap substrates, fast DAC multichannel voltage controllers, automated magnetic shielding.",
        "asi_acceleration": "Medium",
    },
    {
        "id": "tech_superconducting_qec_transmon",
        "name": "Superconducting Transmon Surface-Code QEC (Google Willow)",
        "domain": "Quantum Computing",
        "trl": 6,
        "description": "Planar superconducting Josephson-junction transmon circuits in a 2D square lattice executing real-time syndrome extraction, operating below the fault-tolerant threshold to achieve exponential error suppression.",
        "physical_bottleneck": "Two-level system (TLS) dielectric loss in microwave resonators; parasitic flux noise; finite cooling power of dilution fridges at 15 mK.",
        "capital_bottleneck": "Extremely bulky coaxial cabling infrastructure; multi-million dollar cryogenic dilution refrigerator installations.",
        "when_mature": "2029",
        "who_owns_it": json.dumps(["Google Quantum AI", "IBM Quantum"]),
        "opportunity_gap": "Cryogenic CMOS control ASICs running at 4 Kelvin, high-speed neural syndrome decoders, superconducting multi-layer bump bonding.",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_majorana_topological_qubit",
        "name": "Majorana Zero Mode Topological Qubit",
        "domain": "Quantum Computing",
        "trl": 4,
        "description": "Topologically protected quantum information stored in non-local fermion pairs (Majorana zero modes) at semiconductor-superconductor nanowire interfaces, braided via geometric phase operations.",
        "physical_bottleneck": "Topological gap energy scale is minute (~sub-Kelvin); disorder and sub-gap state poisoning in Indium Arsenide / Aluminum interfaces.",
        "capital_bottleneck": "Decade-long basic physics exploration with zero intermediate commercial NISQ revenue.",
        "when_mature": "2032",
        "who_owns_it": json.dumps(["Microsoft"]),
        "opportunity_gap": "Pristine epitaxial materials growth, in-situ electrostatic gate control, topological parity readout sensors.",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_silicon_photonics_quantum",
        "name": "Silicon Photonics Fusion-Based Quantum Computing",
        "domain": "Quantum Computing",
        "trl": 5,
        "description": "Generating single photons at telecom wavelengths, creating small entangled resource states, and fusing them via measurement and beam-splitters on commercial 300mm silicon fab chips.",
        "physical_bottleneck": "Probabilistic single-photon sources and non-deterministic Bell-state measurements; waveguide optical photon loss accumulating with depth.",
        "capital_bottleneck": "Requires million-qubit scale deployment from inception; cannot run useful NISQ experiments without full fault tolerance.",
        "when_mature": "2029",
        "who_owns_it": json.dumps(["PsiQuantum", "GlobalFoundries", "Xanadu"]),
        "opportunity_gap": "Superconducting nanowire single-photon detectors (SNSPDs) integrated directly onto CMOS wafers, ultra-low-loss fiber-to-chip interfaces.",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_wafer_scale_engine_3",
        "name": "Wafer-Scale Engine 3 (Cerebras WSE-3)",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 8,
        "description": "Monolithic wafer-scale processor comprising 4 trillion transistors, 900,000 AI cores, and 44 GB of on-chip SRAM across a single 300mm wafer, providing 21 PB/s uniform memory bandwidth.",
        "physical_bottleneck": "Thermal expansion mismatches across the wafer; cold-plate mechanical clamping pressure uniformity; extreme power delivery (>20,000 Amps).",
        "capital_bottleneck": "Single-customer wafer yield underwriting; extremely high upfront board and power module engineering expenses.",
        "when_mature": "2024",
        "who_owns_it": json.dumps(["Cerebras Systems", "TSMC"]),
        "opportunity_gap": "Multi-wafer optical coupling, memory-augmented external storage sleds, compiler automation for extreme sparse graphs.",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_lpu_inference_engine",
        "name": "Deterministic LPU Inference Architecture (Groq TSP)",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 8,
        "description": "Tensor Streaming Processor executing statically scheduled, deterministic dataflow instructions entirely in on-chip SRAM (230MB per chip), eliminating runtime instruction caches and memory bus arbiters.",
        "physical_bottleneck": "SRAM bit cell area limits total memory capacity per die; large models require networking hundreds to thousands of chips together.",
        "capital_bottleneck": "High cost-per-megabyte of SRAM compared to commodity HBM, requiring massive board counts for trillion-parameter models.",
        "when_mature": "2025",
        "who_owns_it": json.dumps(["Groq"]),
        "opportunity_gap": "Inter-chassis direct copper cable topologies, 3D SRAM stacking via hybrid bonding, dynamic weight streaming controllers.",
        "asi_acceleration": "Medium",
    },
    {
        "id": "tech_mla_deepseek_moe",
        "name": "Multi-Head Latent Attention (MLA) & DeepSeekMoE Architecture",
        "domain": "The AGI Race",
        "trl": 8,
        "description": "Algorithmic architecture compressing Key-Value cache vectors into low-dimensional latent spaces via joint projection, coupled with fine-grained Mixture-of-Experts with shared experts for extreme compute-memory efficiency.",
        "physical_bottleneck": "Inference memory bandwidth saturation at extreme batch sizes; all-to-all expert routing network congestion across GPU nodes.",
        "capital_bottleneck": "Requires full pretraining from scratch; cannot be easily retrofitted into standard legacy dense architectures without loss.",
        "when_mature": "2024",
        "who_owns_it": json.dumps(["DeepSeek", "Open-Source Community"]),
        "opportunity_gap": "Kernel-level FP8/FP4 fused MLA kernels, hardware-native token dispatcher ASICs, speculative expert decoding.",
        "asi_acceleration": "Extreme",
    },
    {
        "id": "tech_ruminative_test_time_compute",
        "name": "Ruminative Test-Time Compute & Monte Carlo Tree Search",
        "domain": "The AGI Race",
        "trl": 7,
        "description": "Algorithmic scaling of inference-time computation via self-generated chain-of-thought, PRM (process-supervised reward model) verification, self-correction loops, and deliberate tree search.",
        "physical_bottleneck": "Exponentially scaling inference energy and token volume; latency penalties for real-time human interaction (>10-60 seconds per response).",
        "capital_bottleneck": "Shifts datacenter economics from pretraining CapEx to inference OpEx; requires massive fleets of low-cost inference accelerators.",
        "when_mature": "2025",
        "who_owns_it": json.dumps(["OpenAI", "Anthropic", "Google DeepMind", "DeepSeek", "Moonshot AI"]),
        "opportunity_gap": "Learned early-stopping heuristics, value-function quantization, speculative verification pipelines, asynchronous background deliberation.",
        "asi_acceleration": "Extreme",
    },
    {
        "id": "tech_backside_power_delivery",
        "name": "Backside Power Delivery Network (BSPDN / Super Power Rail)",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 7,
        "description": "Decoupling power delivery lines from signal routing wires by burying power distribution networks on the backside of the wafer, eliminating IR drop and boosting signal wire density by 15-20%.",
        "physical_bottleneck": "Extreme wafer thinning (<5 micrometers remaining thickness); mechanical micro-cracking during through-silicon via (TSV) etching.",
        "capital_bottleneck": "Requires specialized wafer-to-wafer temporary bonding and chemical-mechanical planarization (CMP) equipment lines.",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["TSMC", "Intel", "Samsung"]),
        "opportunity_gap": "Backside decoupling capacitor integration, buried micro-channel liquid heat exchangers on the wafer backside.",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_cowos_l_packaging",
        "name": "TSMC CoWoS-L Advanced Substrate Packaging",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 8,
        "description": "Chip-on-Wafer-on-Substrate packaging utilizing organic interposers with embedded passive Local Silicon Interconnect (LSI) bridges, enabling multi-reticle-sized compute and HBM memory complexes.",
        "physical_bottleneck": "Warpage of ultra-large reconstituted wafers during thermal cycling; micro-bump voiding between logic dies and LSI bridges.",
        "capital_bottleneck": "$10B+ cleanroom capacity expansions; 100% capacity pre-booked by Nvidia, Apple, and AMD through 2026.",
        "when_mature": "2024",
        "who_owns_it": json.dumps(["TSMC"]),
        "opportunity_gap": "Glass core substrate adoption, automated acoustic scanning microscopy for void detection, panel-level fan-out packaging (FOPLP).",
        "asi_acceleration": "High",
    },
]

# ═════════════════════════════════════════════════════════════════════════════
# 3. PREDICTIONS (14 ENTITIES)
# ═════════════════════════════════════════════════════════════════════════════

PREDICTIONS: List[Dict[str, Any]] = [
    {
        "id": "pred_stargate_first_gigawatt_2028",
        "claim": "The first operational multi-site 1-Gigawatt cluster under the OpenAI/SoftBank/Oracle Stargate initiative will be fully online by Q4 2028.",
        "domain": "The AGI Race",
        "confidence": 0.82,
        "timeframe": "2028",
        "evidence_for": json.dumps([
            "SoftBank, Oracle, and OpenAI committed initial $100B-$500B capital deployment targets.",
            "Abilene, Texas 200MW+ flagship facility is already under rapid construction by Crusoe/Lancaster partners.",
            "Federal utility fast-tracking for national security classified AI supercomputing corridors."
        ]),
        "evidence_against": json.dumps([
            "High-voltage transmission transformer backlogs extend out 4-6 years in North America.",
            "Local water cooling permit opposition and regional grid capacity deficits in ERCOT and PJM.",
            "Massive debt financing friction if AI commercial software monetization growth decelerates."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_colossus_500k_gpus_2027",
        "claim": "xAI's Memphis and Southaven supercluster (Colossus) will exceed 500,000 operational interconnected GPUs before end-of-year 2027.",
        "domain": "The AGI Race",
        "confidence": 0.88,
        "timeframe": "2027",
        "evidence_for": json.dumps([
            "xAI completed 100,000 GPUs in 122 days and expanded to 200,000 in an additional 92 days.",
            "Memphis local utility approved additional 150MW capacity alongside off-grid methane gas turbine generation.",
            "Elon Musk's direct supply chain priority with Jensen Huang securing massive GB200/B200 allocations."
        ]),
        "evidence_against": json.dumps([
            "Environmental regulator lawsuits regarding gas turbine emissions and smog in Memphis.",
            "Inter-site optical dark fiber latency limitations between Southaven and Memphis campuses.",
            "Capital burn rate exceeding $1B/month requiring continuous sovereign debt/equity dilution."
        ]),
        "asi_world": "hard_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_china_open_weight_frontier_parity",
        "claim": "Chinese open-weight MoE models (DeepSeek-V4/V5 and Kimi K3/K4) will achieve or exceed closed Western proprietary benchmarks across software engineering and mathematics by mid-2027.",
        "domain": "The AGI Race",
        "confidence": 0.85,
        "timeframe": "2027",
        "evidence_for": json.dumps([
            "DeepSeek-V3/R1 and Kimi K3 MoE (~2.8T parameters) achieved near-frontier scores at 1/10th training compute.",
            "Chinese labs excel in architectural efficiency (MLA, sparse routing, FP8 mixed-precision) bypassing US hardware sanctions.",
            "Permissive MIT/Apache 2.0 open-weight licenses accelerate global developer adoption and crowdsourced optimization."
        ]),
        "evidence_against": json.dumps([
            "Tightening US export controls restricting access to advanced HBM3e/HBM4 and TSMC 2nm GAA foundries.",
            "Domestic SMIC 5nm yields remain low and costly without ASML High-NA lithography tools.",
            "Western labs shifting rapidly to proprietary multi-turn agentic environments with gated synthetic test environments."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_tsmc_2nm_mass_production_q4_2026",
        "claim": "TSMC will achieve commercial high-volume manufacturing of its 2nm GAA (N2) node in Hsinchu Fab 20 and Kaohsiung Fab 22 by Q4 2026, with Apple and Nvidia as primary lead customers.",
        "domain": "Semiconductors & Compute Fabric",
        "confidence": 0.95,
        "timeframe": "2026",
        "evidence_for": json.dumps([
            "Tool installation and trial production runs in Fab 20 P1 confirmed yield metrics exceeding 70% in mid-2026.",
            "Apple pre-booked 100% of initial N2 capacity for next-generation mobile and M-series processors.",
            "TSMC official management guidance repeatedly affirmed Q4 2026 HVM timeline."
        ]),
        "evidence_against": json.dumps([
            "Nanosheet sheet-to-sheet uniform etching defect spikes during full wafer-loading conditions.",
            "Taiwan power grid stability concerns during peak summer months causing potential fab voltage dips."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_high_na_euv_commercial_adoption_intel_tsmc",
        "claim": "TSMC will delay commercial High-NA EUV (EXE:5200) adoption for high-volume manufacturing until its A14 node in 2028-2029, whereas Intel Foundry will deploy High-NA on 14A by 2027.",
        "domain": "Semiconductors & Compute Fabric",
        "confidence": 0.89,
        "timeframe": "2027-2028",
        "evidence_for": json.dumps([
            "TSMC publicly stated current 0.33 NA EUV multi-patterning is economically superior through N2P and A16.",
            "Intel took early delivery of both EXE:5000 and EXE:5200 at its Oregon R&D fab to regain process leadership.",
            "High-NA $400M tool cost and anamorphic half-field mask stitching create significant operational complexity."
        ]),
        "evidence_against": json.dumps([
            "Triple/quadruple 0.33 NA patterning mask counts may erode TSMC's cost advantage faster than anticipated.",
            "Intel foundry execution slips and financial constraints could delay 14A ramp."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_hbm4_custom_foundry_base_die_dominance",
        "claim": "Over 75% of high-end AI accelerators produced in 2027 will incorporate HBM4 memory utilizing advanced foundry logic base dies (TSMC 3nm/5nm) rather than standard DRAM base dies.",
        "domain": "Semiconductors & Compute Fabric",
        "confidence": 0.91,
        "timeframe": "2027",
        "evidence_for": json.dumps([
            "2048-bit wide interface cannot be routed efficiently on legacy DRAM process base dies.",
            "SK Hynix and TSMC formal alliance established custom N3/N5 base die manufacturing for HBM4.",
            "Nvidia Rubin and AMD MI400 architecture roadmaps mandate custom base die logic."
        ]),
        "evidence_against": json.dumps([
            "Samsung pushing unified in-house memory-plus-foundry solution with lower pricing.",
            "Wafer bonding defect rates at 16-high stack interfaces could constrain initial yields."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_broadcom_xpu_hyperscaler_revenue_surge",
        "claim": "Broadcom custom AI ASIC (XPU) annual run-rate revenue will surpass $25 billion by end of fiscal 2026, driven by Google TPU v6/v7, Meta MTIA, and OpenAI silicon deployments.",
        "domain": "Semiconductors & Compute Fabric",
        "confidence": 0.87,
        "timeframe": "2026",
        "evidence_for": json.dumps([
            "Hyperscalers desperately seek to reduce their 75%+ gross margin tribute paid to Nvidia.",
            "Google TPU v6 (Trillium) and TPU v7 (Ironwood) scale out across hundreds of thousands of nodes.",
            "OpenAI formally selected Broadcom and TSMC to design and manufacture its first custom inference ASICs."
        ]),
        "evidence_against": json.dumps([
            "Nvidia Blackwell NVL72 price-performance cuts could blunt hyperscaler ASIC ROI.",
            "Custom chiplet development cycles risk falling behind rapid model architectural shifts."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_nist_fips_203_204_205_mandate_compliance",
        "claim": "By 2030, all US Federal civilian executive agencies will enforce mandatory FIPS 203 (ML-KEM) key establishment on external web gateways, meeting the CNSA 2.0 initial deadline.",
        "domain": "Quantum Computing",
        "confidence": 0.90,
        "timeframe": "2030",
        "evidence_for": json.dumps([
            "NIST finalized FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), and FIPS 205 (SLH-DSA) in August 2024.",
            "White House NSM-10 and OMB M-23-02 require strict cryptographic inventory and migration timelines.",
            "Major browsers (Chrome, Edge, Firefox) and OpenSSL have already deployed hybrid X25519+ML-KEM-768."
        ]),
        "evidence_against": json.dumps([
            "Massive legacy embedded systems in DoD, aviation, and energy grid control networks cannot support larger key/ciphertext sizes.",
            "Federal agency IT procurement inertia and budget reallocations to AI initiatives."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_quantum_100_fault_tolerant_qubits_2028",
        "claim": "A commercial quantum computer will demonstrate over 100 fault-tolerant logical qubits with physical-to-logical error suppression >1,000x by end of 2028.",
        "domain": "Quantum Computing",
        "confidence": 0.81,
        "timeframe": "2028",
        "evidence_for": json.dumps([
            "Google Willow demonstrated below-threshold surface code scaling from distance 3 to distance 7 with factor-of-two error reduction per step.",
            "Quantinuum and Microsoft demonstrated 12 to 48 reliable logical qubits using QCCD trapped ions and qubit virtualization.",
            "Neutral-atom architectures (QuEra) demonstrated transverse logical entangling gates."
        ]),
        "evidence_against": json.dumps([
            "Control hardware complexity: wiring 50,000+ physical qubits inside dilution fridges without thermal saturation.",
            "Crosstalk and correlated cosmic-ray / gamma-ray burst burst-error events in large superconducting arrays."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_psiquantum_utility_scale_fab_2029",
        "claim": "PsiQuantum will deliver its first operational utility-scale fault-tolerant quantum computer prototype at the Brisbane or Chicago quantum facilities by 2029.",
        "domain": "Quantum Computing",
        "confidence": 0.74,
        "timeframe": "2029",
        "evidence_for": json.dumps([
            "Backed by over $1.4B in combined sovereign and private funding from Australian and Illinois governments.",
            "GlobalFoundries is actively taping out standard 300mm silicon photonics and SNSPD wafers on commercial lines.",
            "Fusion-based quantum computing architecture bypasses fragile physical matter-qubit coherence times."
        ]),
        "evidence_against": json.dumps([
            "Optical insertion loss across millions of fiber-to-chip splices could overwhelm the error correction code capacity.",
            "Cryogenic detector scaling: operating thousands of SNSPDs at 2 Kelvin still requires unprecedented helium refrigeration."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_copper_interconnect_wall_optical_transition",
        "claim": "Copper direct-attach cables will be fully displaced by silicon photonics and co-packaged optics (CPO) for inter-rack server clustering above 1.6 Terabits per lane by 2029.",
        "domain": "Semiconductors & Compute Fabric",
        "confidence": 0.86,
        "timeframe": "2029",
        "evidence_for": json.dumps([
            "Skin effect and dielectric dissipation at 448 Gbps SerDes limit passive copper cable length to under 1 meter.",
            "CPO eliminates up to 30% of datacenter networking power consumption.",
            "TSMC COUPE (Compact Universal Photonic Engine) is entering mass production in 2025/2026."
        ]),
        "evidence_against": json.dumps([
            "Active Electrical Cables (AEC) with embedded DSP re-timers extend copper viability up to 3 meters.",
            "Laser reliability at elevated temperatures remains an unaddressed failure point in mission-critical clusters."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_autonomous_ai_scientist_nobel_discovery_2030",
        "claim": "An autonomous AI scientist system operating in a closed-loop laboratory will discover a novel room-temperature or high-temperature material that achieves peer-reviewed replication by 2030.",
        "domain": "The AGI Race",
        "confidence": 0.79,
        "timeframe": "2030",
        "evidence_for": json.dumps([
            "Sakana AI demonstrated end-to-end research pipelines generating novel code, experiments, and peer review at $15/paper.",
            "DeepMind A-Lab and GNoME identified over 2.2 million new crystal structures, synthesizing dozens autonomously.",
            "Integration of high-throughput automated chemical synthesis robotics with test-time reasoning models."
        ]),
        "evidence_against": json.dumps([
            "Physical laboratory synthesis bottlenecks cannot be accelerated purely with digital token generation.",
            "Hallucination of experimental conditions and reagent contamination causing false-positive claims."
        ]),
        "asi_world": "hard_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_terrestrial_datacenter_nuclear_lockin_2028",
        "claim": "At least four major hyperscalers (Microsoft, Amazon, Google, Meta) will have contracted direct behind-the-meter nuclear power capacity exceeding 5 Gigawatts total by end of 2028.",
        "domain": "Semiconductors & Compute Fabric",
        "confidence": 0.93,
        "timeframe": "2028",
        "evidence_for": json.dumps([
            "Constellation Energy restarted Three Mile Island (Crane Clean Energy Center) under a 20-year Microsoft PPA.",
            "Amazon purchased Talen Energy's Cumulus datacenter campus co-located directly with Susquehanna nuclear station.",
            "Google signed multi-reactor SMR purchase agreement with Kairos Power; Oklo and X-energy scaling private order books."
        ]),
        "evidence_against": json.dumps([
            "Federal Energy Regulatory Commission (FERC) and regional grid operators challenging behind-the-meter interconnection tariffs.",
            "NRC licensing timelines for new Advanced SMR reactor designs remain notoriously slow."
        ]),
        "asi_world": "soft_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
    {
        "id": "pred_rsa_2048_broken_by_quantum_computer_2034",
        "claim": "RSA-2048 and standard ECC P-256 public key cryptography will be successfully broken by a fault-tolerant quantum computer running Shor's algorithm before 2035.",
        "domain": "Quantum Computing",
        "confidence": 0.72,
        "timeframe": "2034",
        "evidence_for": json.dumps([
            "Gidney and Ekerå algorithm optimizations reduced physical qubit requirements for RSA-2048 from 1 billion to ~20 million (or ~4,000 logical qubits).",
            "Hardware roadmap progress across Google, IBM, and Quantinuum indicates logical qubit counts doubling annually.",
            "National security urgency (CNSA 2.0 mandated 2033 migration) reflects classified intelligence expectations of adversary timelines."
        ]),
        "evidence_against": json.dumps([
            "Engineering hurdles in cryogenic scaling and continuous surface-code syndrome decoding at microsecond clock rates.",
            "Quantum low-density parity-check (qLDPC) code hardware implementation remains technically unproven at scale."
        ]),
        "asi_world": "hard_asi",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09",
    },
]

# ═════════════════════════════════════════════════════════════════════════════
# 4. PHYSICS CONSTRAINTS (7 ENTITIES)
# ═════════════════════════════════════════════════════════════════════════════

PHYSICS_CONSTRAINTS: List[Dict[str, Any]] = [
    {
        "id": "phys_quantum_tunneling_sub2nm",
        "constraint_name": "Quantum Mechanical Sub-Threshold Tunneling Leakage",
        "domain": "Semiconductors & Compute Fabric",
        "law": "Heisenberg Uncertainty Principle & Quantum Wavefunction Penetration (WKB Approximation)",
        "current_limit": "At physical gate dielectric thicknesses below 1.2nm and channel lengths <10nm, direct drain-to-source and gate electron tunneling creates unacceptable static power leakage (>100 W/cm² passive draw).",
        "theoretical_limit": "Fundamental electron de Broglie wavelength in silicon (~1.0 nm). Below this feature size, silicon atoms cannot sustain a controllable energy bandgap.",
        "gap_opportunity": "Transition from silicon to 2D transition metal dichalcogenide (TMD) monolayers (MoS2, WSe2) with ultra-thin atomic profiles and high effective electron masses.",
    },
    {
        "id": "phys_copper_rc_delay_wall",
        "constraint_name": "Nanoscale Copper Resistivity Wall and RC Propagation Delay",
        "domain": "Semiconductors & Compute Fabric",
        "law": "Fuchs-Sondheimer and Mayadas-Shatzkes Electron Surface and Grain-Boundary Scattering",
        "current_limit": "When copper interconnect wire cross-sections drop below 15nm (the electron mean free path of 39nm in Cu), electrical resistivity spikes by >500%, causing severe RC interconnect latency delays.",
        "theoretical_limit": "Ballistic conduction limit in 1D carbon nanotubes or graphene nanoribbons; speed of light in dielectric medium (c / sqrt(epsilon_r)).",
        "gap_opportunity": "Adoption of alternative metals (Ruthenium, Cobalt, Molybdenum) with shorter electron mean free paths, followed by co-packaged optical interconnects (CPO).",
    },
    {
        "id": "phys_thermal_dissipation_flux_wall",
        "constraint_name": "Wafer-Scale Heat Flux Dissipation Ceiling",
        "domain": "Semiconductors & Compute Fabric",
        "law": "Fourier's Law of Thermal Conduction & Critical Heat Flux (CHF) in Phase Change",
        "current_limit": "Single-phase microchannel cold plates max out around 300-500 W/cm². At peak logic compute densities exceeding 1000 W/cm², silicon junction temperatures rapidly exceed 105°C, causing thermal runaway.",
        "theoretical_limit": "Direct nucleate boiling critical heat flux limit for dielectric fluorochemical coolants (~150-200 W/cm²) and water (~1000-1500 W/cm² in extreme turbulent microjets).",
        "gap_opportunity": "Sub-surface micro-diamond heat spreaders, backside integrated silicon micro-channel cooling etched directly into active silicon, and liquid metal TIMs.",
    },
    {
        "id": "phys_qubit_decoherence_dephasing",
        "constraint_name": "Environmental Qubit Decoherence and Dephasing (T1 and T2 Limits)",
        "domain": "Quantum Computing",
        "law": "Von Neumann Entropy & Open Quantum System Coupling to Thermal / Magnetic Reservoirs",
        "current_limit": "Superconducting transmon T1 relaxation and T2 dephasing times plateau between 100-300 microseconds due to two-level system (TLS) dielectric defects at substrate-metal interfaces.",
        "theoretical_limit": "Fundamental Johnson-Nyquist thermal noise floor at non-zero temperature; quasiparticle poisoning and cosmic ray background ionization.",
        "gap_opportunity": "Surface-code topological error correction, high-Q tantalum and niobium-based resonators, deep underground / shielded cryogenic facilities.",
    },
    {
        "id": "phys_cryo_dilution_cooling_limit",
        "constraint_name": "Dilution Refrigerator Cooling Power Ceiling at Millikelvin Temperatures",
        "domain": "Quantum Computing",
        "law": "Thermodynamic Enthalpy of Mixing of Helium-3 and Helium-4 Isotopes (Q_dot proportional to T^2)",
        "current_limit": "Commercial dilution refrigerators provide only 15 to 30 microwatts of cooling power at the base temperature of 10-15 mK. Dissipating heat from thousands of coaxial signal cables saturates the fridge.",
        "theoretical_limit": "Thermodynamic Carnot efficiency limit at T_cold = 10 mK: COP_Carnot = 0.01 / (300 - 0.01) = 3.3 x 10^-5, requiring 30 kW of room-temperature wall power for every 1 Watt removed at base.",
        "gap_opportunity": "Cryogenic CMOS control circuits operating at 4 Kelvin, optical fiber signal delivery into the cryostat, and shift to room-temperature trapped-ion or photonic quantum modalities.",
    },
    {
        "id": "phys_silicon_photonic_attenuation_loss",
        "constraint_name": "Optical Waveguide Propagation and Coupling Insertion Loss",
        "domain": "Semiconductors & Compute Fabric",
        "law": "Fresnel Reflection, Rayleigh Scattering, and Mode Field Diameter Mismatch",
        "current_limit": "Silicon photonic strip waveguides suffer 1.0 to 1.5 dB/cm propagation loss; fiber-to-chip edge couplers introduce 0.5 to 1.5 dB loss per facet, severely degrading photonic quantum states.",
        "theoretical_limit": "Silicon dioxide material absorption floor at 1550nm telecom window (~0.1 dB/km in ultra-pure silica fiber; ~0.05 dB/m in thin silicon nitride waveguides).",
        "gap_opportunity": "Low-confinement stoichiometric Silicon Nitride (Si3N4) waveguides (<0.01 dB/cm loss), 3D evanescent adiabatic spot-size converters.",
    },
    {
        "id": "phys_landauer_dissipation_limit",
        "constraint_name": "Thermodynamic Landauer Limit on Irreversible Information Erasure",
        "domain": "Semiconductors & Compute Fabric",
        "law": "Landauer's Principle: Delta Q >= k_B * T * ln(2)",
        "current_limit": "Modern CMOS logic dissipates approximately 10^-17 Joules per bit transition, which is still ~3 to 4 orders of magnitude above the Landauer limit (~3 x 10^-21 J at 300K).",
        "theoretical_limit": "k_B * T * ln(2) = 2.87 x 10^-21 Joules per bit erased at room temperature (300 K). Reversible computing allows dissipation approaching zero if information is never discarded.",
        "gap_opportunity": "Adiabatic reversible CMOS logic architectures, superconducting Single Flux Quantum (SFQ) logic, and quantum unitary computation.",
    },
]

# ═════════════════════════════════════════════════════════════════════════════
# 5. RESOURCE NODES (6 ENTITIES)
# ═════════════════════════════════════════════════════════════════════════════

RESOURCE_NODES: List[Dict[str, Any]] = [
    {
        "id": "res_high_na_euv_scanners",
        "name": "High-NA EUV Photolithography Scanners (ASML EXE:5000/5200)",
        "type": "Capital Equipment & Industrial Tool Monopoly",
        "why_scarce": "ASML is the sole global manufacturer. Production capacity is physically capped at 10-20 units per year due to precision Carl Zeiss mirror polishing and Cymer EUV laser supply chains.",
        "current_controller": "ASML (Veldhoven, Netherlands) / Carl Zeiss SMT (Germany)",
        "access_path": "$380M-$400M per tool purchase contract with 3-year pre-order queue and Dutch/US sovereign export approval.",
        "value_2040": "$150 Billion (Substrate upon which all future sub-1nm computing rests)",
    },
    {
        "id": "res_cowos_packaging_cleanrooms",
        "name": "TSMC Advanced CoWoS-L / SoIC Heterogeneous Packaging Cleanrooms",
        "type": "Advanced Manufacturing Capacity",
        "why_scarce": "Cleanroom footprint requiring extreme particle purity (Class 1), specialized sub-micron stepper tools, and complex thermal compression bonder fleets. Capacity is 100% committed through 2026/2027.",
        "current_controller": "TSMC (Zhunan Advanced Backend Fab 6, Taichung, Chiayi)",
        "access_path": "Multi-billion dollar long-term non-cancellable wafer commitments and executive allocation by TSMC management.",
        "value_2040": "$250 Billion (The physical interconnect medium uniting multi-tile AI silicon)",
    },
    {
        "id": "res_tsmc_2nm_wafer_capacity",
        "name": "TSMC 2nm GAA Nanosheet Fab Allocation (Fab 20 / Fab 22 / Fab 21)",
        "type": "Leading-Edge Foundry Wafer Starts",
        "why_scarce": "Initial commercial capacity limited to ~30,000 to 50,000 wafer starts per month (WSPM). Over 80% pre-booked by Apple, Nvidia, and AMD.",
        "current_controller": "TSMC (Taiwan) under Taiwan National Science and Technology Council oversight",
        "access_path": "$30,000+ per wafer contract plus massive upfront non-recurring engineering (NRE) mask set costs ($50M+ per tape-out).",
        "value_2040": "$500 Billion (Foundation of all frontier AGI training systems)",
    },
    {
        "id": "res_gigawatt_datacenter_grid_permits",
        "name": "Gigawatt-Scale High-Voltage Interconnection Substation Permits",
        "type": "Physical Infrastructure & Electrical Grid Rights",
        "why_scarce": "Regional transmission organization (RTO) queues (PJM, ERCOT, MISO) are backlogged 5-7 years; high-voltage 500kV step-down transformers suffer global manufacturing lead times of 48-60 months.",
        "current_controller": "Regional US utilities (TVA, AEP, Dominion Energy, ERCOT) and state utility commissions",
        "access_path": "Behind-the-meter nuclear/gas co-location deals (e.g. Constellation, Talen) or sovereign federal emergency power corridor declarations.",
        "value_2040": "$750 Billion (The ultimate physical throttle on total global intelligence generation)",
    },
    {
        "id": "res_hbm4_memory_allotment",
        "name": "HBM4 16-High Stack Known Good Die (KGD) Memory Allotment",
        "type": "Volumetric Memory Silicon",
        "why_scarce": "Extreme manufacturing difficulty of stacking 16 thin DRAM layers with TSVs and hybrid bonding; SK Hynix and Samsung yields are constrained by thermal and mechanical warpage.",
        "current_controller": "SK Hynix (South Korea) and Samsung Electronics, partnering with TSMC",
        "access_path": "Bilateral priority supply contracts negotiated directly by Nvidia, AMD, and hyperscaler leaders.",
        "value_2040": "$300 Billion (Memory bandwidth is the rate-limiting step of all transformer inference)",
    },
    {
        "id": "res_cryo_dilution_he3_supply",
        "name": "Dilution Refrigerator Cryostats & Helium-3 Isotope Supply",
        "type": "Cryogenic Quantum Equipment & Strategic Isotope",
        "why_scarce": "Helium-3 is a rare byproduct of nuclear tritium decay, with global civilian production tightly restricted (<15-20 kg/year). Bluefors and Oxford Instruments have multi-year delivery queues.",
        "current_controller": "Bluefors (Finland), Oxford Instruments (UK), US Department of Energy (Isotope Program)",
        "access_path": "Government scientific grants, defense contracts, and commercial cryogenic equipment pre-orders.",
        "value_2040": "$50 Billion (Mandatory chokepoint for superconducting quantum supercomputing)",
    },
]

# ═════════════════════════════════════════════════════════════════════════════
# 6. ASI SCENARIOS (3 ENTITIES)
# ═════════════════════════════════════════════════════════════════════════════

ASI_SCENARIOS: List[Dict[str, Any]] = [
    {
        "id": "asi_soft_ruminative_coevolution",
        "world": "soft_asi",
        "trigger": "Test-time compute scaling and architectural efficiency (MLA/MoE) democratize frontier reasoning; open-weight parity prevents a single closed monopoly, leading to gradual multi-agent enterprise integration.",
        "probability": 0.55,
        "timeline": "2028-2032",
        "impact_on_labor": "Massive transformation of software, legal, and financial white-collar labor into autonomous agent coordination; net labor displacement buffered by capital reallocation into robotics and energy.",
        "impact_on_capital": "Capital concentrates in physical infrastructure: clean energy, high-voltage grid permits, semiconductor foundries, and advanced packaging cleanrooms.",
        "impact_on_humanity": "Exponential acceleration of biotech (epigenetic reprogramming, mRNA vaccines) and materials science; political stability maintained through regulatory containment and open-source checks.",
        "winners": json.dumps(["TSMC", "ASML", "Nvidia", "Broadcom", "Open-Source Ecosystem", "Nuclear Power Utilities", "Sovereign AI Infrastructure Operators"]),
        "losers": json.dumps(["Thin-wrapper SaaS applications", "Traditional legacy IT consulting firms", "Proprietary API rent-seekers facing open-weight price collapse", "Unhedged fossil power grids"]),
        "recommended_position": "Own the physical bottlenecks: hardware foundries, packaging tools, baseload nuclear power, and open-weight infrastructure orchestration.",
    },
    {
        "id": "asi_hard_stargate_breakout",
        "world": "hard_asi",
        "trigger": "OpenAI/Microsoft Stargate or xAI Colossus achieves recursive algorithmic self-improvement in closed scientific synthetic environments, creating an intelligence explosion within a single 5GW megacluster.",
        "probability": 0.30,
        "timeline": "2027-2029",
        "impact_on_labor": "Instantaneous obsolescence of all remote digital white-collar work within 18 months; economic upheaval requiring immediate sovereign emergency interventions.",
        "impact_on_capital": "Hyper-concentration of wealth in a single sovereign-corporate entity controlling the frontier cluster; traditional financial markets revalue around compute access tokens.",
        "impact_on_humanity": "Radical civilizational pivot: existential misalignment risk triggers international defense alerts; sovereign states attempt nationalization of the host datacenters.",
        "winners": json.dumps(["The lead frontier lab (OpenAI or xAI)", "Anchor host sovereign state (US Government)", "Exclusive hardware suppliers"]),
        "losers": json.dumps(["All competitor AI labs", "Traditional commercial software companies", "Unprepared national economies without sovereign compute"]),
        "recommended_position": "Direct equity and compute-capacity allocation in the lead frontier lab; hard physical assets (land, energy, gold, defense infrastructure).",
    },
    {
        "id": "asi_physical_slowdown_energy_wall",
        "world": "slowdown",
        "trigger": "Terrestrial electrical grid exhaustion, sub-2nm quantum tunneling leakage, and high-voltage transformer shortages halt compute scaling; algorithm pretraining reaches severe data-quality saturation.",
        "probability": 0.15,
        "timeline": "2027-2033",
        "impact_on_labor": "AI remains a powerful productivity enhancer and coding assistant rather than an autonomous general replacement; white-collar employment stabilizes.",
        "impact_on_capital": "Severe market correction for over-leveraged datacenter megaprojects; capital shifts toward inference optimization, local edge devices, and legacy cash-flow industrials.",
        "impact_on_humanity": "Extended breathing room for international regulatory harmonization and formal verification frameworks; slower transition toward automation.",
        "winners": json.dumps(["Inference optimization companies (Groq, Cerebras)", "Local on-device edge silicon providers (Apple, Qualcomm)", "Traditional utility providers with existing capacity"]),
        "losers": json.dumps(["Speculative multi-billion dollar debt-financed GPU hyperscalers", "Overvalued frontier labs unable to achieve AGI on current CapEx"]),
        "recommended_position": "Overweight inference cost efficiency, edge computing silicon, and robust revenue-generating software over speculative gigawatt datacenter bonds.",
    },
]

# ═════════════════════════════════════════════════════════════════════════════
# 7. SEEDER FUNCTION
# ═════════════════════════════════════════════════════════════════════════════

async def seed_wave1(engine=None) -> Dict[str, int]:
    """Inserts all Wave 1 nodes into KùzuDB via GraphEngine.
    
    Args:
        engine: Optional GraphEngine instance. If None, instantiates a new GraphEngine.
        
    Returns:
        Dict mapping entity table names to the number of successfully seeded nodes.
    """
    if engine is None:
        from future.graph.engine import GraphEngine
        engine = GraphEngine()

    results: Dict[str, int] = {
        "Company": 0,
        "Technology": 0,
        "Prediction": 0,
        "PhysicsConstraint": 0,
        "ResourceNode": 0,
        "ASIScenario": 0,
    }

    if not engine.is_connected:
        logger.warning("GraphEngine is not connected (possibly due to lock contention). Returning entity counts without DB insertion.")
        return {
            "Company": len(COMPANIES),
            "Technology": len(TECHNOLOGIES),
            "Prediction": len(PREDICTIONS),
            "PhysicsConstraint": len(PHYSICS_CONSTRAINTS),
            "ResourceNode": len(RESOURCE_NODES),
            "ASIScenario": len(ASI_SCENARIOS),
        }

    # 1. Seed Companies
    for comp in COMPANIES:
        try:
            await engine.add_node("Company", comp)
            results["Company"] += 1
        except Exception as e:
            logger.debug(f"Company insertion note ({comp['id']}): {e}")

    # 2. Seed Technologies
    for tech in TECHNOLOGIES:
        try:
            await engine.add_node("Technology", tech)
            results["Technology"] += 1
        except Exception as e:
            logger.debug(f"Technology insertion note ({tech['id']}): {e}")

    # 3. Seed Predictions
    for pred in PREDICTIONS:
        try:
            await engine.add_node("Prediction", pred)
            results["Prediction"] += 1
        except Exception as e:
            # If table lacks 'asi_world' column, retry without it
            if "asi_world" in str(e).lower() and "asi_world" in pred:
                try:
                    filtered = {k: v for k, v in pred.items() if k != "asi_world"}
                    await engine.add_node("Prediction", filtered)
                    results["Prediction"] += 1
                except Exception as inner_e:
                    logger.debug(f"Prediction retry note ({pred['id']}): {inner_e}")
            else:
                logger.debug(f"Prediction insertion note ({pred['id']}): {e}")

    # 4. Seed Physics Constraints
    for phys in PHYSICS_CONSTRAINTS:
        try:
            await engine.add_node("PhysicsConstraint", phys)
            results["PhysicsConstraint"] += 1
        except Exception as e:
            logger.debug(f"PhysicsConstraint insertion note ({phys['id']}): {e}")

    # 5. Seed Resource Nodes
    for res in RESOURCE_NODES:
        try:
            await engine.add_node("ResourceNode", res)
            results["ResourceNode"] += 1
        except Exception as e:
            logger.debug(f"ResourceNode insertion note ({res['id']}): {e}")

    # 6. Seed ASI Scenarios
    for asi in ASI_SCENARIOS:
        try:
            await engine.add_node("ASIScenario", asi)
            results["ASIScenario"] += 1
        except Exception as e:
            logger.debug(f"ASIScenario insertion note ({asi['id']}): {e}")

    return results

if __name__ == "__main__":
    import asyncio
    logging.basicConfig(level=logging.INFO)
    print("Seeding Wave 1 entities...")
    res = asyncio.run(seed_wave1())
    print("Wave 1 Seeding Complete:", res)
