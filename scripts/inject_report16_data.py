"""Inject Silicon, Advanced Packaging, and Compute Horizon Data (Canonical Report 6) into FUTURE OS KùzuDB."""

import asyncio
import sys
from datetime import datetime

sys.path.append(".")

from future.graph.engine import GraphEngine

async def safe_add_node(engine: GraphEngine, table: str, props: dict):
    node_id = props.get("id")
    node_name = props.get("name")
    try:
        # Check by id or name
        pk_field = "name" if table == "Technology" else "id"
        pk_val = node_name if table == "Technology" else node_id
        existing = await engine.get_node(table, pk_val)
        if existing:
            set_clauses = []
            params = {"pk": pk_val}
            for k, v in props.items():
                if k != pk_field:
                    set_clauses.append(f"n.{k} = ${k}")
                    params[k] = v
            if set_clauses:
                q = f"MATCH (n:{table} {{{pk_field}: $pk}}) SET {', '.join(set_clauses)} RETURN n"
                await engine.cypher(q, params)
            return pk_val
        await engine.add_node(table, props)
        return pk_val
    except Exception as e:
        print(f"[{table}] Error adding {node_id or node_name}: {e}")
        return None

async def safe_add_rel(engine: GraphEngine, from_table: str, from_id: str, rel_type: str, to_table: str, to_id: str):
    try:
        await engine.add_relationship(from_table, from_id, rel_type, to_table, to_id)
        print(f"Linked ({from_id}) -[:{rel_type}]-> ({to_id})")
    except Exception as e:
        print(f"Error linking ({from_id}) -[:{rel_type}]-> ({to_id}): {e}")

async def main():
    engine = GraphEngine()
    now_str = datetime.now().isoformat()
    print("GraphEngine initialized. Ingesting Silicon, Packaging, and Compute Horizon (Canonical Report 6)...")

    # 1. COMPANIES
    companies = [
        {
            "id": "comp_tsmc",
            "name": "TSMC",
            "domain": "Semiconductors / Foundry",
            "vision": "Dominant global manufacturer of leading-edge sub-2nm GAA and A16 BSPDN logic.",
            "infrastructure_layer": "Frontier Logic Foundry & Advanced Packaging (CoWoS / SoIC)",
            "monopoly_vector": "Leading-Edge Foundry Monopoly & CoWoS Capacity",
            "moat_type": "Multi-die packaging yields, BSPDN Super Power Rail, N2 GAA nanosheet IP.",
            "founder_leverage": "Taiwan semiconductor cluster / Morris Chang institutional legacy",
            "terafab_relationship": "Terrestrial foundry benchmark; primary supplier for Nvidia/Apple.",
            "capital_path": "$30B-$40B annual CapEx funded via pure foundry margins.",
            "asi_survival": "Vulnerable to Taiwan strait geopolitical disruption & high-NA EUV defectivity.",
            "created_at": now_str
        },
        {
            "id": "comp_nvidia",
            "name": "Nvidia",
            "domain": "AI / Compute",
            "vision": "Full-stack accelerated computing monopoly spanning Blackwell, Rubin, and optical NVLink racks.",
            "infrastructure_layer": "Compute Hardware & Networking (NVLink / Spectrum-X / CPO)",
            "monopoly_vector": "CUDA Software Moat & Multi-Die CoWoS-L Rack Integration",
            "moat_type": "Hardware-software co-design; 250kW+ rack architecture standard.",
            "founder_leverage": "Jensen Huang",
            "terafab_relationship": "Primary benchmark for compute density and GPU microarchitecture.",
            "capital_path": "Enterprise & Hyperscaler CapEx supercycle (>75% gross margins).",
            "asi_survival": "High until transition to optical in-memory computing (2032+).",
            "created_at": now_str
        },
        {
            "id": "comp_asml",
            "name": "ASML",
            "domain": "Lithography / Tools",
            "vision": "Exclusive global manufacturer of 0.55 High-NA EUV lithography systems (Twinscan EXE).",
            "infrastructure_layer": "Semiconductor Capital Equipment",
            "monopoly_vector": "0.55 NA Anamorphic Projection Lithography Monopoly",
            "moat_type": "Zeiss optics integration, tin droplet laser plasma source, unreplicable supply chain.",
            "founder_leverage": "Veldhoven engineering ecosystem",
            "terafab_relationship": "Upstream tooling chokepoint for sub-2nm nodes.",
            "capital_path": "Monopoly pricing power ($350M+ per High-NA scanner).",
            "asi_survival": "Critical physical gatekeeper for all silicon scaling.",
            "created_at": now_str
        },
        {
            "id": "comp_lightmatter",
            "name": "Lightmatter",
            "domain": "Optical Interconnects / Compute",
            "vision": "Photonic computing and Co-Packaged Optics (Passage) bypassing the electrical shoreline bottleneck.",
            "infrastructure_layer": "Area-Array Optical I/O & Photonic Interconnect",
            "monopoly_vector": "Area-Array Silicon Photonics Packaging",
            "moat_type": "Proprietary DWDM optical waveguides, 112G optical SerDes integration.",
            "founder_leverage": "Nick Harris",
            "terafab_relationship": "Sub-tier optical interconnect provider.",
            "capital_path": "Venture Scale ($500M+ raised, top-tier institutional backing).",
            "asi_survival": "Critical bridge technology to scale past 224G copper limits.",
            "created_at": now_str
        },
        {
            "id": "comp_sk_hynix",
            "name": "SK Hynix",
            "domain": "Memory / HBM",
            "vision": "Leading producer of high-bandwidth memory (HBM3e / HBM4) using advanced foundry base dies.",
            "infrastructure_layer": "High-Bandwidth Memory (HBM) Stacking",
            "monopoly_vector": "2048-bit HBM4 Architecture Integration with TSMC",
            "moat_type": "Mass Reflow Molded Underfill (MR-MUF) packaging technology.",
            "founder_leverage": "Chey Tae-won / Korean memory conglomerate",
            "terafab_relationship": "Primary HBM stack provider for frontier AI accelerators.",
            "capital_path": "Memory supercycle cashflow and multi-billion fab investments.",
            "asi_survival": "High through 2032 until disaggregated optical pooling.",
            "created_at": now_str
        },
        {
            "id": "comp_broadcom",
            "name": "Broadcom",
            "domain": "Networking / ASIC",
            "vision": "Custom silicon ASIC and Bailly Co-Packaged Optics (CPO) networking leader.",
            "infrastructure_layer": "Datacenter Switch Silicon & CPO Optical Engines",
            "monopoly_vector": "Tomahawk / Jericho Switch Silicon & Hyperscaler Custom ASICs",
            "moat_type": "High-speed SerDes IP (224G/448G) and co-packaged optical transceivers.",
            "founder_leverage": "Hock Tan",
            "terafab_relationship": "Networking competitor / custom ASIC provider.",
            "capital_path": "Hyperscaler custom silicon contracts (Google TPU, Meta MTIA).",
            "asi_survival": "High - controls datacenter networking spine.",
            "created_at": now_str
        },
        {
            "id": "comp_sibelco",
            "name": "Sibelco (Spruce Pine)",
            "domain": "Materials / Quartz",
            "vision": "Exclusive global producer of ultra-pure quartz for Czochralski silicon crucibles.",
            "infrastructure_layer": "Semiconductor Raw Materials",
            "monopoly_vector": "High-Purity Quartz (IOTA) Monopsony",
            "moat_type": "Geological uniqueness of Spruce Pine, North Carolina pegmatite deposit.",
            "founder_leverage": "Geological natural monopoly",
            "terafab_relationship": "Upstream single point of failure (SPOF) for all monocrystalline silicon.",
            "capital_path": "Privately held European mineral extraction.",
            "asi_survival": "Extreme vulnerability to geological / climatic disruption.",
            "created_at": now_str
        }
    ]

    for c in companies:
        await safe_add_node(engine, "Company", c)
    print(f"Upserted {len(companies)} companies.")

    # 2. PHYSICS CONSTRAINTS
    physics_constraints = [
        {
            "id": "phys_high_na_dof",
            "constraint_name": "Rayleigh Depth of Focus (DoF) Collapse in High-NA Lithography",
            "domain": "Lithography / Optics",
            "law": "DoF = k2 * lambda / (NA^2)",
            "current_limit": "Scaling NA to 0.55 reduces DoF quadratically, creating a hyper-narrow focal plane (<20nm).",
            "theoretical_limit": "Requires ultra-thin photoresists (<15nm) to prevent pattern collapse, which exacerbates stochastic shot-noise defectivity.",
            "gap_opportunity": "Anamorphic magnification (4x X, 8x Y) requiring intra-die stitching and metal-oxide EUV photoresists."
        },
        {
            "id": "phys_skin_depth_serdes",
            "constraint_name": "Copper Skin Effect & High-Frequency Dielectric Attenuation",
            "domain": "Electromagnetics / High-Speed Signals",
            "law": "Skin Depth delta = sqrt(rho / (pi * f * mu))",
            "current_limit": "At 224 Gbps and 448 Gbps PAM4, high-frequency signals crowd the conductor skin, restricting copper reach to < 1 meter.",
            "theoretical_limit": "Copper channel insertion loss exceeds -35dB in Megtron-8 substrates beyond 0.8 meters.",
            "gap_opportunity": "Co-Packaged Optics (CPO) replacing copper SerDes with area-array silicon photonics."
        },
        {
            "id": "phys_shoreline_io_mismatch",
            "constraint_name": "Shoreline I/O Geometric Scaling Mismatch",
            "domain": "Chip Architecture / Packaging",
            "law": "Area vs. Perimeter Scaling Limit: Logic Area scales as r^2 while shoreline perimeter scales linearly as 2*pi*r.",
            "current_limit": "Die edge pin density cannot provide sufficient escape bandwidth for 200B+ transistor multi-die processors.",
            "theoretical_limit": "Maximum electrical shoreline bandwidth density capped at ~1.5 Tbps/mm.",
            "gap_opportunity": "3D optical area-array I/O (Lightmatter Passage / Celestial AI) placing optical transceivers directly across the die area."
        },
        {
            "id": "phys_anamorphic_field_halving",
            "constraint_name": "High-NA EUV Anamorphic Reticle Field Halving",
            "domain": "Lithography / Mask Design",
            "law": "Fixed Reticle Dimensions (6x6 inch) with 4x/8x Anamorphic Magnification",
            "current_limit": "Halves the printed field size on wafer to 26mm x 16.5mm (429 mm^2), splitting monolithic AI accelerator dies in half.",
            "theoretical_limit": "Large frontier chips (>800 mm^2) cannot be printed in a single exposure.",
            "gap_opportunity": "Advanced reticle stitching across multiple exposures using CoWoS-L active interposers."
        },
        {
            "id": "phys_cte_mismatch_strain",
            "constraint_name": "Coefficient of Thermal Expansion (CTE) Thermomechanical Shear",
            "domain": "Advanced Packaging / Mechanics",
            "law": "Thermal Strain epsilon = Delta_alpha * Delta_T (Silicon 2.6 ppm/K vs. Organic Substrate 15-20 ppm/K)",
            "current_limit": "At 5.5x to 8x reticle scale packages, thermal cycling from 40C to 105C causes extreme mechanical shear stress.",
            "theoretical_limit": "Interfacial shear causes micro-cracking, underfill delamination, and die warping across large interposers.",
            "gap_opportunity": "Silicon-on-Integrated-Chips (SoIC-X) direct Cu-Cu hybrid bonding with matched expansion materials."
        },
        {
            "id": "phys_laser_thermal_mtbf",
            "constraint_name": "Continuous-Wave Laser Diode Thermal Degradation",
            "domain": "Optoelectronics / Reliability",
            "law": "Arrhenius Reaction Rate: MTBF decreases exponentially with junction temperature.",
            "current_limit": "Operating heterogeneous InP/GaAs lasers on active GPU substrates at 85C cuts operational lifespan by >60%.",
            "theoretical_limit": "Internal laser thermal failure makes monolithic optical compute unserviceable.",
            "gap_opportunity": "External Laser Sources (ELS) located on cooler, field-replaceable chassis faceplates piping light via polarization-maintaining fibers."
        }
    ]

    for p in physics_constraints:
        await safe_add_node(engine, "PhysicsConstraint", p)
    print(f"Upserted {len(physics_constraints)} physics constraints.")

    # 3. TECHNOLOGIES
    technologies = [
        {
            "id": "tech_bspdn_super_power_rail",
            "name": "Backside Power Delivery Network (BSPDN / Super Power Rail)",
            "domain": "Semiconductors / Logic",
            "trl": 7,
            "description": "Moving power routing to the backside of the wafer via through-silicon vias, eliminating IR drop and freeing frontside tracks.",
            "physical_bottleneck": "Buried power rails trap heat in the center of active logic, increasing localized junction temperatures by 5-10C.",
            "capital_bottleneck": "High wafer thinning and backside alignment tooling CapEx ($25k+ per wafer).",
            "when_mature": "2026",
            "who_owns_it": "TSMC (A16) / Intel (PowerVia) / Samsung",
            "opportunity_gap": "10-15% logic cell density scaling and 5-10% clock frequency gains.",
            "asi_acceleration": "High."
        },
        {
            "id": "tech_high_na_euv",
            "name": "0.55 High-NA EUV Lithography",
            "domain": "Lithography / Tools",
            "trl": 8,
            "description": "Anamorphic 0.55 NA EUV scanner printing sub-2nm critical dimensions in a single exposure.",
            "physical_bottleneck": "Field size halving (429 mm^2) requiring reticle stitching; stochastic defectivity in ultra-thin resists.",
            "capital_bottleneck": "$350M-$400M per tool; high installation facility requirements.",
            "when_mature": "2026",
            "who_owns_it": "ASML (Twinscan EXE:5000/5200) / Carl Zeiss",
            "opportunity_gap": "Enables sub-1.4nm Angstrom class logic nodes without complex multi-patterning.",
            "asi_acceleration": "Extreme."
        },
        {
            "id": "tech_cowos_l_stitching",
            "name": "CoWoS-L Multi-Reticle Advanced Packaging",
            "domain": "Packaging / Interconnect",
            "trl": 8,
            "description": "Local Silicon Interconnects (LSI) embedded in organic substrate scaling package area to 3.3x-8.0x reticle limit.",
            "physical_bottleneck": "CTE mismatch causing die warping and micro-crack failures under thermal cycling.",
            "capital_bottleneck": "Dedicated packaging cleanrooms and low-yield interposer scrap costs.",
            "when_mature": "2026",
            "who_owns_it": "TSMC",
            "opportunity_gap": "Allows Nvidia Rubin to stitch 4 compute tiles and 8-16 HBM4 stacks into a unified compute engine.",
            "asi_acceleration": "Critical."
        },
        {
            "id": "tech_soic_hybrid_bonding",
            "name": "System-on-Integrated-Chips (SoIC-X) Cu-Cu Direct Hybrid Bonding",
            "domain": "Packaging / 3D Integration",
            "trl": 7,
            "description": "Bumpless direct copper-to-copper 3D stacking with sub-1um interconnect pitch.",
            "physical_bottleneck": "Atomic-level surface roughness requirements and particle contamination.",
            "capital_bottleneck": "Ultra-clean chemical mechanical polishing (CMP) tools.",
            "when_mature": "2027",
            "who_owns_it": "TSMC / Intel (Foveros Direct)",
            "opportunity_gap": "Massive vertical 3D memory and logic stacking bypassing lateral interconnect limits.",
            "asi_acceleration": "High."
        },
        {
            "id": "tech_hbm4_logic_base",
            "name": "HBM4 with 2048-Bit Advanced Foundry Base Die",
            "domain": "Memory / HBM",
            "trl": 7,
            "description": "High-bandwidth memory overhauling bus width to 2048 bits with base dies manufactured on TSMC N4/N3 nodes.",
            "physical_bottleneck": "Thermal stacking: memory dies heat up directly over active logic base die.",
            "capital_bottleneck": "Foundry-memory joint manufacturing coordination (TSMC + SK Hynix/Micron).",
            "when_mature": "2026",
            "who_owns_it": "SK Hynix / Samsung / Micron / TSMC",
            "opportunity_gap": "Delivers >2.0 TB/s to 3.0 TB/s per stack at 48GB-64GB capacity.",
            "asi_acceleration": "Critical."
        },
        {
            "id": "tech_cpo_area_array",
            "name": "Area-Array Co-Packaged Optics (CPO) with External Laser Sources",
            "domain": "Photonics / Interconnect",
            "trl": 6,
            "description": "Silicon photonics engines integrated directly adjacent to compute dies with modular external laser sources.",
            "physical_bottleneck": "Laser source thermal degradation; fiber micro-alignment and coupling losses.",
            "capital_bottleneck": "Co-packaging foundry integration and optical test equipment.",
            "when_mature": "2027",
            "who_owns_it": "Lightmatter / Broadcom / Celestial AI",
            "opportunity_gap": "Reduces data movement energy to < 3-5 pJ/bit and provides >64 Tbps aggregate package I/O.",
            "asi_acceleration": "Extreme."
        },
        {
            "id": "tech_2d_tmd_transistors",
            "name": "2D Transition Metal Dichalcogenide (TMD) FETs",
            "domain": "Post-Silicon Materials",
            "trl": 3,
            "description": "Atomically thin channels using MoS2 and WSe2 preventing short-channel effects at sub-1nm gate lengths.",
            "physical_bottleneck": "Contact resistance at metal-2D semiconductor interface; wafer-scale monolayer synthesis.",
            "capital_bottleneck": "High-vacuum MOCVD 2D crystal growth reactors.",
            "when_mature": "2032",
            "who_owns_it": "IMEC / TSMC R&D / Academic Labs",
            "opportunity_gap": "Extends transistor scaling past physical limits of silicon finFETs and nanosheets.",
            "asi_acceleration": "High."
        },
        {
            "id": "tech_neuromorphic_memristor",
            "name": "Analog Memristive In-Memory Compute Arrays",
            "domain": "Neuromorphic Architecture",
            "trl": 5,
            "description": "Non-volatile ReRAM / PCM crossbar arrays executing analog matrix-vector multiplications directly inside memory cells.",
            "physical_bottleneck": "Device-to-device conductance variability and analog-to-digital converter (ADC) power overhead.",
            "capital_bottleneck": "Foundry integration of exotic phase-change materials.",
            "when_mature": "2030",
            "who_owns_it": "IBM (NorthPole lineage) / Intel / Mythic",
            "opportunity_gap": "50x-70x higher energy efficiency than GPUs for deterministic deep learning inference.",
            "asi_acceleration": "High."
        },
        {
            "id": "tech_synthetic_diamond_heatspreaders",
            "name": "Synthetic Diamond Thermal Substrates",
            "domain": "Thermal Materials",
            "trl": 4,
            "description": "CVD polycrystalline diamond heat-spreading layers with thermal conductivities approaching 2000 W/(m·K).",
            "physical_bottleneck": "Diamond-silicon acoustic mismatch and high interfacial thermal resistance.",
            "capital_bottleneck": "CVD diamond synthesis throughput and mechanical polishing costs.",
            "when_mature": "2029",
            "who_owns_it": "Element Six / Coherent / Diamond Foundry",
            "opportunity_gap": "Enables 2000W+ package TDP dissipation without localized thermal runaway.",
            "asi_acceleration": "High."
        }
    ]

    for t in technologies:
        await safe_add_node(engine, "Technology", t)
    print(f"Upserted {len(technologies)} technologies.")

    # 4. RESOURCE NODES
    resource_nodes = [
        {
            "id": "res_high_purity_quartz",
            "name": "High-Purity Quartz (HPQ / IOTA Standard)",
            "type": "Critical Mineral / Crucible Substrate",
            "why_scarce": "Required for Czochralski crucibles to melt monocrystalline silicon; Spruce Pine, NC holds global monopoly.",
            "current_controller": "Sibelco / The Quartz Corp (Spruce Pine, North Carolina)",
            "access_path": "Primary mine allocations, synthetic quartz synthesis R&D.",
            "value_2040": "Strategic single point of failure for all global semiconductor manufacturing."
        },
        {
            "id": "res_euv_zeiss_mirrors",
            "name": "Carl Zeiss Ultra-Flat High-NA EUV Projection Optics",
            "type": "Optical Component",
            "why_scarce": "Atomic-scale surface roughness (<0.1nm RMS) utilizing molybdenum-silicon multilayer reflective coatings.",
            "current_controller": "Carl Zeiss SMT (Oberkochen, Germany) / ASML exclusive partnership",
            "access_path": "ASML tool delivery allocation lists.",
            "value_2040": "$50M+ per optical lens column assembly."
        },
        {
            "id": "res_cnt_euv_pellicles",
            "name": "Carbon Nanotube High-Transmission EUV Pellicles",
            "type": "Consumable Semiconductor Hardware",
            "why_scarce": "Must withstand >500W-1000W EUV beam exposure in hard vacuum without thermal rupture or distortion.",
            "current_controller": "ASML / Mitsui Chemicals / IMEC consortium",
            "access_path": "High-NA foundry maintenance contracts.",
            "value_2040": "$100,000 per pellicle unit."
        }
    ]

    for r in resource_nodes:
        await safe_add_node(engine, "ResourceNode", r)
    print(f"Upserted {len(resource_nodes)} resource nodes.")

    # 5. PREDICTIONS
    predictions = [
        {
            "id": "pred_2028_rack_power_250kw",
            "claim": "Frontier AI rack power consumption structurally surpasses 250 kW per rack, obsolescing single-phase direct-to-chip cooling.",
            "domain": "Compute / Infrastructure",
            "confidence": 95.0,
            "timeframe": "2028-2029",
            "evidence_for": "Rubin Ultra TDP reaching 1500W-2000W per package; multi-die packaging leakage current scaling.",
            "evidence_against": "Rapid breakthroughs in low-voltage optical compute lowering total I/O power dissipation.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        },
        {
            "id": "pred_2027_wafer_pricing_surge",
            "claim": "Leading-edge A16 logic wafer pricing surpasses $35,000 per wafer due to BSPDN complexity and High-NA depreciation.",
            "domain": "Economics / Foundry",
            "confidence": 90.0,
            "timeframe": "2026-2028",
            "evidence_for": "TSMC pricing trajectory (3nm at $20k, 2nm at $25k-30k), High-NA scanner cost amortized at $350M/unit.",
            "evidence_against": "Yield learning curves improving faster than projected or competitive pricing pressure from Intel 18A.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        },
        {
            "id": "pred_2029_100k_gpu_cluster_tco",
            "claim": "Total Cost of Ownership for a 100,000 frontier GPU cluster hits $6B-$8B, forcing hyperscalers to commit >$500B/yr in aggregate CapEx.",
            "domain": "Macro Finance / AI",
            "confidence": 85.0,
            "timeframe": "2028-2030",
            "evidence_for": "Hardware inflation, HBM4 cost stacking, optical interconnect fabrics, and dedicated multi-gigawatt power substations.",
            "evidence_against": "Macroeconomic recession or algorithmic efficiency gains reducing required cluster sizes.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        },
        {
            "id": "pred_2030_byte_to_flop_collapse",
            "claim": "The Byte-to-FLOP ratio collapses below 0.05, forcing frontier AI models to transition to disaggregated optical memory pooling.",
            "domain": "Compute Architecture",
            "confidence": 90.0,
            "timeframe": "2028-2032",
            "evidence_for": "Compute TFLOPS scaling at 3x-4x per generation while HBM bandwidth scales at only 1.5x.",
            "evidence_against": "Development of 3D stacked DRAM directly on top of active logic dies.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        },
        {
            "id": "pred_2032_post_silicon_emergence",
            "claim": "First commercial sub-1nm AI accelerators deploy 2D Transition Metal Dichalcogenide (MoS2) channels in specialized compute tiles.",
            "domain": "Nanotechnology",
            "confidence": 75.0,
            "timeframe": "2032-2035",
            "evidence_for": "Silicon gate length physical tunneling limits reached; IMEC/TSMC 2D material roadmaps.",
            "evidence_against": "Monolayer crystal defectivity and high contact resistance delaying high-volume manufacturing.",
            "resolved": False,
            "resolution": "",
            "created_at": now_str
        }
    ]

    for p in predictions:
        await safe_add_node(engine, "Prediction", p)
    print(f"Upserted {len(predictions)} predictions.")

    # 6. MONOPOLY VECTORS
    monopoly_vectors = [
        {
            "id": "vec_cowos_reticle_stitching",
            "name": "Advanced Multi-Reticle Packaging Monopsony",
            "domain": "Semiconductors",
            "description": "Owning the high-yield CoWoS-L and SoIC-X packaging infrastructure capable of stitching 4x to 8x reticle silicon systems.",
            "why_scarce": "Extreme thermomechanical CTE shear stress, warpage, and sub-micron alignment tolerances.",
            "market_size_2035": "$120B annual packaging market.",
            "who_to_beat": "TSMC, Intel IFS, Samsung.",
            "entry_strategy": "Asymmetric silicon interposer architectures or specialized dielectric underfills.",
            "chokepoint": "Cu-Cu hybrid bonding yield and CTE-matched organic substrate fabrication.",
            "build_sequence": "Packaging IP -> Interposer design -> Foundry partnership."
        },
        {
            "id": "vec_cpo_optical_interconnect",
            "name": "Co-Packaged Optical Transceiver & DWDM Interconnect Fabric",
            "domain": "Networking",
            "description": "Owning the area-array optical I/O fabric that replaces copper SerDes in frontier training clusters.",
            "why_scarce": "Copper signal loss at 224G/448G PAM4; optical alignment and laser thermal degradation.",
            "market_size_2035": "$80B.",
            "who_to_beat": "Broadcom, Lightmatter, Marvell/Celestial AI.",
            "entry_strategy": "Standardized ELS laser modules + high-density photonic interposers.",
            "chokepoint": "External laser source interface standards and low-loss fiber array coupling.",
            "build_sequence": "Waveguide design -> Photonic IC tapeout -> Co-packaged deployment."
        }
    ]

    for v in monopoly_vectors:
        await safe_add_node(engine, "MonopolyVector", v)
    print(f"Upserted {len(monopoly_vectors)} monopoly vectors.")

    # 7. CHALLENGES
    challenges = [
        {
            "id": "chal_2000w_package_thermal_flux",
            "target": "2000W Package Heat Flux & Convective Limits",
            "challenge_type": "Thermodynamics / Cooling",
            "steel_man": "Heat flux density in 3D multi-die packages exceeds single-phase liquid water cooling limits, risking thermal runaway.",
            "destruction_argument": "If thermal density cannot be extracted, clock speeds throttle, negating multi-billion dollar transistor scaling.",
            "severity": 10,
            "survival_condition": "Deployment of synthetic diamond heatspreaders, liquid metal TIMs, and two-phase dielectric cooling."
        },
        {
            "id": "chal_high_na_field_stitching",
            "target": "High-NA EUV Anamorphic Reticle Stitching Yield",
            "challenge_type": "Manufacturing / Lithography",
            "steel_man": "Halved field size forces intra-die stitching across critical routing lines, where nanometer overlay errors create catastrophic circuit breaks.",
            "destruction_argument": "High overlay error kills chiplet yields, making monolithic multi-reticle accelerators economically unviable.",
            "severity": 9,
            "survival_condition": "Modular chiplet partitioning along non-critical interconnect boundaries via CoWoS-L."
        },
        {
            "id": "chal_spruce_pine_quartz_spof",
            "target": "Spruce Pine High-Purity Quartz Single Point of Failure",
            "challenge_type": "Supply Chain / Geopolitics",
            "steel_man": "Over 80% of the world's high-purity quartz crucibles depend on a single pegmatite deposit in Spruce Pine, NC vulnerable to natural disasters.",
            "destruction_argument": "Disruption at Spruce Pine halts global monocrystalline Czochralski ingot pulling, freezing all semiconductor fabrication globally.",
            "severity": 9,
            "survival_condition": "Commercialization of synthetic chemical vapor synthesis for ultra-pure quartz crucibles."
        }
    ]

    for ch in challenges:
        await safe_add_node(engine, "Challenge", ch)
    print(f"Upserted {len(challenges)} challenges.")

    # 8. KNOWLEDGE EPISODE
    episode = {
        "id": "ep_rep_16_silicon_horizon",
        "source": "Report 6: The Physical and Compute Infrastructure of Artificial Superintelligence (Silicon & Compute Expansion 2026-2035)",
        "content_summary": "Technical deep dive into Nvidia Blackwell-Rubin cadence, TSMC A16 BSPDN, ASML 0.55 High-NA EUV, CoWoS-L multi-reticle packaging, HBM4 2048-bit bus, Co-Packaged Optics, and wafer cost inflation to $35k-45k.",
        "domain": "Semiconductors / Compute / Infrastructure",
        "key_entities": '["TSMC", "Nvidia", "ASML", "Lightmatter", "SK Hynix", "Broadcom", "Sibelco"]',
        "key_insights": '["250kW+ rack densities force two-phase cooling", "High-NA EUV field size halving forces reticle stitching", "Copper SerDes reach drops to <1m at 224G, making CPO mandatory", "Byte-to-FLOP ratio collapses below 0.05"]',
        "contradicts": '["The assumption that copper interconnects and single-phase direct liquid cooling can sustain computing past 2028"]',
        "supports": '["The necessity of transitioning high-density compute to optical architectures and eventual orbital deployment"]',
        "ingested_at": now_str
    }
    await safe_add_node(engine, "KnowledgeEpisode", episode)
    print("Upserted KnowledgeEpisode for Canonical Report 6 (Compute Horizon).")

    # 9. RELATIONSHIPS
    print("Creating cross-entity graph edges...")
    # CONSTRAINS: PhysicsConstraint -> Technology
    await safe_add_rel(engine, "PhysicsConstraint", "phys_high_na_dof", "CONSTRAINS", "Technology", "0.55 High-NA EUV Lithography")
    await safe_add_rel(engine, "PhysicsConstraint", "phys_skin_depth_serdes", "CONSTRAINS", "Technology", "Area-Array Co-Packaged Optics (CPO) with External Laser Sources")
    await safe_add_rel(engine, "PhysicsConstraint", "phys_shoreline_io_mismatch", "CONSTRAINS", "Technology", "Area-Array Co-Packaged Optics (CPO) with External Laser Sources")
    await safe_add_rel(engine, "PhysicsConstraint", "phys_anamorphic_field_halving", "CONSTRAINS", "Technology", "CoWoS-L Multi-Reticle Advanced Packaging")
    await safe_add_rel(engine, "PhysicsConstraint", "phys_cte_mismatch_strain", "CONSTRAINS", "Technology", "System-on-Integrated-Chips (SoIC-X) Cu-Cu Direct Hybrid Bonding")
    await safe_add_rel(engine, "PhysicsConstraint", "phys_laser_thermal_mtbf", "CONSTRAINS", "Technology", "Area-Array Co-Packaged Optics (CPO) with External Laser Sources")

    # ENABLES: Technology -> MonopolyVector
    await safe_add_rel(engine, "Technology", "CoWoS-L Multi-Reticle Advanced Packaging", "ENABLES", "MonopolyVector", "vec_cowos_reticle_stitching")
    await safe_add_rel(engine, "Technology", "System-on-Integrated-Chips (SoIC-X) Cu-Cu Direct Hybrid Bonding", "ENABLES", "MonopolyVector", "vec_cowos_reticle_stitching")
    await safe_add_rel(engine, "Technology", "Area-Array Co-Packaged Optics (CPO) with External Laser Sources", "ENABLES", "MonopolyVector", "vec_cpo_optical_interconnect")

    # DEPENDS_ON: Technology -> Technology
    await safe_add_rel(engine, "Technology", "CoWoS-L Multi-Reticle Advanced Packaging", "DEPENDS_ON", "Technology", "0.55 High-NA EUV Lithography")
    await safe_add_rel(engine, "Technology", "HBM4 with 2048-Bit Advanced Foundry Base Die", "DEPENDS_ON", "Technology", "System-on-Integrated-Chips (SoIC-X) Cu-Cu Direct Hybrid Bonding")

    # CHALLENGES: Challenge -> Idea
    await safe_add_rel(engine, "Challenge", "chal_2000w_package_thermal_flux", "CHALLENGES", "Idea", "idea_104abd7e")
    await safe_add_rel(engine, "Challenge", "chal_high_na_field_stitching", "CHALLENGES", "Idea", "idea_104abd7e")
    await safe_add_rel(engine, "Challenge", "chal_spruce_pine_quartz_spof", "CHALLENGES", "Idea", "idea_104abd7e")

    print("\n--- INGESTION COMPLETE ---")

asyncio.run(main())
