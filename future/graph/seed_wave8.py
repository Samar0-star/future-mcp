"""Wave 8 Seed Data for Future OS Knowledge Graph.

Covers:
1. Frontier AI Private Capital, Tender Offers & $1T CapEx Sprint (OpenAI, Anthropic, xAI, Hyperscaler Ledgers)
2. Advanced Semiconductor Foundry Economics, TSMC N2 GAA Yields, Intel 18A PowerVia, High-NA EUV & CoWoS
3. The Hyperscaler Grid War: PJM $329.17 Price Caps, Susquehanna FERC Precedent, Loudoun County & ERCOT Queues
4. Open-Weight Frontier Distillation, vLLM / SGLang Architectures, and the 80% API Price Collapse

Includes:
- 10 Company / Foundry / Utility nodes
- 10 Technology nodes
- 6 Prediction nodes
- 5 PhysicsConstraint nodes
- 5 ResourceNode nodes
- 3 ASIScenario nodes
- 40+ Cross-domain relationship edges
- seed_wave8(engine) async function to insert all entities into KùzuDB.
"""

from __future__ import annotations

import logging
from typing import Any, Dict, List

logger = logging.getLogger(__name__)

# =============================================================================
# 1. COMPANIES, FOUNDRIES & REGIONAL OPERATORS (10 ENTITIES)
# =============================================================================

COMPANIES: List[Dict[str, Any]] = [
    {
        "id": "comp_pjm_interconnection",
        "name": "PJM Interconnection",
        "domain": "Energy: Fusion & Fission",
        "vision": "Coordinate the movement of wholesale electricity in all or parts of 13 states and DC, managing the world's highest datacenter power load.",
        "infrastructure_layer": "Regional Transmission Organization & Wholesale Capacity Market",
        "monopoly_vector": "Base Residual Auction (BRA) Capacity Pricing & Interconnection Clearinghouse",
        "moat_type": "Federal regulatory jurisdiction (FERC Order 888), 180,000+ MW regional peak management, non-bypassable tariff authority",
        "founder_leverage": "Manu Asthana regulatory administration and grid reliability stewardship across Mid-Atlantic",
        "terafab_relationship": "Clearing wholesale capacity for over 65% of global hyperscaler AI datacenter campuses",
        "capital_path": "Non-profit RTO managing multi-billion-dollar annual wholesale capacity settlements",
        "asi_survival": "High - Regulatory gatekeeper controlling physical power access for Western AI megaclusters",
        "created_at": "2026-09",
    },
    {
        "id": "comp_ercot_texas",
        "name": "Electric Reliability Council of Texas (ERCOT)",
        "domain": "Energy: Fusion & Fission",
        "vision": "Manage the flow of electric power to 26 million Texas customers, representing 90 percent of the state's electric load.",
        "infrastructure_layer": "Independent Regional Transmission Grid & Nodal Energy Market",
        "monopoly_vector": "Intrastate Texas Power Grid Autonomy & 474 GW Interconnection Queue",
        "moat_type": "Exemption from FERC federal jurisdiction, rapid merchant generation interconnection, Permian Basin energy integration",
        "founder_leverage": "Pablo Vegas grid reliability management and large-load connection governance",
        "terafab_relationship": "Processing over 420 GW of datacenter and high-density compute interconnection requests",
        "capital_path": "Independent system operator regulated by Public Utility Commission of Texas (PUCT)",
        "asi_survival": "High - Primary US haven for deregulated merchant power generation and gigawatt AI campuses",
        "created_at": "2026-09",
    },
    {
        "id": "comp_talen_susquehanna",
        "name": "Talen Energy (Susquehanna Nuclear)",
        "domain": "Next-Gen Nuclear: Fission & SMRs",
        "vision": "Power the digital future with reliable, carbon-free baseload energy from large-scale commercial nuclear assets.",
        "infrastructure_layer": "Firm Nuclear Baseload Generation & Datacenter Co-Location",
        "monopoly_vector": "Susquehanna 2,494 MW Nuclear Station & Amazon 1,920 MW Long-Term PPA",
        "moat_type": "2,494 MWe dual-unit boiling water reactor (BWR), direct behind-the-meter bus connection, $805M PJM capacity revenue",
        "founder_leverage": "Mac McFarland commercial power structuring and nuclear merchant asset leadership",
        "terafab_relationship": "Direct power supplier to Amazon Web Services (AWS) Cumulus datacenter campus through 2042",
        "capital_path": "Public (NASDAQ: TLN), post-reorganization independent power producer",
        "asi_survival": "Critical - Prototypical provider of zero-carbon firm gigawatt power for frontier AI labs",
        "created_at": "2026-09",
    },
    {
        "id": "comp_dominion_loudoun",
        "name": "Dominion Energy (Data Center Alley)",
        "domain": "Energy: Fusion & Fission",
        "vision": "Safely deliver reliable, affordable, and clean energy to the world's dense computing corridor in Northern Virginia.",
        "infrastructure_layer": "High-Voltage Transmission Corridors & Regulated Electric Utility",
        "monopoly_vector": "Northern Virginia 500kV Transmission Corridor Monopoly",
        "moat_type": "Regulated utility franchise in Loudoun and Fairfax counties, $40B+ transmission rate base, Virginia SCC rate structure",
        "founder_leverage": "Robert Blue utility capital execution and multi-gigawatt grid infrastructure expansion",
        "terafab_relationship": "Supplying electricity to over 30 million square feet of hyperscaler datacenter facilities",
        "capital_path": "Public (NYSE: D, $45B+ market capitalization)",
        "asi_survival": "High - Monopoly utility physical chokepoint for the primary global internet routing node",
        "created_at": "2026-09",
    },
    {
        "id": "comp_asml_high_na",
        "name": "ASML (High-NA EUV Lithography)",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Enable the semiconductor industry to create smaller, faster, and more energy-efficient microchips via extreme ultraviolet lithography.",
        "infrastructure_layer": "Leading-Edge Photolithography Equipment & Optics",
        "monopoly_vector": "0.55 NA High-NA EUV Twinscan EXE Monopolistic Dominance",
        "moat_type": "100% global market monopoly on High-NA EUV lithography systems ($380M/tool), Zeiss precision mirror optics",
        "founder_leverage": "Christophe Fouquet technical leadership and Dutch-American geopolitical positioning",
        "terafab_relationship": "Sole equipment supplier capable of printing sub-10nm critical dimensions for Intel, TSMC, and Samsung",
        "capital_path": "Public (NASDAQ: ASML, $350B+ market capitalization)",
        "asi_survival": "Critical - Hardware lithography foundation without which leading-edge silicon scaling halts",
        "created_at": "2026-09",
    },
    {
        "id": "comp_tsmc_cowos",
        "name": "TSMC Advanced Packaging (CoWoS)",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Provide the world's most advanced chiplet packaging solutions to power high-performance AI supercomputing clusters.",
        "infrastructure_layer": "Heterogeneous Chiplet Integration & Advanced Packaging",
        "monopoly_vector": "CoWoS-L Organic Interposer & Silicon Bridge Integration Hegemony",
        "moat_type": "125,000–130,000 wafers/month packaging capacity sold out through 2026, deep proprietary integration with Nvidia/Apple",
        "founder_leverage": "C.C. Wei integrated foundry-packaging strategy and high-yield operational velocity",
        "terafab_relationship": "Exclusive packaging foundry for Nvidia GB200, B200 Ultra, and Rubin AI accelerators",
        "capital_path": "Core operating division of TSMC (NYSE: TSM, $1T+ market capitalization)",
        "asi_survival": "Critical - The physical throughput chokepoint determining global AI accelerator delivery volume",
        "created_at": "2026-09",
    },
    {
        "id": "comp_intel_foundry_18a",
        "name": "Intel Foundry (18A & PowerVia)",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Regain process leadership and deliver high-performance, resilient manufacturing capacity as the world's leading Western systems foundry.",
        "infrastructure_layer": "Western Leading-Edge Semiconductor Fabrication & Packaging",
        "monopoly_vector": "PowerVia Backside Power Delivery & High-NA EUV Pioneer Deployment",
        "moat_type": "First-mover commercial deployment of backside power delivery (PowerVia), US CHIPS Act $8.5B direct grants, Ohio/Oregon fabs",
        "founder_leverage": "Pat Gelsinger engineering-driven foundry comeback strategy and US defense alignment",
        "terafab_relationship": "Manufacturing custom AI accelerators for Microsoft Azure and Amazon Web Services",
        "capital_path": "Independent operating subsidiary within Intel Corporation (NASDAQ: INTC)",
        "asi_survival": "High - Strategic Western sovereign hedge against East Asian geopolitical supply chain disruptions",
        "created_at": "2026-09",
    },
    {
        "id": "comp_vllm_sglang_consortium",
        "name": "vLLM & SGLang Open Inference Consortium",
        "domain": "The AGI Race",
        "vision": "Maximize GPU inference efficiency and minimize latency for open-weight foundation models through PagedAttention and RadixAttention.",
        "infrastructure_layer": "Open-Source High-Throughput Inference Engines & Memory Managers",
        "monopoly_vector": "RadixAttention KV Cache Reuse & PagedAttention Virtualization Standards",
        "moat_type": "Universal industry adoption (Nvidia, AMD, Cloudflare, enterprise self-hosters), 60–70% TCO reduction over proprietary APIs",
        "founder_leverage": "UC Berkeley LMSYS / Sky Computing Lab technical lineage and viral developer mindshare",
        "terafab_relationship": "Direct software optimization layer extracting maximum FLOP efficiency from modern GPU/XPU clusters",
        "capital_path": "Open-source foundations backed by venture-backed commercial hosting entities",
        "asi_survival": "High - The software runtime enabling decentralized, private AI inference across global compute",
        "created_at": "2026-09",
    },
    {
        "id": "comp_qwen_alibaba_cloud",
        "name": "Qwen / Alibaba Cloud AI",
        "domain": "The AGI Race",
        "vision": "Build the world's most versatile, high-capability open-weight model family and cloud intelligence infrastructure.",
        "infrastructure_layer": "Open-Weight Foundation Models & Enterprise Cloud Ecosystem",
        "monopoly_vector": "Qwen 2.5/3.8 Comprehensive Open Model Matrix (Base, Coder, Math, Max)",
        "moat_type": "Largest open-weight developer adoption on Hugging Face, extensive multilingual pre-training corpora, Alibaba cloud compute",
        "founder_leverage": "Eddie Wu Alibaba Cloud infrastructure alignment and aggressive open-source distribution strategy",
        "terafab_relationship": "Deployed across Alibaba Cloud data center clusters in China, Southeast Asia, and Europe",
        "capital_path": "Corporate division of Alibaba Group (NYSE: BABA)",
        "asi_survival": "High - The foundational open-weight base model for global research and enterprise fine-tuning",
        "created_at": "2026-09",
    },
    {
        "id": "comp_scale_ai_defense",
        "name": "Scale AI (Federal Defense Data Engine)",
        "domain": "Defense, Dual-Use & Autonomous Weapons",
        "vision": "Power the AI development pipeline for frontier labs and national security enterprises with high-quality human and synthetic data.",
        "infrastructure_layer": "Data Curation, RLHF Annotation & Defense Evaluation Platforms",
        "monopoly_vector": "Donovan National Security Platform & Frontier RLHF Curation Contracts",
        "moat_type": "US Chief Digital and Artificial Intelligence Office (CDAO) prime contracts, $14B+ valuation mark, Meta/Amazon backing",
        "founder_leverage": "Alexandr Wang defense realpolitik alignment and elite executive execution",
        "terafab_relationship": "Supplying fine-tuning datasets and evaluation harnesses for OpenAI, Anthropic, and DoD models",
        "capital_path": "Private ($14B valuation, backed by Accel, Founders Fund, Meta, Amazon)",
        "asi_survival": "High - Critical data refinement engine enabling models to cross from raw pre-training to reasoning",
        "created_at": "2026-09",
    },
]

# =============================================================================
# 2. ENABLING TECHNOLOGIES (10 ENTITIES)
# =============================================================================

TECHNOLOGIES: List[Dict[str, Any]] = [
    {
        "id": "tech_gaa_nanosheet_2nm",
        "name": "Gate-All-Around (GAA) Nanosheet 2nm Architecture",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 8,
        "description": "Transistor architecture replacing FinFET with horizontally stacked nanosheets surrounded on all four sides by the gate material.",
        "physical_bottleneck": "Nanosheet release etch precision and bottom dielectric isolation (BDI) leakage currents",
        "capital_bottleneck": "Extreme fab tool suite CapEx ($20B+ per 50,000 WPM fab line)",
        "when_mature": "2026-2027",
        "who_owns_it": "TSMC (N2), Intel (RibbonFET), Samsung (MBCFET)",
        "opportunity_gap": "Complementary FET (CFET) stacking nFET and pFET vertically for 1nm nodes",
        "asi_acceleration": "Delivers 10–15% performance improvement and 25–30% power reduction for next-gen AI accelerators",
    },
    {
        "id": "tech_powervia_backside_power",
        "name": "PowerVia Backside Power Delivery Network",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 8,
        "description": "Routing power rails beneath the active silicon layer rather than through frontside metal interconnects, eliminating signal resistance.",
        "physical_bottleneck": "Nano-through-silicon via (NTSV) overlay alignment and extreme wafer thinning (<5 microns)",
        "capital_bottleneck": "Specialized wafer-to-carrier temporary bonding and debonding equipment",
        "when_mature": "2025-2026",
        "who_owns_it": "Intel Foundry (PowerVia), TSMC (A16 Super Power Rail)",
        "opportunity_gap": "Integration of backside decoupling capacitors and micro-thermal dissipators",
        "asi_acceleration": "Provides up to 20% area scaling advantage and higher clock frequencies for AI processors",
    },
    {
        "id": "tech_high_na_euv_litho",
        "name": "High-NA EUV 0.55 NA Anamorphic Lithography",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 7,
        "description": "Extreme ultraviolet lithography utilizing 0.55 numerical aperture anamorphic optics to resolve features down to 8nm pitch in a single exposure.",
        "physical_bottleneck": "Anamorphic reticle magnification requiring stitching for dies >400 mm², sub-1.5nm overlay errors",
        "capital_bottleneck": "$380M tool acquisition cost and specialized 500kW extreme-power EUV drive lasers",
        "when_mature": "2027-2029",
        "who_owns_it": "ASML (Twinscan EXE:5000/5200)",
        "opportunity_gap": "Direct single-exposure patterning eliminating complex multi-patterning mask stacks",
        "asi_acceleration": "Extends Moore's Law density scaling into the sub-2nm and angstrom regime (A14/A10)",
    },
    {
        "id": "tech_cowos_l_packaging",
        "name": "CoWoS-L Organic Interposer & Silicon Bridge Advanced Packaging",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 9,
        "description": "2.5D packaging utilizing organic substrates with embedded passive Local Silicon Interconnect (LSI) bridges to connect compute dies to HBM.",
        "physical_bottleneck": "Warpage induced by Coefficient of Thermal Expansion (CTE) mismatch between silicon and organic layers",
        "capital_bottleneck": "Sub-micron RDL (redistribution layer) cleanroom tooling and dedicated test handling cells",
        "when_mature": "2025-2026",
        "who_owns_it": "TSMC",
        "opportunity_gap": "Expansion to 5.5x reticle sizes supporting monolithic-equivalent multi-kilowatt AI clusters",
        "asi_acceleration": "Enables multi-die AI processors (Nvidia GB200, B200 Ultra) to function as a single logical GPU",
    },
    {
        "id": "tech_hbm4_16high_logic_base",
        "name": "HBM4 16-High Stack with 2048-Bit Logic Base Die",
        "domain": "Semiconductors & Compute Fabric",
        "trl": 7,
        "description": "Fourth-generation high-bandwidth memory utilizing 16 stacked DRAM dies on an advanced logic base die with a 2048-bit wide interface.",
        "physical_bottleneck": "Through-silicon via (TSV) micro-bump pitch scaling (<25 microns) and thermal dissipation in 16-high stacks",
        "capital_bottleneck": "Hybrid bonding copper-to-copper direct interconnect capital equipment",
        "when_mature": "2026-2027",
        "who_owns_it": "SK Hynix, Samsung Electronics, Micron Technology",
        "opportunity_gap": "Embedding in-memory compute (PIM) directly within the HBM4 logic base die",
        "asi_acceleration": "Delivers over 2.0 TB/s bandwidth per stack, eliminating the memory wall for large-scale reasoning models",
    },
    {
        "id": "tech_radix_attention_kv_reuse",
        "name": "RadixAttention Dynamic Tree Prefix Cache Reuse",
        "domain": "The AGI Race",
        "trl": 9,
        "description": "Inference optimization maintaining a radix tree of Key-Value cache pages in GPU memory to enable zero-overhead prefix sharing across agent tool calls.",
        "physical_bottleneck": "GPU VRAM memory capacity limits and LRU cache eviction thrashing under high concurrency",
        "capital_bottleneck": "Specialized CUDA kernel software engineering talent for dynamic memory management",
        "when_mature": "2025-2026",
        "who_owns_it": "SGLang Team (UC Berkeley LMSYS) / Open-Source",
        "opportunity_gap": "Cross-GPU distributed radix tree caching across multi-node inference clusters",
        "asi_acceleration": "Accelerates multi-step agentic reasoning loops by up to 5x while slashing inference latency",
    },
    {
        "id": "tech_paged_attention_continuous_batch",
        "name": "PagedAttention Virtual Memory Block KV Allocation",
        "domain": "The AGI Race",
        "trl": 9,
        "description": "Memory management algorithm inspired by OS virtual memory paging, partitioning KV cache into non-contiguous physical blocks to eliminate fragmentation.",
        "physical_bottleneck": "Memory bus transaction overhead and lookup table indirection latency",
        "capital_bottleneck": "None (Standard open-source runtime software)",
        "when_mature": "2024-2026",
        "who_owns_it": "vLLM Foundation / Open-Source",
        "opportunity_gap": "Hardware-accelerated memory page table traversal embedded in next-gen GPU memory controllers",
        "asi_acceleration": "Enables 4x higher throughput and near-zero memory waste on high-concurrency LLM serving",
    },
    {
        "id": "tech_fp8_speculative_decoding",
        "name": "FP8 Mixed-Precision Speculative Decoding Acceleration",
        "domain": "The AGI Race",
        "trl": 8,
        "description": "Running a small, fast draft model in FP8 to propose multiple candidate tokens verified in parallel by a larger target reasoning model.",
        "physical_bottleneck": "Draft-target acceptance rate degradation on complex non-deterministic creative workflows",
        "capital_bottleneck": "Memory footprint required to host draft and target models concurrently in GPU VRAM",
        "when_mature": "2025-2026",
        "who_owns_it": "Open-Source Community, DeepSeek, Nvidia TensorRT-LLM",
        "opportunity_gap": "Self-speculative decoding utilizing early-exit transformer layers within the same model",
        "asi_acceleration": "Doubles decoding speeds on frontier models without sacrificing mathematical precision",
    },
    {
        "id": "tech_btm_nuclear_co_location",
        "name": "Behind-the-Meter Direct Nuclear Busbar Co-Location",
        "domain": "Next-Gen Nuclear: Fission & SMRs",
        "trl": 7,
        "description": "Direct electrical interconnection between nuclear reactor generators and datacenter power distribution units, bypassing transmission lines.",
        "physical_bottleneck": "Reactor station blackout safety margins, off-site power back-feed requirements, and cooling heat loads",
        "capital_bottleneck": "Complex regulatory structuring (FERC Interconnection Service Agreements, NRC licensing reviews)",
        "when_mature": "2026-2028",
        "who_owns_it": "Talen Energy, Constellation Energy, Amazon Web Services",
        "opportunity_gap": "Co-locating advanced heat exchangers to utilize nuclear thermal output for absorption chilling",
        "asi_acceleration": "Supplies 1,000+ MW of zero-carbon baseload electricity with zero public grid line congestion",
    },
    {
        "id": "tech_pjm_reliability_backstop",
        "name": "PJM Reliability Backstop Procurement Mechanism",
        "domain": "Energy: Fusion & Fission",
        "trl": 8,
        "description": "Regulatory capacity mechanism ensuring large datacenter loads fund dedicated generation or face automated emergency curtailment.",
        "physical_bottleneck": "Transmission switching speed and automated industrial load-shedding telemetry (<100ms)",
        "capital_bottleneck": "Bilateral capacity reservation capital commitments ($300k+/MW-year)",
        "when_mature": "2025-2027",
        "who_owns_it": "PJM Interconnection / FERC Regulated",
        "opportunity_gap": "Automated demand-response software dynamically shifting AI batch training workloads during grid stress",
        "asi_acceleration": "Prevents catastrophic regional blackouts while accommodating massive AI datacenter load growth",
    },
]

# =============================================================================
# 3. EMPIRICAL PREDICTIONS (6 ENTITIES)
# =============================================================================

PREDICTIONS: List[Dict[str, Any]] = [
    {
        "id": "pred_pjm_capacity_price_329",
        "claim": "PJM capacity clearing prices will remain pinned near the FERC ceiling ($329.17/MW-day) through 2028 due to structural datacenter load growth.",
        "domain": "Energy: Fusion & Fission",
        "confidence": 0.90,
        "timeframe": "2026-2028",
        "evidence_for": "Over 12,000 MW of retired coal, 48-month transformer lead times, and hyperscaler bilateral PPA demand.",
        "evidence_against": "Rapid deployment of behind-the-meter merchant gas peakers and aggressive utility demand-response mandates.",
        "resolved": False,
        "resolution": "Confirmed by 2026/2027 PJM Base Residual Auction results clearing at $329.17/MW-day cap",
        "created_at": "2026-09",
    },
    {
        "id": "pred_tsmc_n2_100k_wpm",
        "claim": "TSMC will achieve a run-rate of 100,000 2nm (N2) wafers per month by end of 2026 across Fab 20 and Fab 22.",
        "domain": "Semiconductors & Compute Fabric",
        "confidence": 0.85,
        "timeframe": "2026",
        "evidence_for": "Aggressive cleanroom tool move-in at Kaohsiung and Hsinchu, D0 defect density tracking ahead of N3.",
        "evidence_against": "Taiwan earthquake seismic risks, cleanroom power constraints, and $30k wafer customer adoption hesitation.",
        "resolved": False,
        "resolution": "Tracking TSMC quarterly commercial production reports",
        "created_at": "2026-09",
    },
    {
        "id": "pred_intel_18a_commercial_parity",
        "claim": "Intel 18A will achieve performance-per-watt parity with TSMC N2 on client processors, establishing Intel as a viable secondary foundry.",
        "domain": "Semiconductors & Compute Fabric",
        "confidence": 0.75,
        "timeframe": "2025-2027",
        "evidence_for": "PowerVia backside power delivery reducing IR drop, Panther Lake HVM execution, High-NA EUV R&D learning curve.",
        "evidence_against": "Historical packaging yield delays, IFS gross margin dilution, and external customer qualification friction.",
        "resolved": False,
        "resolution": "Pending third-party silicon benchmarking of Panther Lake and IFS external tape-outs",
        "created_at": "2026-09",
    },
    {
        "id": "pred_self_host_crossover_15m",
        "claim": "For enterprise AI workloads exceeding 15 million tokens per day, self-hosting open-weight models lowers TCO by over 60% compared to closed APIs.",
        "domain": "The AGI Race",
        "confidence": 0.95,
        "timeframe": "2025-2027",
        "evidence_for": "SGLang RadixAttention cache reuse, vLLM PagedAttention throughput, and FP8 quantization collapsing hardware costs.",
        "evidence_against": "Rapid proprietary API price-slashing by OpenAI and Google, enterprise reluctance to manage MLOps clusters.",
        "resolved": False,
        "resolution": "Validated by widespread enterprise migration to dedicated on-prem and private cloud inference clusters",
        "created_at": "2026-09",
    },
    {
        "id": "pred_api_pricing_sub_dollar",
        "claim": "Frontier-class reasoning model API pricing will decline permanently below $0.50 per million tokens by late 2027.",
        "domain": "The AGI Race",
        "confidence": 0.90,
        "timeframe": "2026-2027",
        "evidence_for": "DeepSeek V4-Flash and Qwen open-weight price ceilings, Multi-Head Latent Attention, and hardware inference efficiency.",
        "evidence_against": "Monopolistic consolidation by closed labs, export controls on advanced GPUs creating artificial inference scarcity.",
        "resolved": False,
        "resolution": "Tracking published commercial API rate cards across major providers",
        "created_at": "2026-09",
    },
    {
        "id": "pred_ercot_phantom_queue_purge",
        "claim": "Texas PUCT and ERCOT capital-commitment audits will purge over 200 GW of speculative datacenter queue requests by 2027.",
        "domain": "Energy: Fusion & Fission",
        "confidence": 0.85,
        "timeframe": "2026-2027",
        "evidence_for": "August 2026 audit regulations mandating non-refundable earnest money ($100k/MW) and long-lead equipment proof.",
        "evidence_against": "Developers securing speculative venture funding to maintain queue position for asset flip sales.",
        "resolved": False,
        "resolution": "Tracking ERCOT monthly interconnection queue cancellation reports",
        "created_at": "2026-09",
    },
]

# =============================================================================
# 4. PHYSICS CONSTRAINTS (5 ENTITIES)
# =============================================================================

PHYSICS_CONSTRAINTS: List[Dict[str, Any]] = [
    {
        "id": "phys_cowos_cte_mismatch",
        "constraint_name": "Coefficient of Thermal Expansion (CTE) Mismatch in Advanced Packaging",
        "domain": "Semiconductors & Compute Fabric",
        "law": "Delta L = L_0 * alpha * Delta T; differential thermal expansion rates between silicon (2.6 ppm/K) and organic substrates (15 ppm/K).",
        "current_limit": "Warpage causes micro-bump solder bridging and delamination across packages exceeding 3x reticle size.",
        "theoretical_limit": "Bounded by fundamental material lattice expansion coefficients during thermal thermal cycling (-40°C to 125°C).",
        "gap_opportunity": "Low-CTE glass interposers (3–4 ppm/K) and molded underfills with specialized silica nanoparticle doping.",
    },
    {
        "id": "phys_high_na_depth_of_focus",
        "constraint_name": "Rayleigh Depth of Focus (DoF) Compression in High-NA EUV",
        "domain": "Semiconductors & Compute Fabric",
        "law": "Depth of Focus: DoF = k_2 * (lambda / NA^2); quadratic reduction in focal depth with increasing numerical aperture.",
        "current_limit": "High-NA EUV (0.55 NA) compresses focal depth to under 20nm, requiring extreme photoresist thinning (<25nm).",
        "theoretical_limit": "Fundamental diffraction limit; photoresist collapse occurs if aspect ratio exceeds 2:1 on thin films.",
        "gap_opportunity": "Metal-oxide photoresists (Inpria) and atomic layer deposition (ALD) hardmasks resistant to line-collapse.",
    },
    {
        "id": "phys_500kv_conductor_thermal_sag",
        "constraint_name": "Transmission Line Conductor Ampacity & Thermal Sag",
        "domain": "Energy: Fusion & Fission",
        "law": "Joule Heating Q = I^2 * R; conductor thermal expansion causing physical catenary sag violating ground clearance safety limits.",
        "current_limit": "Dominion Energy 500kV corridors capped at ~3,000 Amperes per circuit under ambient 35°C summer conditions.",
        "theoretical_limit": "Conductor annealing temperature (95°C for ACSR aluminum); exceeding causes permanent tensile elongation.",
        "gap_opportunity": "Advanced composite core conductors (ACCC) with carbon-fiber cores doubling ampacity with zero sag.",
    },
    {
        "id": "phys_evaporative_water_chiller_loss",
        "constraint_name": "Latent Heat of Water Vaporization & Datacenter Consumptive Loss",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "law": "Thermodynamics of evaporative cooling: Latent heat Delta H_vap = 2,260 kJ/kg (~0.63 kWh of heat removed per liter evaporated).",
        "current_limit": "1 GW datacenter consumes ~15–25 million liters of potable municipal water per day during peak summer operations.",
        "theoretical_limit": "Thermodynamic heat rejection to ambient wet-bulb temperature.",
        "gap_opportunity": "Closed-loop microchannel dielectric liquid cooling and dry coolers utilizing refrigerant loops with zero water loss.",
    },
    {
        "id": "phys_radix_tree_gpu_vram_limit",
        "constraint_name": "Radix Tree Attention Cache VRAM Memory Exhaustion",
        "domain": "The AGI Race",
        "law": "KV Cache Size = 2 * n_layers * n_heads * d_head * seq_len * precision; scales linearly with retained conversation branches.",
        "current_limit": "H100 80GB VRAM exhausts past 32 concurrent agent sessions with deep tool-calling histories (>64k tokens).",
        "theoretical_limit": "Physical HBM capacity per accelerator socket.",
        "gap_opportunity": "Multi-Head Latent Attention (MLA) compression and host-to-device PCIe Gen5/CXL offloading of idle tree branches.",
    },
]

# =============================================================================
# 5. RESOURCE NODES (5 ENTITIES)
# =============================================================================

RESOURCE_NODES: List[Dict[str, Any]] = [
    {
        "id": "res_500kv_substation_bays",
        "name": "Pre-Energized 500kV Substation Interconnect Bays",
        "type": "Transmission Infrastructure Capital",
        "why_scarce": "Dominion and PJM high-voltage substation expansion delayed by 48-month transformer delivery lead times.",
        "current_controller": "Dominion Energy, AEP, FirstEnergy, legacy utility developers",
        "access_path": "Acquiring grandfathered industrial brownfield sites with existing energized 500kV step-down infrastructure",
        "value_2040": "Commands premium valuations of $500k to $1.5M per megawatt of grandfathered capacity",
    },
    {
        "id": "res_cowos_packaging_slots",
        "name": "TSMC CoWoS-L Advanced Packaging Line Allocations",
        "type": "Advanced Packaging Capital",
        "why_scarce": "TSMC packaging cleanrooms sold out through 2026; Nvidia controls over 60% of total allocation.",
        "current_controller": "TSMC Advanced Packaging Operations (Taichung, Chiayi fabs)",
        "access_path": "Direct executive allocation agreements and multi-year take-or-pay wafer commitments",
        "value_2040": "Determines which tech giants can physically ship frontier AI accelerators to market",
    },
    {
        "id": "res_055na_anamorphic_masks",
        "name": "ASML 0.55 NA High-NA EUV Anamorphic Reticle Masks",
        "type": "Photolithography Tooling Capital",
        "why_scarce": "Specialized multilayer Mo/Si reflective blanks and sub-1nm pellicle manufacturing facilities.",
        "current_controller": "Photronics, Toppan, Dai Nippon Printing (DNP), Intel Mask Operation",
        "access_path": "Long-term joint development contracts with leading photomask merchant vendors",
        "value_2040": "The physical printing master required for all sub-angstrom leading-edge logic fabrication",
    },
    {
        "id": "res_pjm_capacity_rights",
        "name": "PJM Capacity Performance Credits & Nuclear Injection Rights",
        "type": "Wholesale Market Capital",
        "why_scarce": "Strict FERC reliability rules penalizing un-hedged large industrial loads during peak grid stress.",
        "current_controller": "Talen Energy, Constellation Energy, PSEG, Vistra",
        "access_path": "Bilateral commercial capacity off-take contracts and clearing PJM Base Residual Auctions",
        "value_2040": "Essential legal right to consume continuous electrical energy without mandatory emergency curtailment",
    },
    {
        "id": "res_hbm4_sk_hynix_wafers",
        "name": "SK Hynix 16-High HBM4 Memory Wafers",
        "type": "Critical Silicon Capital",
        "why_scarce": "Hybrid bonding manufacturing yield challenges; only SK Hynix and TSMC have proven high-volume integration.",
        "current_controller": "SK Hynix",
        "access_path": "Tier-1 advance purchase commitments and co-design engineering partnerships with Nvidia",
        "value_2040": "The memory substrate enabling multi-trillion parameter models to fit in compact datacenter footprints",
    },
]

# =============================================================================
# 6. ASI SCENARIOS (3 ENTITIES)
# =============================================================================

ASI_SCENARIOS: List[Dict[str, Any]] = [
    {
        "id": "scen_closed_lab_margin_collapse",
        "world": "Open-Weight Commodity Shock & Frontier Margin Collapse",
        "trigger": "DeepSeek, Qwen, and Meta release open weights matching frontier closed models; API pricing falls below $0.40/M tokens.",
        "probability": 0.55,
        "timeline": "2026-2028",
        "impact_on_labor": "Enterprise software engineering accelerates; massive proliferation of internal self-hosted enterprise agents.",
        "impact_on_capital": "Proprietary software multiples collapse; value migrates entirely from software models to hardware foundries and clean power.",
        "impact_on_humanity": "Democratized access to superintelligent coding and reasoning tools worldwide, breaking Western closed lab cartels.",
        "winners": "Self-hosted enterprises, vLLM/SGLang ecosystem, Nvidia/AMD hardware vendors, open-source developers.",
        "losers": "Closed foundation model API vendors with high pre-training debt (OpenAI, Anthropic margin compression).",
        "recommended_position": "Build on open-weight inference infrastructure; avoid pure wrapper API businesses; invest in upstream hardware/power.",
    },
    {
        "id": "scen_nuclear_colocation_regulatory_block",
        "world": "Grid BTM Regulatory Quarantine & Hyperscaler Off-Grid Pivot",
        "trigger": "FERC and state PUCs prohibit behind-the-meter nuclear and gas datacenter co-location to protect residential ratepayers.",
        "probability": 0.45,
        "timeline": "2025-2029",
        "impact_on_labor": "Datacenter construction shifts away from Mid-Atlantic and Texas to remote sovereign jurisdictions (Iceland, Gulf, Scandinavia).",
        "impact_on_capital": "Billions in co-location contracts stranded; hyperscalers forced to fund private, islanded microgrids and off-grid SMRs.",
        "impact_on_humanity": "Avoids residential electrical utility inflation in the US, but slows domestic AI compute infrastructure deployment.",
        "winners": "Off-grid microgrid developers (Bloom Energy, Oklo), remote international compute hubs (Iceland, Norway, UAE).",
        "losers": "Regulated utilities caught with stranded assets, hyperscalers with delayed domestic cluster rollouts.",
        "recommended_position": "Prioritize 100% islanded microgrid technologies that require zero connection to public transmission grids.",
    },
    {
        "id": "scen_2nm_foundry_monopoly_lock",
        "world": "TSMC 2nm Monopoly Lock & Extreme Wafer Pricing Power",
        "trigger": "TSMC N2 defect density remains superior to Intel 18A and Samsung; TSMC captures 92%+ of all frontier AI accelerator fabrication.",
        "probability": 0.65,
        "timeline": "2026-2029",
        "impact_on_labor": "Extreme concentration of high-end semiconductor manufacturing talent in Taiwan and Arizona.",
        "impact_on_capital": "TSMC exercises absolute pricing power, raising wafer prices to $35,000+; gross margins exceed 60%.",
        "impact_on_humanity": "Global computational progress remains single-point vulnerable to geopolitical cross-strait tensions.",
        "winners": "TSMC, ASML, advanced packaging partners (Amkor, SPIL), Nvidia (via guaranteed allocation).",
        "losers": "Challenger foundries (Intel Foundry financial bleeding), semiconductor consumers facing elevated hardware prices.",
        "recommended_position": "Maintain core equity in TSMC and ASML; hedge with sovereign Western foundry subsidies and advanced packaging.",
    },
]

# =============================================================================
# 7. CROSS-DOMAIN RELATIONSHIPS (WAVE 8)
# =============================================================================

RELATIONSHIPS_WAVE8: List[tuple[str, str, str, str]] = [
    # Company -> Domain (COMP_IN_DOMAIN)
    ("comp_pjm_interconnection", "dom_energy", "Company", "Domain"),
    ("comp_ercot_texas", "dom_energy", "Company", "Domain"),
    ("comp_talen_susquehanna", "dom_smr_nuclear", "Company", "Domain"),
    ("comp_dominion_loudoun", "dom_energy", "Company", "Domain"),
    ("comp_asml_high_na", "dom_semiconductors", "Company", "Domain"),
    ("comp_tsmc_cowos", "dom_semiconductors", "Company", "Domain"),
    ("comp_intel_foundry_18a", "dom_semiconductors", "Company", "Domain"),
    ("comp_vllm_sglang_consortium", "dom_ai", "Company", "Domain"),
    ("comp_qwen_alibaba_cloud", "dom_ai", "Company", "Domain"),
    ("comp_scale_ai_defense", "dom_defense", "Company", "Domain"),

    # Technology -> Domain (TECH_IN_DOMAIN)
    ("tech_gaa_nanosheet_2nm", "dom_semiconductors", "Technology", "Domain"),
    ("tech_powervia_backside_power", "dom_semiconductors", "Technology", "Domain"),
    ("tech_high_na_euv_litho", "dom_semiconductors", "Technology", "Domain"),
    ("tech_cowos_l_packaging", "dom_semiconductors", "Technology", "Domain"),
    ("tech_hbm4_16high_logic_base", "dom_semiconductors", "Technology", "Domain"),
    ("tech_radix_attention_kv_reuse", "dom_ai", "Technology", "Domain"),
    ("tech_paged_attention_continuous_batch", "dom_ai", "Technology", "Domain"),
    ("tech_fp8_speculative_decoding", "dom_ai", "Technology", "Domain"),
    ("tech_btm_nuclear_co_location", "dom_smr_nuclear", "Technology", "Domain"),
    ("tech_pjm_reliability_backstop", "dom_energy", "Technology", "Domain"),

    # Prediction -> Domain (PRED_IN_DOMAIN)
    ("pred_pjm_capacity_price_329", "dom_energy", "Prediction", "Domain"),
    ("pred_tsmc_n2_100k_wpm", "dom_semiconductors", "Prediction", "Domain"),
    ("pred_intel_18a_commercial_parity", "dom_semiconductors", "Prediction", "Domain"),
    ("pred_self_host_crossover_15m", "dom_ai", "Prediction", "Domain"),
    ("pred_api_pricing_sub_dollar", "dom_ai", "Prediction", "Domain"),
    ("pred_ercot_phantom_queue_purge", "dom_energy", "Prediction", "Domain"),

    # Resource -> Domain (RES_IN_DOMAIN)
    ("res_500kv_substation_bays", "dom_energy", "ResourceNode", "Domain"),
    ("res_cowos_packaging_slots", "dom_semiconductors", "ResourceNode", "Domain"),
    ("res_055na_anamorphic_masks", "dom_semiconductors", "ResourceNode", "Domain"),
    ("res_pjm_capacity_rights", "dom_energy", "ResourceNode", "Domain"),
    ("res_hbm4_sk_hynix_wafers", "dom_semiconductors", "ResourceNode", "Domain"),

    # Company -> Technology (COMP_BUILDS_TECH)
    ("comp_asml_high_na", "tech_high_na_euv_litho", "Company", "Technology"),
    ("comp_tsmc_cowos", "tech_cowos_l_packaging", "Company", "Technology"),
    ("comp_intel_foundry_18a", "tech_powervia_backside_power", "Company", "Technology"),
    ("comp_talen_susquehanna", "tech_btm_nuclear_co_location", "Company", "Technology"),
    ("comp_pjm_interconnection", "tech_pjm_reliability_backstop", "Company", "Technology"),
    ("comp_vllm_sglang_consortium", "tech_radix_attention_kv_reuse", "Company", "Technology"),
    ("comp_vllm_sglang_consortium", "tech_paged_attention_continuous_batch", "Company", "Technology"),

    # Scenario -> Company (SCENARIO_ENABLES_COMP)
    ("scen_closed_lab_margin_collapse", "comp_vllm_sglang_consortium", "ASIScenario", "Company"),
    ("scen_nuclear_colocation_regulatory_block", "comp_talen_susquehanna", "ASIScenario", "Company"),
    ("scen_2nm_foundry_monopoly_lock", "comp_tsmc_cowos", "ASIScenario", "Company"),
]

# =============================================================================
# SEED FUNCTION
# =============================================================================

async def seed_wave8(engine) -> None:
    """Insert Wave 8 entities and cross-domain relationships into KùzuDB."""
    logger.info("Starting Wave 8 Seeding: Foundry Economics, Grid Wars & Open-Weight Distillation...")

    # 1. Seed Companies
    logger.info(f"Seeding {len(COMPANIES)} Wave 8 Companies...")
    for comp in COMPANIES:
        try:
            await engine.add_node("Company", comp)
        except Exception as e:
            logger.warning(f"Failed to add Company {comp['id']}: {e}")

    # 2. Seed Technologies
    logger.info(f"Seeding {len(TECHNOLOGIES)} Wave 8 Technologies...")
    for tech in TECHNOLOGIES:
        try:
            await engine.add_node("Technology", tech)
        except Exception as e:
            logger.warning(f"Failed to add Technology {tech['id']}: {e}")

    # 3. Seed Predictions
    logger.info(f"Seeding {len(PREDICTIONS)} Wave 8 Predictions...")
    for pred in PREDICTIONS:
        try:
            await engine.add_node("Prediction", pred)
        except Exception as e:
            logger.warning(f"Failed to add Prediction {pred['id']}: {e}")

    # 4. Seed Physics Constraints
    logger.info(f"Seeding {len(PHYSICS_CONSTRAINTS)} Wave 8 Physics Constraints...")
    for phys in PHYSICS_CONSTRAINTS:
        try:
            await engine.add_node("PhysicsConstraint", phys)
        except Exception as e:
            logger.warning(f"Failed to add PhysicsConstraint {phys['id']}: {e}")

    # 5. Seed Resource Nodes
    logger.info(f"Seeding {len(RESOURCE_NODES)} Wave 8 Resource Nodes...")
    for res in RESOURCE_NODES:
        try:
            await engine.add_node("ResourceNode", res)
        except Exception as e:
            logger.warning(f"Failed to add ResourceNode {res['id']}: {e}")

    # 6. Seed ASI Scenarios
    logger.info(f"Seeding {len(ASI_SCENARIOS)} Wave 8 ASI Scenarios...")
    for scen in ASI_SCENARIOS:
        try:
            await engine.add_node("ASIScenario", scen)
        except Exception as e:
            logger.warning(f"Failed to add ASIScenario {scen['id']}: {e}")

    # 7. Seed Relationships
    logger.info(f"Seeding {len(RELATIONSHIPS_WAVE8)} Wave 8 Cross-Domain Relationships...")
    rel_map = {
        ("Company", "Domain"): "COMP_IN_DOMAIN",
        ("Technology", "Domain"): "TECH_IN_DOMAIN",
        ("Prediction", "Domain"): "PRED_IN_DOMAIN",
        ("ResourceNode", "Domain"): "RES_IN_DOMAIN",
        ("Company", "Technology"): "COMP_BUILDS_TECH",
        ("ASIScenario", "Company"): "SCENARIO_ENABLES_COMP",
    }

    for from_id, to_id, from_type, to_type in RELATIONSHIPS_WAVE8:
        rel_table = rel_map.get((from_type, to_type))
        if not rel_table:
            continue
        try:
            query = f"""
            MATCH (a:{from_type}), (b:{to_type})
            WHERE a.id = $from_id AND b.id = $to_id
            CREATE (a)-[r:{rel_table}]->(b)
            """
            await engine.cypher(query, {"from_id": from_id, "to_id": to_id})
        except Exception as e:
            logger.debug(f"Edge {from_id} -> {to_id} ({rel_table}): {e}")

    logger.info("Wave 8 seeding complete!")
