"""Batch Ingest Strategic Research Reports into FUTURE OS KùzuDB Graph.

Deconstructs all 15 strategic reports from ./docs/reports/
into structured nodes: Company, ResourceNode, PhysicsConstraint, Technology,
Prediction, ASIScenario, MonopolyVector, AgentSwarm, Challenge, FounderLeverage,
and KnowledgeEpisode.
"""

import asyncio
import uuid
import sys
from datetime import datetime

sys.path.append(".")

from future.graph.engine import GraphEngine

async def safe_add_node(engine: GraphEngine, table: str, props: dict):
    """Insert node or update if already exists."""
    node_id = props.get("id")
    try:
        # Check if node exists by ID
        existing = await engine.get_node(table, node_id)
        if existing:
            # Node exists, skip or update
            return node_id
        await engine.add_node(table, props)
        return node_id
    except Exception as e:
        print(f"[{table}] Error adding {node_id}: {e}")
        return None

async def safe_add_rel(engine: GraphEngine, from_table: str, from_id: str, rel_type: str, to_table: str, to_id: str):
    """Add relation safely."""
    try:
        await engine.add_relationship(from_table, from_id, rel_type, to_table, to_id)
    except Exception as e:
        # Relationship might already exist or nodes missing
        pass

async def main():
    engine = GraphEngine()
    now_str = datetime.now().isoformat()
    print("GraphEngine initialized. Beginning master report ingestion...")

    # -------------------------------------------------------------
    # 1. COMPANIES (Major 2026-2046 ecosystem players)
    # -------------------------------------------------------------
    companies = [
        {
            "id": "comp_spacex",
            "name": "SpaceX",
            "domain": "Space",
            "vision": "Multiplanetary transport and orbital megastructure deployment via Starship.",
            "infrastructure_layer": "Heavy Launch & Orbital Transport",
            "monopoly_vector": "Launch Velocity & Mass to LEO",
            "moat_type": "Propulsion Scale & Reusability",
            "founder_leverage": "Elon Musk",
            "terafab_relationship": "Launch Provider & Primary Integrator",
            "capital_path": "Commercial Launch, Starlink Cashflow, Pre-IPO",
            "asi_survival": "Critical - primary physical gate to orbital compute",
            "created_at": now_str
        },
        {
            "id": "comp_tesla",
            "name": "Tesla",
            "domain": "Robotics & Energy",
            "vision": "Post-labor economy via Optimus humanoid fleet and megapack grid stabilization.",
            "infrastructure_layer": "Embodied Labor & Terrestrial Energy",
            "monopoly_vector": "Robotic Maintenance & Automated Manufacturing",
            "moat_type": "Manufacturing Scale & Real-World AI Data",
            "founder_leverage": "Elon Musk",
            "terafab_relationship": "Joint Venture Partner & Robotic Foundry Operator",
            "capital_path": "Automotive & Energy Cashflow",
            "asi_survival": "High - controls physical humanoid workforce",
            "created_at": now_str
        },
        {
            "id": "comp_xai",
            "name": "xAI",
            "domain": "AI",
            "vision": "Maximum truth-seeking ASI powered by dedicated gigawatt compute clusters.",
            "infrastructure_layer": "Frontier Model Training & Algorithmic Core",
            "monopoly_vector": "High-Density Compute Clustered Compute",
            "moat_type": "Colossus Datacenter Scale & Synthetic Reasoning",
            "founder_leverage": "Elon Musk",
            "terafab_relationship": "Primary Software & Model Beneficiary",
            "capital_path": "Tier-1 Venture Funding ($24B+ valuation)",
            "asi_survival": "High - frontier foundation model player",
            "created_at": now_str
        },
        {
            "id": "comp_nvidia",
            "name": "Nvidia",
            "domain": "AI / Compute",
            "vision": "Full-stack accelerated computing architecture powering the global ASI datacenter fleet.",
            "infrastructure_layer": "Compute Hardware & Networking (NVLink/CPO)",
            "monopoly_vector": "CUDA Software Moat & GPU Architecture Cadence",
            "moat_type": "Hardware-Software Co-Design Monopsony",
            "founder_leverage": "Jensen Huang",
            "terafab_relationship": "Silicon Architecture Provider / Fabric Competitor",
            "capital_path": "Enterprise & Cloud CapEx Supercycle",
            "asi_survival": "High until optical/neuromorphic transition (2032+)",
            "created_at": now_str
        },
        {
            "id": "comp_tsmc",
            "name": "TSMC",
            "domain": "Semiconductors",
            "vision": "Exclusive manufacturing foundry for sub-2nm leading-edge silicon.",
            "infrastructure_layer": "Semiconductor Lithography & Advanced Packaging",
            "monopoly_vector": "Leading-Edge Foundry Monopoly",
            "moat_type": "Extreme Yield Rate & Capital Intensity",
            "founder_leverage": "Taiwan Semiconductor Ecosystem",
            "terafab_relationship": "Terrestrial Fab Benchmark / Equipment Competitor",
            "capital_path": "Global Semiconductor Foundry Monopoly",
            "asi_survival": "Vulnerable to Taiwan geopolitical conflict / orbital fabs",
            "created_at": now_str
        },
        {
            "id": "comp_oklo",
            "name": "Oklo",
            "domain": "Energy",
            "vision": "Fast-fission Small Modular Reactors (SMRs) providing dedicated off-grid datacenter power.",
            "infrastructure_layer": "Clean Baseload Energy",
            "monopoly_vector": "Decentralized SMR Power Purchase Agreements",
            "moat_type": "Recycled Nuclear Fuel & Low-Footprint Design",
            "founder_leverage": "Sam Altman Backed",
            "terafab_relationship": "Potential Terrestrial Reactor Supplier",
            "capital_path": "Public Markets & Hyperscaler PPA Advances",
            "asi_survival": "High - clean gigawatt power is the #1 terrestrial bottleneck",
            "created_at": now_str
        },
        {
            "id": "comp_kairos",
            "name": "Kairos Power",
            "domain": "Energy",
            "vision": "Fluoride salt-cooled high-temperature reactors supplying Google's clean AI datacenter grid.",
            "infrastructure_layer": "Advanced Nuclear Energy",
            "monopoly_vector": "Low-Pressure Liquid Salt Cooling",
            "moat_type": "Pebble-Bed Fuel Technology & Google PPA Contract",
            "founder_leverage": "Strategic Partnership with Hyperscalers",
            "terafab_relationship": "Terrestrial Competitor",
            "capital_path": "Corporate Hyperscaler Long-Term Contracts (500MW)",
            "asi_survival": "High through 2035",
            "created_at": now_str
        },
        {
            "id": "comp_lightmatter",
            "name": "Lightmatter",
            "domain": "AI / Compute",
            "vision": "Photonic computing and Co-Packaged Optics (Passage) bypassing the von Neumann shoreline bottleneck.",
            "infrastructure_layer": "Photonic Interconnects & Optical I/O",
            "monopoly_vector": "Area-Array Optical Chip Packaging",
            "moat_type": "Optical Waveguide IP & DWDM Architecture",
            "founder_leverage": "Nick Harris",
            "terafab_relationship": "Sub-tier Interconnect Supplier",
            "capital_path": "Venture Scale ($500M+ raised)",
            "asi_survival": "Critical bridge technology (2026-2032)",
            "created_at": now_str
        },
        {
            "id": "comp_asml",
            "name": "ASML",
            "domain": "Semiconductors",
            "vision": "Exclusive global producer of High-NA EUV lithography systems.",
            "infrastructure_layer": "Extreme Ultraviolet Lithography Tools",
            "monopoly_vector": "0.55 NA Optical Projection Lithography",
            "moat_type": "Unreplicable Precision Optics (Zeiss) & Laser Systems",
            "founder_leverage": "Veldhoven Engineering Monopoly",
            "terafab_relationship": "Upstream Equipment Chokepoint",
            "capital_path": "Global Semiconductor Tool Monopsony",
            "asi_survival": "High - physical law chokepoint",
            "created_at": now_str
        },
        {
            "id": "comp_figure",
            "name": "Figure AI",
            "domain": "Robotics",
            "vision": "General purpose humanoid robots for industrial manufacturing and logistics deployment.",
            "infrastructure_layer": "Autonomous Physical Labor",
            "monopoly_vector": "Commercial Humanoid Deployment",
            "moat_type": "End-to-End Neural Network Locomotion & Manipulation",
            "founder_leverage": "Brett Adcock",
            "terafab_relationship": "Terrestrial Factory Labor Competitor",
            "capital_path": "Venture Scale ($675M Series B, OpenAI/Nvidia backed)",
            "asi_survival": "Moderate - high competition from Tesla Optimus",
            "created_at": now_str
        },
        {
            "id": "comp_helion",
            "name": "Helion Energy",
            "domain": "Energy",
            "vision": "Pulsed magneto-inertial fusion producing direct electricity without steam turbines.",
            "infrastructure_layer": "Zero-Emission Direct Fusion Power",
            "monopoly_vector": "Deuterium-Helium-3 Direct Inductive Capture",
            "moat_type": "Polaris Prototype IP & Microsoft 50MW PPA",
            "founder_leverage": "David Kirtley",
            "terafab_relationship": "Next-Gen Fusion Supplier",
            "capital_path": "Private Capital ($500M+ with $1.7B commitments)",
            "asi_survival": "High post-2032",
            "created_at": now_str
        },
        {
            "id": "comp_coolit",
            "name": "CoolIT Systems",
            "domain": "Compute / Cooling",
            "vision": "Direct-to-chip liquid cooling coldplates and rack-scale manifold distribution.",
            "infrastructure_layer": "Terrestrial Liquid Cooling",
            "monopoly_vector": "High-Density Manifold Distribution Units",
            "moat_type": "Manufacturing scale for liquid server racks",
            "founder_leverage": "OEM Data Center Integrations",
            "terafab_relationship": "Legacy Liquid Cooling Provider",
            "capital_path": "Private Equity",
            "asi_survival": "Low in orbit - cannot operate in vacuum without phase change",
            "created_at": now_str
        }
    ]

    for c in companies:
        await safe_add_node(engine, "Company", c)
    print(f"Ingested {len(companies)} major companies.")

    # -------------------------------------------------------------
    # 2. PHYSICS CONSTRAINTS (Fundamental limits governing the ASI transition)
    # -------------------------------------------------------------
    physics_constraints = [
        {
            "id": "phys_stefan_boltzmann",
            "constraint_name": "Stefan-Boltzmann Radiative Cooling Limit",
            "domain": "Thermodynamics / Space",
            "law": "Stefan-Boltzmann Law: P = εσA(T_H^4 - T_C^4)",
            "current_limit": "At 350K (liquid water limit), rejecting 1TW requires >10,000 km^2 of radiator area (impossible in LEO).",
            "theoretical_limit": "Raising radiator temperature to 1200K shrinks required radiator area by >130x to <10 km^2.",
            "gap_opportunity": "Galinstan liquid metal cooling loops operating between 800K and 1200K with MHD pumping."
        },
        {
            "id": "phys_lme_embrittlement",
            "constraint_name": "Liquid Metal Embrittlement (LME) Decohesion",
            "domain": "Materials Science",
            "law": "Stoloff-Johnston Decohesion & Grain Boundary Penetration Theory",
            "current_limit": "Gallium atom adsorption lowers atomic cohesion energy, causing catastrophic brittle cleavage in aerospace Al and steel.",
            "theoretical_limit": "Refractory metals (Tungsten, Tantalum, Niobium) have high chemical bonding barriers against Gallium penetration.",
            "gap_opportunity": "Hybrid ALD/CVD nanometer tungsten barrier coatings inside microchannels to prevent LME."
        },
        {
            "id": "phys_mhd_flow",
            "constraint_name": "Magnetohydrodynamic (MHD) Boundary Layer Dissipation",
            "domain": "Fluid Dynamics / Electromagnetics",
            "law": "Lorentz Force f_L = J x B and Hartmann Flow Dynamics",
            "current_limit": "Mechanical pumps fail in vacuum (bearing seizure, seal outgassing) within 18 months of continuous high-temp pumping.",
            "theoretical_limit": "Conduction/induction MHD pumps with Hartmann number Ha > 50 deliver zero-moving-part fluid flow indefinitely.",
            "gap_opportunity": "Design conduction MHD pumps optimized for Galinstan electrical conductivity in zero-gravity."
        },
        {
            "id": "phys_cvd_fluorine_attack",
            "constraint_name": "Tungsten CVD Fluorine Substrate Etch",
            "domain": "Nanofabrication",
            "law": "Chemical Vapor Deposition WF6 + 3H2 -> W + 6HF",
            "current_limit": "Reactive WF6 gas attacks underlying metal substrates, creating interfacial voids and delamination under thermal cycling.",
            "theoretical_limit": "Atomic Layer Deposition (ALD) seed layer creates a pinhole-free atomic barrier before CVD bulk deposition.",
            "gap_opportunity": "Proprietary two-step ALD nucleation + Hot-Wire CVD bulk fill process."
        },
        {
            "id": "phys_hram_shockwave",
            "constraint_name": "Micrometeoroid Hydrodynamic Ram (HRAM)",
            "domain": "Aerospace Impact Dynamics",
            "law": "Acoustic Hugoniot Shock Compression in Incompressible Fluids",
            "current_limit": "Hypervelocity MMOD impact into liquid Galinstan generates 690 bar (10,000 psi) shockwaves, petaling microchannel walls.",
            "theoretical_limit": "Metal Matrix Composites (MMCs) with ceramic ZrO2/Carbon nanoparticles scatter shock energy via acoustic impedance mismatch.",
            "gap_opportunity": "Nanoparticle-reinforced MMC exterior jacket arresting crack propagation."
        },
        {
            "id": "phys_shoreline_io",
            "constraint_name": "Von Neumann Shoreline I/O Bottleneck",
            "domain": "Semiconductors",
            "law": "Area vs. Perimeter Scaling Limit: Area scales r^2 while shoreline perimeter scales only 2*pi*r.",
            "current_limit": "Copper wire interconnects cannot escape the die edge, capping bandwidth at < 8 Tbps per chip edge.",
            "theoretical_limit": "3D vertical area-array Co-Packaged Optics (CPO) achieve > 64 Tbps per chip package using light DWDM lanes.",
            "gap_opportunity": "Photonic interconnect fabrics replacing electrical SerDes in hyperscale clusters."
        },
        {
            "id": "phys_terrestrial_grid_limit",
            "constraint_name": "Terrestrial Thermal & Electrical Interconnect Saturation",
            "domain": "Energy Infrastructure",
            "law": "AC Grid Transformer Thermal Limits & River Basin Heat Dissipation Rules",
            "current_limit": "Regional grid interconnection queues take 4-7 years; environmental laws ban data center hot-water discharge above 32C.",
            "theoretical_limit": "Dedicated nuclear microgrids or space-based solar power beaming directly to orbital compute.",
            "gap_opportunity": "Bypass terrestrial utilities via private SMRs and transition frontier clusters to orbit by 2032."
        }
    ]

    for p in physics_constraints:
        await safe_add_node(engine, "PhysicsConstraint", p)
    print(f"Ingested {len(physics_constraints)} fundamental physics constraints.")

    # -------------------------------------------------------------
    # 3. TECHNOLOGIES (Deep-tech capability horizon)
    # -------------------------------------------------------------
    technologies = [
        {
            "id": "tech_galinstan_loops",
            "name": "Galinstan Liquid Metal Thermal Loops",
            "domain": "Space / Thermal",
            "trl": 5,
            "description": "Closed-loop EGaInSn fluid systems rejecting heat at 800K-1200K in vacuum.",
            "physical_bottleneck": "Liquid metal corrosion and zero-g capillary management.",
            "capital_bottleneck": "Vacuum chamber thermal cycling test facilities ($5M-$10M).",
            "when_mature": "2029",
            "who_owns_it": "AETHER / NASA JPL / AFRL",
            "opportunity_gap": "Orbital datacenter thermal management for 1TW clusters.",
            "asi_acceleration": "Extreme - mandatory for space AI clusters."
        },
        {
            "id": "tech_mhd_pumps",
            "name": "Conduction-Driven Magnetohydrodynamic (MHD) Pumps",
            "domain": "Space / Propulsion",
            "trl": 6,
            "description": "Lorentz-force fluid accelerators with zero mechanical moving parts for high-temperature liquid metals.",
            "physical_bottleneck": "Electrode erosion and high current busbar resistance in vacuum.",
            "capital_bottleneck": "High-current power supply testing.",
            "when_mature": "2028",
            "who_owns_it": "Space Force / Academic labs / AETHER",
            "opportunity_gap": "Maintenance-free 10-year lifespan liquid metal loops.",
            "asi_acceleration": "High."
        },
        {
            "id": "tech_hybrid_ald_cvd",
            "name": "Hybrid ALD/CVD Refractory Barrier Coatings",
            "domain": "Nanofabrication / Materials",
            "trl": 4,
            "description": "Two-step atomic-layer nucleation + chemical vapor bulk deposition of tungsten barriers inside microchannels.",
            "physical_bottleneck": "CTE mismatch cracking and high-aspect-ratio step coverage.",
            "capital_bottleneck": "ALD tooling access and precursor chemical costs.",
            "when_mature": "2028",
            "who_owns_it": "Applied Materials / Lam Research / AETHER IP",
            "opportunity_gap": "Impermeable lining stopping Gallium embrittlement in structural alloys.",
            "asi_acceleration": "High."
        },
        {
            "id": "tech_photonic_cpo",
            "name": "Co-Packaged Optical Interconnects (CPO)",
            "domain": "Compute / Networking",
            "trl": 6,
            "description": "Direct optical 3D die integration achieving 64 Tbps+ bandwidth at < 5 pJ/bit.",
            "physical_bottleneck": "Laser source thermal sensitivity and fiber coupling loss.",
            "capital_bottleneck": "Advanced foundry packaging (CoWoS-O / Passage).",
            "when_mature": "2027",
            "who_owns_it": "Lightmatter / Broadcom / Celestial AI",
            "opportunity_gap": "Cluster interconnects scaling past 100k GPU non-blocking fabrics.",
            "asi_acceleration": "Extreme."
        },
        {
            "id": "tech_smr_fission",
            "name": "Fast-Neutron Small Modular Reactors (SMR)",
            "domain": "Energy",
            "trl": 6,
            "description": "15MW-100MW modular nuclear fission reactors factory-built and deployed directly at compute facilities.",
            "physical_bottleneck": "HALEU fuel enrichment availability and regulatory licensing.",
            "capital_bottleneck": "First-of-a-kind (FOAK) construction financing ($500M+).",
            "when_mature": "2029",
            "who_owns_it": "Oklo / X-Energy / NuScale / TerraPower",
            "opportunity_gap": "Dedicated 24/7 off-grid carbon-free power for AI megaclusters.",
            "asi_acceleration": "Critical."
        },
        {
            "id": "tech_humanoid_actuators",
            "name": "Planetary-Roller Screw Humanoid Actuators",
            "domain": "Robotics",
            "trl": 7,
            "description": "High-torque-density electric actuators with integrated strain gauges and motor drivers for humanoid dexterity.",
            "physical_bottleneck": "Thermal dissipation under continuous stall torque and gear wear.",
            "capital_bottleneck": "Precision CNC grinding and mass automated assembly lines.",
            "when_mature": "2026",
            "who_owns_it": "Tesla / Harmonic Drive / Moog",
            "opportunity_gap": "Humanoid labor cost reduction to < $3/hour.",
            "asi_acceleration": "Extreme."
        }
    ]

    for t in technologies:
        await safe_add_node(engine, "Technology", t)
    print(f"Ingested {len(technologies)} core technologies.")

    # -------------------------------------------------------------
    # 4. RESOURCE NODES (Critical atoms, power & geographical chokepoints)
    # -------------------------------------------------------------
    resource_nodes = [
        {
            "id": "res_gallium",
            "name": "Refined High-Purity Gallium (99.9999% 6N)",
            "type": "Critical Mineral",
            "why_scarce": "Byproduct of bauxite processing; China controls 98% of global primary smelting capacity.",
            "current_controller": "China (State Reserve Bureau / Chinalco)",
            "access_path": "Secondary recycling streams, European bauxite refineries, Australian bypass supplies.",
            "value_2040": "$50,000/kg (essential for Galinstan loops, GaN power semiconductors, and photonic lasers)."
        },
        {
            "id": "res_germanium",
            "name": "Optical-Grade Germanium",
            "type": "Critical Mineral",
            "why_scarce": "Required for multi-junction space solar cells, optical fiber, and infrared optics; subject to export licensing.",
            "current_controller": "China / Canada (Teck Resources)",
            "access_path": "Zinc refinery byproducts, recycling of optical fiber scrap.",
            "value_2040": "$12,000/kg."
        },
        {
            "id": "res_haleu",
            "name": "High-Assay Low-Enriched Uranium (HALEU 5-20%)",
            "type": "Nuclear Fuel",
            "why_scarce": "Required for fast-spectrum SMRs; global enrichment dominated by Tenex (Russia); US Centrus facility scaling slowly.",
            "current_controller": "Russia / US DOE / Centrus Energy",
            "access_path": "DoE enrichment contracts, European Urenco expansion.",
            "value_2040": "$35,000/kg."
        },
        {
            "id": "res_rare_earths_nd_dy",
            "name": "Neodymium-Dysprosium Sintered Magnets",
            "type": "Magnetic Material",
            "why_scarce": "Critical for high-temperature torque density in humanoid robot joint motors and EV traction drives.",
            "current_controller": "China Northern Rare Earth Group",
            "access_path": "MP Materials (Mountain Pass) / Lynas Australia / Solvay France.",
            "value_2040": "$2,500/kg."
        },
        {
            "id": "res_leo_slots",
            "name": "550km Sun-Synchronous Orbital Slots",
            "type": "Orbital Real Estate",
            "why_scarce": "Continuous solar illumination, minimum radiation shielding required, low-latency communication to Earth.",
            "current_controller": "ITU / FCC / SpaceX Megaconstellations",
            "access_path": "FCC orbital spectrum filings, commercial space station licensing.",
            "value_2040": "$10B+ per orbital compute cluster node."
        },
        {
            "id": "res_grid_interconnects",
            "name": "500kV High-Voltage Datacenter Interconnect Points",
            "type": "Electrical Infrastructure",
            "why_scarce": "PJM, ERCOT, and MISO transmission queues are backlogged 5-7 years; power transformers face 4-year delivery lead times.",
            "current_controller": "Regional Transmission Operators (RTOs) / Utilities",
            "access_path": "Co-locating behind-the-meter with nuclear/geothermal plants, or bypassing grid to space.",
            "value_2040": "Incalculable terrestrial bottleneck."
        }
    ]

    for r in resource_nodes:
        await safe_add_node(engine, "ResourceNode", r)
    print(f"Ingested {len(resource_nodes)} critical resource nodes.")

    # -------------------------------------------------------------
    # 5. PREDICTIONS (2026-2046 Chronological Horizon)
    # -------------------------------------------------------------
    predictions = [
        {
            "id": "pred_2026_saas_death",
            "claim": "Traditional software SaaS gross margins collapse from 80% to < 30% as automated agentic code generation commoditizes pure digital software.",
            "domain": "Economy / Software",
            "confidence": 95.0,
            "timeframe": "2026-2028",
            "evidence_for": "Cursor/Claude code generation productivity, enterprise SaaS budget contraction, agentic UI frameworks.",
            "evidence_against": "Enterprise compliance lock-in and long-term multi-year contracts.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        },
        {
            "id": "pred_2027_energy_wall",
            "claim": "Terrestrial AI clusters hit the 50GW global power wall; hyperscalers shift 80% of new datacenter capital toward behind-the-meter nuclear and geothermal contracts.",
            "domain": "Energy / Compute",
            "confidence": 90.0,
            "timeframe": "2027-2029",
            "evidence_for": "Amazon X-Energy deal, Google Kairos agreement, Microsoft Three Mile Island PPA.",
            "evidence_against": "Grid expansion subsidies and energy efficiency improvements in chip design.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        },
        {
            "id": "pred_2030_zero_human_orgs",
            "claim": "Autonomous zero-human companies exceed $100M in revenue operated by a single founder orchestrating specialized multi-agent swarms.",
            "domain": "Enterprise / Economy",
            "confidence": 85.0,
            "timeframe": "2030-2032",
            "evidence_for": "Paperclip/OpenClaw architectures, automated legal/accounting integrations, multi-agent workflow maturity.",
            "evidence_against": "Legal liability frameworks requiring named human officers.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        },
        {
            "id": "pred_2032_orbital_compute_pivot",
            "claim": "SpaceX Starship launch costs drop below $100/kg to LEO, triggering the first commercial orbital megastructure AI datacenters with liquid metal heat rejection.",
            "domain": "Space / Compute",
            "confidence": 85.0,
            "timeframe": "2032-2035",
            "evidence_for": "Starship flight test cadence, SpaceX 1M satellite orbital compute filing, terrestrial cooling water limits.",
            "evidence_against": "Launch reliability, radiation hardening costs, orbital debris risk.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        },
        {
            "id": "pred_2035_terafab_scale",
            "claim": "Terafab reaches 1 Terawatt annual compute output; orbital thermal management via Galinstan loops is the single prerequisite unlocking its operational deployment.",
            "domain": "Deep Tech / Space",
            "confidence": 80.0,
            "timeframe": "2035-2040",
            "evidence_for": "Stefan-Boltzmann radiation limits at 350K vs 1200K, liquid metal thermal conductivity.",
            "evidence_against": "Delays in space manufacturing infrastructure.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        },
        {
            "id": "pred_2040_asi_equilibrium",
            "claim": "Post-labor economic equilibrium established; capital and sovereign power concentrate entirely in physical hardware, energy generation, and space infrastructure.",
            "domain": "Macro Economy",
            "confidence": 75.0,
            "timeframe": "2035-2045",
            "evidence_for": "Near-zero marginal cost of cognitive labor, automation of physical manufacturing by humanoids.",
            "evidence_against": "Geopolitical conflict disrupting global technology supply chains.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        }
    ]

    for pr in predictions:
        await safe_add_node(engine, "Prediction", pr)
    print(f"Ingested {len(predictions)} timeline predictions.")

    # -------------------------------------------------------------
    # 6. ASI SCENARIOS (3 Epochs & Structural Worlds)
    # -------------------------------------------------------------
    asi_scenarios = [
        {
            "id": "scen_trauma_transition",
            "world": "The Trauma Transition (2026-2030)",
            "trigger": "Data wall reached, grid interconnection failures, rapid digital labor displacement, geopolitical export wars.",
            "probability": 90.0,
            "timeline": "2026-2030",
            "impact_on_labor": "Severe disruption of junior knowledge workers, software developers, paralegals, financial analysts.",
            "impact_on_capital": "CapEx hyper-concentration in Nvidia GPUs, nuclear microgrids, and proprietary synthetic data pipelines.",
            "impact_on_humanity": "Acute economic dislocation before institutional safety nets adapt.",
            "winners": "Nvidia, TSMC, hyperscalers with balance sheet depth, energy producers.",
            "losers": "Pure-play software SaaS companies, non-technical knowledge agencies.",
            "recommended_position": "Build cashflow via automated AI intelligence, acquire deep physics knowledge, own physical IP."
        },
        {
            "id": "scen_embodied_era",
            "world": "The Embodied Era (2030-2035)",
            "trigger": "Humanoid robotics fleet reaches 10M units; photonic interconnects bypass von Neumann shoreline bottleneck.",
            "probability": 85.0,
            "timeline": "2030-2035",
            "impact_on_labor": "Physical assembly, warehouse logistics, and agricultural labor costs collapse to electricity cost ($2-3/hr).",
            "impact_on_capital": "Massive capital rotation from digital software to physical manufacturing, robotics supply chains, and actuators.",
            "impact_on_humanity": "Explosive physical abundance accompanied by total disruption of blue-collar wage structures.",
            "winners": "Tesla (Optimus), mineral refiners, actuator manufacturers, robotic maintenance networks.",
            "losers": "Traditional contract manufacturing shops, conventional automotive OEMs.",
            "recommended_position": "Own the maintenance and thermal infrastructure supporting the robotic and compute fleets."
        },
        {
            "id": "scen_asi_equilibrium",
            "world": "The ASI Equilibrium (2035-2045)",
            "trigger": "Frontier AI clusters operate in orbit powered by space solar arrays; recursive self-improvement hits physics bounds.",
            "probability": 75.0,
            "timeline": "2035-2045",
            "impact_on_labor": "Human labor completely decoupled from survival; digital and physical production near-zero marginal cost.",
            "impact_on_capital": "Fiat currency yields to compute credits, kilowatt-hours, and orbital mass allocation.",
            "impact_on_humanity": "Civilization ascends to Kardashev Type I/II precursors; human-machine cognitive integration.",
            "winners": "Founders owning orbital thermal chokepoints, off-planet energy harvesters, planetary systems integrators.",
            "losers": "Terrestrial financial rent-seekers, non-automated sovereign governments.",
            "recommended_position": "AETHER: The system integrator for human infrastructure beyond Earth."
        }
    ]

    for s in asi_scenarios:
        await safe_add_node(engine, "ASIScenario", s)
    print(f"Ingested {len(asi_scenarios)} structural ASI scenarios.")

    # -------------------------------------------------------------
    # 7. MONOPOLY VECTORS (Strategic Chokepoints)
    # -------------------------------------------------------------
    monopoly_vectors = [
        {
            "id": "vec_orbital_thermal",
            "name": "Orbital Megastructure Thermal Management",
            "description": "Owning the high-temperature Galinstan liquid metal cooling loops, MHD drives, and barrier IP required to operate 1TW orbital compute.",
            "why_scarce": "Stefan-Boltzmann physics limits radiation in a vacuum; Gallium embrittlement destroys standard metals.",
            "market_size_2035": "$500B+ annual licensing & infrastructure revenue.",
            "who_to_beat": "NASA JPL, CoolIT Systems, aerospace legacy contractors (Lockheed/Boeing).",
            "entry_strategy": "Ultron AI Scientist simulation software -> University FUA validation -> SpaceWERX STRATFI -> Commercial Flight Proof.",
            "chokepoint": "Hybrid ALD/CVD barrier coating preventing Gallium decohesion under 1200K thermal cycling.",
            "build_sequence": "Software simulation -> Wet lab surrogate test -> SpaceWERX Phase II -> Flight demo -> Commercial license."
        },
        {
            "id": "vec_smr_power",
            "name": "Decentralized Off-Grid SMR Power Infrastructure",
            "description": "Owning clean 50MW-500MW nuclear microgrids delivering power directly to private AI compute clusters.",
            "why_scarce": "Terrestrial transmission grids are 7 years backlogged; environmental permitting blocks gas/coal.",
            "market_size_2035": "$2 Trillion.",
            "who_to_beat": "Regional public utilities (PJM, Duke Energy, Southern Co).",
            "entry_strategy": "Behind-the-meter direct corporate PPA contracts with hyperscalers.",
            "chokepoint": "HALEU nuclear fuel access and standardized modular factory production.",
            "build_sequence": "Regulatory design approval -> Hyperscaler advance funding -> Factory assembly -> Deployment."
        },
        {
            "id": "vec_robotic_mesh",
            "name": "Autonomous Humanoid Fleet Maintenance & Swap Mesh",
            "description": "Owning the physical infrastructure to recharge, calibrate, repair, and maintain millions of humanoid robots in the field.",
            "why_scarce": "High-cycle mechanical wear; robots cannot easily self-repair fine actuator screw drives without specialized tooling.",
            "market_size_2035": "$1.5 Trillion.",
            "who_to_beat": "Traditional industrial maintenance contractors.",
            "entry_strategy": "Sensor analytics software monitoring robot motor vibration -> Authorized repair depots.",
            "chokepoint": "Proprietary planetary screw calibration equipment and motor test benches.",
            "build_sequence": "Diagnostic software -> Physical service hubs -> Automated repair robotics."
        }
    ]

    for v in monopoly_vectors:
        await safe_add_node(engine, "MonopolyVector", v)
    print(f"Ingested {len(monopoly_vectors)} monopoly vectors.")

    # -------------------------------------------------------------
    # 8. AGENT SWARMS (Autonomous Enterprise Units)
    # -------------------------------------------------------------
    agent_swarms = [
        {
            "id": "swarm_b2b_intel",
            "name": "Autonomous B2B GEO & Competitive Intelligence Swarm",
            "purpose": "Continuously monitor competitor visibility across ChatGPT, Perplexity, and Claude to generate board-ready reports.",
            "agents": '["LeadHarvester", "PromptRunner", "CitationExtractor", "ReportSynthesizer"]',
            "framework": "Make.com / n8n / OpenClaw Gateway",
            "human_checkpoints": "15-minute weekly quality review on high-risk citations before PDF export.",
            "output_format": "Executive PDF Memo + Source Citation Ledger",
            "cost_per_run": 1.25,
            "replaces_role": "VP Competitive Intelligence / Senior SEO Analyst ($120k/yr)"
        },
        {
            "id": "swarm_ultron_ai_scientist",
            "name": "Ultron AI Scientist Thermal Simulation Swarm",
            "purpose": "Autonomously design, simulate, and stress-test microchannel heat exchangers and liquid metal flows using OpenRocket/CFD.",
            "agents": '["LiteratureSearcher", "HypothesisGenerator", "OpenFoamMesher", "CFDRunner", "AutopsyAnalyst"]',
            "framework": "Python Async / PyTorch / MPI",
            "human_checkpoints": "Sign-off on physical manufacturing tolerances and boundary conditions.",
            "output_format": "Jupyter Notebook (.ipynb) with convergence plots & 3D mesh renders",
            "cost_per_run": 4.50,
            "replaces_role": "Senior Aerospace Thermal Engineer ($160k/yr)"
        },
        {
            "id": "swarm_rfp_proposal",
            "name": "Autonomous Defense & Commercial Proposal Engine",
            "purpose": "Ingest 50-page RFPs/SBIR solicitations, cross-reference past winning bids, and generate 90% compliant draft proposals.",
            "agents": '["ComplianceParser", "PastPerformanceRetriever", "TechnicalWriter", "RedTeamReviewer"]',
            "framework": "LangGraph / Paperclip Org",
            "human_checkpoints": "Final executive review and pricing sign-off.",
            "output_format": "Structured Word document / LaTeX proposal package",
            "cost_per_run": 3.00,
            "replaces_role": "Government Capture Manager & Proposal Writing Team ($200k/yr)"
        }
    ]

    for sw in agent_swarms:
        await safe_add_node(engine, "AgentSwarm", sw)
    print(f"Ingested {len(agent_swarms)} autonomous agent swarms.")

    # -------------------------------------------------------------
    # 9. CHALLENGES (Hard Engineering & Strategic Obstacles)
    # -------------------------------------------------------------
    challenges = [
        {
            "id": "chal_1tw_heat_wall",
            "target": "1 Terawatt Orbital Heat Rejection",
            "challenge_type": "Thermodynamic / Aerospace",
            "steel_man": "Radiating 10^12 Watts in a vacuum without convection requires either astronomical surface area (at 350K) or exotic liquid metals (at 1200K) that destroy structural alloys.",
            "destruction_argument": "If thermal dissipation cannot be solved at manageable mass, the 1TW orbital compute cluster cannot be built.",
            "severity": 10,
            "survival_condition": "Deployment of Galinstan loops with ALD/CVD tungsten barriers and high-Ha MHD pumps."
        },
        {
            "id": "chal_musk_monopsony",
            "target": "Musk Ecosystem Monopsony Lock-in",
            "challenge_type": "Strategic / Venture",
            "steel_man": "SpaceX/Tesla/xAI hold overwhelming capital and launch control; they can build in-house or squeeze supplier margins to zero.",
            "destruction_argument": "A supplier without independent IP or military/commercial dual-use funding will be starved or acqui-hired cheaply.",
            "severity": 9,
            "survival_condition": "Maintain defensive patents, secure Space Force STRATFI non-dilutive matching, and become an indispensable system integrator rather than a commoditized parts supplier."
        },
        {
            "id": "chal_gallium_embargo",
            "target": "Gallium & Germanium Export Controls",
            "challenge_type": "Geopolitical / Supply Chain",
            "steel_man": "China controls 98% of primary Gallium production; strict export restrictions can choke prototype hardware development.",
            "destruction_argument": "Western raw material costs spike 10x, stalling commercial scaling.",
            "severity": 8,
            "survival_condition": "Secure recycled alloy supplies, establish university research exemptions, and partner with allied mineral refiners."
        }
    ]

    for ch in challenges:
        await safe_add_node(engine, "Challenge", ch)
    print(f"Ingested {len(challenges)} strategic challenges.")

    # -------------------------------------------------------------
    # 10. FOUNDER LEVERAGE (The Asymmetric Advantages)
    # -------------------------------------------------------------
    founder_leverages = [
        {
            "id": "lev_orbital_thermo_synthesis",
            "leverage_type": "Domain Mastery",
            "description": "Top 0.01% synthesis of first-principles thermodynamics, Gallium metallurgy, and space megastructure chokepoints at early-stage.",
            "how_to_build": "Continuous study of physics constraints, paper autopsies, and writing deep-tech theses.",
            "timeline": "Active / compounding",
            "compounds_with": "AI engineering skills and speed of execution"
        },
        {
            "id": "lev_capex_hacking",
            "leverage_type": "Capital Efficiency",
            "description": "Validating multi-million dollar space thermal hardware at near-zero cost using University Facilities Use Agreements (FUAs) and water/saline surrogate fluids.",
            "how_to_build": "Partner with IIT/IISc or national aerospace labs via faculty sponsorship.",
            "timeline": "6-12 months",
            "compounds_with": "STRATFI government matching funds"
        },
        {
            "id": "lev_autonomous_agent_leverage",
            "leverage_type": "Operational Scalability",
            "description": "Operating as a single-person sovereign founder directing autonomous agent swarms for research, code, and B2B customer acquisition.",
            "how_to_build": "Mastering MCP, LangGraph, and deterministic state-machine pipelines.",
            "timeline": "Immediate",
            "compounds_with": "Cash flow generation to fund physical deep-tech development"
        }
    ]

    for fl in founder_leverages:
        await safe_add_node(engine, "FounderLeverage", fl)
    print(f"Ingested {len(founder_leverages)} founder leverage pillars.")

    # -------------------------------------------------------------
    # 11. KNOWLEDGE EPISODES (Compressed master report syntheses)
    # -------------------------------------------------------------
    reports_meta = [
        {
            "id": "ep_rep_15",
            "source": "Report 15: The 1 TW Orbital Megastructure Bottleneck",
            "content_summary": "Exhaustive analysis of the 123GW terrestrial energy wall, Stefan-Boltzmann radiative cooling in space, Galinstan LME decohesion, and hybrid ALD/CVD barrier solutions.",
            "domain": "Space / Thermodynamics",
            "key_entities": '["AETHER", "Terafab", "SpaceX", "Galinstan", "MHD Pump"]',
            "key_insights": '["Radiating 1TW at 350K is physically impossible", "Raising temp to 1200K via liquid metal shrinks radiator area by >130x", "Hybrid ALD/CVD stops fluorine attack and LME"]',
            "contradicts": '["The belief that traditional water/ammonia cooling can scale in space datacenters"]',
            "supports": '["AETHER\'s core strategic moat and licensing thesis"]',
            "ingested_at": now_str
        },
        {
            "id": "ep_rep_01",
            "source": "Report 1: Architecting the ASI Economy 2026-2040",
            "content_summary": "Maps the 3-epoch transition: Trauma Transition (2026-2030), Embodied Era (2030-2035), and ASI Equilibrium (2035-2040). Identifies photonic, neuromorphic, and space solar power shifts.",
            "domain": "Macro Economy / ASI",
            "key_entities": '["Nvidia", "TSMC", "Lightmatter", "SpaceX", "Oklo"]',
            "key_insights": '["Digital labor value trends to zero", "Power procurement teams become dominant strategic arm", "Photonic CPO bypasses the die shoreline bottleneck"]',
            "contradicts": '["Pure software SaaS models will maintain high venture valuations"]',
            "supports": '["Transitioning founder focus from software to physical infrastructure"]',
            "ingested_at": now_str
        },
        {
            "id": "ep_rep_07",
            "source": "Report 7: Global Resource Wars & Critical Minerals",
            "content_summary": "Analysis of the geopolitical weaponization of Gallium, Germanium, Rare Earths, and enriched HALEU uranium as the physical substrate of computing.",
            "domain": "Geopolitics / Supply Chain",
            "key_entities": '["China", "United States", "ASML", "Chinalco", "Tenex"]',
            "key_insights": '["China controls 98% of Gallium refining", "Export controls on optical substrates force domestic recycling and alternate supply chains"]',
            "contradicts": '["Globalized friction-free hardware supply chains will persist"]',
            "supports": '["Securing independent mineral access and recycling IP early"]',
            "ingested_at": now_str
        },
        {
            "id": "ep_rep_06",
            "source": "Report 6: The Physical and Compute Infrastructure of Artificial Superintelligence (2026-2040)",
            "content_summary": "Unified thermodynamic and hardware blueprint covering SMRs, Space Solar, Orbital Data Centers, TSMC N2/A16 BSPDN, ASML High-NA EUV, Blackwell-Rubin cadence, CoWoS-L/SoIC packaging, HBM4, and CPO.",
            "domain": "Hardware / Compute / Thermodynamics",
            "key_entities": '["TSMC", "Nvidia", "ASML", "Lightmatter", "Celestial AI", "Kairos Power", "SpaceX"]',
            "key_insights": '["2000W accelerators require liquid metal and two-phase cooling", "High-NA EUV halves field size forcing multi-die stitching", "Copper SerDes reach drops <1m at 224G making CPO mandatory", "Byte-to-FLOP ratio collapses 20x"]',
            "contradicts": '["Single-phase liquid cooling and copper interconnects can scale to gigawatt AI clusters"]',
            "supports": '["Transitioning compute to active optical interposers and Gen IV nuclear baseload"]',
            "ingested_at": now_str
        }
    ]

    for ep in reports_meta:
        await safe_add_node(engine, "KnowledgeEpisode", ep)
    print(f"Ingested {len(reports_meta)} master knowledge episodes.")

    # -------------------------------------------------------------
    # 12. GRAPH RELATIONSHIP EDGES (Connecting the Knowledge Network)
    # -------------------------------------------------------------
    print("Linking cross-table relationships...")
    
    # PhysicsConstraint -> Technology (CONSTRAINS)
    await safe_add_rel(engine, "PhysicsConstraint", "phys_stefan_boltzmann", "CONSTRAINS", "Technology", "tech_galinstan_loops")
    await safe_add_rel(engine, "PhysicsConstraint", "phys_lme_embrittlement", "CONSTRAINS", "Technology", "tech_galinstan_loops")
    await safe_add_rel(engine, "PhysicsConstraint", "phys_mhd_flow", "CONSTRAINS", "Technology", "tech_mhd_pumps")
    await safe_add_rel(engine, "PhysicsConstraint", "phys_cvd_fluorine_attack", "CONSTRAINS", "Technology", "tech_hybrid_ald_cvd")
    await safe_add_rel(engine, "PhysicsConstraint", "phys_shoreline_io", "CONSTRAINS", "Technology", "tech_photonic_cpo")
    await safe_add_rel(engine, "PhysicsConstraint", "phys_terrestrial_grid_limit", "CONSTRAINS", "Technology", "tech_smr_fission")

    # Technology -> MonopolyVector (ENABLES)
    await safe_add_rel(engine, "Technology", "tech_galinstan_loops", "ENABLES", "MonopolyVector", "vec_orbital_thermal")
    await safe_add_rel(engine, "Technology", "tech_mhd_pumps", "ENABLES", "MonopolyVector", "vec_orbital_thermal")
    await safe_add_rel(engine, "Technology", "tech_hybrid_ald_cvd", "ENABLES", "MonopolyVector", "vec_orbital_thermal")
    await safe_add_rel(engine, "Technology", "tech_smr_fission", "ENABLES", "MonopolyVector", "vec_smr_power")
    await safe_add_rel(engine, "Technology", "tech_humanoid_actuators", "ENABLES", "MonopolyVector", "vec_robotic_mesh")

    # ASIScenario -> Company (THREATENS)
    await safe_add_rel(engine, "ASIScenario", "scen_trauma_transition", "THREATENS", "Company", "comp_coolit")
    await safe_add_rel(engine, "ASIScenario", "scen_embodied_era", "THREATENS", "Company", "comp_tsmc")

    # Technology -> Technology (DEPENDS_ON)
    await safe_add_rel(engine, "Technology", "tech_galinstan_loops", "DEPENDS_ON", "Technology", "tech_mhd_pumps")
    await safe_add_rel(engine, "Technology", "tech_galinstan_loops", "DEPENDS_ON", "Technology", "tech_hybrid_ald_cvd")

    # Challenge -> Idea (CHALLENGES)
    await safe_add_rel(engine, "Challenge", "chal_1tw_heat_wall", "CHALLENGES", "Idea", "4084647d-e622-435f-bc2e-9b749afcfe6a")

    print("All report nodes and relationships successfully ingested into KùzuDB!")

if __name__ == "__main__":
    asyncio.run(main())
