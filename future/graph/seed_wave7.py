"""Wave 7 Seed Data for Future OS Knowledge Graph.

Covers:
1. Frontier AI CEO Consensus & Architectural Paradigms (Altman, Amodei, Hassabis, Legg, LeCun, Huang, Zuckerberg, Liang Wenfeng, Yang Zhilin)
2. Musk 2036 Post-Money Thesis & Abundance Economics (UHI, Khosla Positional Goods, Acemoglu Power & Progress, Nordhaus Singularity)
3. 10-to-20 Year Civilizational Horizon Forecasting (2026-2046: Energy Grid Wall, Fusion, Humanoid Fleets, In-Silico Biology, Astro-Compute)
4. The 4 New Hard Currencies of the Post-Labor World (Gigawatts, Exaflops, Sovereign Territory, Heavy Rare Earths)

Includes:
- 16 Company / Institution nodes
- 16 Technology nodes
- 12 Prediction nodes
- 8 PhysicsConstraint nodes
- 6 ResourceNode nodes
- 4 ASIScenario nodes
- Full cross-domain relationships
- seed_wave7(engine) async function to insert all entities into KùzuDB.
"""

from __future__ import annotations

import logging
from typing import Any, Dict, List

logger = logging.getLogger(__name__)

# =============================================================================
# 1. COMPANIES & FRONTIER LABS (16 ENTITIES)
# =============================================================================

COMPANIES: List[Dict[str, Any]] = [
    {
        "id": "comp_openai_stargate",
        "name": "OpenAI (Stargate & Reasoning Infrastructure)",
        "domain": "The AGI Race",
        "vision": "Build safe Artificial General Intelligence and scale test-time reasoning clusters up to 5 GW multi-datacenter Stargate campuses.",
        "infrastructure_layer": "Frontier Foundation Intelligence & Test-Time Search Compute",
        "monopoly_vector": "Reasoning Token Monopoly (o1/o3) & Stargate Megacluster Compute Syndicate",
        "moat_type": "First-mover developer mindshare, proprietary process-based reward models (PRM), $7T global infrastructure partnership network",
        "founder_leverage": "Sam Altman capital synthesis and sovereign compute diplomatic access (US/Japan/UAE)",
        "terafab_relationship": "Flagship customer for TSMC 2nm GAA/A16 wafers and Nvidia Blackwell/Rubin clusters via Microsoft Azure and Oracle",
        "capital_path": "Private (transitioning to for-profit benefit corporation at $157B+ valuation; projected $500B+ public offering)",
        "asi_survival": "Critical - Primary architect of the cognitive transition toward recursive self-improvement",
        "created_at": "2026-09",
    },
    {
        "id": "comp_anthropic_reasoning",
        "name": "Anthropic (Claude Reasoning & Safety)",
        "domain": "The AGI Race",
        "vision": "Develop reliable, interpretable frontier intelligence ('Machines of Loving Grace') that compresses 50-100 years of biological progress into 5-10 years.",
        "infrastructure_layer": "Constitutional AI & Mechanistic Interpretability Core",
        "monopoly_vector": "Claude 3.7 Hybrid Reasoning Architecture & Enterprise Cognitive Workflows",
        "moat_type": "Monosemantic feature dictionary mapping, Constitutional AI alignment framework, Amazon & Google Cloud multi-hyperscaler compute syndicates",
        "founder_leverage": "Dario & Daniela Amodei technical integrity and frontier AI safety governance leadership",
        "terafab_relationship": "Primary anchor tenant on AWS Trainium2/Trainium3 and Google TPU v6/v7 clusters",
        "capital_path": "Private ($40B+ valuation, backed by Amazon $8B cumulative commitments and Alphabet)",
        "asi_survival": "High - Mechanistic interpretability provides the foundation for formal verification in post-AGI governance",
        "created_at": "2026-09",
    },
    {
        "id": "comp_deepseek_mla",
        "name": "DeepSeek / High-Flyer Quant",
        "domain": "The AGI Race",
        "vision": "Democratize superhuman intelligence through algorithmic efficiency, low-rank attention compression, and open-weight reasoning architectures.",
        "infrastructure_layer": "Algorithmic Efficiency & Open-Weight Foundation Models",
        "monopoly_vector": "Multi-Head Latent Attention (MLA) & DeepSeek-MoE Architectural Standards",
        "moat_type": "Proprietary FP8 mixed-precision dual-pipe training frameworks, zero-loss load balancing MoE, sub-$6M frontier training economics",
        "founder_leverage": "Liang Wenfeng quantitative algorithmic optimization and capital self-sufficiency via High-Flyer Quant",
        "terafab_relationship": "Optimized to run on mixed legacy DUV/SMIC and domestic Chinese cluster architectures, bypassing US BIS hardware caps",
        "capital_path": "Privately self-funded via High-Flyer quantitative hedge fund cash flows; zero external venture dilution",
        "asi_survival": "High - Open-weight distribution ensures algorithmic survivability against sovereign closed-lab cartels",
        "created_at": "2026-09",
    },
    {
        "id": "comp_moonshot_kimi",
        "name": "Moonshot AI (Kimi K3 & Thinking Agents)",
        "domain": "The AGI Race",
        "vision": "Pioneer trillion-parameter long-context foundation architectures capable of sustained autonomous multi-step reasoning and tool execution.",
        "infrastructure_layer": "Ultra-Long Context Inference & Multi-Step Agentic Planning",
        "monopoly_vector": "Kimi Delta Attention (KDA) & Long-Horizon Thinking Agents",
        "moat_type": "Attention Residuals (AttnRes), Muon optimizer scaling, 1M+ token coherent context execution",
        "founder_leverage": "Yang Zhilin foundational research lineage (Transformer-XL, XLNet) and algorithmic depth",
        "terafab_relationship": "Deploying hybrid cloud architectures across Alibaba Cloud and sovereign Chinese compute clusters",
        "capital_path": "Private ($3.3B+ valuation, backed by Alibaba, Tencent, and HongShan)",
        "asi_survival": "Medium-High - Pioneer of long-horizon autonomous tool orchestration for research swarms",
        "created_at": "2026-09",
    },
    {
        "id": "comp_meta_fair_jepa",
        "name": "Meta FAIR (Joint Embedding World Models)",
        "domain": "The AGI Race",
        "vision": "Move beyond autoregressive token prediction to Non-Generative Energy-Based World Models (V-JEPA / AMI) that learn physical common sense.",
        "infrastructure_layer": "Open-Science Machine Intelligence & Latent Space World Modeling",
        "monopoly_vector": "V-JEPA Architectural Hegemony & Llama Open-Source Ecosystem",
        "moat_type": "World's largest corporate open-science AI repository, 100,000+ H100/B200 compute cluster access, Mark Zuckerberg CapEx commitment",
        "founder_leverage": "Yann LeCun Turing Award-winning scientific authority and structural critique of autoregressive limits",
        "terafab_relationship": "Direct custom ASIC silicon development (Meta MTIA) and multi-billion-dollar Nvidia enterprise allocations",
        "capital_path": "Corporate division of Meta Platforms, Inc. (NASDAQ: META), supported by $115B–$145B annual infrastructure CapEx",
        "asi_survival": "High - Latent world modeling provides the essential substrate for robotic common sense and physical AI",
        "created_at": "2026-09",
    },
    {
        "id": "comp_nvidia_physical_ai",
        "name": "Nvidia (Physical AI & AI Factories)",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Modernize the global $2T computing infrastructure into AI Factories and power the $50T Physical AI revolution via Omniverse and Cosmos.",
        "infrastructure_layer": "Accelerated Compute, Full-Stack Silicon & Physics Simulation",
        "monopoly_vector": "CUDA-X Software Ecosystem & NVLink High-Bandwidth Interconnect Fabric",
        "moat_type": "NVLink 5.0 (1.8 TB/s bidirectional bandwidth), CoWoS-L packaging integration, Omniverse physics-accurate digital twin simulation",
        "founder_leverage": "Jensen Huang visionary execution, full-stack vertical integration, and aggressive annual product cycle",
        "terafab_relationship": "Sole anchor partner for TSMC CoWoS advanced packaging lines and SK Hynix/Micron HBM3e/HBM4 allocations",
        "capital_path": "Public (NASDAQ: NVDA, $4.8T+ market capitalization)",
        "asi_survival": "Critical - Hardware and interconnect chokepoint through which all cognitive and physical AI flows",
        "created_at": "2026-09",
    },
    {
        "id": "comp_cfs_sparc",
        "name": "Commonwealth Fusion Systems (CFS)",
        "domain": "Energy: Fusion & Fission",
        "vision": "Commercialize clean, inexhaustible fusion energy utilizing High-Temperature Superconducting (HTS) magnets via the SPARC and ARC tokamaks.",
        "infrastructure_layer": "Firm Clean Baseload Generation & HTS Magnet Technology",
        "monopoly_vector": "REBCO Superconducting Magnet Design & Compact Tokamak Confinement",
        "moat_type": "20+ Tesla magnetic field demonstration, MIT Plasma Science and Fusion Center patents, $3B+ capital moat",
        "founder_leverage": "Bob Mumgaard plasma physics leadership and deep institutional capital syndication",
        "terafab_relationship": "Upstream consumer of high-purity yttrium-barium-copper-oxide (YBCO/REBCO) superconducting tapes",
        "capital_path": "Private ($3B+ raised from Breakthrough Energy Ventures, Eni, Google, Temasek)",
        "asi_survival": "Critical - Provides the multi-gigawatt baseload power required to operate post-2030 ASI datacenter campuses",
        "created_at": "2026-09",
    },
    {
        "id": "comp_helion_orion",
        "name": "Helion Energy",
        "domain": "Energy: Fusion & Fission",
        "vision": "Pioneer pulsed magneto-inertial fusion with direct energy conversion, delivering the world's lowest-cost electricity directly to the grid.",
        "infrastructure_layer": "Direct Electrical Extraction & Non-Thermal Fusion Power",
        "monopoly_vector": "Pulsed Field-Reversed Configuration (FRC) & Inductive Energy Recapture",
        "moat_type": "Zero-steam-turbine direct electricity extraction (85%+ electrical efficiency), Helium-3 closed fuel cycle, Sam Altman backing",
        "founder_leverage": "David Kirtley fusion engineering mastery and commercial execution mindset",
        "terafab_relationship": "Direct behind-the-meter PPA to power Microsoft cloud datacenters by 2028 (50 MW initial capacity)",
        "capital_path": "Private ($570M+ direct funding with $1.7B commitments, backed by Sam Altman, Peter Thiel, SoftBank)",
        "asi_survival": "Critical - Direct electricity conversion bypasses thermal turbine supply bottlenecks",
        "created_at": "2026-09",
    },
    {
        "id": "comp_form_energy_grid",
        "name": "Form Energy",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "vision": "Solve multi-day renewable intermittency with 100-hour iron-air battery systems, making clean energy fully dispatchable 365 days a year.",
        "infrastructure_layer": "Long-Duration Energy Storage (LDES) & Grid Balancing",
        "monopoly_vector": "100-Hour Iron-Air Reversible Rusting Battery Technology",
        "moat_type": "Abundant low-cost iron/water/air chemistry (<$20/kWh capital cost), utility-scale multi-megawatt pilot contracts (Xcel, Georgia Power)",
        "founder_leverage": "Mateo Jaramillo (former Tesla Energy VP) grid storage deployment expertise and MIT lineage",
        "terafab_relationship": "Direct power smoothing for gigawatt AI campuses co-located with dedicated wind and solar farms",
        "capital_path": "Private ($1.2B+ raised, Weirton West Virginia manufacturing plant operational)",
        "asi_survival": "High - Guarantees baseload resilience during multi-day grid curtailments and extreme weather events",
        "created_at": "2026-09",
    },
    {
        "id": "comp_retro_bio_rejuvenation",
        "name": "Retro Biosciences",
        "domain": "Longevity, Biotech & Augmentation",
        "vision": "Add 10 healthy years to human lifespan by targeting cellular reprogramming, autophagy, and plasma therapeutics.",
        "infrastructure_layer": "Cellular Rejuvenation & Epigenetic Healthspan Therapeutics",
        "monopoly_vector": "Partial Epigenetic In-Vivo Reprogramming & Autophagy Enhancement",
        "moat_type": "Sam Altman $180M initial capitalization, dedicated multi-pipeline clinical translation facility in Redwood City, Australian clinical trials",
        "founder_leverage": "Joe Betts-LaCroix biophysics execution and high-risk translational science capability",
        "terafab_relationship": "Integration with frontier AI protein design models to synthesize novel epigenetic reprogramming factors",
        "capital_path": "Private ($180M anchor investment from Sam Altman, institutional longevity syndicates)",
        "asi_survival": "High - Essential human biological preservation platform for navigating the Singularity transition",
        "created_at": "2026-09",
    },
    {
        "id": "comp_altos_reprogramming",
        "name": "Altos Labs",
        "domain": "Longevity, Biotech & Augmentation",
        "vision": "Reverse disease, injury, and the disabilities of aging through cellular reprogramming biology.",
        "infrastructure_layer": "Cellular Health & Epigenetic Rejuvenation Science",
        "monopoly_vector": "Yamanaka Factor Partial Reprogramming & Epigenetic Reset Platforms",
        "moat_type": "$3B inaugural funding commitment, Nobel laureate scientific directorate (Shinya Yamanaka, Frances Arnold, Jennifer Doudna)",
        "founder_leverage": "Hal Barron drug development track record and unprecedented scientific talent concentration",
        "terafab_relationship": "High-throughput biological automation utilizing robotic sequencing and machine learning cellular phenotyping",
        "capital_path": "Private ($3B launch funding, backed by Yuri Milner and tech founders)",
        "asi_survival": "High - Foundational research pillar enabling Longevity Escape Velocity by 2032–2035",
        "created_at": "2026-09",
    },
    {
        "id": "comp_tesla_optimus_fab",
        "name": "Tesla (Optimus Humanoid Robotics)",
        "domain": "Humanoid & Embodied Robotics",
        "vision": "Achieve radical economic abundance by deploying tens of billions of general-purpose humanoid robots (Optimus) at sub-$20,000 cost.",
        "infrastructure_layer": "Embodied Physical AI & Mass Humanoid Production Lines",
        "monopoly_vector": "End-to-End Neural Network Vision-Action Policy & Gigafactory Manufacturing Scale",
        "moat_type": "Fremont/Austin automotive manufacturing infrastructure, custom in-house actuators and hands (22-DOF), Full Self-Driving vision architecture",
        "founder_leverage": "Elon Musk unyielding production velocity, structural cost-reduction obsession, and vertically integrated supply chains",
        "terafab_relationship": "Internal silicon design (Tesla AI5/AI6 chip) and Dojo supercomputer cluster infrastructure",
        "capital_path": "Public (NASDAQ: TSLA), internal corporate allocation backed by multi-billion-dollar balance sheet",
        "asi_survival": "Critical - The primary physical engine behind the 2036 Post-Money Abundance transition",
        "created_at": "2026-09",
    },
    {
        "id": "comp_figure_robotics",
        "name": "Figure AI",
        "domain": "Humanoid & Embodied Robotics",
        "vision": "Deploy autonomous general-purpose humanoid robots into industrial manufacturing, commercial logistics, and domestic environments.",
        "infrastructure_layer": "Embodied Robotic Intelligence & Neural Manipulation Policies",
        "monopoly_vector": "Helix Neural Network & Commercial Industrial Fleet Deployments (BMW)",
        "moat_type": "Strategic commercial partnership with BMW Spartanburg, OpenAI speech-to-action neural models, $39B valuation mark",
        "founder_leverage": "Brett Adcock serial venture execution velocity and elite engineering recruitment",
        "terafab_relationship": "Nvidia Jetson Thor compute integration and Microsoft Azure cloud training pipelines",
        "capital_path": "Private ($39B valuation, backed by Parkway Venture Capital, Intel Capital, Jeff Bezos, Nvidia, OpenAI)",
        "asi_survival": "High - Leading commercial contender for industrial warehouse and automotive assembly automation",
        "created_at": "2026-09",
    },
    {
        "id": "comp_unitree_robotics",
        "name": "Unitree Robotics",
        "domain": "Humanoid & Embodied Robotics",
        "vision": "Mass-produce high-performance quadruped and humanoid robots at accessible consumer and small-business price points.",
        "infrastructure_layer": "Low-Cost Robotic Hardware & Chinese Industrial Supply Chain Integration",
        "monopoly_vector": "Sub-$16,000 Humanoid Price Disruption (Unitree G1 / H1)",
        "moat_type": "Hangzhou manufacturing ecosystem, vertically integrated harmonic reducers and motor controllers, extreme price-to-performance ratio",
        "founder_leverage": "Xingxing Wang low-cost robotic hardware engineering and rapid iteration cycles",
        "terafab_relationship": "Domestic Chinese semiconductor integration and open-source RL locomotion policies",
        "capital_path": "Private (Series B/C, backed by Chinese venture syndicates, preparing for STAR market IPO)",
        "asi_survival": "High - Primary global deflationary vector forcing Western humanoid competitors to compress prices",
        "created_at": "2026-09",
    },
    {
        "id": "comp_palantir_maven_titan",
        "name": "Palantir Technologies (AIP & Defense Swarms)",
        "domain": "Defense, Dual-Use & Autonomous Weapons",
        "vision": "Deliver the operational operating system for the modern military and enterprise, fusing AI reasoning with real-time sensor-to-shooter telemetry.",
        "infrastructure_layer": "Defense AI Operating Systems, Sensor Fusion & Kinetic Command-and-Control",
        "monopoly_vector": "Palantir AIP (Artificial Intelligence Platform) & TITAN Tactical Ground Station",
        "moat_type": "US DoD Secret/Top Secret IL6 cloud accreditations, Project Maven deep neural network targeting contracts, enterprise ontology engine",
        "founder_leverage": "Alex Karp philosophical defense realpolitik and Peter Thiel political-strategic positioning",
        "terafab_relationship": "Integration with hyperscaler secure enclaves (AWS GovCloud, Azure Government Secret)",
        "capital_path": "Public (NYSE: PLTR, $300B+ market cap)",
        "asi_survival": "High - The kinetic and algorithmic perimeter safeguarding Western assets during the Singularity transition",
        "created_at": "2026-09",
    },
    {
        "id": "comp_mgx_sovereign_compute",
        "name": "MGX (UAE Sovereign AI & Compute Fund)",
        "domain": "Sovereign Capital & Geopolitics",
        "vision": "Deploy $100B+ in sovereign capital to anchor global AI infrastructure, semiconductor fabs, and clean baseload energy corridors.",
        "infrastructure_layer": "Sovereign Capital Deployment, Semiconductor Equity & Datacenter Power",
        "monopoly_vector": "Global AI Infrastructure Syndicate (OpenAI Stargate, G42, BlackRock AIP)",
        "moat_type": "Abu Dhabi sovereign wealth (Mubadala / ADIA backing), Sheikh Tahnoon bin Zayed chairmanship, billions in zero-tax petro-capital",
        "founder_leverage": "Sovereign diplomatic agility bridging US technology giants with Gulf nuclear/solar baseload power",
        "terafab_relationship": "Direct equity co-investor in global leading-edge foundries and gigawatt AI campuses",
        "capital_path": "Sovereign State Vehicle (Targeting $100B+ AUM)",
        "asi_survival": "Critical - Neutral sovereign capital haven funding the physical energy and datacenter buildout",
        "created_at": "2026-09",
    },
]

# =============================================================================
# 2. ENABLING TECHNOLOGIES (16 ENTITIES)
# =============================================================================

TECHNOLOGIES: List[Dict[str, Any]] = [
    {
        "id": "tech_test_time_compute_mcts",
        "name": "Test-Time Compute Scaling & Monte Carlo Tree Search",
        "domain": "The AGI Race",
        "trl": 8,
        "description": "Allocating computational budget at inference time to search, branch, self-correct, and verify reasoning paths before outputting tokens.",
        "physical_bottleneck": "Memory bandwidth (HBM) and latency during sequential speculative token verification loops",
        "capital_bottleneck": "Extreme inference cost per complex query ($1–$100 per deep mathematical or code solution)",
        "when_mature": "2026-2027",
        "who_owns_it": "OpenAI (o1/o3), Google DeepMind (Gemini Thinking), DeepSeek (R1), Moonshot (K2)",
        "opportunity_gap": "Formal verification and process-reward models (PRMs) for non-coding and non-mathematical fuzzy real-world reasoning",
        "asi_acceleration": "Primary engine enabling systems to transcend human-level cognitive performance in STEM",
    },
    {
        "id": "tech_multi_head_latent_attention",
        "name": "Multi-Head Latent Attention (MLA) & FP8 Dual-Pipe",
        "domain": "The AGI Race",
        "trl": 9,
        "description": "Attention mechanism compressing Key-Value matrices into low-rank latent spaces, reducing KV cache memory by 85-95% during inference.",
        "physical_bottleneck": "Low-rank compression projection overhead and matrix multiplication precision limits",
        "capital_bottleneck": "Custom CUDA/Triton kernel engineering talent capable of micro-architectural scheduling",
        "when_mature": "2025-2026",
        "who_owns_it": "DeepSeek (Liang Wenfeng) / Open-Weight Community",
        "opportunity_gap": "Native hardware implementation in next-gen ASIC tensor cores optimized for low-rank decompression",
        "asi_acceleration": "Democratizes frontier-level inference concurrency by 10x on identical GPU footprints",
    },
    {
        "id": "tech_vjepa_world_models",
        "name": "Vision-Joint Embedding Predictive Architecture (V-JEPA)",
        "domain": "The AGI Race",
        "trl": 6,
        "description": "Non-generative self-supervised world model that predicts abstract representations in latent space rather than generating pixels or tokens.",
        "physical_bottleneck": "Energy-based loss landscape optimization and multimodal sensory alignment stability",
        "capital_bottleneck": "Massive video pre-training compute datasets required to infer 3D physical dynamics",
        "when_mature": "2027-2029",
        "who_owns_it": "Meta FAIR (Yann LeCun)",
        "opportunity_gap": "Bridging abstract latent state predictions to fine-grained symbolic reasoning and conversational fluency",
        "asi_acceleration": "Eliminates autoregressive drift and enables real-world physical common sense for robotics",
    },
    {
        "id": "tech_physical_ai_world_foundations",
        "name": "Physical AI & Generative Video World Models",
        "domain": "Semiconductors & Compute Fabric",
        "vision": "Foundation models trained on billions of hours of physical and egocentric video to simulate real-world kinematics and affordances.",
        "trl": 7,
        "description": "Foundation models simulating Newtonian dynamics, friction, and tool manipulation directly from visual tokens (Nvidia Cosmos, Isaac).",
        "physical_bottleneck": "Sim-to-real tactile transfer and high-frequency real-time inference latency (<10ms)",
        "capital_bottleneck": "Multi-billion-dollar simulation compute farms generating synthetic physics datasets",
        "when_mature": "2027-2028",
        "who_owns_it": "Nvidia, Tesla, World Labs (Fei-Fei Li)",
        "opportunity_gap": "Micro-contact physics modeling (liquid, granular, and non-rigid deformable object manipulation)",
        "asi_acceleration": "Allows robotics swarms to train billions of years of manipulation in virtual digital twins",
    },
    {
        "id": "tech_pulsed_frc_fusion",
        "name": "Pulsed Field-Reversed Configuration (FRC) Direct Conversion",
        "domain": "Energy: Fusion & Fission",
        "trl": 6,
        "description": "Magneto-inertial fusion accelerating two plasmoids into a central chamber, capturing electrical energy directly via magnetic induction.",
        "physical_bottleneck": "D-3He fuel cycle containment temperature (>100M degrees Celsius) and magnetic field repetition rates",
        "capital_bottleneck": "High-voltage solid-state switching circuitry and custom pulse capacitor banks",
        "when_mature": "2028-2032",
        "who_owns_it": "Helion Energy",
        "opportunity_gap": "Scalable production of Helium-3 from commercial deuterium-deuterium side reactions",
        "asi_acceleration": "Delivers sub-$0.02/kWh clean electricity with zero steam turbines for behind-the-meter datacenters",
    },
    {
        "id": "tech_hts_sparc_tokamak",
        "name": "High-Temperature Superconducting (HTS) SPARC Tokamak",
        "domain": "Energy: Fusion & Fission",
        "trl": 7,
        "description": "Compact fusion tokamak utilizing Rare-Earth Barium Copper Oxide (REBCO) magnets producing 20+ Tesla magnetic confinement.",
        "physical_bottleneck": "Neutron damage to superconducting magnet insulations and plasma divertor heat flux",
        "capital_bottleneck": "Global manufacturing capacity for high-uniformity REBCO superconducting tapes",
        "when_mature": "2029-2033",
        "who_owns_it": "Commonwealth Fusion Systems (CFS)",
        "opportunity_gap": "Commercial balance-of-plant thermal-to-electric supercritical CO2 power conversion cycles",
        "asi_acceleration": "Solves the gigawatt baseload energy bottleneck for continental ASI compute grids",
    },
    {
        "id": "tech_iron_air_multiday_storage",
        "name": "100-Hour Iron-Air Grid Battery Storage",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "trl": 8,
        "description": "Long-duration energy storage utilizing the reversible oxidation of iron (rusting) to discharge electricity continuously for 100 hours.",
        "physical_bottleneck": "Round-trip electrical efficiency (45–50%) and physical footprint (bulk weight)",
        "capital_bottleneck": "Multi-gigawatt factory tooling and utility interconnection regulatory clearance",
        "when_mature": "2026-2028",
        "who_owns_it": "Form Energy",
        "opportunity_gap": "Co-locating gigawatt iron-air batteries directly behind-the-meter at AI datacenter campuses",
        "asi_acceleration": "Eliminates renewable intermittency as a barrier to 100% clean 24/7 AI compute",
    },
    {
        "id": "tech_epigenetic_partial_reprogramming",
        "name": "In-Vivo Epigenetic Partial Reprogramming (OSK Cocktails)",
        "domain": "Longevity, Biotech & Augmentation",
        "trl": 6,
        "description": "Transient expression of Yamanaka factors (Oct4, Sox2, Klf4) to reset cellular DNA methylation age without inducing pluripotency/teratomas.",
        "physical_bottleneck": "Targeted tissue-specific systemic delivery vectors (engineered LNPs / AAVs) and oncogenic risk boundaries",
        "capital_bottleneck": "High cost of primate safety trials and multi-year regulatory clinical endpoints",
        "when_mature": "2030-2034",
        "who_owns_it": "Altos Labs, Retro Biosciences, Life Biosciences",
        "opportunity_gap": "Small-molecule and mRNA-based non-viral transient delivery mechanisms",
        "asi_acceleration": "Achieves Longevity Escape Velocity (LEV) for humans navigating the Singularity",
    },
    {
        "id": "tech_insilico_whole_cell_simulation",
        "name": "In-Silico Eukaryotic Whole-Cell Stochastic Simulation",
        "domain": "AI Drug Discovery & Computational Biology",
        "trl": 6,
        "description": "4D spatiotemporal molecular dynamics simulation modeling 100M+ macromolecular interactions in a human cell in real time.",
        "physical_bottleneck": "Thermodynamic compute complexity of non-equilibrium biophysical molecular dynamics",
        "capital_bottleneck": "Massive GPU/TPU cluster allocation dedicated to biophysical numerical solvers",
        "when_mature": "2029-2032",
        "who_owns_it": "Google DeepMind, Isomorphic Labs, Xaira Therapeutics",
        "opportunity_gap": "Automated closed-loop wet-lab validation robotics providing high-frequency calibration data",
        "asi_acceleration": "Compresses preclinical drug discovery timelines from 5 years to 48 hours",
    },
    {
        "id": "tech_humanoid_roller_screw_actuation",
        "name": "Planetary Roller Screw & High-Torque Humanoid Actuators",
        "domain": "Humanoid & Embodied Robotics",
        "trl": 8,
        "description": "High-load, precision linear and rotary actuators capable of delivering superhuman force density in compact humanoid leg and arm joints.",
        "physical_bottleneck": "Metallurgical wear tolerances, needle bearing heat dissipation, and micro-precision machining",
        "capital_bottleneck": "Specialized multi-axis CNC grinding machine tools (dominated by Japanese and European vendors)",
        "when_mature": "2026-2028",
        "who_owns_it": "Tesla (Optimus), Harmonic Drive, Unitree",
        "opportunity_gap": "Direct-drive axial flux electric motors eliminating gear backlash entirely",
        "asi_acceleration": "Drops the fully burdened hourly operating cost of robotic labor below $1.00/hour",
    },
    {
        "id": "tech_tactile_mems_skin",
        "name": "High-Density Compliant Tactile Sensor Skin",
        "domain": "Humanoid & Embodied Robotics",
        "trl": 7,
        "description": "Piezoresistive and optical tactile sensor arrays covering robotic fingertips and palms to detect micro-shear stress and slip.",
        "physical_bottleneck": "Mechanical flex endurance (>10 million bending cycles) and wire-routing signal integrity",
        "capital_bottleneck": "High-yield micro-MEMS cleanroom packaging tooling",
        "when_mature": "2027-2029",
        "who_owns_it": "Figure AI, Sanctuary AI, Tesla",
        "opportunity_gap": "Self-healing elastomeric polymers with embedded neuromorphic spike-encoding circuits",
        "asi_acceleration": "Enables zero-shot dexterous manipulation of fragile, non-rigid objects in unstructured homes",
    },
    {
        "id": "tech_delegated_agentic_auth",
        "name": "Cryptographic Delegated Agent Authority Protocols",
        "domain": "Agentic Commerce & AI Financial Rails",
        "trl": 8,
        "description": "Asymmetric cryptographic delegation credentials allowing autonomous AI agents to transact, negotiate, and clear payments on behalf of users.",
        "physical_bottleneck": "Hardware secure enclave signing latency and distributed ledger consensus settlement times",
        "capital_bottleneck": "Global banking compliance, KYC/AML regulatory clearance for non-human autonomous actors",
        "when_mature": "2026-2027",
        "who_owns_it": "Visa (TAP), Mastercard (AP4M), Stripe (ACP/SPT)",
        "opportunity_gap": "Micropayment streaming channels (<$0.001/tx) settled in real-time between machine agents",
        "asi_acceleration": "Forms the financial substrate of an autonomous, post-human transaction economy",
    },
    {
        "id": "tech_btm_microgrid_smr",
        "name": "Behind-the-Meter High-Temperature SMR Nuclear Generation",
        "domain": "Next-Gen Nuclear: Fission & SMRs",
        "trl": 7,
        "description": "Factory-built Small Modular Reactors (HTGR / Sodium-cooled) deployed on-site at AI datacenters, bypassing public transmission grids.",
        "physical_bottleneck": "High-Assay Low-Enriched Uranium (HALEU) supply chain and high-temperature graphite core longevity",
        "capital_bottleneck": "Nuclear Regulatory Commission (NRC) design certification timelines and initial serial fab buildout",
        "when_mature": "2028-2031",
        "who_owns_it": "Oklo, X-energy, Kairos Power, TerraPower",
        "opportunity_gap": "Co-generation utilizing reactor waste heat for district heating and industrial hydrogen production",
        "asi_acceleration": "Unlocks dedicated 1 GW to 5 GW power islands immune to public grid interconnection queues",
    },
    {
        "id": "tech_gigabit_cortical_interface",
        "name": "Gigabit Direct Cortical Cloud Synchronizer",
        "domain": "Brain-Computer Interfaces",
        "trl": 5,
        "description": "Micro-channel neural thread arrays implanted across the cerebral cortex enabling direct bi-directional broadband synchronization with cloud AI.",
        "physical_bottleneck": "Glial scarring immune response, biocompatible thread stability, and brain heat dissipation (<0.5°C delta)",
        "capital_bottleneck": "Robotic surgical inserter commercialization and FDA Class III neurological clinical trials",
        "when_mature": "2036-2042",
        "who_owns_it": "Neuralink, Paradromics, Precision Neuroscience",
        "opportunity_gap": "Direct visual and sensory cortex stimulation bypassing biological optic and auditory nerves",
        "asi_acceleration": "Enables non-biological cognitive expansion, merging human consciousness with superintelligence",
    },
    {
        "id": "tech_space_based_solar_beaming",
        "name": "Space-Based Solar Power (SBSP) Phased Microwave Beaming",
        "domain": "Space & Off-World Expansion",
        "trl": 5,
        "description": "Geostationary kilometer-scale solar photovoltaic arrays beaming gigawatts of continuous baseload energy via phased microwave arrays to Earth.",
        "physical_bottleneck": "Mass-to-orbit launch costs ($/kg) and microwave beam pointing accuracy during atmospheric turbulence",
        "capital_bottleneck": "Multi-hundred-billion-dollar orbital assembly and terrestrial rectenna land acquisition",
        "when_mature": "2035-2042",
        "who_owns_it": "Caltech Space Solar Power Project, JAXA, US Space Force",
        "opportunity_gap": "In-situ additive manufacturing using lunar silicon and structural aluminum",
        "asi_acceleration": "Supplies clean, unconstrained baseload energy directly to planetary compute grids",
    },
    {
        "id": "tech_lunar_isru_mass_driver",
        "name": "Lunar In-Situ Refining & Electromagnetic Mass Driver",
        "domain": "Space Resources & Asteroid Mining",
        "trl": 5,
        "description": "Polar lunar mining facilities extracting water ice, silicon, and titanium, launching payloads into Earth-Moon orbit via magnetic rail launchers.",
        "physical_bottleneck": "Abrasive lunar regolith dust mitigation and high-vacuum mechanical wear on magnetic levitation tracks",
        "capital_bottleneck": "Heavy-lift launch cadences (SpaceX Starship) and autonomous robotic lunar surface infrastructure",
        "when_mature": "2034-2040",
        "who_owns_it": "NASA Artemis Architecture, SpaceX, Blue Origin",
        "opportunity_gap": "Ultra-pure crystal growth in native lunar hard vacuum (10^-11 Torr) for advanced semiconductors",
        "asi_acceleration": "Decouples industrial compute manufacturing from Earth's gravitational well and biosphere",
    },
]

# =============================================================================
# 3. EMPIRICAL PREDICTIONS (12 ENTITIES)
# =============================================================================

PREDICTIONS: List[Dict[str, Any]] = [
    {
        "id": "pred_altman_agi_2026",
        "claim": "Artificial General Intelligence (AGI), traditionally understood as matching median human cognitive capability across all tasks, will be achieved by late 2026 or 2027.",
        "domain": "The AGI Race",
        "confidence": 0.85,
        "timeframe": "2026-2027",
        "evidence_for": "Rapid breakthrough in test-time compute search (o1/o3), automated code synthesis, and multi-modal reasoning.",
        "evidence_against": "Pre-training data exhaustion, massive inference compute cost per query, and physical embodiment gaps.",
        "resolved": False,
        "resolution": "Pending late 2026/2027 frontier evaluations",
        "created_at": "2026-09",
    },
    {
        "id": "pred_amodei_country_geniuses_2027",
        "claim": "By late 2026 or 2027, an AI datacenter cluster will possess the collective intellectual problem-solving capability of a 'country of geniuses' (50M Nobel laureates).",
        "domain": "The AGI Race",
        "confidence": 0.80,
        "timeframe": "2026-2027",
        "evidence_for": "Exponential scaling of reasoning compute, autonomous agent swarms, and Claude hybrid architectures.",
        "evidence_against": "Evaluation drift, benchmark contamination, and hardware power supply delays in 1 GW+ campuses.",
        "resolved": False,
        "resolution": "Pending 2027 model releases",
        "created_at": "2026-09",
    },
    {
        "id": "pred_musk_post_money_2036",
        "claim": "Money won't matter by 2036 as mass humanoid robotics and AGI drive the marginal cost of physical and cognitive labor to near-zero, enabling Universal High Income.",
        "domain": "Economics of Abundance & Post-Labor",
        "confidence": 0.65,
        "timeframe": "2036",
        "evidence_for": "Tesla Optimus scaling, Unitree $16k humanoids, collapse of robotics BOM, rapid automation of supply chains.",
        "evidence_against": "Inelastic physical positional goods (prime land, baseload power, rare earths), sovereign debt overhang, and power asymmetries.",
        "resolved": False,
        "resolution": "Pending 2036 macroeconomic audit",
        "created_at": "2026-09",
    },
    {
        "id": "pred_hassabis_jagged_agi_2028",
        "claim": "AGI will be achieved around 2028–2030, but will manifest as a 'jagged frontier'—superhuman in scientific discovery and math, but constrained in physical environments.",
        "domain": "The AGI Race",
        "confidence": 0.85,
        "timeframe": "2028-2030",
        "evidence_for": "AlphaFold 3, AlphaProof mathematical synthesis, persistent sim-to-real robotic transfer bottlenecks.",
        "evidence_against": "Rapid acceleration of physical AI foundation models (Nvidia Cosmos, Tesla FSD v13/v14).",
        "resolved": False,
        "resolution": "Pending 2028–2030 milestone verification",
        "created_at": "2026-09",
    },
    {
        "id": "pred_legg_50pct_2028",
        "claim": "There is a 50% probability that human-level Artificial General Intelligence will be created by 2028, tracking computational scaling trajectories since 2011.",
        "domain": "The AGI Race",
        "confidence": 0.50,
        "timeframe": "2028",
        "evidence_for": "Compute power doubling cadence, test-time inference scaling, and algorithmic efficiency gains.",
        "evidence_against": "Thermodynamic power wall, transformer supply shortages, and formal verification bottlenecks.",
        "resolved": False,
        "resolution": "Pending 2028",
        "created_at": "2026-09",
    },
    {
        "id": "pred_lecun_llm_deadend",
        "claim": "Autoregressive LLMs cannot achieve true human-level intelligence due to exponential error accumulation (1-e)^N and lack of underlying physical world models.",
        "domain": "The AGI Race",
        "confidence": 0.75,
        "timeframe": "2026-2030",
        "evidence_for": "Persistent hallucinations, inability to solve novel spatial physics puzzles without extensive fine-tuning, exponential cost of test-time search.",
        "evidence_against": "Empirical success of test-time search (o1/o3/R1) discovering novel mathematical proofs and algorithmic kernels.",
        "resolved": False,
        "resolution": "Pending structural paradigm shift to V-JEPA / AMI",
        "created_at": "2026-09",
    },
    {
        "id": "pred_huang_10000x_inference",
        "claim": "The transition from generative AI to reasoning models (100x) and agentic swarms (100x) creates a 10,000x explosion in inference compute demand per query.",
        "domain": "Semiconductors & Compute Fabric",
        "confidence": 0.90,
        "timeframe": "2025-2028",
        "evidence_for": "Multi-token speculative decoding, internal reflection tokens, tool execution sandboxes, and enterprise agent deployment.",
        "evidence_against": "Extreme algorithmic distillation, quantization (FP4/INT4), and Multi-Head Latent Attention compressing KV caches.",
        "resolved": False,
        "resolution": "Tracking hyperscaler datacenter CapEx buildouts",
        "created_at": "2026-09",
    },
    {
        "id": "pred_khosla_positional_scarcity",
        "claim": "Physical positional goods (prime metropolitan land, water rights, baseload power, and mineral queues) will maintain intense monetary pricing regardless of AI abundance.",
        "domain": "Economics of Abundance & Post-Labor",
        "confidence": 0.95,
        "timeframe": "2026-2040",
        "evidence_for": "Fixed terrestrial surface area, grid interconnection delays (5-7 years), Fred Hirsch positional economic theory.",
        "evidence_against": "Space habitats, deep-well geothermal abundance, virtual reality spatial substitution.",
        "resolved": False,
        "resolution": "Strongly supported by real estate and power asset market prices",
        "created_at": "2026-09",
    },
    {
        "id": "pred_acemoglu_power_concentration",
        "claim": "Technological abundance will concentrate institutional power, intellectual rents, and capital ownership rather than automatically eliminating money or hierarchy.",
        "domain": "Sovereign Capital & Geopolitics",
        "confidence": 0.85,
        "timeframe": "2026-2035",
        "evidence_for": "Historical industrial precedents (Engels' Pause), corporate market cap concentration ($22T in top 5 tech firms), IP enforcement.",
        "evidence_against": "Open-weight model proliferation (DeepSeek, Llama) destroying software pricing power.",
        "resolved": False,
        "resolution": "Tracking corporate profit share of GDP vs biological labor share",
        "created_at": "2026-09",
    },
    {
        "id": "pred_nordhaus_singularity_test",
        "claim": "An unconstrained economic singularity cannot occur in the physical world because elasticity of substitution is <1 for essential non-automated physical bottlenecks.",
        "domain": "Economics of Abundance & Post-Labor",
        "confidence": 0.80,
        "timeframe": "2026-2036",
        "evidence_for": "Baumol's cost disease in construction, healthcare regulation, high-voltage grid queues, and rare-earth refining.",
        "evidence_against": "Humanoid robotics achieving universal physical labor substitution across all extraction and manufacturing.",
        "resolved": False,
        "resolution": "Pending full physical labor substitution verification",
        "created_at": "2026-09",
    },
    {
        "id": "pred_amodei_50pct_white_collar",
        "claim": "Up to 50% of entry-level cognitive white-collar jobs across software, law, and finance will be displaced or substantially automated within 1 to 5 years (2025–2029).",
        "domain": "The AGI Race",
        "confidence": 0.80,
        "timeframe": "2025-2029",
        "evidence_for": "38% decline in junior developer postings, 85% automation of tier-1 support, agentic legal discovery tools.",
        "evidence_against": "Jevons Paradox expanding aggregate demand for complex software and bespoke institutional compliance.",
        "resolved": False,
        "resolution": "Tracking OECD employment and labor elasticity telemetry",
        "created_at": "2026-09",
    },
    {
        "id": "pred_fusion_commercial_net_2032",
        "claim": "The first commercial-scale modular fusion power plant will deliver net electricity to a public or hyperscaler industrial grid by 2032.",
        "domain": "Energy: Fusion & Fission",
        "confidence": 0.70,
        "timeframe": "2028-2032",
        "evidence_for": "CFS SPARC D-T plasma demonstration, Helion Orion 50 MW PPA with Microsoft, private fusion capital ($7B+).",
        "evidence_against": "Tritium breeding blanket engineering limits, plasma disruption containment, and magnet neutron embrittlement.",
        "resolved": False,
        "resolution": "Pending 2028 Helion and 2030 CFS commercial operational tests",
        "created_at": "2026-09",
    },
]

# =============================================================================
# 4. PHYSICS CONSTRAINTS (8 ENTITIES)
# =============================================================================

PHYSICS_CONSTRAINTS: List[Dict[str, Any]] = [
    {
        "id": "phys_autoregressive_drift",
        "constraint_name": "Exponential Error Drift in Autoregressive Generation",
        "domain": "The AGI Race",
        "law": "Probability of ungrounded token sequence correctness decays as (1-epsilon)^N.",
        "current_limit": "Autoregressive generation degrades significantly past 5,000–10,000 unverified sequential reasoning steps.",
        "theoretical_limit": "As N -> infinity, P(correct) -> 0 unless bounded by an external formal verifier or energy-based world model.",
        "gap_opportunity": "Hybrid architectures combining autoregressive generators with Lean 4 / Coq mathematical verifiers and V-JEPA world models.",
    },
    {
        "id": "phys_landauer_dissipation_limit",
        "constraint_name": "Landauer Thermodynamic Erasure Limit",
        "domain": "Semiconductors & Compute Fabric",
        "law": "Minimum energy required to erase one bit of information is E = k_B * T * ln(2) (~2.87e-21 Joules at 300K).",
        "current_limit": "Modern CMOS silicon operates at ~10^-14 Joules/FLOP (~7 orders of magnitude above the Landauer bound).",
        "theoretical_limit": "2.87e-21 Joules per bit erasure at room temperature.",
        "gap_opportunity": "Reversible adiabatic CMOS, cryogenic superconducting RSFQ logic, and optical computing closing 4 orders of magnitude.",
    },
    {
        "id": "phys_heat_flux_silicon_die",
        "constraint_name": "Silicon Die Heat Flux & Microfluidic Dissipation Ceiling",
        "domain": "Semiconductors & Compute Fabric",
        "law": "Fourier's Law of Thermal Conduction: q = -k * grad(T); maximum heat flux removable without exceeding junction temperature (105°C).",
        "current_limit": "Air cooling fails past 100 W/cm²; single-phase direct-to-chip liquid cooling reaches limit at 150–200 W/cm².",
        "theoretical_limit": "Direct-to-chip two-phase microfluidic dielectric boiling ceiling (~350–500 W/cm²).",
        "gap_opportunity": "3D integrated microfluidic silicon cooling channels etched directly into the backside of compute dies.",
    },
    {
        "id": "phys_in_vivo_biological_clock",
        "constraint_name": "In-Vivo Biological Replication and Organism Turnover Ceiling",
        "domain": "Longevity, Biotech & Augmentation",
        "law": "Cell division cycle kinetics and organism chronological maturation cannot be accelerated infinitely in living biology.",
        "current_limit": "Mammalian in-vivo clinical trials and safety toxicity readouts require 6 to 36 calendar months.",
        "theoretical_limit": "Bounded by protein synthesis rates (~20 amino acids/sec) and cellular mitosis cycle duration (~24 hours).",
        "gap_opportunity": "In-silico whole-cell simulations and microfluidic organ-on-a-chip platforms compressing preclinical screening to hours.",
    },
    {
        "id": "phys_dysprosium_magnetic_saturation",
        "constraint_name": "Magnetic Saturation in Rare-Earth Permanent Magnets",
        "domain": "Humanoid & Embodied Robotics",
        "law": "Slater-Pauling curve and magnetic domain saturation flux density (B_sat) in NdFeB-Dy alloys.",
        "current_limit": "Remanence B_r ~ 1.3–1.5 Tesla; coercivity H_cj drops sharply above 150°C without heavy dysprosium doping.",
        "theoretical_limit": "Fe-Co alloys reach absolute Slater-Pauling limit of ~2.45 Tesla at room temperature.",
        "gap_opportunity": "Iron-nitride (Fe16N2) rare-earth-free permanent magnets and axial-flux dual-rotor stator topologies.",
    },
    {
        "id": "phys_lawson_triple_product_fusion",
        "constraint_name": "Lawson Criterion for Net-Electricity Fusion",
        "domain": "Energy: Fusion & Fission",
        "law": "Plasma density (n), confinement time (tau), and temperature (T): n * tau * T >= 3e21 keV * s / m^3 for D-T ignition.",
        "current_limit": "Experimental tokamaks achieve scientific Q > 1 transiently (NIF / JET); engineering Q_eng remains < 1.",
        "theoretical_limit": "Q_eng >= 5–10 required to offset recirculating cryogenic and magnet heating power.",
        "gap_opportunity": "High-field REBCO magnets (>20 Tesla) shrinking tokamak volume by 40x while preserving Lawson triple-product margins.",
    },
    {
        "id": "phys_large_power_transformer_copper",
        "constraint_name": "Transformer Core Saturation & High-Voltage Interconnect Lead-Time",
        "domain": "Energy: Fusion & Fission",
        "law": "Electromagnetic induction in silicon-steel laminated cores; magnetic saturation limit (~1.8–2.0 Tesla).",
        "current_limit": "345–765 kV step-up transformers require 48-month manufacturing lead times due to electrical steel and copper wire shortages.",
        "theoretical_limit": "Limited by specialized high-permeability grain-oriented (GOES) electrical steel rolling capacity.",
        "gap_opportunity": "Behind-the-meter co-located nuclear SMRs and HVDC microgrids bypassing public AC transmission corridors.",
    },
    {
        "id": "phys_atmospheric_radiative_forcing_compute",
        "constraint_name": "Planetary Heat Dissipation & Biospheric Thermal Budget",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "law": "First and Second Laws of Thermodynamics: All electrical energy consumed by computation is converted into sensible heat.",
        "current_limit": "Datacenters consume ~50 GW globally (<0.03% of planetary solar radiative budget).",
        "theoretical_limit": "At >1,000 GW aggregate compute, localized heat dissipation causes microclimate thermal pollution, driving compute off-world or to ocean floors.",
        "gap_opportunity": "Deep benthic ocean-floor datacenters (1,000m depth) and space-based orbital compute radiators rejecting heat directly to 3K CMB.",
    },
]

# =============================================================================
# 5. RESOURCE NODES (THE 4 HARD CURRENCIES + ASSETS) (6 ENTITIES)
# =============================================================================

RESOURCE_NODES: List[Dict[str, Any]] = [
    {
        "id": "res_firm_baseload_megawatts",
        "name": "Firm Baseload Power (Gigawatts of 24/7 Clean Electricity)",
        "type": "Thermodynamic Flow Capital",
        "why_scarce": "The first law of thermodynamics cannot be inflated; high-voltage grid queues and transformer shortages create an absolute energy ceiling.",
        "current_controller": "Nuclear operators (Constellation, Vistra), geothermal pioneers (Fervo), sovereign Gulf grids (UAE/Saudi)",
        "access_path": "Direct behind-the-meter (BTM) PPAs with SMR, fission restarts, or deep geothermal sites",
        "value_2040": "The ultimate primary currency of civilization; goods and compute transactions are priced directly in Megawatt-Hours (MWh)",
    },
    {
        "id": "res_exaflops_coherent_compute",
        "name": "Exaflops of Verified Coherent Compute",
        "type": "Cognitive Inference Capital",
        "why_scarce": "Advanced lithography packaging (CoWoS-L), HBM memory bandwidth, and sub-10-microsecond optical interconnect fabrics.",
        "current_controller": "OpenAI/Microsoft Stargate, Meta, Google, xAI, ByteDance, Sovereign SWFs",
        "access_path": "Cryptographic compute-allocation tokens and multi-year hyperscaler capacity reservations",
        "value_2040": "Global cognitive currency; trades on liquid decentralized clearinghouses as FP8 ExaFLOP-hours",
    },
    {
        "id": "res_prime_spatial_territory",
        "name": "Prime Deeded Spatial Territory & Defensible Land",
        "type": "Positional Spatial Capital",
        "why_scarce": "Fixed terrestrial planetary surface area (510M km²); waterfront land and high-amenity metropolitan topography cannot be manufactured.",
        "current_controller": "Sovereign nations, historical landholding trusts, real estate sovereign funds",
        "access_path": "Deeded physical ownership, Georgist Land Value Tax compliance, kinetic defense pacts",
        "value_2040": "Supreme positional asset clearing luxury markets; completely immune to robotic manufacturing deflation",
    },
    {
        "id": "res_heavy_rare_earth_alloys",
        "name": "Heavy Rare-Earth Elements (Dysprosium & Neodymium)",
        "type": "Critical Elemental Capital",
        "why_scarce": "Essential dopants for high-torque permanent magnet motors in humanoid robots; 90%+ refining concentrated in China.",
        "current_controller": "China Northern Rare Earth Group, MP Materials, Lynas Rare Earths",
        "access_path": "Long-term sovereign bilateral offtake treaties and deep-sea polymetallic nodule harvesting (CCZ)",
        "value_2040": "Physical hardware manufacturing chokepoint governing the global cadence of humanoid robot deployments",
    },
    {
        "id": "res_grid_interconnection_queues",
        "name": "High-Voltage Grid Interconnection Queue Slots",
        "type": "Regulatory & Transmission Capital",
        "why_scarce": "FERC/PJM/ERCOT queue backlog exceeding 5–7 years due to transmission line capacity limits.",
        "current_controller": "Legacy regional transmission organizations (RTOs) and early merchant utility developers",
        "access_path": "Acquiring decommissioned coal/gas sites with pre-approved grandfathered 500kV substations",
        "value_2040": "Worth more than the hardware itself during the 2026–2030 transition window",
    },
    {
        "id": "res_lunar_polar_water_ice",
        "name": "Lunar South Pole Water Ice Reserves",
        "type": "Off-World Propellant Capital",
        "why_scarce": "Permanently shadowed crater deposits (Shackleton, Cabeus); essential feed for liquid oxygen/hydrogen deep-space propellant.",
        "current_controller": "Unclaimed international territory governed by Artemis Accords vs. Sino-Russian ILRS contestation",
        "access_path": "Autonomous cryogenic surface drillers and solar thermal sublimation depots",
        "value_2040": "The lifeblood of off-world cis-lunar industrial transport and asteroid propellant logistics",
    },
]

# =============================================================================
# 6. ASI SCENARIOS (4 ENTITIES)
# =============================================================================

ASI_SCENARIOS: List[Dict[str, Any]] = [
    {
        "id": "scen_post_labor_abundance_2036",
        "world": "Muskian Post-Money Abundance & Universal High Income",
        "trigger": "Tesla Optimus and Chinese humanoid fleets scale to 50M+ units; marginal physical and cognitive labor collapses to near-zero.",
        "probability": 0.35,
        "timeline": "2035-2040",
        "impact_on_labor": "Human wage labor becomes purely voluntary; 95%+ of goods and services produced autonomously.",
        "impact_on_capital": "Fiat currency undergoes terminal deflation; purchasing power over manufactured goods approaches infinity.",
        "impact_on_humanity": "Eradication of absolute material poverty; existential crisis of purpose and meaning.",
        "winners": "Citizens worldwide receiving automated physical dividends; humanoid robotics manufacturers; energy baseload owners.",
        "losers": "Traditional fiat debt structures, commercial retail landlords, legacy human staffing agencies.",
        "recommended_position": "Accumulate physical energy infrastructure (Gigawatts) and verified compute equity; prepare for post-money resource allocation.",
    },
    {
        "id": "scen_oligarchic_positional_capture",
        "world": "Positional Scarcity & Algorithmic Rentier Economy",
        "trigger": "Khosla/Acemoglu dynamics dominate: physical positional bottlenecks (land, power, mineral queues) concentrate 95% of wealth in top 0.01%.",
        "probability": 0.40,
        "timeline": "2028-2036",
        "impact_on_labor": "Mass structural displacement of white- and blue-collar labor; biological wages fall below subsistence without state intervention.",
        "impact_on_capital": "Hyper-concentration of capital into proprietary foundation model cartels and physical positional asset owners.",
        "impact_on_humanity": "Deep societal stratification; gated physical sanctuaries vs. automated public dole enclaves.",
        "winners": "Hyperscale AI founders, prime metropolitan real estate holders, sovereign defense contractors.",
        "losers": "Displaced cognitive middle class, un-augmented biological workers, sovereign states reliant on payroll taxes.",
        "recommended_position": "Acquire un-inflatable physical spatial assets (land), sovereign grid interconnects, and private AI infrastructure equity.",
    },
    {
        "id": "scen_sovereign_tri_stack_cold_war",
        "world": "The Sovereign Tri-Stack & Mutually Assured Cyber Disruption",
        "trigger": "Geopolitical fragmentation splits planetary compute into Western Hyperscale, Sino-Eurasian State, and Petro-Compute Blocs.",
        "probability": 0.60,
        "timeline": "2030-2046",
        "impact_on_labor": "National mobilization of automated manufacturing; robotics production converted to sovereign defense and drone swarms.",
        "impact_on_capital": "Bifurcated capital flows; stringent export controls and sovereign compute sovereignty mandates.",
        "impact_on_humanity": "Permanent state of algorithmic cyber-deterrence; high security perimeters and strict digital provenance tracking.",
        "winners": "Defense AI primes (Palantir, Anduril), domestic semiconductor foundries (TSMC/Intel), neutral petro-compute havens (UAE).",
        "losers": "Globalized open-source collaboration, unaligned peripheral nations without sovereign compute capacity.",
        "recommended_position": "Align investments with Western and neutral Gulf sovereign compute corridors; hedge geopolitical kinetic risk.",
    },
    {
        "id": "scen_biological_longevity_singularity",
        "world": "Amodei Biological Renaissance & Longevity Escape Velocity",
        "trigger": "In-silico whole-cell simulations and autonomous AI chemistry swarms compress 100 years of biological Nobel discoveries into 8 years.",
        "probability": 0.50,
        "timeline": "2027-2035",
        "impact_on_labor": "Workforce healthspan expands dramatically; elimination of age-related cognitive decline and retirement cliff.",
        "impact_on_capital": "Healthcare system shifts from reactive disease management ($4T/yr) to low-cost preventative epigenetic maintenance.",
        "impact_on_humanity": "Eradication of major viral, cardiovascular, and oncological mortality; human healthy life expectancy breaches 120+ years.",
        "winners": "Computational biology platforms (Isomorphic, Xaira, Altos), preventative biotech founders, human healthspan.",
        "losers": "Legacy pharmaceutical business models reliant on chronic disease symptom management, life insurance actuarial models.",
        "recommended_position": "Invest heavily in AI biological foundation models, epigenetic reprogramming pipelines, and personal longevity maintenance.",
    },
]

# =============================================================================
# 7. CROSS-DOMAIN RELATIONSHIPS (WAVE 7)
# =============================================================================

RELATIONSHIPS_WAVE7: List[tuple[str, str, str, str]] = [
    # Company -> Domain (COMP_IN_DOMAIN)
    ("comp_openai_stargate", "dom_ai", "Company", "Domain"),
    ("comp_anthropic_reasoning", "dom_ai", "Company", "Domain"),
    ("comp_deepseek_mla", "dom_ai", "Company", "Domain"),
    ("comp_moonshot_kimi", "dom_ai", "Company", "Domain"),
    ("comp_meta_fair_jepa", "dom_ai", "Company", "Domain"),
    ("comp_nvidia_physical_ai", "dom_semiconductors", "Company", "Domain"),
    ("comp_cfs_sparc", "dom_energy", "Company", "Domain"),
    ("comp_helion_orion", "dom_energy", "Company", "Domain"),
    ("comp_form_energy_grid", "dom_adjacent", "Company", "Domain"),
    ("comp_retro_bio_rejuvenation", "dom_longevity", "Company", "Domain"),
    ("comp_altos_reprogramming", "dom_longevity", "Company", "Domain"),
    ("comp_tesla_optimus_fab", "dom_robotics", "Company", "Domain"),
    ("comp_figure_robotics", "dom_robotics", "Company", "Domain"),
    ("comp_unitree_robotics", "dom_robotics", "Company", "Domain"),
    ("comp_palantir_maven_titan", "dom_defense", "Company", "Domain"),
    ("comp_mgx_sovereign_compute", "dom_sovereign_capital", "Company", "Domain"),

    # Technology -> Domain (TECH_IN_DOMAIN)
    ("tech_test_time_compute_mcts", "dom_ai", "Technology", "Domain"),
    ("tech_multi_head_latent_attention", "dom_ai", "Technology", "Domain"),
    ("tech_vjepa_world_models", "dom_ai", "Technology", "Domain"),
    ("tech_physical_ai_world_foundations", "dom_semiconductors", "Technology", "Domain"),
    ("tech_pulsed_frc_fusion", "dom_energy", "Technology", "Domain"),
    ("tech_hts_sparc_tokamak", "dom_energy", "Technology", "Domain"),
    ("tech_iron_air_multiday_storage", "dom_adjacent", "Technology", "Domain"),
    ("tech_epigenetic_partial_reprogramming", "dom_longevity", "Technology", "Domain"),
    ("tech_insilico_whole_cell_simulation", "dom_ai_biology", "Technology", "Domain"),
    ("tech_humanoid_roller_screw_actuation", "dom_robotics", "Technology", "Domain"),
    ("tech_tactile_mems_skin", "dom_robotics", "Technology", "Domain"),
    ("tech_delegated_agentic_auth", "dom_agentic_commerce", "Technology", "Domain"),
    ("tech_btm_microgrid_smr", "dom_smr_nuclear", "Technology", "Domain"),
    ("tech_gigabit_cortical_interface", "dom_neuro", "Technology", "Domain"),
    ("tech_space_based_solar_beaming", "dom_space", "Technology", "Domain"),
    ("tech_lunar_isru_mass_driver", "dom_space_resources", "Technology", "Domain"),

    # Prediction -> Domain (PRED_IN_DOMAIN)
    ("pred_altman_agi_2026", "dom_ai", "Prediction", "Domain"),
    ("pred_amodei_country_geniuses_2027", "dom_ai", "Prediction", "Domain"),
    ("pred_musk_post_money_2036", "dom_abundance", "Prediction", "Domain"),
    ("pred_hassabis_jagged_agi_2028", "dom_ai", "Prediction", "Domain"),
    ("pred_legg_50pct_2028", "dom_ai", "Prediction", "Domain"),
    ("pred_lecun_llm_deadend", "dom_ai", "Prediction", "Domain"),
    ("pred_huang_10000x_inference", "dom_semiconductors", "Prediction", "Domain"),
    ("pred_khosla_positional_scarcity", "dom_abundance", "Prediction", "Domain"),
    ("pred_acemoglu_power_concentration", "dom_sovereign_capital", "Prediction", "Domain"),
    ("pred_nordhaus_singularity_test", "dom_abundance", "Prediction", "Domain"),
    ("pred_amodei_50pct_white_collar", "dom_ai", "Prediction", "Domain"),
    ("pred_fusion_commercial_net_2032", "dom_energy", "Prediction", "Domain"),

    # Resource -> Domain (RES_IN_DOMAIN)
    ("res_firm_baseload_megawatts", "dom_energy", "ResourceNode", "Domain"),
    ("res_exaflops_coherent_compute", "dom_semiconductors", "ResourceNode", "Domain"),
    ("res_prime_spatial_territory", "dom_abundance", "ResourceNode", "Domain"),
    ("res_heavy_rare_earth_alloys", "dom_robotics", "ResourceNode", "Domain"),
    ("res_grid_interconnection_queues", "dom_energy", "ResourceNode", "Domain"),
    ("res_lunar_polar_water_ice", "dom_space_resources", "ResourceNode", "Domain"),

    # Company -> Technology (COMP_BUILDS_TECH)
    ("comp_openai_stargate", "tech_test_time_compute_mcts", "Company", "Technology"),
    ("comp_deepseek_mla", "tech_multi_head_latent_attention", "Company", "Technology"),
    ("comp_meta_fair_jepa", "tech_vjepa_world_models", "Company", "Technology"),
    ("comp_nvidia_physical_ai", "tech_physical_ai_world_foundations", "Company", "Technology"),
    ("comp_helion_orion", "tech_pulsed_frc_fusion", "Company", "Technology"),
    ("comp_cfs_sparc", "tech_hts_sparc_tokamak", "Company", "Technology"),
    ("comp_form_energy_grid", "tech_iron_air_multiday_storage", "Company", "Technology"),
    ("comp_altos_reprogramming", "tech_epigenetic_partial_reprogramming", "Company", "Technology"),
    ("comp_tesla_optimus_fab", "tech_humanoid_roller_screw_actuation", "Company", "Technology"),
    ("comp_figure_robotics", "tech_tactile_mems_skin", "Company", "Technology"),

    # Scenario -> Company (SCENARIO_ENABLES_COMP)
    ("scen_post_labor_abundance_2036", "comp_tesla_optimus_fab", "ASIScenario", "Company"),
    ("scen_oligarchic_positional_capture", "comp_openai_stargate", "ASIScenario", "Company"),
    ("scen_sovereign_tri_stack_cold_war", "comp_palantir_maven_titan", "ASIScenario", "Company"),
    ("scen_biological_longevity_singularity", "comp_altos_reprogramming", "ASIScenario", "Company"),
    ("scen_sovereign_tri_stack_cold_war", "comp_mgx_sovereign_compute", "ASIScenario", "Company"),
]

# =============================================================================
# SEED FUNCTION
# =============================================================================

async def seed_wave7(engine) -> None:
    """Insert Wave 7 entities and cross-domain relationships into KùzuDB."""
    logger.info("Starting Wave 7 Seeding: Frontier AI CEOs, Musk 2036 Thesis & 20-Year Horizon...")

    # 1. Seed Companies
    logger.info(f"Seeding {len(COMPANIES)} Companies...")
    for comp in COMPANIES:
        try:
            await engine.add_node("Company", comp)
        except Exception as e:
            logger.warning(f"Failed to add Company {comp['id']}: {e}")

    # 2. Seed Technologies
    logger.info(f"Seeding {len(TECHNOLOGIES)} Technologies...")
    for tech in TECHNOLOGIES:
        try:
            await engine.add_node("Technology", tech)
        except Exception as e:
            logger.warning(f"Failed to add Technology {tech['id']}: {e}")

    # 3. Seed Predictions
    logger.info(f"Seeding {len(PREDICTIONS)} Predictions...")
    for pred in PREDICTIONS:
        try:
            await engine.add_node("Prediction", pred)
        except Exception as e:
            logger.warning(f"Failed to add Prediction {pred['id']}: {e}")

    # 4. Seed Physics Constraints
    logger.info(f"Seeding {len(PHYSICS_CONSTRAINTS)} Physics Constraints...")
    for phys in PHYSICS_CONSTRAINTS:
        try:
            await engine.add_node("PhysicsConstraint", phys)
        except Exception as e:
            logger.warning(f"Failed to add PhysicsConstraint {phys['id']}: {e}")

    # 5. Seed Resource Nodes
    logger.info(f"Seeding {len(RESOURCE_NODES)} Resource Nodes...")
    for res in RESOURCE_NODES:
        try:
            await engine.add_node("ResourceNode", res)
        except Exception as e:
            logger.warning(f"Failed to add ResourceNode {res['id']}: {e}")

    # 6. Seed ASI Scenarios
    logger.info(f"Seeding {len(ASI_SCENARIOS)} ASI Scenarios...")
    for scen in ASI_SCENARIOS:
        try:
            await engine.add_node("ASIScenario", scen)
        except Exception as e:
            logger.warning(f"Failed to add ASIScenario {scen['id']}: {e}")

    # 7. Seed Relationships
    logger.info(f"Seeding {len(RELATIONSHIPS_WAVE7)} Wave 7 Cross-Domain Relationships...")
    rel_map = {
        ("Company", "Domain"): "COMP_IN_DOMAIN",
        ("Technology", "Domain"): "TECH_IN_DOMAIN",
        ("Prediction", "Domain"): "PRED_IN_DOMAIN",
        ("ResourceNode", "Domain"): "RES_IN_DOMAIN",
        ("Company", "Technology"): "COMP_BUILDS_TECH",
        ("ASIScenario", "Company"): "SCENARIO_ENABLES_COMP",
    }

    for from_id, to_id, from_type, to_type in RELATIONSHIPS_WAVE7:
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

    logger.info("Wave 7 seeding complete!")
