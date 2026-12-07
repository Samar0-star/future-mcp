"""Wave 2 Seed Data: Physical & Embodied Systems for FUTURE OS Knowledge Graph.

Covers:
1. Humanoid & Embodied Robotics
2. Realistic Androids & Human-Facsimile Robotics
3. Autonomous Vehicles & Robotic Transportation
4. Defense, Dual-Use & Autonomous Weapons
"""

import os
import sys
from pathlib import Path

# Ensure mcp repository root is in python path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import json
import logging
from rich.console import Console
from rich.progress import track

console = Console()
logger = logging.getLogger("seed_wave2")

# ═══════════════════════════════════════════════════════════════
# 1. COMPANIES (20 entities)
# ═══════════════════════════════════════════════════════════════
COMPANIES = [
    {
        "id": "comp_figure_ai",
        "name": "Figure AI, Inc.",
        "domain": "dom_robotics",
        "vision": "Deploy autonomous general-purpose humanoid robots (Figure 03) across commercial manufacturing and domestic environments.",
        "infrastructure_layer": "Physical Embodied AI & Bipedal Humanoid Hardware",
        "monopoly_vector": "Vertically integrated humanoid fleet data flywheels and proprietary Helix VLA models",
        "moat_type": "Data Flywheel + Proprietary Actuator Hardware + Automotive Manufacturing Offtake",
        "founder_leverage": "Brett Adcock (serial deep-tech founder: Archer Aviation, Vettery, Figure; high-velocity capital deployment)",
        "terafab_relationship": "High-volume consumer of leading-edge AI inference silicon and high-density GaN motor drives",
        "capital_path": "Series C $1B+ raise at $39B valuation (Sep 2025); backed by Microsoft, OpenAI, Nvidia, Jeff Bezos, Parkway",
        "asi_survival": "High; primary physical manifestation platform for general artificial superintelligence in macro-labor tasks",
        "created_at": "2026-09"
    },
    {
        "id": "comp_unitree",
        "name": "Unitree Robotics",
        "domain": "dom_robotics",
        "vision": "Make legged and humanoid robots as ubiquitous, affordable, and accessible as smartphones and consumer drones.",
        "infrastructure_layer": "Mass Consumer & Industrial Bipedal/Quadruped Robotics",
        "monopoly_vector": "Extreme BOM Cost Reduction & Global Direct-to-Consumer Robotic Hardware Volume",
        "moat_type": "Proprietary high-torque low-cost joint motors, rapid hardware iteration, dominant direct supply chains",
        "founder_leverage": "Xingxing Wang (pioneering quadruped robotics engineer, relentless hardware cost optimization)",
        "terafab_relationship": "Consumer of low-cost domestic inference silicon and mass automotive-grade power semiconductors",
        "capital_path": "Completed Shanghai STAR Market IPO in August 2026 raising ~$904M at ~$9B valuation. 2025 revenue ~$235M-$252M; G1 base priced at $13,500.",
        "asi_survival": "High - Will produce millions of low-cost robotic embodiments to absorb embodied general AI models",
        "created_at": "2026-09"
    },
    {
        "id": "comp_agibot",
        "name": "AgiBot (Zhiyuan Robotics)",
        "domain": "dom_robotics",
        "vision": "Create general-purpose embodied intelligence robots with leading AI reasoning and robust bipedal agility.",
        "infrastructure_layer": "Commercial Humanoid Robotics & Industrial Dual-Arm Logistics",
        "monopoly_vector": "Chinese Domestic Enterprise Industrial Offtake & Rapid Multi-Form-Factor Lineups",
        "moat_type": "Broad product matrix (Expedition, Raise, Lingxi), tight integration with domestic automotive/electronics manufacturing",
        "founder_leverage": "Zhihui Jun (Peng Zhihui, former Huawei 'Genius Youth' prodigy, massive Chinese developer ecosystem follow-through)",
        "terafab_relationship": "Direct integration with domestic Chinese AI training clusters and automotive-grade motor drives",
        "capital_path": "Hong Kong (HKEX) IPO filing targeting $5.1B-$6.4B valuation (HK$40B-HK$50B); backed by Hillhouse, CDH, and domestic strategic industrial syndicates.",
        "asi_survival": "High - Leading Chinese candidate for national-scale manufacturing robotic automation",
        "created_at": "2026-09"
    },
    {
        "id": "comp_agility",
        "name": "Agility Robotics",
        "domain": "dom_robotics",
        "vision": "Build bipedal robots that work alongside humans in commercial logistics, warehousing, and manufacturing workflows.",
        "infrastructure_layer": "Industrial Logistics Humanoids & Fleet Warehouse Automation",
        "monopoly_vector": "Tote-Handling Warehouse Specialization & Amazon Operations Integration",
        "moat_type": "Proven enterprise customer pilots (Amazon, GXO Logistics), dedicated RoboFab manufacturing infrastructure",
        "founder_leverage": "Damion Shelton & Jonathan Hurst (Oregon State University legged locomotion pioneers; academic rigor to commercial production)",
        "terafab_relationship": "Volume buyer of industrial brushless DC motors, carbon-fiber structural elements, and vision compute chips",
        "capital_path": "Series B/C funded by Amazon Industrial Innovation Fund, DCVC, Playground Global; scaling RoboFab in Salem, OR",
        "asi_survival": "Medium - Deep commercial beachhead in warehouses, but face competition from full-DoF general humanoids",
        "created_at": "2026-09"
    },
    {
        "id": "comp_boston_dynamics",
        "name": "Boston Dynamics",
        "domain": "dom_robotics",
        "vision": "Create exceptional robots that enrich people's lives through advanced dynamic mobility and manipulation.",
        "infrastructure_layer": "High-Performance Dynamic Humanoid & Quadruped Systems",
        "monopoly_vector": "Unrivaled Kinematic Agility, Dynamic Balance, and Google DeepMind Physical AI Partnerships",
        "moat_type": "30+ years of dynamic locomotion patents, electric Atlas 360-degree joint actuation, Hyundai manufacturing testing ground",
        "founder_leverage": "Robert Playter executive direction; Hyundai Motor Group industrial scale and automotive integration",
        "terafab_relationship": "Deployment in Hyundai automotive assembly lines worldwide; joint AI research with Google DeepMind",
        "capital_path": "Acquired by Hyundai Motor Group for $1.1B (2021); Hyundai bought out SoftBank's remaining stake for ~$325M in July 2026 achieving 100% ownership. Fully electric Atlas in factory pilots.",
        "asi_survival": "High; best-in-class dynamic mechanical architecture capable of executing any policy an ASI generates",
        "created_at": "2026-09"
    },
    {
        "id": "comp_apptronik",
        "name": "Apptronik, Inc.",
        "domain": "dom_robotics",
        "vision": "Build versatile, human-centered humanoid robots (Apollo) designed to work safely alongside humans in manufacturing lines.",
        "infrastructure_layer": "Modular Humanoid Actuation & Automotive Kit Transportation",
        "monopoly_vector": "Tier-1 automotive production line contracts, anchored by Mercedes-Benz pilot line integrations",
        "moat_type": "Modular Actuator Architecture (DRACO heritage) + Automotive Manufacturing Partnerships",
        "founder_leverage": "Jeff Cardenas & Dr. Luis Sentis (UT Austin Human Centered Robotics Lab pedigree, NASA Valkyrie legacy)",
        "terafab_relationship": "Integrator of commercial industrial microcontrollers, vision sensors, and safe compliant force actuators",
        "capital_path": "Venture funded by Capital Factory, Perot Jain; commercial enterprise contracts with Mercedes-Benz and commercial logistics",
        "asi_survival": "Medium; high safety compliance provides defensive moat in strict EU/US labor environments",
        "created_at": "2026-09"
    },
    {
        "id": "comp_neura",
        "name": "Neura Robotics GmbH",
        "domain": "dom_robotics",
        "vision": "Establish the European sovereign Cognitive Robotics platform via multi-sensor fusion, touchless safety, and 4NE1 humanoids.",
        "infrastructure_layer": "Cognitive Sensor Fusion & Industrial Human-Robot Collaboration",
        "monopoly_vector": "Proprietary integrated cognitive sensors (vision, acoustics, tactile) and massive capital infusion from sovereign/stablecoin allocators",
        "moat_type": "European Industrial Base Alliances (Bosch, Qualcomm) + Integrated Proprietary Sensor Architecture",
        "founder_leverage": "David Reger (German industrial automation pioneer driving hardware-software unified cognitive stacks)",
        "terafab_relationship": "Consumer of Qualcomm AI hubs, automotive industrial silicon, and Bosch sensor components",
        "capital_path": "Raised $1.4B Series C in June 2026 led by Tether with Amazon, Nvidia, Qualcomm, and Bosch participating",
        "asi_survival": "High; capitalized to build independent European manufacturing and physical AI testing hubs",
        "created_at": "2026-09"
    },
    {
        "id": "comp_engineered_arts",
        "name": "Engineered Arts Ltd.",
        "domain": "dom_androids",
        "vision": "Create breathtakingly lifelike human-facsimile androids that master non-verbal human affective communication.",
        "infrastructure_layer": "Biomimetic Facial Actuation & Affective Interaction OS (Tritium)",
        "monopoly_vector": "Gold standard in bio-realistic expressive robotics: Ameca platform with 61 DoF and 27 facial actuators",
        "moat_type": "Facial Kinematic IP + Silicone Elastomer Formulation + Tritium Cloud Robotic Control Architecture",
        "founder_leverage": "Will Jackson (UK robotics pioneer translating fine-arts biomimicry into high-precision mechanical mechatronics)",
        "terafab_relationship": "Consumer of miniature micro-servos, embedded cameras, and low-latency audio processing chips",
        "capital_path": "Privately owned profitable high-margin commercial R&D and bespoke manufacturing ($250k unit sales, leasing)",
        "asi_survival": "High; indispensable interface layer for human-AI social grounding, psychological alignment, and hospitality",
        "created_at": "2026-09"
    },
    {
        "id": "comp_hanson_robotics",
        "name": "Hanson Robotics",
        "domain": "dom_androids",
        "vision": "Develop empathetic, compassionate androids that achieve true synthetic emotional intelligence and human rapport.",
        "infrastructure_layer": "Patented Biomimetic Frubber Skin & Affective Conversational Robotics",
        "monopoly_vector": "Proprietary Frubber material science mimicking biological facial soft-tissue mechanics and global brand icon (Sophia)",
        "moat_type": "Material Science Patents (Frubber) + Cultural/Brand Dominance in Humanoid Societal Engagement",
        "founder_leverage": "David Hanson (former Disney sculptor and PhD roboticist combining aesthetics with cognitive synthetic psychology)",
        "terafab_relationship": "Consumer of embedded micro-actuators and conversational multimodal inference hardware",
        "capital_path": "Hong Kong / US private venture and research contracts; tokenized AI research tie-ins (SingularityNET)",
        "asi_survival": "Medium; strong aesthetic brand, but faces pressure from industrial-grade mechatronics manufacturers",
        "created_at": "2026-09"
    },
    {
        "id": "comp_avita",
        "name": "AVITA Inc. / Hiroshi Ishiguro Laboratories",
        "domain": "dom_androids",
        "vision": "Realize a cybernetic avatar society where human presence, social interaction, and labor transcend physical biological constraints.",
        "infrastructure_layer": "Tele-Operated Cybernetic Avatars & Synthetic Human Duplication",
        "monopoly_vector": "Pioneering Geminoid and Erica platforms; Japanese government Moonshot R&D Project leadership",
        "moat_type": "Deep Cognitive Psychology / Telepresence Patents + Japanese Sovereign Moonshot Program Endorsement",
        "founder_leverage": "Hiroshi Ishiguro (Osaka University professor and global authority on android cognitive science and the uncanny valley)",
        "terafab_relationship": "Utilizer of precision pneumatic actuators, silicone molding processes, and low-latency streaming chips",
        "capital_path": "Japanese corporate consortia (SBI Investment, CyberAgent, Dai-ichi Life) and MEXT Moonshot funding grants",
        "asi_survival": "High; critical for post-biological telepresence, eldercare interaction, and identity virtualization",
        "created_at": "2026-09"
    },
    {
        "id": "comp_waymo",
        "name": "Waymo LLC (Alphabet)",
        "domain": "dom_transport",
        "vision": "Build the World's Most Experienced Driver to provide autonomous, shared, clean, and ubiquitous urban mobility.",
        "infrastructure_layer": "L4 Autonomous Driving Systems & Commercial Robotaxi Fleets",
        "monopoly_vector": "Commercial volume monopoly: 500,000+ paid rides/week across 10+ metro regions scaling to 1M weekly rides",
        "moat_type": "Multi-Modal Sensor Suite (6th Gen LiDAR/Radar/Vision) + Alphabet Infrastructure + Multi-Billion-Mile Safety Ledger",
        "founder_leverage": "Tekedra Mawakana & Dmitri Dolgov (deepest operational safety bench and longest autonomous software heritage)",
        "terafab_relationship": "Massive purchaser of automotive compute SoCs, custom LiDAR silicon, and automotive camera sensors",
        "capital_path": "Multi-billion parent funding from Alphabet ($5B round in 2024/2025) plus external venture co-investments",
        "asi_survival": "Critical; undisputed commercial gold standard for real-world autonomous edge navigation and fleet routing",
        "created_at": "2026-09"
    },
    {
        "id": "comp_zoox",
        "name": "Zoox, Inc. (Amazon)",
        "domain": "dom_transport",
        "vision": "Reinvent urban transit with a purpose-built, bidirectional, symmetric autonomous robotaxi designed for rider experience.",
        "infrastructure_layer": "Bespoke Ground-Up Autonomous Vehicle Architectures & Fleet Dispatch",
        "monopoly_vector": "Zero-pedal, zero-steering-wheel purpose-built passenger cabin with four-wheel steering and dual battery packs",
        "moat_type": "Clean-Sheet Vehicle Architecture + Amazon Fulfillment Logistics Synergy + Las Vegas Strip Commercial Footprint",
        "founder_leverage": "Aicha Evans & Jesse Levinson (Stanford autonomous systems pioneer and high-execution operational leadership)",
        "terafab_relationship": "Heavy consumer of automotive compute clusters, 360-degree sensor suites, and high-capacity battery cells",
        "capital_path": "Wholly owned subsidiary of Amazon ($1.2B acquisition + billions in internal scaling capital); launched Las Vegas commercial rides Aug 2026",
        "asi_survival": "High; vertically integrated physical platform perfectly adapted for Amazon's autonomous local delivery and ride networks",
        "created_at": "2026-09"
    },
    {
        "id": "comp_baidu_apollo",
        "name": "Baidu Apollo (Baidu, Inc.)",
        "domain": "dom_transport",
        "vision": "Scale the largest driverless robotaxi network across major Asian and global metropolises at negative marginal labor costs.",
        "infrastructure_layer": "Urban Autonomous Mobility Platforms & V2X Infrastructure",
        "monopoly_vector": "Wuhan mega-fleet dominance (1,000+ autonomous vehicles operating 24/7) and Abu Dhabi international expansion",
        "moat_type": "Chinese Municipal Regulatory Capture + Ultra-Low Vehicle BOM (RT6 platform <$28,000) + V2X Smart City Infrastructure",
        "founder_leverage": "Robin Li & Zhenyu Li (leveraging China's centralized regulatory sandbox and massive urban scale)",
        "terafab_relationship": "Consumer of domestic Kunlun AI chips and Chinese tier-1 automotive components",
        "capital_path": "Funded by Baidu Inc. free cash flow; Apollo Go approaching operational profitability across tier-1 Chinese cities",
        "asi_survival": "Critical; establishes the world's most aggressive unit-economics proof point for driverless fleet operations",
        "created_at": "2026-09"
    },
    {
        "id": "comp_pony_ai",
        "name": "Pony.ai (Guangzhou Xiaoma Zhixing)",
        "domain": "dom_transport",
        "vision": "Deliver safe, reliable, and scalable autonomous mobility and freight across China, Europe, and the Middle East.",
        "infrastructure_layer": "Full-Stack Autonomous Driving Software & Commercial Fleet Operations",
        "monopoly_vector": "Global fleet expansion through strategic partnership with Uber deploying 2,000+ robotaxis in Europe and MENA",
        "moat_type": "Dual Commercial Footprint (US/China/Europe/MENA) + Toyota Deep Manufacturing Integration",
        "founder_leverage": "James Peng & Tiancheng Lou ('LouTianCheng', legendary competitive programmer and ex-Google/Baidu autonomous architect)",
        "terafab_relationship": "Off-taker of NVIDIA DRIVE Thor/Orin platforms and automotive-grade solid-state LiDAR",
        "capital_path": "Listed on Nasdaq (PONY); backed by Toyota, Neom Investment Fund, and top-tier global venture firms",
        "asi_survival": "High; agile cross-border commercial strategy avoids single-nation regulatory chokepoints",
        "created_at": "2026-09"
    },
    {
        "id": "comp_weride",
        "name": "WeRide Inc. (Guangzhou Jingchi)",
        "domain": "dom_transport",
        "vision": "Develop Level 4 autonomous driving technology spanning Robotaxis, Robobuses, Robovans, and Robosweepers across global cities.",
        "infrastructure_layer": "Multi-Modal Autonomous Fleet Software & Municipal Operational Platforms",
        "monopoly_vector": "Operating footprint in 30+ cities across 7 countries; first national driverless license in the UAE",
        "moat_type": "Diversified Autonomous Vehicle Modalities + UAE Sovereign Regulatory Monopoly + Grab/Uber Integrations",
        "founder_leverage": "Tony Han (former chief scientist of Baidu Autonomous Driving Unit, aggressive international commercial expansion)",
        "terafab_relationship": "Large-scale user of high-performance automotive compute, LiDAR arrays, and edge AI inferencing silicon",
        "capital_path": "Listed on Nasdaq (WRD); backed by Alliance Ventures (Renault-Nissan-Mitsubishi), Bosch, and GAC Group",
        "asi_survival": "High; diversified platform mitigates pure-passenger robotaxi regulatory delays via sanitation and delivery lines",
        "created_at": "2026-09"
    },
    {
        "id": "comp_anduril",
        "name": "Anduril Industries",
        "domain": "dom_defense",
        "vision": "Transform US and allied defense capability by creating low-cost, software-first, attritable autonomous combat systems.",
        "infrastructure_layer": "Algorithmic Command-and-Control (C2) & Attritable Autonomous Defense Hardware",
        "monopoly_vector": "Lattice OS battlefield software monopoly + 10-year $20B US Army enterprise contract + Arsenal-1 megafactory",
        "moat_type": "Software-Defined Architecture + High-Volume Hyperscale Production (Arsenal-1) + Prime Contractor Status",
        "founder_leverage": "Palmer Luckey (Oculus founder, ruthless execution, hardware iteration speed, anti-bureaucratic defense disruption)",
        "terafab_relationship": "Major off-taker of defense-grade edge GPUs, ruggedized microcontrollers, and secure wireless mesh hardware",
        "capital_path": "Series H $5B raise at $61B valuation (May 2026); secondary/Series I discussions scaling toward $100B valuation",
        "asi_survival": "Absolute; primary Western kinetic deterrent and autonomous martial shield during the geopolitical ASI transition",
        "created_at": "2026-09"
    },
    {
        "id": "comp_palantir",
        "name": "Palantir Technologies Inc.",
        "domain": "dom_defense",
        "vision": "Deliver the digital operating system for modern warfare and sovereign intelligence, enabling real-time algorithmic decision superiority.",
        "infrastructure_layer": "Defense AI Operating Systems & Enterprise Data Integration",
        "monopoly_vector": "Project Maven AI targeting pipeline + TITAN ground stations + AIP (Artificial Intelligence Platform) defense monopoly",
        "moat_type": "Deepest Pentagon Security Clearances (IL6) + Proprietary Ontology Data Model + NATO Theater Lock-In",
        "founder_leverage": "Alex Karp & Peter Thiel (philosophical conviction in Western technological deterrence, uncompromising mission clarity)",
        "terafab_relationship": "Primary consumer of hyperscaler compute clusters and classified government sovereign cloud partitions",
        "capital_path": "Publicly traded (NYSE: PLTR); market capitalization ~$418B-$439B as of Sep 2026; major prime contracts including Project Maven AIP, TITAN, and sovereign defense data fabrics",
        "asi_survival": "Absolute; the enterprise cognitive operating system directing military, intelligence, and industrial supply chains",
        "created_at": "2026-09"
    },
    {
        "id": "comp_shield_ai",
        "name": "Shield AI, Inc.",
        "domain": "dom_defense",
        "vision": "Protect service members and civilians with artificial intelligence pilots that operate without GPS or communications in contested airspace.",
        "infrastructure_layer": "Autonomous Tactical Flight Autonomy & Edge Tactical Aviation",
        "monopoly_vector": "Hivemind AI pilot software monopoly: combat-proven autonomous dogfighting and V-BAT swarm coordination",
        "moat_type": "RL Combat Flight Algorithms + GPS-Denied Autonomous Navigation + US Air Force CCA Program Selection",
        "founder_leverage": "Ryan Tseng & Brandon Tseng (former Navy SEAL officer paired with elite technical systems engineering)",
        "terafab_relationship": "Integrator of ruggedized edge tensor processing units (TPUs) and high-bandwidth optical cameras",
        "capital_path": "Valued at $12.7B following Series G round in March 2026 (scaling from $2.8B in late 2023); backed by Snowpoint Ventures, Point72, a16z, and primary provider of Hivemind autonomous pilot software.",
        "asi_survival": "High; owns the air-tactical edge autonomy stack required when electronic warfare shuts down the electromagnetic spectrum",
        "created_at": "2026-09"
    },
    {
        "id": "comp_saronic",
        "name": "Saronic Technologies",
        "domain": "dom_defense",
        "vision": "Dominate maritime conflict by delivering swarming, attritable, autonomous surface vessels that restore Western naval mass.",
        "infrastructure_layer": "Autonomous Naval Surface Vessels (ASVs) & Maritime Edge Swarm AI",
        "monopoly_vector": "Production monopoly on high-speed attritable autonomous warships (Spyglass 6-ft, Cutlass 14-ft, Corsair 24-ft)",
        "moat_type": "Vertically Integrated Naval Shipyard + Swarm Collaboration Algorithms + US Navy Offtake Contracts",
        "founder_leverage": "Dino Mavrookas (former Navy SEAL officer pioneering rapid attritable hardware fabrication for Pacific deterrence)",
        "terafab_relationship": "Consumer of marine-grade compute, satellite terminals (Starlink/Kacific), and thermal/optical sensor suites",
        "capital_path": "Valued at $9.25B following $1.75B Series D in March 2026 (backed by 8VC, a16z, Lightspeed); awarded $392M US Navy production contract for Corsair autonomous surface vessels in Dec 2025.",
        "asi_survival": "High; critical for Taiwan Strait asymmetric naval deterrence and counter-blockade maritime autonomous operations",
        "created_at": "2026-09"
    },
    {
        "id": "comp_hermeus",
        "name": "Hermeus Corporation",
        "domain": "dom_defense",
        "vision": "Radically accelerate military intelligence, strike, and global transport through hypersonic autonomous aircraft.",
        "infrastructure_layer": "Hypersonic Propulsion Architectures & High-Mach Autonomous Flight",
        "monopoly_vector": "Chimera turbine-based combined cycle (TBCC) hypersonic engine and Darkhorse/Quarterhorse autonomous testbeds",
        "moat_type": "Propulsion Physics Patents (Pre-Cooled Turbojet / Ramjet) + Mach 5+ Flight Test Telemetry + DoD Reusable Hypersonic Contracts",
        "founder_leverage": "AJ Piplica (ex-Generation Orbit, aerospace propulsion visionary executing hardware-rich rapid flight test iterations)",
        "terafab_relationship": "Specialized consumer of high-temperature ceramic matrix composites, nickel superalloys, and ultra-high-speed avionics",
        "capital_path": "Backed by Founders Fund, Khosla Ventures, In-Q-Tel, and major AFWERX / US Air Force hypersonic flight contracts",
        "asi_survival": "High; essential for prompt global strike and rapid autonomous theater reconnaissance beyond anti-air missile engagement envelopes",
        "created_at": "2026-09"
    }
]

# ═══════════════════════════════════════════════════════════════
# 2. TECHNOLOGIES (16 entities)
# ═══════════════════════════════════════════════════════════════
TECHNOLOGIES = [
    {
        "id": "tech_humanoid_bipedal_locomotion",
        "name": "Dynamic Whole-Body Bipedal Locomotion",
        "domain": "dom_robotics",
        "trl": 8,
        "description": "Real-time model predictive control (MPC) and reinforcement learning policies enabling humanoids to walk, run, balance, and traverse chaotic 3D terrain.",
        "physical_bottleneck": "Actuator response latency (<10ms control loops) and dynamic joint torque density (Nm/kg) under high shock impact.",
        "capital_bottleneck": "High CapEx required for physical fleet stress-testing and hardware drop/fall destruction testing.",
        "when_mature": "2027",
        "who_owns_it": "Boston Dynamics, Unitree, Figure AI, Tesla, Agility Robotics",
        "opportunity_gap": "Universal physics-compliant sim-to-real foundation models for immediate zero-shot bipedal stabilization.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_cycloidal_actuators",
        "name": "High-Shock Cycloidal Speed Reducers",
        "domain": "dom_robotics",
        "trl": 7,
        "description": "Eccentric cam-driven cycloidal pin-wheel reducers providing extreme shock-load tolerance (>500% overload without failure) and compact torque density.",
        "physical_bottleneck": "Complex multi-lobed pin precision machining tolerances (<2 microns) and non-linear torque ripple damping.",
        "capital_bottleneck": "Specialized ultra-precision multi-axis CNC grinding machines and specialized metallurgical heat treatment furnaces.",
        "when_mature": "2028",
        "who_owns_it": "Nabtesco, Leaderdrive, Sumitomo Heavy Industries, Unitree",
        "opportunity_gap": "Automated hard-whirling techniques replacing slow multi-step grinding to lower unit cost from $800 to $150.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_harmonic_drive_reducers",
        "name": "Precision Strain Wave (Harmonic) Gearing",
        "domain": "dom_robotics",
        "trl": 9,
        "description": "Elastic flexspline mechanisms delivering zero-backlash, high reduction ratios (50:1 to 160:1), and high positioning accuracy for robot arms and wrists.",
        "physical_bottleneck": "Cyclical fatigue failure of thin-walled flexspline steel cups and thermal breakdown of internal synthetic lubricants.",
        "capital_bottleneck": "Production capacity concentration in Japan (Harmonic Drive Systems) and emerging tier-1 Chinese suppliers (Leaderdrive).",
        "when_mature": "2026",
        "who_owns_it": "Harmonic Drive Systems, Leaderdrive, Zhejiang Shuanghuan, Sanmin",
        "opportunity_gap": "Laser-welded and advanced composite flexsplines designed to survive 100,000 continuous hours without backlash degradation.",
        "asi_acceleration": "Low"
    },
    {
        "id": "tech_planetary_roller_screws",
        "name": "High-Load Planetary Roller Screws",
        "domain": "dom_robotics",
        "trl": 8,
        "description": "Linear mechanical actuators utilizing threaded rollers around a central screw to deliver massive axial load capacity for humanoid knees and hips.",
        "physical_bottleneck": "Thread contact fatigue, heat dissipation under sustained multi-ton dynamic loading, and lubrication retention.",
        "capital_bottleneck": "Ultra-precise internal and external hard-whirling machine availability (Leistritz, Klingelnberg).",
        "when_mature": "2027",
        "who_owns_it": "Rollvis, Rexroth (Bosch), SKF, Tesla (internal fabrication)",
        "opportunity_gap": "Monopolizing specialized hard-whirling tooling lines to break European supply dependencies for Western humanoid OEMs.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_tactile_sensor_skin",
        "name": "High-Density Piezoresistive Tactile Sensor Skin",
        "domain": "dom_robotics",
        "trl": 6,
        "description": "Compliant, multi-modal artificial skin matrices providing sub-millimeter spatial resolution, shear force vector detection, and contact thermal sensing.",
        "physical_bottleneck": "Mechanical hysteresis of conductive elastomers, sensor wire routing across 5-finger articulated hands, and durability under abrasive friction.",
        "capital_bottleneck": "Micro-electronics packaging and flexible printed circuit board (FPCB) cleanroom assembly yields.",
        "when_mature": "2028",
        "who_owns_it": "GelSight, SynTouch, Figure AI, Meta Reality Labs, Tesla",
        "opportunity_gap": "Vision-based elastomeric tactile sensors embedded into mass-market robot fingertips at <$5 per finger.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_egocentric_video_teleop",
        "name": "First-Person Egocentric Video Teleoperation & Imitation Learning",
        "domain": "dom_robotics",
        "trl": 8,
        "description": "Immersive VR headset teleoperation pipelines capturing high-frequency synchronized joint positions, tactile feedback, and egocentric camera streams.",
        "physical_bottleneck": "Human operator bandwidth limits and simulator sensory latency (>20ms induces teleoperator fatigue and tracking errors).",
        "capital_bottleneck": "Human teleoperator payroll costs ($30-$50/hr) to amass tens of millions of demonstration hours.",
        "when_mature": "2026",
        "who_owns_it": "Figure AI, 1X Technologies, Sanctuary AI, Tesla, AgiBot",
        "opportunity_gap": "Autonomous synthetic demonstration generation via generative world models validating against physical laws.",
        "asi_acceleration": "Extreme"
    },
    {
        "id": "tech_expressive_facial_micro_actuation",
        "name": "Biomimetic Facial Micro-Actuation Arrays",
        "domain": "dom_androids",
        "trl": 7,
        "description": "High-density micro-servo and cable-driven mechanical networks (25-35 DoF) coupled to hyper-elastic silicone to replicate human facial muscle kinematics.",
        "physical_bottleneck": "Packaging dozens of high-speed micro-motors inside a human-sized cranium without excessive heat buildup and audible mechanical noise.",
        "capital_bottleneck": "High manual assembly labor and artisan sculpting requirements; lack of mass automated fabrication tooling.",
        "when_mature": "2029",
        "who_owns_it": "Engineered Arts, Hanson Robotics, AVITA, Disney Research",
        "opportunity_gap": "Direct-drive shape memory alloy (SMA) or dielectric elastomer artificial muscles replacing rotating electric micro-servos.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_vision_only_robotaxi_stack",
        "name": "End-to-End Neural Vision-Only Driving Stack",
        "domain": "dom_transport",
        "vision": "Full photon-to-control neural architectures that interpret 360-degree video feeds to output steering, throttle, and braking without HD maps or LiDAR.",
        "trl": 8,
        "description": "Transformer-based end-to-end foundation models trained on massive real-world driving fleets predicting continuous trajectory vectors directly from pixels.",
        "physical_bottleneck": "Sensor degradation during extreme atmospheric occlusion (heavy fog, blizzard, direct solar glare on optical glass).",
        "capital_bottleneck": "Billion-dollar AI training superclusters (100k+ GPUs) dedicated to training trillion-parameter spatial-temporal video models.",
        "when_mature": "2027",
        "who_owns_it": "Tesla (FSD V12/Cybercab), Wayve",
        "opportunity_gap": "Validating safety edge cases with formal mathematical proofs to achieve non-discretionary regulatory approvals.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_4d_solid_state_lidar",
        "name": "High-Definition 4D Solid-State Digital LiDAR",
        "domain": "dom_transport",
        "trl": 8,
        "description": "Optical phased array and silicon photonics LiDAR sensors measuring 3D point clouds plus instantaneous radial velocity per point with zero moving parts.",
        "physical_bottleneck": "Laser diode power efficiency and thermal dissipation in hot automotive headlamp enclosures.",
        "capital_bottleneck": "Semiconductor foundry tape-out costs for high-yield indium phosphide (InP) and silicon photonics transceivers.",
        "when_mature": "2027",
        "who_owns_it": "Luminar, Hesai Technology, RoboSense, Waymo (proprietary sensors)",
        "opportunity_gap": "Monolithic CMOS-integrated LiDAR-on-a-chip collapsing automotive sensor costs below $200 per unit.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_high_discharge_assb",
        "name": "High-C-Rate Sulfide All-Solid-State Batteries",
        "domain": "dom_robotics",
        "trl": 6,
        "description": "Solid electrolyte battery cells (sulfide/argyrodite) delivering >400 Wh/kg gravimetric energy density and 20C-50C instantaneous burst discharge for robotic dynamics.",
        "physical_bottleneck": "Solid-solid interface impedance, dendrite formation at high current densities, and atmospheric sensitivity of lithium sulfide (H2S generation).",
        "capital_bottleneck": "Dry-room gigafactory scaling costs and raw lithium sulfide ($Li_2S$) precursor pricing ($500/kg).",
        "when_mature": "2028",
        "who_owns_it": "Samsung SDI, QuantumScape, CATL, Toyota, EVE Energy",
        "opportunity_gap": "Automated continuous roll-to-roll dry electrode coating to drop sulfide ASSB costs below $150/kWh.",
        "asi_acceleration": "Extreme"
    },
    {
        "id": "tech_quasi_direct_drive",
        "name": "Quasi-Direct Drive (QDD) High-Torque Motors",
        "domain": "dom_robotics",
        "trl": 8,
        "description": "Low-gear-ratio (6:1 to 15:1) high-torque electric actuators optimized for extreme backdrivability, impact absorption, and physical compliance.",
        "physical_bottleneck": "Joule heating ($I^2R$) in motor windings during high sustained static torque holds without gear mechanical advantage.",
        "capital_bottleneck": "High consumption of expensive Heavy Rare Earth NdFeB magnets (Dysprosium/Terbium) to sustain high flux densities.",
        "when_mature": "2026",
        "who_owns_it": "1X Technologies, Unitree, UBTECH, Fourier Intelligence",
        "opportunity_gap": "Ultra-thin high-temperature superconducting windings or Halbach magnetic arrays doubling torque density to 100 Nm/kg.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_lattice_c2_autonomy",
        "name": "Lattice Algorithmic Multi-Domain Command-and-Control (C2)",
        "domain": "dom_defense",
        "trl": 9,
        "description": "Automated battlefield sensor-to-shooter operating system fusing radar, optical, RF, and acoustic data into a real-time synthetic 3D operating picture with automated weapon assignment.",
        "physical_bottleneck": "Tactical edge communication bandwidth under severe adversary EW jamming and directional antenna pointing.",
        "capital_bottleneck": "Multi-billion-dollar DoD prime contractor security accreditations and classified integration labs.",
        "when_mature": "2026",
        "who_owns_it": "Anduril Industries",
        "opportunity_gap": "Open-architecture decentralized edge C2 nodes operating autonomously across fragmented micro-networks.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_hivemind_autonomous_flight",
        "name": "Hivemind Edge AI Combat Pilot",
        "domain": "dom_defense",
        "trl": 8,
        "description": "Reinforcement learning-trained autonomous combat flight stack executing beyond-visual-range missile tactics, within-visual-range BFM dogfighting, and swarm tactics without GPS.",
        "physical_bottleneck": "Real-time edge compute thermal limits inside supersonic fighter airframes under 9g+ sustained maneuvers.",
        "capital_bottleneck": "High flight-hour costs on supersonic aircraft testbeds (F-16 / Kratos Firejet) to validate safety margins.",
        "when_mature": "2027",
        "who_owns_it": "Shield AI",
        "opportunity_gap": "Heterogeneous cross-platform swarm orchestration commanding both attritable drones and crewed 6th-gen fighters.",
        "asi_acceleration": "Extreme"
    },
    {
        "id": "tech_high_power_microwave_cuas",
        "name": "High-Power Microwave (HPM) Counter-Electronics System",
        "domain": "dom_defense",
        "trl": 8,
        "description": "Solid-state GaN-based directed energy weapon that projects wide-angle microwave pulses to instantly fry the microelectronics of incoming drone swarms.",
        "physical_bottleneck": "Thermal management of multi-megawatt pulsed GaN semiconductor arrays and atmospheric dielectric breakdown.",
        "capital_bottleneck": "High unit costs of advanced Gallium Nitride (GaN) active electronically steered arrays (AESA).",
        "when_mature": "2026",
        "who_owns_it": "Epirus (Leonidas platform), Raytheon (Collins)",
        "opportunity_gap": "Vehicle-mounted tactical HPM pods operating on standard military 24V battery systems with rapid recharge capacitors.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_tbcc_ramjet",
        "name": "Turbine-Based Combined Cycle (TBCC) Hypersonic Engine",
        "domain": "dom_defense",
        "trl": 6,
        "description": "Hybrid aerospace propulsion combining a pre-cooled turbojet engine for takeoff and low-speed flight with a ramjet/scramjet for sustained Mach 5+ cruise.",
        "physical_bottleneck": "Thermodynamic heat exchange inside the ultra-compact pre-cooler and high-Mach inlet shockwave boundary layer stability.",
        "capital_bottleneck": "Multi-million-dollar supersonic and hypersonic wind tunnel test campaigns and specialized titanium/nickel manufacturing.",
        "when_mature": "2029",
        "who_owns_it": "Hermeus, Pratt & Whitney, GE Aerospace, Rolls-Royce",
        "opportunity_gap": "Additive-manufactured integrated monolithic heat exchangers capable of rejecting 100MW of heat in milliseconds.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_asv_swarm_nav",
        "name": "Autonomous Surface Vessel (ASV) Contested Swarm Navigation",
        "domain": "dom_defense",
        "trl": 8,
        "description": "Decentralized multi-agent cooperative maritime navigation algorithms allowing dozens of uncrewed vessels to coordinate reconnaissance, strike, and electronic warfare in heavy sea states.",
        "physical_bottleneck": "Wave-impact sensor vibration, salt-spray optical occlusion, and satellite communication denial in coastal waters.",
        "capital_bottleneck": "Dedicated maritime test ranges and shipyard scaling for high-throughput hull production.",
        "when_mature": "2026",
        "who_owns_it": "Saronic Technologies, Saildrone, Ocean Aero",
        "opportunity_gap": "Sub-surface acoustic to surface optical communications cross-gateways linking uncrewed submarines with surface swarms.",
        "asi_acceleration": "High"
    }
]

# ═══════════════════════════════════════════════════════════════
# 3. PREDICTIONS (12 entities)
# ═══════════════════════════════════════════════════════════════
PREDICTIONS = [
    {
        "id": "pred_humanoid_adoption_curve",
        "claim": "Global humanoid robot annual shipments will exceed 500,000 units by 2030, with China accounting for over 70% of total unit manufacturing output.",
        "domain": "dom_robotics",
        "confidence": 0.85,
        "timeframe": "2026-2030",
        "evidence_for": "Unitree target of 20,000 units in 2026; AgiBot reaching 15,000 units produced in mid-2026; China National Robotics Plan aggressive state subsidies; Figure AI and Tesla building 1-unit/hour mass manufacturing lines.",
        "evidence_against": "Actuator strain wave and planetary roller screw manufacturing bottlenecks; battery runtime limits (2-4 hours under heavy load); high upfront CapEx for Western industrial buyers during macro rate uncertainty.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_l5_saturation",
        "claim": "Level 4/Level 5 commercial robotaxi services will exceed 25 million paid trips weekly across North America, China, and the Gulf by 2030, reducing ride-hail costs below $0.40/mile.",
        "domain": "dom_transport",
        "confidence": 0.80,
        "timeframe": "2028-2032",
        "evidence_for": "Waymo providing 500,000 paid rides/week in late 2026 scaling toward 1M; Baidu Apollo Go operating thousands of vehicles at unit-level breakeven in Wuhan; Zoox commercial launch in Las Vegas; Tesla Cybercab commercial rollouts in Austin and Nevada.",
        "evidence_against": "Severe municipal pushback against congestion; edge-case collision liability lawsuits; harsh-weather operational halts; expensive remote teleoperation supervisor staffing ratios.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_autonomous_weapons_procurement",
        "claim": "By 2030, over 40% of US and Chinese frontline tactical combat aircraft and naval surface hulls will be uncrewed, autonomous attritable platforms.",
        "domain": "dom_defense",
        "confidence": 0.88,
        "timeframe": "2026-2030",
        "evidence_for": "Anduril 10-year $20B US Army enterprise contract; USAF CCA (Collaborative Combat Aircraft) commitments to Shield AI Hivemind and Anduril Fury; Saronic mass production of Corsair and Cutlass ASVs; Ukraine drone attrition proving manned armor obsolescence.",
        "evidence_against": "Legacy defense prime lobbying (Lockheed, Boeing, General Dynamics); military brass risk-aversion; ethical treaties banning fully autonomous lethality; RF/cyber vulnerabilities.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_chinese_humanoid_dominance",
        "claim": "Chinese humanoid manufacturers will maintain an insurmountable 5:1 unit-cost advantage over Western competitors through 2032, dominating the sub-$20,000 price tier.",
        "domain": "dom_robotics",
        "confidence": 0.90,
        "timeframe": "2026-2032",
        "evidence_for": "Unitree G1 available at $13.5k-$21.5k; localized domestic supply chains in Shenzhen/Zhejiang for harmonic drives, brushless motors, and machined links; complete domestic rare-earth magnet processing control (>90%).",
        "evidence_against": "Western technological leadership in foundation vision-language-action (VLA) AI models (Helix, Gemini, OpenAI); potential US/EU protective tariffs and national security bans on Chinese embodied robots.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_assb_robotics_inflection",
        "claim": "Sulfide-based all-solid-state batteries will achieve commercial mass production in robotics by 2028, extending humanoid continuous industrial operation past 8 hours on a single charge.",
        "domain": "dom_robotics",
        "confidence": 0.72,
        "timeframe": "2027-2029",
        "evidence_for": "Samsung SDI 'S-line' pilot plant ramping toward 2027 mass production; CATL and Farasis shipping 400 Wh/kg solid-state engineering samples to robotics OEMs; 50C peak pulse discharge capability validated.",
        "evidence_against": "Extremely high lithium sulfide precursor costs ($500/kg); moisture reactivity manufacturing yield problems; solid-solid interface degradation under mechanical shock.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
        {
        "id": "pred_naval_attritable_mass",
        "claim": "Uncrewed autonomous surface vessel (ASV) swarms will become the primary deterrent against Taiwan Strait maritime blockades before 2029, rendering traditional surface combatants vulnerable.",
        "domain": "dom_defense",
        "confidence": 0.82,
        "timeframe": "2027-2029",
        "evidence_for": "Ukrainian MAGURA V5 and Sea Baby USVs sinking over a third of Russia's Black Sea Fleet; Saronic ramping high-volume Corsair/Cutlass production under US Navy Replicator initiatives; low-cost attritable economics ($1M ASV vs $2B destroyer).",
        "evidence_against": "PLA long-range airborne electronic warfare; high-energy laser and microwave shipboard defense systems; limited range and seaworthiness of small ASVs in rough sea states.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_epirus_leonidas_cuas",
        "claim": "High-Power Microwave (HPM) directed energy weapons will replace kinetic interceptor missiles as the primary close-in defense for military bases and ships against drone swarms by 2029.",
        "domain": "dom_defense",
        "confidence": 0.85,
        "timeframe": "2027-2029",
        "evidence_for": "Epirus Leonidas destroying 100% of attacking drone swarms in US Army trials; zero marginal cost per shot ($0.10 in electricity vs $100k-$1M per missile); instant engagement speed without magazine capacity limits.",
        "evidence_against": "High upfront capital cost of GaN AESA arrays; high power consumption requiring dedicated megawatt generators; potential RF shielding on advanced military drones.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
        {
        "id": "pred_android_affective_market",
        "claim": "Hyper-realistic human-facsimile androids will capture a $15B luxury eldercare and hospitality market in East Asia by 2035, driven by catastrophic demographic decline.",
        "domain": "dom_androids",
        "confidence": 0.74,
        "timeframe": "2030-2035",
        "evidence_for": "Japan, South Korea, and China experiencing severe elderly dependency ratios; AVITA and Hiroshi Ishiguro lab government deployments; Engineered Arts Ameca proving uncanny valley can be navigated via micro-affective biomimicry.",
        "evidence_against": "Societal revulsion and persistent uncanny valley anxiety; high cost per unit ($100k-$250k); physical maintenance vulnerability of delicate silicone skins and micro-actuators.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_robotaxi_sensor_divergence",
        "claim": "Regulatory safety mandates will force Tesla to integrate radar or solid-state LiDAR into European and Asian commercial Cybercab fleets by 2028, abandoning pure vision-only in those regions.",
        "domain": "dom_transport",
        "confidence": 0.65,
        "timeframe": "2027-2028",
        "evidence_for": "European UNECE and Chinese automotive safety regulators enforcing multi-sensor redundancy in zero-driver vehicles; extreme weather optical blind spots.",
        "evidence_against": "Tesla's relentless hardware cost minimization; rapid advancements in synthetic neural de-weathering and radar-emulating vision transformers; successful Nevada/Texas permits without LiDAR.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_hypersonic_strike_deterrence",
        "claim": "Autonomous reusable hypersonic reconnaissance/strike aircraft will enter operational military service by 2032, nullifying all existing anti-access/area-denial (A2/AD) missile networks.",
        "domain": "dom_defense",
        "confidence": 0.76,
        "timeframe": "2030-2032",
        "evidence_for": "Hermeus Quarterhorse and Darkhorse flight test progression; TBCC propulsion maturity; DoD hypersonics budget surpassing $15B annually; vulnerability of static airbases.",
        "evidence_against": "Extreme aerothermal degradation of airframe materials at Mach 5+ (>1000 deg C); massive capital intensity of hypersonic engine testbeds; advanced space-based tracking constellations (SDA).",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    }
]

# ═══════════════════════════════════════════════════════════════
# 4. PHYSICS CONSTRAINTS (6 entities)
# ═══════════════════════════════════════════════════════════════
PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_actuator_thermal_saturation",
        "constraint_name": "Joint Actuator Joule Heating & Thermal Dissipation Limit",
        "domain": "dom_robotics",
        "law": "Joule's First Law (P = I^2 * R) & Fourier's Law of Thermal Conduction (q = -k * grad(T))",
        "current_limit": "Continuous torque density capped at 30-50 Nm/kg for air-cooled electric actuators; copper winding temperatures exceed 155 deg C (Class F insulation limit) under sustained static loads.",
        "theoretical_limit": "Carnot thermodynamic limits on heat rejection from enclosed limb volumes; magnetic flux saturation of high-permeability cobalt-iron alloys (B_sat ~ 2.4 Tesla).",
        "gap_opportunity": "Phase-change heat pipes integrated directly into actuator rotor shafts and active liquid-metal (Galinstan) thermal cooling loops."
    },
    {
        "id": "phys_battery_power_density_mass_ratio",
        "constraint_name": "Robotic Gravitational Mass Penalty & Battery Density Ceiling",
        "domain": "dom_robotics",
        "law": "Gravitational Potential Energy (E_p = m * g * h) & Electrochemical Specific Energy Limits",
        "current_limit": "Commercial Li-ion packs deliver ~220-250 Wh/kg at pack level; powering a 2 kW industrial humanoid for 8 hours requires an 80 kg battery pack, exceeding the total payload weight of the robot.",
        "theoretical_limit": "Theoretical chemical energy density of lithium-air or lithium-sulfur chemistries (~2,000 Wh/kg); mechanical strength limits of biological-scale humanoid skeletons.",
        "gap_opportunity": "Solid-state sulfide electrolytes enabling pure lithium-metal anodes (>450 Wh/kg) and automated 10-minute inductive micro-charging docks."
    },
    {
        "id": "phys_reflected_inertia_gear_ratio",
        "constraint_name": "Reflected Rotor Inertia & Backdrivability Trade-Off",
        "domain": "dom_robotics",
        "law": "Rotational Dynamics: Reflected Inertia J_reflected = J_motor * N^2 (where N is gear reduction ratio)",
        "current_limit": "High reduction ratios (N > 100:1 in harmonic drives) multiply effective rotor inertia by 10,000x, creating extreme joint stiffness, low impact compliance, and catastrophic shock gear shearing.",
        "theoretical_limit": "Zero reflected inertia (N = 1:1 direct drive), bounded by the maximum magnetic shear stress of permanent magnets (~100 kPa).",
        "gap_opportunity": "Quasi-Direct Drive (QDD) actuators with low gear ratios (N = 6-15:1) utilizing high-pole-count frameless torque motors."
    },
    {
        "id": "phys_hypersonic_aerothermal_boundary",
        "constraint_name": "High-Mach Aerodynamic Shockwave Stagnation Heating",
        "domain": "dom_defense",
        "law": "Stagnation Enthalpy (H_0 = C_p * T_0 = C_p * T_inf + V^2 / 2) & Stefan-Boltzmann Radiation (P = epsilon * sigma * T^4)",
        "current_limit": "At Mach 5+, leading-edge stagnation temperatures exceed 1,500 deg C; uncooled metals lose tensile strength, requiring heavy ceramic thermal protection systems (TPS).",
        "theoretical_limit": "Equilibrium radiation temperature where Stefan-Boltzmann re-radiation balances convective aerodynamic shock layer heating.",
        "gap_opportunity": "Endothermic hydrocarbon fuels used as active regenerative coolant circulating through double-walled scramjet combustion liners before burning."
    },
    {
        "id": "phys_sensor_weather_attenuation",
        "constraint_name": "Atmospheric Scattering & Attenuation of Optical/RF Photons",
        "domain": "dom_transport",
        "law": "Mie Scattering (particle size ~ photon wavelength) & Beer-Lambert Law (I = I_0 * exp(-alpha * x))",
        "current_limit": "Dense fog (droplet radius 1-10 microns) completely scatters 905nm/1550nm LiDAR optical pulses and optical camera photons within 15 meters; heavy precipitation attenuates millimeter-wave radar.",
        "theoretical_limit": "Rayleigh-Jeans long-wavelength penetration limits; sub-terahertz and low-frequency radar penetration bounded by spatial angular resolution.",
        "gap_opportunity": "Multi-spectral fusion coupling 77 GHz imaging radar, long-wave infrared (LWIR 8-14 micron), and time-gated single-photon avalanche diode (SPAD) LiDAR."
    },
    {
        "id": "phys_hpm_dielectric_breakdown",
        "constraint_name": "High-Power Microwave Air Breakdown & Aperture Thermal Blooming",
        "domain": "dom_defense",
        "law": "Paschen's Law & Atmospheric Dielectric Breakdown (~3 MV/m at sea level atmospheric pressure)",
        "current_limit": "Propagating ultra-intense pulsed microwave beams through standard atmosphere causes air ionization (plasma discharge), reflecting and absorbing the RF energy before target impact.",
        "theoretical_limit": "Ionization threshold of atmospheric nitrogen and oxygen; vacuum dielectric breakdown limit.",
        "gap_opportunity": "Frequency-agile and chirped pulse modulation spreading instantaneous electric field intensities below the atmospheric ionization threshold."
    }
]

# ═══════════════════════════════════════════════════════════════
# 5. RESOURCE NODES (5 entities)
# ═══════════════════════════════════════════════════════════════
RESOURCE_NODES = [
    {
        "id": "res_heavy_rare_earth_magnets",
        "name": "Heavy Rare-Earth Doped Neodymium Magnets (Dy/Tb-NdFeB)",
        "type": "Critical Raw Material & Advanced Metallurgy",
        "why_scarce": "Dysprosium (Dy) and Terbium (Tb) are indispensable to prevent permanent motor demagnetization at elevated joint temperatures (>100 deg C); refinement is 90%+ geopolitically concentrated in China.",
        "current_controller": "China Northern Rare Earth Group, JL MAG Rare-Earth, MP Materials (emerging US)",
        "access_path": "Long-term bilateral sovereign offtake agreements; strategic stockpiling; recycling permanent magnets from legacy industrial motors.",
        "value_2040": "$120 Billion annual market for high-performance embodied robotic and EV actuators"
    },
    {
        "id": "res_precision_gear_grinding_machinery",
        "name": "Ultra-Precision Gear Whirling & Grinding CNC Machines",
        "type": "Precision Machine Tooling Infrastructure",
        "why_scarce": "Required to manufacture micron-tolerance planetary roller screws and flexsplines; global production capacity is constrained to a handful of German, Swiss, and Japanese toolmakers.",
        "current_controller": "Leistritz, Klingelnberg, Gleason Corporation, DMG Mori",
        "access_path": "Multi-year advance capital machinery allocation; co-development partnerships with precision machine tool builders.",
        "value_2040": "$45 Billion critical manufacturing chokepoint"
    },
    {
        "id": "res_defense_ota_procurement_lines",
        "name": "Defense Other Transaction Authority (OTA) Fast-Track Lines",
        "type": "Sovereign Procurement & Capital Allocation Channel",
        "why_scarce": "Circumvents traditional 5-to-10-year FAR defense procurement cycles, enabling Silicon Valley software-defined primes to secure multi-billion-dollar production contracts directly.",
        "current_controller": "US Department of Defense (DIU, US Army C5ISR, Air Force Rapid Capabilities Office)",
        "access_path": "Demonstrated operational capability in frontline combat evaluations; high-level national security executive relationships.",
        "value_2040": "$150 Billion cumulative annual defense AI and autonomous systems budget allocation"
    },
    {
        "id": "res_teleop_embodied_telemetry",
        "name": "High-Fidelity Multi-Modal Teleoperation Telemetry Datasets",
        "type": "AI Training Data Infrastructure",
        "why_scarce": "Capturing synchronized 100 Hz kinematic, video, and multi-axis force-torque sensor data across unstructured real-world manipulation tasks is labor-intensive and cannot be web-scraped.",
        "current_controller": "Figure AI, Tesla, 1X Technologies, Agility Robotics",
        "access_path": "Deploying massive human teleoperator fleets in brownfield commercial facilities or licensing specialized robotic telemetry datasets.",
        "value_2040": "$80 Billion foundational value for general physical task automation models"
    },
    {
        "id": "res_defense_grade_gan_sic_semiconductors",
        "name": "Defense-Grade High-Voltage GaN & SiC Power Semiconductors",
        "type": "Power Semiconductor Fabrication",
        "why_scarce": "Crucial for high-frequency microwave directed-energy weapons (C-UAS), compact motor inverters, and high-efficiency radar transmitters operating under extreme thermal stress.",
        "current_controller": "Wolfspeed, STMicroelectronics, Infineon, Navitas, US DoD Trusted Foundries",
        "access_path": "Title III Defense Production Act subsidies; secure domestic 8-inch SiC/GaN fabrication line reservations.",
        "value_2040": "$65 Billion defense and robotics electrification market"
    }
]

# ═══════════════════════════════════════════════════════════════
# 6. ASI SCENARIOS (2 entities)
# ═══════════════════════════════════════════════════════════════
ASI_SCENARIOS = [
    {
        "id": "asi_embodied_singularity",
        "world": "hard_asi",
        "trigger": "Recursive self-improvement in multimodal physical world models leading to zero-shot robotic physical manipulation across 100% of human mechanical labor.",
        "probability": 0.45,
        "timeline": "2032",
        "impact_on_labor": "Complete obsolescence of manual, industrial, and logistics human labor; global median hourly wage for physical tasks collapses to energy and raw material amortized cost (<$0.50/hr).",
        "impact_on_capital": "Hyper-concentration of wealth in entities owning automated manufacturing supply chains (foundries, gigafactories, rare-earth mines, energy generation).",
        "impact_on_humanity": "Potential post-scarcity material abundance paired with extreme social dislocation requiring universal basic assets or radical sovereign redistribution models.",
        "winners": "Vertically integrated humanoid manufacturers (Figure, Tesla, Unitree), robotic infrastructure operators, energy producers",
        "losers": "Unskilled and semi-skilled manual labor forces, traditional commercial real estate, non-automated manufacturing economies",
        "recommended_position": "Acquire chokepoints in precision machining, rare-earth metallurgy, and sovereign clean baseload power generation."
    },
    {
        "id": "asi_attritable_drone_saturation",
        "world": "soft_asi",
        "trigger": "Autonomous multi-domain swarming algorithms achieve tactical supremacy over all crewed military platforms in contested environments.",
        "probability": 0.55,
        "timeline": "2029",
        "impact_on_labor": "Elimination of frontline human combat personnel; military recruitment shifts entirely to algorithmic warfare software engineers and high-volume automated line technicians.",
        "impact_on_capital": "Massive reallocation of sovereign defense budgets away from legacy multi-billion-dollar carriers and fighters into high-rate attritable swarms and directed-energy defense grids.",
        "impact_on_humanity": "Shift in geopolitical deterrence: national security becomes directly proportional to industrial manufacturing throughput and edge compute capacity.",
        "winners": "Software-first defense primes (Anduril, Palantir, Shield AI, Saronic), semiconductor fabrication leaders, directed-energy developers",
        "losers": "Legacy defense primes dependent on multi-decade cost-plus crewed contracts, nations without domestic hardware fabrication capacity",
        "recommended_position": "Long algorithmic C2 operating systems, high-volume attritable autonomous platforms, and counter-autonomy microwave weapons."
    }
]

# ═══════════════════════════════════════════════════════════════
# SEED FUNCTION
# ═══════════════════════════════════════════════════════════════
async def seed_wave2(engine=None):
    """Seed Wave 2 entities into KùzuDB Knowledge Graph.
    
    Includes 20 Companies, 16 Technologies, 12 Predictions,
    6 PhysicsConstraints, 5 ResourceNodes, and 2 ASIScenarios.
    """
    if engine is None:
        from future.graph.engine import GraphEngine
        engine = GraphEngine()

    total_seeded = 0

    # 1. Companies
    for comp in track(COMPANIES, description="[cyan]Seeding 20 Wave 2 Companies...[/cyan]"):
        try:
            await engine.add_node("Company", comp)
            total_seeded += 1
        except Exception as e:
            logger.debug(f"Company seed note: {e}")

    # 2. Technologies
    for tech in track(TECHNOLOGIES, description="[yellow]Seeding 16 Wave 2 Technologies...[/yellow]"):
        try:
            await engine.add_node("Technology", tech)
            total_seeded += 1
        except Exception as e:
            logger.debug(f"Technology seed note: {e}")

    # 3. Predictions
    for pred in track(PREDICTIONS, description="[green]Seeding 12 Wave 2 Predictions...[/green]"):
        try:
            await engine.add_node("Prediction", pred)
            total_seeded += 1
        except Exception as e:
            logger.debug(f"Prediction seed note: {e}")

    # 4. Physics Constraints
    for phys in track(PHYSICS_CONSTRAINTS, description="[red]Seeding 6 Physics Constraints...[/red]"):
        try:
            await engine.add_node("PhysicsConstraint", phys)
            total_seeded += 1
        except Exception as e:
            logger.debug(f"PhysicsConstraint seed note: {e}")

    # 5. Resource Nodes
    for res in track(RESOURCE_NODES, description="[magenta]Seeding 5 Resource Nodes...[/magenta]"):
        try:
            await engine.add_node("ResourceNode", res)
            total_seeded += 1
        except Exception as e:
            logger.debug(f"ResourceNode seed note: {e}")

    # 6. ASI Scenarios
    for asi in track(ASI_SCENARIOS, description="[blue]Seeding 2 ASI Scenarios...[/blue]"):
        try:
            await engine.add_node("ASIScenario", asi)
            total_seeded += 1
        except Exception as e:
            logger.debug(f"ASIScenario seed note: {e}")

    console.print(f"[bold green]Wave 2 Seeding Finished: {total_seeded} entities processed across 6 categories![/bold green]")
    return total_seeded

if __name__ == "__main__":
    import asyncio
    asyncio.run(seed_wave2())
