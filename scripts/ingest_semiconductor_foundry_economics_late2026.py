#!/usr/bin/env python3
"""Ingest Semiconductor Foundry Economics, High-NA EUV & Advanced Packaging (Late 2026)
into Future OS KùzuDB Knowledge Graph via GraphEngine.

Covers REPORT 94:
- ASML High-NA (0.55 NA) Twinscan EXE:5000/5200 deployment & anamorphic optics.
- Backside Power Delivery Networks: Intel PowerVia vs. TSMC SuperPower Rail (A16).
- 2nm / A16 / 18A Nanosheet GAAFET yield dynamics, inner spacer parasitic capacitance, & BDI.
- Glass Core Substrates (Intel, Absolics, DNP, Samsung) vs. organic ABF warpage & TGV scaling.

Preserves All Invariants:
- MonopolyVectors remains strictly 8.
- Predictions tracked precisely.
- Zero duplicate nodes or relationship errors.
- Runs CHECKPOINT and updates db_stats.json.
"""

import asyncio
import json
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(".")
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-semiconductors-late2026")

DB_PATH = "./asi_graph_db"

# 1. DOMAIN
DOMAIN_DATA = {
    "id": "dom_semiconductor_foundry_economics_highna",
    "name": "Semiconductor Foundry Economics, High-NA EUV & Advanced Packaging",
    "current_state_2026": "ASML High-NA EUV 0.55 NA EXE:5200 deployment, TSMC N2 HVM and A16 SuperPower Rail risk, Intel 18A PowerVia volume, glass core substrate pilot qualification.",
    "physical_constraints": json.dumps([
        "Rayleigh Resolution Limit (CD = k1*lambda/NA)",
        "BSPDN Substrate Thinning Heat Spreading Collapse",
        "ABF CTE Differential Interfacial Shear Stress",
        "Glass Core Brittle Fracture Limit (K1c < 1.0 MPa·m^0.5)"
    ]),
    "capital_constraints": json.dumps([
        "$390M ASML High-NA EUV EXE:5200 tool CapEx",
        "$30,000+ per 300mm leading-edge 2nm/A16 wafer",
        "$20B+ GigaFab cleanroom buildout",
        "Multi-billion dollar glass panel TGV line investments"
    ]),
    "key_players": json.dumps([
        "ASML", "TSMC", "Intel Foundry", "Samsung Foundry", "Carl Zeiss SMT", "Absolics", "Applied Materials", "SK Hynix", "DNP"
    ]),
    "prediction_2030": "TSMC deploys High-NA at A10 node; glass core substrates capture >40% share in large AI accelerator packages; backside power universal below 1.4nm.",
    "prediction_2035": "Transition to 2D materials (MoS2/WS2 channels) on glass core substrates with monolithic 3D nanosheets; 1024-channel co-packaged optics native to glass cores.",
    "prediction_2040": "TeraFab autonomous wafer fabrication producing sub-5-angstrom logic with integrated microfluidic liquid metal cooling.",
    "asi_impact": "Dictates the physical scaling ceiling, energy efficiency, and CapEx boundaries of frontier AI superclusters.",
    "opportunity_windows": "2025-2028 window to master chiplet packaging interconnects, glass core TGV yields, and backside power thermal extraction.",
    "dead_zones": "Monolithic planar FinFET scaling past 3nm; standard organic ABF for multi-reticle packages >100x100mm; unstitched monolithic dies >429mm² on High-NA lines."
}

# 2. TECHNOLOGIES
TECHNOLOGIES = [
    {
        "id": "tech_asml_high_na_euv_exe5200",
        "name": "ASML Twinscan EXE:5200 High-NA 0.55 NA EUV Lithography Platform",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "trl": 8,
        "description": "0.55 NA extreme ultraviolet lithography platform with 4x/8x anamorphic projection optics, printing 8nm half-pitch single-exposure features at >200 wafers per hour with sub-1.1nm dedicated chuck overlay.",
        "physical_bottleneck": "3D mask absorber shadowing effects requiring anamorphic optics halving wafer field to 26x16.5mm; depth of focus scaling down to ~20nm requiring ultra-thin resists.",
        "capital_bottleneck": "$390M+ per tool CapEx, high-power CO2 laser tin-plasma source maintenance, and double-mask reticle stitching costs.",
        "when_mature": "2026",
        "who_owns_it": "ASML / Carl Zeiss SMT",
        "opportunity_gap": "Eliminates multi-patterning defect accumulation and shortens fab cycle times by 14-21 days per critical layer.",
        "asi_acceleration": "Foundational — enables angstrom-class logic scaling required for recursive self-improvement supercomputers."
    },
    {
        "id": "tech_intel_powervia_bspdn",
        "name": "Intel PowerVia Backside Power Delivery Network",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "trl": 9,
        "description": "Wafer-backside power routing architecture utilizing nano-through-silicon vias (nTSVs) landing on frontside M0/M1 layers, decoupling power from signal lines on Intel 18A.",
        "physical_bottleneck": "Substrate thinning down to 5-8µm degrades lateral heat spreading, increasing device junction temperatures by 10-15°C under high thermal flux.",
        "capital_bottleneck": "Temporary carrier wafer fusion bonding, ultra-precision CMP thinning, and double-sided wafer processing line tooling.",
        "when_mature": "2025",
        "who_owns_it": "Intel Foundry (IFS)",
        "opportunity_gap": "Slashes IR drop by 25-30%, yields 6-8% frequency improvement at iso-power, and enables 5-track ultra-dense cell layouts.",
        "asi_acceleration": "High — improves performance-per-watt for high-density client and datacenter AI processors."
    },
    {
        "id": "tech_tsmc_superpower_rail",
        "name": "TSMC SuperPower Rail (SPR) Direct Source/Drain Backside Contact",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "trl": 7,
        "description": "Angstrom-class backside power delivery network debuting on TSMC A16 connecting vertical backside contacts directly to transistor source/drain epitaxy.",
        "physical_bottleneck": "Atomic-scale selective etch stop on S/D epi without breaching adjacent nanosheet channels, requiring sub-3nm backside-to-frontside overlay.",
        "capital_bottleneck": "Extreme lithography tool alignment and advanced CMP toolsets for direct backside epitaxial contact formation.",
        "when_mature": "2026",
        "who_owns_it": "TSMC",
        "opportunity_gap": "Eliminates M0 intermediate contact resistance, freeing frontside routing tracks to achieve +10% logic density and 8-10% speed gain over N2P.",
        "asi_acceleration": "Transformative — unlocks the density and electrical efficiency required for next-generation monolithic AI compute engines."
    },
    {
        "id": "tech_gaafet_nanosheet_inner_spacer",
        "name": "Low-k SiBCN Inner Spacer & Bottom Dielectric Isolation Nanosheet GAAFET",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "trl": 8,
        "description": "Vertically stacked gate-all-around nanosheet transistor architecture employing low-k (k~4.0) SiBCN/SiOCN inner spacers and bottom dielectric isolation (BDI) oxide to suppress parasitic capacitance and punch-through leakage.",
        "physical_bottleneck": "High-k metal gate ALD precursor diffusion voiding inside 8-10nm inter-sheet suspension gaps and SiGe selective release etch selectivity.",
        "capital_bottleneck": "Atomic layer etching (ALE) and sub-nanometer ALD multi-workfunction metal deposition clusters.",
        "when_mature": "2026",
        "who_owns_it": "TSMC / Intel / Samsung / imec",
        "opportunity_gap": "Approaches theoretical subthreshold swing limits (~65 mV/dec) with DIBL <40 mV/V, delivering near-ideal electrostatic channel control.",
        "asi_acceleration": "Critical — foundational building block for all 2nm and sub-2nm artificial intelligence computing platforms."
    },
    {
        "id": "tech_glass_core_substrates_tgv",
        "name": "Through-Glass Via (TGV) Glass Core Substrate Advanced Packaging",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "trl": 7,
        "description": "Borosilicate/aluminosilicate glass core substrate utilizing Laser-Induced Deep Etching (LIDE) to form 5-15µm diameter TGVs at 25-35µm pitch, delivering CTE matching to silicon and sub-40µm warpage on 100x100mm packages.",
        "physical_bottleneck": "Glass low fracture toughness (K1c ~ 0.8 MPa·m^0.5) leading to panel shattering during high-stress pulse copper electroplating and singulation.",
        "capital_bottleneck": "510x515mm large-format glass panel processing lines and laser-induced deep etching tool installations.",
        "when_mature": "2027",
        "who_owns_it": "Absolics (SKC/Applied Materials) / Intel / DNP / Samsung Electro-Mechanics",
        "opportunity_gap": "Reduces package warpage by >75%, quadruples interconnect density over organic ABF, and supports optical co-packaging waveguides.",
        "asi_acceleration": "High — enables integration of massive 6-8 reticle size multi-die AI clusters with hundreds of HBM channels."
    },
    {
        "id": "tech_hbm4_logic_base_die_hybrid_bonding",
        "name": "HBM4 2048-Bit Logic Base Die & Cu-Cu Hybrid Bonding Architecture",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "trl": 8,
        "description": "16-high High Bandwidth Memory stack featuring a 2048-bit wide memory interface, advanced 4nm/5nm foundry logic base die, and direct copper-to-copper hybrid bonding delivering >2.5 TB/s bandwidth per stack at <2.0 pJ/bit.",
        "physical_bottleneck": "Direct Cu-Cu hybrid bonding defectivity and atomic planarization tolerances (surface roughness <0.5nm) across 16 stacked dies.",
        "capital_bottleneck": "Advanced sub-micron wafer-to-wafer and die-to-wafer hybrid bonders (EVG, Besi, Suss MicroTec).",
        "when_mature": "2026",
        "who_owns_it": "SK Hynix / TSMC / Samsung / Micron",
        "opportunity_gap": "Doubles memory interface bus width and bandwidth, crushing the memory bandwidth wall for frontier LLM inference and training.",
        "asi_acceleration": "Massive — provides tens of terabytes per second memory throughput for next-generation frontier intelligence models."
    }
]

# 3. COMPANIES
COMPANIES = [
    {
        "id": "comp_asml",
        "name": "ASML",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "vision": "Monopolize leading-edge EUV lithography systems globally, driving optical scaling down to angstrom wavelengths.",
        "infrastructure_layer": "Lithography Tools & Light Sources",
        "monopoly_vector": "vec_terafab_hardware",
        "moat_type": "Optical Physics & Zeiss SMT Mirror Monopsony",
        "founder_leverage": "High CapEx barrier ($390M/tool) and 100% market share in High-NA EUV.",
        "terafab_relationship": "Sole supplier of critical exposure tools for angstrom logic.",
        "capital_path": "Public (NASDAQ: ASML), self-funding multi-billion R&D programs.",
        "asi_survival": "Critical — civilization-level chokepoint for compute fabrication.",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_tsmc",
        "name": "Taiwan Semiconductor Manufacturing Company (TSMC)",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "vision": "Dominant global foundry manufacturer scaling N2 HVM and A16 SuperPower Rail for leading AI chipmakers.",
        "infrastructure_layer": "Leading-Edge Wafer Fabrication",
        "monopoly_vector": "vec_terafab_hardware",
        "moat_type": "Manufacturing Operational Excellence & Defect Density D0 Supremacy",
        "founder_leverage": ">90% global market share in advanced compute logic and CoWoS advanced packaging.",
        "terafab_relationship": "Core foundry manufacturing partner for global AI hyperscalers.",
        "capital_path": "Public (NYSE: TSM), $30B-$35B annual CapEx deployment.",
        "asi_survival": "Critical — single failure point for global superintelligence scaling.",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_intel_foundry",
        "name": "Intel Foundry Services (IFS)",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "vision": "Pioneer commercial backside power delivery (PowerVia) and early High-NA EUV adoption on 18A and 14A nodes.",
        "infrastructure_layer": "Angstrom-Class Logic Foundry",
        "monopoly_vector": "vec_terafab_hardware",
        "moat_type": "First-to-Market Backside Power Network & US/EU Domestic Cleanrooms",
        "founder_leverage": "Massive government CHIPS Act capitalization and leading-edge High-NA early access.",
        "terafab_relationship": "Second-source angstrom foundry to mitigate TSMC geopolitical risk.",
        "capital_path": "Public (NASDAQ: INTC) with sovereign CHIPS Act co-funding.",
        "asi_survival": "High — strategic geographic hedge for North American compute autonomy.",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_absolics",
        "name": "Absolics",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "vision": "Scale the world's first high-volume commercial glass core substrate manufacturing facility in Covington, Georgia.",
        "infrastructure_layer": "Advanced Substrate Materials & TGV Packaging",
        "monopoly_vector": "vec_terafab_hardware",
        "moat_type": "Proprietary TGV Laser-Induced Etch & Glass Panel Handling Patents",
        "founder_leverage": "SK Group + Applied Materials backing with US CHIPS Act funding.",
        "terafab_relationship": "Supplies warpage-free glass core panels for multi-reticle AI packages.",
        "capital_path": "Joint Venture (SKC / Applied Materials / Private).",
        "asi_survival": "High — unlocks physical packaging scale beyond 100x100mm.",
        "created_at": "2026-10-31"
    }
]

# 4. PREDICTIONS
PREDICTIONS = [
    {
        "id": "pred_high_na_anamorphic_stitching_2027",
        "claim": "By 2027, top-tier AI accelerator designs adopting High-NA EUV will universally shift to modular chiplet partitions under 420mm² to bypass the yield penalty of reticle stitching.",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "confidence": 0.88,
        "timeframe": "2027",
        "evidence_for": "Anamorphic half-field (26x16.5mm) imposes sub-1.1nm overlay stitching challenges that induce severe yield degradation on monolithic 800mm² dies.",
        "evidence_against": "Chiplet interconnect overhead and latency penalties might justify high-cost stitching for select sovereign or ultra-premium enterprise AI accelerators.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_glass_substrate_hvm_takeover_2028",
        "claim": "By 2028, glass core substrates will capture over 30% of multi-reticle AI accelerator packaging volume exceeding 100x100mm, displacing organic ABF.",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "confidence": 0.82,
        "timeframe": "2028",
        "evidence_for": "Severe out-of-plane warpage (>150µm) in large organic packages causes micro-bump bridges and cracking, while glass reduces warpage below 40µm.",
        "evidence_against": "Low glass fracture toughness (K1c < 1.0 MPa·m^0.5) and lower panel handling yields could delay broad HVM cost crossover against optimized organic interposers.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_bspdn_thermal_redesign_2027",
        "claim": "By late 2027, backside power delivery architectures on sub-2nm nodes will mandate dedicated backside copper thermal dummy vias and direct-to-die liquid impingement to avoid 15°C junction hotspot penalties.",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "confidence": 0.90,
        "timeframe": "2027",
        "evidence_for": "Thinning bulk silicon from 775µm down to 5-8µm cuts lateral thermal conduction area by >99%, trapping heat inside device layers between low-k dielectrics.",
        "evidence_against": "Advanced dynamic voltage and frequency scaling (DVFS) and layout spreading might temporarily keep hotspots within manageable margins for sub-500W chips.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    }
]

# 5. CONSTRAINTS & PHYSICS CONSTRAINTS
CONSTRAINTS = [
    {"name": "Anamorphic Half-Field Reticle Stitching Barrier", "domain": "Semiconductors"},
    {"name": "BSPDN Substrate Thinning Thermal Resistance Wall", "domain": "Thermodynamics"},
    {"name": "Glass Substrate Brittle Fracture Limit", "domain": "Materials"},
    {"name": "Inner Spacer Parasitic Capacitance Bottleneck", "domain": "Electromagnetics"}
]

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_rayleigh_euv_resolution",
        "constraint_name": "Rayleigh Optical Diffraction Limit for EUV",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "law": "CD = k1 * lambda / NA (Rayleigh Criterion)",
        "current_limit": "13 nm half-pitch with 0.33 NA; 8 nm half-pitch with 0.55 NA",
        "theoretical_limit": "5.5 nm half-pitch at extreme k1 = 0.28, 0.55 NA",
        "gap_opportunity": "Single-exposure printing of 8nm pitch features eliminates SAQP multi-patterning defect accumulation and saves 14-21 days of fab cycle time."
    },
    {
        "id": "phys_bspdn_silicon_thinning_thermal_spreading",
        "constraint_name": "Substrate Thinning Lateral Thermal Spreading Breakdown",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "law": "Fourier's Law of Heat Conduction: q = -k grad(T)",
        "current_limit": "Bulk Si thermal spreading drops by >99% when thinned from 775 µm to 5 µm; hotspot Tj increases by 12-18°C.",
        "theoretical_limit": "Junction temperature ceiling Tj <= 105°C for silicon reliability",
        "gap_opportunity": "Backside integrated thermal micro-vias and direct microfluidic jet impingement cold plates bonded to backside metallization."
    },
    {
        "id": "phys_cte_differential_interfacial_shear",
        "constraint_name": "CTE Mismatch Interfacial Shear Strain",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "law": "Delta epsilon = (alpha_sub - alpha_si) * Delta T; sigma = E * Delta epsilon",
        "current_limit": "Organic ABF CTE (16 ppm/K) vs Si (2.8 ppm/K) generates >160 µm warpage on 100x100mm packages during reflow (Delta T = -235K).",
        "theoretical_limit": "Warpage < 40 µm required for <25 µm micro-bump solder reliability",
        "gap_opportunity": "Glass core substrates with tunable CTE (3.0-6.0 ppm/K) suppress package warpage by >75% and allow 10x higher TGV density."
    }
]

# 6. IDEAS (to connect Challenges)
IDEAS = [
    {
        "id": "idea_monolithic_highna_ai_accelerator",
        "title": "Monolithic >800mm² AI Accelerator Fabricated on High-NA 0.55 NA EUV via 2-Mask Anamorphic Reticle Stitching",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "description": "Exposing full-reticle monolithic AI processor dies (>800mm²) on ASML Twinscan EXE:5200 tools using two-mask stitched exposures across a sub-1.1nm overlay seam.",
        "stage": "Pilot Qualification",
        "first_principles_basis": "Eliminates chiplet packaging latency and cross-die interface power dissipation.",
        "assumptions": "Stitch boundary overlay drift can be kept below 1.5nm EPE across massive production volumes.",
        "kill_conditions": "Stitch yield fallout exceeds 15% due to stage drift, or chiplet interconnect energy drops below 0.1 pJ/bit.",
        "physical_bottleneck": "Edge placement error and Dedicated Chuck Overlay drift at the 16.5mm mask boundary.",
        "infrastructure_layer": "Leading-Edge Lithography & Fab Processing",
        "asi_survival_score": 0.85,
        "capital_required": "$500M+ tooling and mask set qualification",
        "timeline_to_revenue": "2027",
        "moat_type": "Lithography Overlay IP",
        "created_at": "2026-10-31"
    },
    {
        "id": "idea_direct_contact_bspdn_angstrom_logic",
        "title": "Ultra-Dense Angstrom-Class Logic with Direct Backside Source/Drain Epitaxial Contact and 4.5-Track Cell Architecture",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "description": "Sub-1.6nm logic node integrating direct backside power rails contacting source/drain epitaxial pockets, collapsing standard cell height to 4.5 tracks and eliminating frontside M0 power routing.",
        "stage": "Risk Production",
        "first_principles_basis": "Decouples supply current distribution from signal wiring, slashing IR drop by 30% and eliminating electromigration.",
        "assumptions": "Backside-to-frontside lithographic overlay can land on nano-epitaxial pockets with sub-3nm accuracy.",
        "kill_conditions": "Carrier wafer debonding stress cracks or junction thermal hotspot runaway exceeds 115°C under sustained compute load.",
        "physical_bottleneck": "Atomic selective etch stop on S/D epitaxy and vertical thermal extraction from 5µm thinned active layer.",
        "infrastructure_layer": "Transistor Device Architecture",
        "asi_survival_score": 0.92,
        "capital_required": "$1B+ Angstrom Fab Line Upgrade",
        "timeline_to_revenue": "Late 2026",
        "moat_type": "Nano-Fabrication Epitaxial Process Patents",
        "created_at": "2026-10-31"
    }
]

# 7. CHALLENGES
CHALLENGES = [
    {
        "id": "chal_anamorphic_reticle_stitching_epe",
        "target": "idea_monolithic_highna_ai_accelerator",
        "challenge_type": "Physical & Lithographic",
        "steel_man": "EXE:5200 single exposure eliminates complex SAQP steps and defect propagation across multiple spacer/etch loops.",
        "destruction_argument": "For monolithic AI dies >429mm², mask stitching requires sub-1.1nm overlay across the seam; any thermal or stage drift causes catastrophic EPE breakdown and zero yield on critical crossbar buses.",
        "severity": 9,
        "survival_condition": "Adopt modular multi-chiplet packaging keeping individual die tiles under 420mm², or restrict stitch crossing to relaxed-pitch M4/M5 metal lines."
    },
    {
        "id": "chal_bspdn_thermal_runaway",
        "target": "idea_direct_contact_bspdn_angstrom_logic",
        "challenge_type": "Thermodynamic & Reliability",
        "steel_man": "Direct backside S/D contact reduces IR drop by 30% and reclaims 10% logic density by eliminating frontside power vias.",
        "destruction_argument": "Thinning the silicon substrate to 5µm removes bulk lateral thermal spreading; active transistors surrounded by low-k dielectric suffer 15°C higher local hotspots, triggering thermal runaway or accelerated electromigration.",
        "severity": 8,
        "survival_condition": "Integrate backside copper thermal dummy vias and implement direct backside liquid jet cooling."
    }
]


async def run_ingestion():
    logger.info("Initializing GraphEngine on %s...", DB_PATH)
    engine = GraphEngine(db_path=DB_PATH, read_only=False)
    logger.info("GraphEngine connected: %s, read_only: %s", engine.is_connected, engine.read_only)

    try:
        # 1. DOMAIN
        logger.info("Processing Domain: %s...", DOMAIN_DATA["id"])
        check_dom = await engine.cypher("MATCH (d:Domain {id: $id}) RETURN d.id", {"id": DOMAIN_DATA["id"]})
        if not check_dom:
            await engine.add_node("Domain", DOMAIN_DATA)
            logger.info("Created Domain node: %s", DOMAIN_DATA["id"])
        else:
            logger.info("Domain %s already exists.", DOMAIN_DATA["id"])

        # 2. TECHNOLOGIES
        for tech in TECHNOLOGIES:
            t_id = tech["id"]
            check_tech = await engine.cypher("MATCH (t:Technology {id: $id}) RETURN t.id", {"id": t_id})
            if not check_tech:
                await engine.add_node("Technology", tech)
                logger.info("Created Technology: %s", t_id)
            else:
                logger.info("Technology %s already exists.", t_id)

        # 3. COMPANIES
        for comp in COMPANIES:
            c_id = comp["id"]
            check_comp = await engine.cypher("MATCH (c:Company {id: $id}) RETURN c.id", {"id": c_id})
            if not check_comp:
                await engine.add_node("Company", comp)
                logger.info("Created Company: %s", c_id)
            else:
                logger.info("Company %s already exists.", c_id)

        # 4. PREDICTIONS
        for pred in PREDICTIONS:
            p_id = pred["id"]
            check_pred = await engine.cypher("MATCH (p:Prediction {id: $id}) RETURN p.id", {"id": p_id})
            if not check_pred:
                await engine.add_node("Prediction", pred)
                logger.info("Created Prediction: %s", p_id)
            else:
                logger.info("Prediction %s already exists.", p_id)

        # 5. CONSTRAINTS
        for con in CONSTRAINTS:
            c_name = con["name"]
            check_con = await engine.cypher("MATCH (c:Constraint {name: $name}) RETURN c.name", {"name": c_name})
            if not check_con:
                await engine.add_node("Constraint", con)
                logger.info("Created Constraint: %s", c_name)
            else:
                logger.info("Constraint %s already exists.", c_name)

        # 6. PHYSICS CONSTRAINTS
        for pc in PHYSICS_CONSTRAINTS:
            pc_id = pc["id"]
            check_pc = await engine.cypher("MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id", {"id": pc_id})
            if not check_pc:
                await engine.add_node("PhysicsConstraint", pc)
                logger.info("Created PhysicsConstraint: %s", pc_id)
            else:
                logger.info("PhysicsConstraint %s already exists.", pc_id)

        # 7. IDEAS
        for idea in IDEAS:
            i_id = idea["id"]
            check_idea = await engine.cypher("MATCH (i:Idea {id: $id}) RETURN i.id", {"id": i_id})
            if not check_idea:
                await engine.add_node("Idea", idea)
                logger.info("Created Idea: %s", i_id)
            else:
                logger.info("Idea %s already exists.", i_id)

        # 8. CHALLENGES
        for chal in CHALLENGES:
            ch_id = chal["id"]
            check_chal = await engine.cypher("MATCH (c:Challenge {id: $id}) RETURN c.id", {"id": ch_id})
            if not check_chal:
                await engine.add_node("Challenge", chal)
                logger.info("Created Challenge: %s", ch_id)
            else:
                logger.info("Challenge %s already exists.", ch_id)

        # RELATIONSHIPS
        logger.info("WIRING GRAPH RELATIONSHIPS...")

        # TECH_IN_DOMAIN
        for tech in TECHNOLOGIES:
            await engine.add_relationship("Technology", tech["id"], "TECH_IN_DOMAIN", "Domain", DOMAIN_DATA["id"])

        # COMP_IN_DOMAIN
        for comp in COMPANIES:
            await engine.add_relationship("Company", comp["id"], "COMP_IN_DOMAIN", "Domain", DOMAIN_DATA["id"])

        # PRED_IN_DOMAIN
        for pred in PREDICTIONS:
            await engine.add_relationship("Prediction", pred["id"], "PRED_IN_DOMAIN", "Domain", DOMAIN_DATA["id"])

        # COMP_BUILDS_TECH
        comp_tech_pairs = [
            ("comp_asml", "tech_asml_high_na_euv_exe5200"),
            ("comp_intel_foundry", "tech_intel_powervia_bspdn"),
            ("comp_intel_foundry", "tech_asml_high_na_euv_exe5200"),
            ("comp_tsmc", "tech_tsmc_superpower_rail"),
            ("comp_tsmc", "tech_gaafet_nanosheet_inner_spacer"),
            ("comp_tsmc", "tech_hbm4_logic_base_die_hybrid_bonding"),
            ("comp_absolics", "tech_glass_core_substrates_tgv"),
        ]
        for cid, tid in comp_tech_pairs:
            await engine.add_relationship("Company", cid, "COMP_BUILDS_TECH", "Technology", tid)

        # DEPENDS_ON
        tech_deps = [
            ("tech_tsmc_superpower_rail", "tech_gaafet_nanosheet_inner_spacer"),
            ("tech_intel_powervia_bspdn", "tech_gaafet_nanosheet_inner_spacer"),
            ("tech_hbm4_logic_base_die_hybrid_bonding", "tech_glass_core_substrates_tgv")
        ]
        for t1, t2 in tech_deps:
            await engine.add_relationship("Technology", t1, "DEPENDS_ON", "Technology", t2)

        # CONSTRAINS (PhysicsConstraint -> Technology)
        con_tech_pairs = [
            ("phys_rayleigh_euv_resolution", "tech_asml_high_na_euv_exe5200"),
            ("phys_bspdn_silicon_thinning_thermal_spreading", "tech_tsmc_superpower_rail"),
            ("phys_bspdn_silicon_thinning_thermal_spreading", "tech_intel_powervia_bspdn"),
            ("phys_cte_differential_interfacial_shear", "tech_glass_core_substrates_tgv")
        ]
        for pc_id, t_id in con_tech_pairs:
            await engine.add_relationship("PhysicsConstraint", pc_id, "CONSTRAINS", "Technology", t_id)

        # SOLVES (Technology -> Constraint)
        solves_pairs = [
            ("tech_asml_high_na_euv_exe5200", "Anamorphic Half-Field Reticle Stitching Barrier"),
            ("tech_tsmc_superpower_rail", "BSPDN Substrate Thinning Thermal Resistance Wall"),
            ("tech_glass_core_substrates_tgv", "Glass Substrate Brittle Fracture Limit"),
            ("tech_gaafet_nanosheet_inner_spacer", "Inner Spacer Parasitic Capacitance Bottleneck")
        ]
        for t_id, c_name in solves_pairs:
            await engine.add_relationship("Technology", t_id, "SOLVES", "Constraint", c_name)

        # CHALLENGES (Challenge -> Idea)
        chal_idea_pairs = [
            ("chal_anamorphic_reticle_stitching_epe", "idea_monolithic_highna_ai_accelerator"),
            ("chal_bspdn_thermal_runaway", "idea_direct_contact_bspdn_angstrom_logic")
        ]
        for ch_id, i_id in chal_idea_pairs:
            await engine.add_relationship("Challenge", ch_id, "CHALLENGES", "Idea", i_id)

        # BELONGS_TO (Idea -> Domain)
        for idea in IDEAS:
            await engine.add_relationship("Idea", idea["id"], "BELONGS_TO", "Domain", DOMAIN_DATA["id"])

        # Checkpoint database
        await engine.cypher("CHECKPOINT;")
        logger.info("CHECKPOINT completed successfully.")

    finally:
        engine.close()
        logger.info("GraphEngine connection closed.")

    # Audit node & rel counts
    logger.info("Performing post-ingestion audit...")
    audit_engine = GraphEngine(db_path=DB_PATH, read_only=True)
    nodes_census = {}
    relationships_census = {}

    res = await audit_engine.cypher("CALL SHOW_TABLES() RETURN name, type")
    tables = [(r["name"], r["type"]) for r in res]

    for name, typ in tables:
        if typ == "NODE":
            count_res = await audit_engine.cypher(f"MATCH (n:{name}) RETURN count(n) AS c")
            cnt = count_res[0]["c"] if count_res else 0
            nodes_census[name] = cnt
        elif typ == "REL":
            count_res = await audit_engine.cypher(f"MATCH (a)-[r:{name}]->(b) RETURN count(r) AS c")
            cnt = count_res[0]["c"] if count_res else 0
            relationships_census[name] = cnt

    audit_engine.close()

    stats = {
        "nodes": dict(sorted(nodes_census.items())),
        "relationships": dict(sorted(relationships_census.items())),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    stats_path = ROOT_DIR / "db_stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)

    logger.info(f"Database census successfully updated: {sum(nodes_census.values())} total nodes, {sum(relationships_census.values())} total relationships across {len(tables)} tables.")
    logger.info("Detailed Node Census: %s", json.dumps(nodes_census, indent=2))
    logger.info("MonopolyVector count check: %s (invariant: strictly 8)", nodes_census.get("MonopolyVector", 0))
    assert nodes_census.get("MonopolyVector", 0) == 8, "INVARIANT VIOLATION: MonopolyVector count changed!"

    print("\n=== INGESTION VERIFICATION COMPLETE ===")
    print(f"Domain nodes: {nodes_census.get('Domain', 0)}")
    print(f"Technology nodes: {nodes_census.get('Technology', 0)}")
    print(f"Company nodes: {nodes_census.get('Company', 0)}")
    print(f"Prediction nodes: {nodes_census.get('Prediction', 0)}")
    print(f"Constraint nodes: {nodes_census.get('Constraint', 0)}")
    print(f"PhysicsConstraint nodes: {nodes_census.get('PhysicsConstraint', 0)}")
    print(f"Idea nodes: {nodes_census.get('Idea', 0)}")
    print(f"Challenge nodes: {nodes_census.get('Challenge', 0)}")
    print(f"Total Nodes: {sum(nodes_census.values())}")
    print(f"Total Relationships: {sum(relationships_census.values())}")


if __name__ == "__main__":
    asyncio.run(run_ingestion())
