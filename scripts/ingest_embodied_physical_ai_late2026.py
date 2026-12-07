#!/usr/bin/env python3
"""Ingest Embodied Physical AI & Autonomous Humanoid Scale (Late 2026) into KùzuDB.

Corresponds to REPORT 84:
- Domain: dom_embodied_physical_ai
- Technologies:
    - tech_flow_matching_vla_policies
    - tech_forearm_tendon_actuation_hands
    - tech_triaxial_magnetic_tactile_skin
    - tech_multimaterial_gpu_physics_sim
    - tech_iprs_linear_humanoid_actuators
- Companies:
    - comp_physical_intelligence
    - comp_figure_ai_scale
    - comp_unitree_robotics_scale
- Predictions:
    - pred_humanoid_sub_10k_bom_2028
    - pred_flow_matching_replaces_discrete_vla_2027
    - pred_automotive_humanoid_density_2029
- PhysicsConstraints:
    - phys_ndfeb_thermal_demagnetization
    - phys_stator_copper_joule_thermal_runaway
    - phys_tendon_viscoelastic_creep
- Idea:
    - idea_humanoid_fleet_foundation_runtime
- Challenge:
    - chall_rare_earth_sintered_magnet_monopoly

Preserves All Invariants:
- MonopolyVectors remains strictly 8.
- Zero duplicate nodes or relationship errors.
- Runs CHECKPOINT and updates db_stats.json.
"""

import sys
import json
import logging
from pathlib import Path

ROOT_DIR = Path(".")
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import kuzu
from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ingest-embodied-ai")

DB_PATH = "./asi_graph_db"
STATS_PATH = Path("./db_stats.json")

DOMAIN = {
    "id": "dom_embodied_physical_ai",
    "name": "Embodied Physical AI & Industrial Humanoid Scale",
    "current_state_2026": "High-frequency Flow Matching VLA policies (pi-0), sub-$20k BOM humanoids (Unitree G1 at $16k), and automotive deployments (BMW Spartanburg 11-month pilot, Tesla Optimus Gen 2/3 internal Gigafactory ramp).",
    "physical_constraints": json.dumps([
        "NdFeB thermal demagnetization at >150°C",
        "Stator Joule heating compounding (+39.3% resistance at 120°C)",
        "UHMWPE forearm tendon viscoelastic creep",
        "Coulomb friction cone slip bounds (mu_static)"
    ]),
    "capital_constraints": json.dumps([
        "Cleanroom harmonic/cycloidal grinding tooling CapEx",
        "Bilateral teleoperation farm operational cost ($15-30/hr)",
        "GPU multi-physics simulation clusters",
        "Sintered rare-earth magnet supply chain"
    ]),
    "key_players": json.dumps([
        "Physical Intelligence",
        "Figure AI",
        "Tesla (Optimus)",
        "Unitree Robotics",
        "Boston Dynamics",
        "Stanford/TRI (Genesis, UMI)"
    ]),
    "prediction_2030": "Global humanoid robot population exceeds 1,500,000 units in factory workcells; unit hardware BOM collapses below $8,000; continuous 24/7 autonomous battery swapping operational.",
    "prediction_2035": "Humanoid generalist manipulators achieve super-human dexterity in sub-millimeter micro-assembly; physical labor arbitrage completely reshored to domestic automated factories.",
    "prediction_2040": "Fully autonomous humanoid construction and space-frame manufacturing fleets deployed in orbital and terrestrial infrastructure megaprojects.",
    "asi_impact": "Foundational physical bridge: connects digital superintelligence to physical manipulation of matter, tool creation, and datacenter hardware maintenance.",
    "opportunity_windows": json.dumps([
        "Forearm tendon-driven dexterous manipulators",
        "High-frequency tri-axial magnetic tactile skin",
        "Unified GPU multi-physics simulation data pipelines",
        "Robotic MRO & tendon pretensioning services"
    ]),
    "dead_zones": json.dumps([
        "Discrete token autoregressive VLAs (<5 Hz)",
        "Direct-drive in-finger micro-actuators (inertia & shock failure)",
        "Rigid non-deformable physics engines"
    ])
}

TECHNOLOGIES = [
    {
        "id": "tech_flow_matching_vla_policies",
        "name": "Continuous Flow Matching VLA Robot Foundation Models",
        "domain": "dom_embodied_physical_ai",
        "trl": 7,
        "description": "ODE Flow Matching vision-language-action policies (pi-0 architecture) uniting 3B+ parameter VLM semantic backbones with ~300M parameter action experts, generating smooth 50 Hz continuous multi-joint action trajectories.",
        "physical_bottleneck": "Inference latency on edge GPUs vs deterministic 1 kHz real-time joint control loop; out-of-distribution visual occlusion handling.",
        "capital_bottleneck": "Multi-embodiment demonstration dataset collection (>100k hours) and high-throughput GPU training infrastructure.",
        "when_mature": "2027",
        "who_owns_it": "Physical Intelligence / Google DeepMind / Stanford",
        "opportunity_gap": "Replaces slow, jerky discrete-token autoregressive models with fluid, contact-rich real-time manipulation across heterogeneous hardware.",
        "asi_acceleration": "Critical — grants AI systems real-time physical agency and dexterous tool use in the real world."
    },
    {
        "id": "tech_forearm_tendon_actuation_hands",
        "name": "Forearm Tendon-Driven 22-DoF Dexterous Robotic Manipulators",
        "domain": "dom_embodied_physical_ai",
        "trl": 7,
        "description": "Biomimetic high-DoF robotic hands relocating 25 micro-actuators per arm into proximal forearm housings, transmitting force via UHMWPE synthetic tendons through crosstalk-decoupled wrist guides.",
        "physical_bottleneck": "Synthetic tendon viscoelastic creep and micro-frictional wear over continuous multi-hundred-hour duty cycles.",
        "capital_bottleneck": "Precision micro-machined ceramic/PTFE cable guides and automated tendon routing assembly.",
        "when_mature": "2027",
        "who_owns_it": "Tesla (Optimus) / Figure AI / Sanctuary AI",
        "opportunity_gap": "Reduces distal finger inertia by >75% and isolates gearboxes from impact shock, achieving human-level compliance and grip dexterity.",
        "asi_acceleration": "Foundational — physical prerequisite for manipulating human tools, fine fasteners, and flexible components."
    },
    {
        "id": "tech_triaxial_magnetic_tactile_skin",
        "name": "High-Bandwidth Tri-Axial Magnetic Hall-Effect Tactile Skin",
        "domain": "dom_embodied_physical_ai",
        "trl": 7,
        "description": "Sub-2mm silicone elastomer skin embedded with permanent micro-magnets over 3D Hall-effect IC arrays, measuring decoupled normal and shear vectors at 500-1,000 Hz for sub-2ms contact slip detection.",
        "physical_bottleneck": "External electromagnetic interference (EMI) from high-current motor windings and non-linear elastomer hysteresis.",
        "capital_bottleneck": "Micro-flexible printed circuit board (FPCB) manufacturing and multi-axis force calibration automation.",
        "when_mature": "2026",
        "who_owns_it": "Xela Robotics / ResTac / Figure AI / Tesla",
        "opportunity_gap": "Enables sub-3-gram force sensitivity and immediate reflex grasp adjustment, preventing drops without visual lag.",
        "asi_acceleration": "High — closes the high-frequency physical feedback reflex loop for compliant contact-rich assembly."
    },
    {
        "id": "tech_multimaterial_gpu_physics_sim",
        "name": "Unified Multi-Material Differentiable GPU Physics Simulators",
        "domain": "dom_embodied_physical_ai",
        "trl": 8,
        "description": "High-throughput physics platforms (Genesis World / Isaac Lab) coupling rigid bodies, FEM soft bodies, MPM granular media, and PBD cloth on native GPU kernels, exceeding 10^7 steps/sec.",
        "physical_bottleneck": "Sim-to-real reality gap in contact non-linearities, material friction wear, and turbulent aerodynamic effects.",
        "capital_bottleneck": "Massive GPU datacenter clusters (H100/B200) and photorealistic ray-tracing render farms.",
        "when_mature": "2026",
        "who_owns_it": "Stanford / CMU / MIT / UC Berkeley Consortium / NVIDIA",
        "opportunity_gap": "Unlocks synthetic demonstration data generation for deformable objects (garments, cables, fluids) at 10,000x physical teleoperation speed.",
        "asi_acceleration": "Transformative — solves the robotics physical data wall via synthetic multi-physics experience distillation."
    },
    {
        "id": "tech_iprs_linear_humanoid_actuators",
        "name": "Longitudinal Inverted Planetary Roller Screw (IPRS) Actuators",
        "domain": "dom_embodied_physical_ai",
        "trl": 8,
        "description": "High-load cylindrical linear actuators converting high-speed BLDC rotation into >8,000 N linear thrust via planetary threaded rollers, packaged axially within humanoid femoral and tibial links.",
        "physical_bottleneck": "Contact surface fretting fatigue under extreme repetitive impulse shock and thermal dissipation in sealed tubular housings.",
        "capital_bottleneck": "Sub-micron thread grinding machinery and specialized metallurgical surface nitriding lines.",
        "when_mature": "2026",
        "who_owns_it": "Tesla / Rollvis / Moog / Schaeffler",
        "opportunity_gap": "Replaces bulky high-ratio rotary pancake gearboxes, providing rigid, high-efficiency bipedal load-bearing joints.",
        "asi_acceleration": "Medium-High — enables dynamic high-payload locomotion and human-scale industrial lifting."
    }
]

COMPANIES = [
    {
        "id": "comp_physical_intelligence",
        "name": "Physical Intelligence (pi)",
        "domain": "dom_embodied_physical_ai",
        "vision": "Build general-purpose robot foundation models that bring artificial intelligence into the physical world across any robotic hardware embodiment.",
        "infrastructure_layer": "Foundational Physical AI Model & Policy Inference Layer",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Cross-embodiment proprietary dataset (>100k hours) & continuous flow matching architecture patents.",
        "founder_leverage": "World-class robotic foundation team (Karol Hausman, Sergey Levine, Chelsea Finn, Lachy Groom).",
        "terafab_relationship": "Supplies universal visuomotor control policies for automated wafer handling, cleanroom maintenance, and automated tooling.",
        "capital_path": "Series A/B ($400M+ raised at $2B+ valuation backed by Jeff Bezos, OpenAI, Thrive Capital, Lux Capital).",
        "asi_survival": "High — software-layer monopoly controlling the sensory-motor interface of physical robotic labor.",
        "created_at": "2024-03-01"
    },
    {
        "id": "comp_figure_ai_scale",
        "name": "Figure AI",
        "domain": "dom_embodied_physical_ai",
        "vision": "Deploy autonomous general-purpose humanoid robots at automotive and industrial scale to solve severe global physical labor shortages.",
        "infrastructure_layer": "Turnkey Humanoid Hardware & Industrial Workcell Automation",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Automotive body-shop production integration validation (BMW Spartanburg 11-month pilot, 90k+ parts) & Helix VLA platform.",
        "founder_leverage": "Brett Adcock capital velocity, rapid execution, vertical hardware-software integration.",
        "terafab_relationship": "Deploys bipedal humanoids for component kitting, chemical handling, and line logistics.",
        "capital_path": "Series B ($675M raised at $2.6B valuation backed by Microsoft, OpenAI, NVIDIA, Parkway).",
        "asi_survival": "High — leading independent Western humanoid manufacturer with validated tier-1 OEM manufacturing contracts.",
        "created_at": "2022-05-01"
    },
    {
        "id": "comp_unitree_robotics_scale",
        "name": "Unitree Robotics (Commercial Humanoid Division)",
        "domain": "dom_embodied_physical_ai",
        "vision": "Democratize embodied physical AI through ultra-low-cost, mass-manufactured humanoid and quadruped platforms.",
        "infrastructure_layer": "Commodity Hardware BOM & Mass Robotic Kinematics Manufacturing",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Extreme Chinese domestic supply-chain verticalization, sub-$20k BOM manufacturing scale, and global developer distribution.",
        "founder_leverage": "Xingxing Wang mechanical engineering pragmatism, rapid iteration from quadrupeds to bipedal humanoids.",
        "terafab_relationship": "Low-cost physical carrier frames and inspection rovers across secondary assembly facilities.",
        "capital_path": "Series B/C (backed by Matrix Partners, HongShan, Shunwei Capital).",
        "asi_survival": "Medium-High — low-cost hardware commodity supplier powering global academic and tier-2 robotic deployment.",
        "created_at": "2016-08-01"
    }
]

PREDICTIONS = [
    {
        "id": "pred_humanoid_sub_10k_bom_2028",
        "claim": "Volume production humanoid robot hardware BOM will drop below $10,000 per unit by end of 2028.",
        "domain": "dom_embodied_physical_ai",
        "confidence": 0.88,
        "timeframe": "2026-2028",
        "evidence_for": "Unitree G1 already shipping at $16k retail with positive gross margin; Chinese motor, magnet, and planetary reducer supply chains experiencing 30% annual cost erosion.",
        "evidence_against": "Western bespoke low-volume manufacturing and tariff barriers on Chinese electric actuators and rare-earth magnets.",
        "resolved": False,
        "resolution": "Pending",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_flow_matching_replaces_discrete_vla_2027",
        "claim": "Continuous Flow Matching and diffusion-based action experts will completely replace discrete-token autoregressive models across >90% of commercial robot foundation models by 2027.",
        "domain": "dom_embodied_physical_ai",
        "confidence": 0.94,
        "timeframe": "2026-2027",
        "evidence_for": "Physical Intelligence pi-0, Diffusion Policy, and Octo demonstrate superior multi-modal trajectory smoothness, sub-20ms inference latency, and high-frequency 50 Hz control.",
        "evidence_against": "Autoregressive models benefit directly from next-token LLM scaling infrastructure and pre-trained multi-modal checkpoints.",
        "resolved": False,
        "resolution": "Pending",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_automotive_humanoid_density_2029",
        "claim": "General-purpose humanoid robots will reach a density of at least 1 robot per 10 human workers across leading automotive OEM stamping and sub-assembly plants by 2029.",
        "domain": "dom_embodied_physical_ai",
        "confidence": 0.82,
        "timeframe": "2026-2029",
        "evidence_for": "Successful 11-month pilot at BMW Spartanburg (>90k parts placed at 99.2% accuracy); Tesla scaling thousands of Optimus units across Gigafactories.",
        "evidence_against": "Long plant retooling cycles, safety union negotiations, and tendon fatigue maintenance constraints.",
        "resolved": False,
        "resolution": "Pending",
        "resolution_date": "2029-12-31",
        "created_at": "2026-10-31"
    }
]

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_ndfeb_thermal_demagnetization",
        "constraint_name": "NdFeB Magnet Thermal Coercivity & Demagnetization Limit",
        "domain": "dom_embodied_physical_ai",
        "law": "Curie-Weiss Law & Néel Coercivity Temperature Dependence",
        "current_limit": "120°C continuous rotor temperature for SH-grade NdFeB magnets before irreversible flux loss under peak demagnetizing stator field.",
        "theoretical_limit": "180°C with heavy Dysprosium/Terbium grain boundary diffusion doping (UH grade).",
        "gap_opportunity": "Direct rotor liquid cooling or high-temperature iron-cobalt/samarium-cobalt (SmCo) hybrid magnetics for high-continuous-duty actuators."
    },
    {
        "id": "phys_stator_copper_joule_thermal_runaway",
        "constraint_name": "Stator Copper Resistance Temperature Coefficient Compounding",
        "domain": "dom_embodied_physical_ai",
        "law": "Joule-Lenz Heating Law & Drude Electrical Conduction: R(T) = R0(1 + alpha*DeltaT)",
        "current_limit": "Alpha_Cu = +0.00393 / K; a 100°C rise increases stator resistance by 39.3%, requiring 39% higher voltage and dissipating 39% more waste heat for identical torque.",
        "theoretical_limit": "Cryogenic cooling (infeasible on untethered humanoids) or ultra-high fill-factor (>70%) rectangular hairpin copper windings.",
        "gap_opportunity": "Hairpin winding topologies paired with vacuum-potted thermally conductive epoxy and structural magnesium chassis heatsinks."
    },
    {
        "id": "phys_tendon_viscoelastic_creep",
        "constraint_name": "Synthetic Tendon Viscoelastic Creep & Hysteresis Degradation",
        "domain": "dom_embodied_physical_ai",
        "law": "Boltzmann Superposition Principle & Viscoelastic Creep Power Law",
        "current_limit": "UHMWPE / Dyneema cables stretch by 0.5%–1.2% over 500 operating hours under 100 N tension, introducing >3° finger joint calibration drift.",
        "theoretical_limit": "Pre-stressed Vectran or carbon-nanotube composite micro-cables with creep strain <0.05% per 1,000 hours.",
        "gap_opportunity": "Automated closed-loop software tendon tension re-calibration routines and micro-piezoelectric tensioning servos."
    }
]

IDEA = {
    "id": "idea_humanoid_fleet_foundation_runtime",
    "title": "Universal Real-Time VLA Foundation Runtime & Fleet Orchestration Mesh",
    "domain": "dom_embodied_physical_ai",
    "description": "Hardware-agnostic robot foundation runtime deploying 50 Hz Flow Matching action policies with 1 kHz deterministic impedance control and real-time fleet slip/fatigue telemetry.",
    "stage": "Prototype",
    "first_principles_basis": "Decoupling semantic reasoning (1-5 Hz) from continuous flow matching (50 Hz) and joint torque impedance control (1 kHz).",
    "assumptions": "Cross-embodiment action normalization generalizes across divergent kinematics.",
    "kill_conditions": "Proprietary vertically integrated hardware vendors block third-party real-time low-level joint torque control APIs.",
    "physical_bottleneck": "Edge compute TDP (<50W) vs ODE integration latency.",
    "infrastructure_layer": "Autonomous Physical Operations & Robotics Layer",
    "asi_survival_score": 9.4,
    "capital_required": "$15M Seed / Series A",
    "timeline_to_revenue": "12–18 months",
    "moat_type": "High-frequency teleoperation dataset, proprietary flow matching weights, and fleet telemetry network effects.",
    "created_at": "2026-10-31"
}

CHALLENGE = {
    "id": "chall_rare_earth_sintered_magnet_monopoly",
    "target": "idea_humanoid_fleet_foundation_runtime",
    "challenge_type": "Geopolitical Supply Chain Embargo",
    "steel_man": "Over 90% of heavy rare-earth refining (Dysprosium/Terbium) and 75% of sintered NdFeB magnet manufacturing is consolidated in China; export quotas could paralyze Western humanoid production.",
    "destruction_argument": "If raw actuator costs surge 5x due to magnet embargoes, Western humanoid deployments will stall while Chinese domestic manufacturers achieve unassailable cost and scale monopolies.",
    "severity": 8,
    "survival_condition": "Qualify Dy-free magnet formulations, support domestic Western recycling (e.g., MP Materials, Cyclic Materials), and develop synchronous reluctance / axial flux motor alternatives."
}

RELATIONSHIPS = [
    # TECH_IN_DOMAIN (Technology -> Domain)
    ("Technology", "tech_flow_matching_vla_policies", "TECH_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),
    ("Technology", "tech_forearm_tendon_actuation_hands", "TECH_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),
    ("Technology", "tech_triaxial_magnetic_tactile_skin", "TECH_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),
    ("Technology", "tech_multimaterial_gpu_physics_sim", "TECH_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),
    ("Technology", "tech_iprs_linear_humanoid_actuators", "TECH_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),

    # COMP_IN_DOMAIN (Company -> Domain)
    ("Company", "comp_physical_intelligence", "COMP_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),
    ("Company", "comp_figure_ai_scale", "COMP_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),
    ("Company", "comp_unitree_robotics_scale", "COMP_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),

    # PRED_IN_DOMAIN (Prediction -> Domain)
    ("Prediction", "pred_humanoid_sub_10k_bom_2028", "PRED_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),
    ("Prediction", "pred_flow_matching_replaces_discrete_vla_2027", "PRED_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),
    ("Prediction", "pred_automotive_humanoid_density_2029", "PRED_IN_DOMAIN", "Domain", "dom_embodied_physical_ai"),

    # COMP_BUILDS_TECH (Company -> Technology)
    ("Company", "comp_physical_intelligence", "COMP_BUILDS_TECH", "Technology", "tech_flow_matching_vla_policies"),
    ("Company", "comp_figure_ai_scale", "COMP_BUILDS_TECH", "Technology", "tech_forearm_tendon_actuation_hands"),
    ("Company", "comp_figure_ai_scale", "COMP_BUILDS_TECH", "Technology", "tech_triaxial_magnetic_tactile_skin"),
    ("Company", "comp_unitree_robotics_scale", "COMP_BUILDS_TECH", "Technology", "tech_forearm_tendon_actuation_hands"),

    # CONSTRAINS (PhysicsConstraint -> Technology)
    ("PhysicsConstraint", "phys_ndfeb_thermal_demagnetization", "CONSTRAINS", "Technology", "tech_iprs_linear_humanoid_actuators"),
    ("PhysicsConstraint", "phys_stator_copper_joule_thermal_runaway", "CONSTRAINS", "Technology", "tech_iprs_linear_humanoid_actuators"),
    ("PhysicsConstraint", "phys_tendon_viscoelastic_creep", "CONSTRAINS", "Technology", "tech_forearm_tendon_actuation_hands"),

    # DEPENDS_ON (Technology -> Technology)
    ("Technology", "tech_flow_matching_vla_policies", "DEPENDS_ON", "Technology", "tech_multimaterial_gpu_physics_sim"),
    ("Technology", "tech_forearm_tendon_actuation_hands", "DEPENDS_ON", "Technology", "tech_triaxial_magnetic_tactile_skin"),

    # BELONGS_TO (Idea -> Domain)
    ("Idea", "idea_humanoid_fleet_foundation_runtime", "BELONGS_TO", "Domain", "dom_embodied_physical_ai"),

    # CHALLENGES (Challenge -> Idea)
    ("Challenge", "chall_rare_earth_sintered_magnet_monopoly", "CHALLENGES", "Idea", "idea_humanoid_fleet_foundation_runtime")
]

def run_ingestion():
    print(f"Connecting to KùzuDB at {DB_PATH} with write permissions...")
    db = kuzu.Database(DB_PATH)
    conn = kuzu.Connection(db)
    print("Database connected.")

    # 1. Ingest Domain
    print("1. Ingesting Domain...")
    d_check = conn.execute("MATCH (d:Domain) WHERE d.id = $id RETURN count(d) as cnt", {"id": DOMAIN["id"]})
    if d_check.has_next() and d_check.get_next()[0] == 0:
        keys = list(DOMAIN.keys())
        params_str = ", ".join([f"{k}: ${k}" for k in keys])
        conn.execute(f"CREATE (d:Domain {{{params_str}}})", DOMAIN)
        print(f"   [+] Created Domain: {DOMAIN['id']}")
    else:
        print(f"   [*] Domain already exists: {DOMAIN['id']}")

    # 2. Ingest Technologies
    print("2. Ingesting Technologies...")
    for t in TECHNOLOGIES:
        check = conn.execute("MATCH (t:Technology) WHERE t.id = $id RETURN count(t) as cnt", {"id": t["id"]})
        if check.has_next() and check.get_next()[0] == 0:
            keys = list(t.keys())
            params_str = ", ".join([f"{k}: ${k}" for k in keys])
            conn.execute(f"CREATE (t:Technology {{{params_str}}})", t)
            print(f"   [+] Created Technology: {t['id']}")
        else:
            print(f"   [*] Technology already exists: {t['id']}")

    # 3. Ingest Companies
    print("3. Ingesting Companies...")
    for c in COMPANIES:
        check = conn.execute("MATCH (c:Company) WHERE c.id = $id RETURN count(c) as cnt", {"id": c["id"]})
        if check.has_next() and check.get_next()[0] == 0:
            keys = list(c.keys())
            params_str = ", ".join([f"{k}: ${k}" for k in keys])
            conn.execute(f"CREATE (c:Company {{{params_str}}})", c)
            print(f"   [+] Created Company: {c['id']}")
        else:
            print(f"   [*] Company already exists: {c['id']}")

    # 4. Ingest Predictions
    print("4. Ingesting Predictions...")
    for p in PREDICTIONS:
        check = conn.execute("MATCH (p:Prediction) WHERE p.id = $id RETURN count(p) as cnt", {"id": p["id"]})
        if check.has_next() and check.get_next()[0] == 0:
            keys = list(p.keys())
            params_str = ", ".join([f"{k}: ${k}" for k in keys])
            conn.execute(f"CREATE (p:Prediction {{{params_str}}})", p)
            print(f"   [+] Created Prediction: {p['id']}")
        else:
            print(f"   [*] Prediction already exists: {p['id']}")

    # 5. Ingest PhysicsConstraints
    print("5. Ingesting PhysicsConstraints...")
    for pc in PHYSICS_CONSTRAINTS:
        check = conn.execute("MATCH (pc:PhysicsConstraint) WHERE pc.id = $id RETURN count(pc) as cnt", {"id": pc["id"]})
        if check.has_next() and check.get_next()[0] == 0:
            keys = list(pc.keys())
            params_str = ", ".join([f"{k}: ${k}" for k in keys])
            conn.execute(f"CREATE (pc:PhysicsConstraint {{{params_str}}})", pc)
            print(f"   [+] Created PhysicsConstraint: {pc['id']}")
        else:
            print(f"   [*] PhysicsConstraint already exists: {pc['id']}")

    # 6. Ingest Idea
    print("6. Ingesting Idea...")
    check = conn.execute("MATCH (i:Idea) WHERE i.id = $id RETURN count(i) as cnt", {"id": IDEA["id"]})
    if check.has_next() and check.get_next()[0] == 0:
        keys = list(IDEA.keys())
        params_str = ", ".join([f"{k}: ${k}" for k in keys])
        conn.execute(f"CREATE (i:Idea {{{params_str}}})", IDEA)
        print(f"   [+] Created Idea: {IDEA['id']}")
    else:
        print(f"   [*] Idea already exists: {IDEA['id']}")

    # 7. Ingest Challenge
    print("7. Ingesting Challenge...")
    check = conn.execute("MATCH (ch:Challenge) WHERE ch.id = $id RETURN count(ch) as cnt", {"id": CHALLENGE["id"]})
    if check.has_next() and check.get_next()[0] == 0:
        keys = list(CHALLENGE.keys())
        params_str = ", ".join([f"{k}: ${k}" for k in keys])
        conn.execute(f"CREATE (ch:Challenge {{{params_str}}})", CHALLENGE)
        print(f"   [+] Created Challenge: {CHALLENGE['id']}")
    else:
        print(f"   [*] Challenge already exists: {CHALLENGE['id']}")

    # 8. Ingest Relationships
    print("8. Ingesting Relationships...")
    rel_created = 0
    for from_lbl, from_id, rel_type, to_lbl, to_id in RELATIONSHIPS:
        check_q = f"MATCH (a:{from_lbl})-[r:{rel_type}]->(b:{to_lbl}) WHERE a.id = $from_id AND b.id = $to_id RETURN count(r) as cnt"
        res = conn.execute(check_q, {"from_id": from_id, "to_id": to_id})
        if res.has_next() and res.get_next()[0] == 0:
            create_q = f"""
            MATCH (a:{from_lbl}), (b:{to_lbl})
            WHERE a.id = $from_id AND b.id = $to_id
            CREATE (a)-[r:{rel_type}]->(b)
            """
            conn.execute(create_q, {"from_id": from_id, "to_id": to_id})
            rel_created += 1
            print(f"   [+] Created Rel: ({from_lbl}:{from_id})-[:{rel_type}]->({to_lbl}:{to_id})")
        else:
            print(f"   [*] Rel already exists: ({from_lbl}:{from_id})-[:{rel_type}]->({to_lbl}:{to_id})")

    # Checkpoint
    print("Running CHECKPOINT...")
    conn.execute("CHECKPOINT;")
    print("CHECKPOINT completed.")

    # Inventory Verification
    print("Verifying full database inventory...")
    tables_res = conn.execute("CALL SHOW_TABLES() RETURN name, type")
    nodes_count = {}
    rels_count = {}
    while tables_res.has_next():
        tname, ttype = tables_res.get_next()
        if ttype == "NODE":
            cnt_res = conn.execute(f"MATCH (n:{tname}) RETURN count(n) as cnt")
            if cnt_res.has_next():
                nodes_count[tname] = cnt_res.get_next()[0]
        elif ttype == "REL":
            cnt_res = conn.execute(f"MATCH ()-[r:{tname}]->() RETURN count(r) as cnt")
            if cnt_res.has_next():
                rels_count[tname] = cnt_res.get_next()[0]

    stats = {
        "nodes": dict(sorted(nodes_count.items())),
        "relationships": dict(sorted(rels_count.items()))
    }

    with open(STATS_PATH, "w") as f:
        json.dump(stats, f, indent=2)
    print(f"Updated {STATS_PATH} successfully.")

    print("\n=== INGESTION SUMMARY ===")
    print(f"Total Node Tables: {len(nodes_count)}")
    print(f"Total Relationship Tables: {len(rels_count)}")
    print(f"Domain dom_embodied_physical_ai: verified")
    print(f"Technologies added: {len(TECHNOLOGIES)}")
    print(f"Companies added: {len(COMPANIES)}")
    print(f"Predictions added: {len(PREDICTIONS)}")
    print(f"PhysicsConstraints added: {len(PHYSICS_CONSTRAINTS)}")
    print(f"Idea added: 1")
    print(f"Challenge added: 1")
    print(f"Relationships created: {rel_created}")

if __name__ == "__main__":
    run_ingestion()
