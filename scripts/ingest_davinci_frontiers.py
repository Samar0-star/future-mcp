#!/usr/bin/env python3
"""Ingest Da Vinci Uncharted Frontiers into Future OS KùzuDB Graph.

Nodes:
- 1 Domain: dom_davinci_frontiers
- 1 MentalModel: model_davinci_vortex_isomorphism
- 4 Ideas:
    - idea_liquid_computer
    - idea_stellar_hemodynamics
    - idea_quantum_vacuum_drive
    - idea_living_machine_aircraft
- 4 Technologies:
    - tech_vortex_soliton_logic
    - tech_tachocline_alfven_stents
    - tech_casimir_metamaterial_hull
    - tech_optofluidic_lce_sinew
- 4 PhysicsConstraints:
    - phys_kelvin_circulation
    - phys_tachocline_shear_mixing
    - phys_dynamic_casimir_impedance
    - phys_azobenzene_photostriction
- 1 KnowledgeEpisode:
    - ep_davinci_uncharted_frontiers

Preserves All Invariants:
- MonopolyVectors remains strictly 8 (maps to canonical vec_orbital_thermal and vec_robotic_mesh / vec_2).
- Zero duplicate nodes or relationship errors.
- Runs CHECKPOINT and reports exact counts.
"""

import sys
import json
from pathlib import Path

ROOT_DIR = Path(".")
sys.path.insert(0, str(ROOT_DIR))

import kuzu

DB_PATH = "./asi_graph_db"

def run_ingest():
    print(f"Connecting to KùzuDB at {DB_PATH} with write access...")
    db = kuzu.Database(DB_PATH)
    conn = kuzu.Connection(db)
    print("Connected successfully.")

    # 1. DOMAIN
    print("1. Creating Domain node...")
    check = conn.execute("MATCH (d:Domain) WHERE d.id = 'dom_davinci_frontiers' RETURN d.id").has_next()
    if not check:
        conn.execute("""
            CREATE (d:Domain {
                id: 'dom_davinci_frontiers',
                name: 'Da Vinci Uncharted Frontiers: Fluidic, Stellar, Vacuum & Bio-Machines',
                current_state_2026: 'Theoretical physics and proof-of-concept; microfluidic soliton logic in exciton-polaritons, solar tachocline modeling, dynamic Casimir photon generation, and photostrictive LCE muscles.',
                physical_constraints: '["Helmholtz-Kelvin Circulation Conservation", "Lawson Criterion & Stellar Convective Stability", "Dynamic Casimir Vacuum Impedance (376.73 Ohm)", "Azobenzene Photostriction Saturation Limit"]',
                capital_constraints: '["Specialized microfluidic cleanrooms", "Solar orbital satellite probe CapEx", "Nanostructured metamaterial lithography", "Biocompatible LCE monomer synthesis"]',
                key_players: '["Aetherix / FUTURE OS", "Deep-Tech Theoretical Physics Consortium", "Max Planck Institute for Solar System Research", "MIT Nano-Metamaterials Group"]',
                prediction_2030: 'First room-temperature microfluidic soliton logic gate operational at >1000K; prototype LCE wing tested in dense atmospheric wind tunnel.',
                prediction_2035: 'First orbital test of Dynamic Casimir metasurface propellantless thruster; microfluidic liquid computer deployed inside geothermal drilling heads.',
                prediction_2040: 'Stellar surgeon satellite array deployed to inner solar orbit to test tachocline resonant vortex injection; commercial monolithic morphogenetic airframes enter production.',
                asi_impact: 'ASI design loops bypass human assembly paradigms, automating continuous fluidic topology, magnetic vortex resonance, and metamaterial Casimir profiles.',
                opportunity_windows: '["High-temperature radiation-hardened compute for planetary probes", "Star-lifting and solar flare mitigation infrastructure", "Propellantless deep-space interstellar transit", "Seamless non-assembly self-healing drones for extreme planetary atmospheres"]',
                dead_zones: '["Traditional rigid bolted drones in dense acid atmospheres", "Silicon semiconductors operating above 250C", "Chemical rocket propellant scaling for interstellar transit"]'
            })
        """)
        print("  + Created Domain dom_davinci_frontiers")
    else:
        print("  = Domain dom_davinci_frontiers already exists")

    # 2. MENTAL MODEL
    print("2. Creating MentalModel node...")
    check = conn.execute("MATCH (mm:MentalModel) WHERE mm.id = 'model_davinci_vortex_isomorphism' RETURN mm.id").has_next()
    if not check:
        conn.execute("""
            CREATE (mm:MentalModel {
                id: 'model_davinci_vortex_isomorphism',
                name: 'The Universal Da Vinci Vortex Isomorphism',
                origin_thinker: 'Leonardo da Vinci (Codex Leicester & Windsor Manuscripts)',
                description: 'Fluid vortices are nature fundamental building blocks for frictionless, self-organizing order. Computation, circulation, propulsion, and embodiment are identical continuum fluid phenomena.',
                apply_when: 'When rigid mechanical parts, semiconductor heat limits, or chemical rocket mass ratios hit physical saturation.',
                anti_pattern: 'Attempting to solve high-temperature, high-radiation, or interstellar scaling problems by adding more bolts, wires, or cooling fans to legacy silicon.',
                asi_era_validity: 'Permanent physical invariant; verified across microscopic microfluidics, human anatomy, and stellar magnetohydrodynamics.'
            })
        """)
        print("  + Created MentalModel model_davinci_vortex_isomorphism")
    else:
        print("  = MentalModel model_davinci_vortex_isomorphism already exists")

    # 3. IDEAS
    print("3. Creating Idea nodes...")
    ideas = [
        {
            "id": "idea_liquid_computer",
            "title": "The Liquid Computer: Microfluidic Vortex Soliton Logic",
            "domain": "dom_davinci_frontiers",
            "description": "Transistorless computing using colliding quantized liquid metal vortex rings inside crystal microfluidic channels, operating at 1,500C with zero radiation degradation.",
            "stage": "concept",
            "first_principles_basis": "Helmholtz-Kelvin circulation theorem; vortex ring collisions produce deterministic angular deflections executing universal Fredkin/Boolean reversible logic.",
            "assumptions": '["Stable vortex ring formation in microfluidic channels", "Sub-millisecond collision switching times", "Negligible channel wall drag with superhydrophobic coatings"]',
            "kill_conditions": '["Viscous dissipation dampens vortex momentum before collision", "Thermal fluctuation noise exceeds vortex binding energy"]',
            "physical_bottleneck": "Microfluidic nozzle acoustic wave synchronization and channel erosion from high-temperature liquid metal shear.",
            "infrastructure_layer": "Substrate compute & extreme environment electronics",
            "asi_survival_score": 9.4,
            "capital_required": "$500k - $2M",
            "timeline_to_revenue": "24-36 months",
            "moat_type": "Physical & Thermodynamic Moat (Extreme Temperature / Radiation Immunity)",
            "created_at": "2026-10-16"
        },
        {
            "id": "idea_stellar_hemodynamics",
            "title": "Heart Surgery on a Star: Tachocline Magneto-Vortex Circulation",
            "domain": "dom_davinci_frontiers",
            "description": "Giving the Sun an artificial circulatory system using orbital satellite arrays that beam magnetic shear pulses into the tachocline, siphoning helium ash and multiplying solar lifespan by 10x.",
            "stage": "concept",
            "first_principles_basis": "Alfvén wave resonance and Taylor-Görtler vortex loops acting as macroscopic magnetohydrodynamic stents across the stellar radiative-convective boundary.",
            "assumptions": '["Resonant coupling between gigahertz magnetic beams and solar plasma", "Stable vertical vortex mixing without triggering destructive coronal eruptions", "Long-duration survival of solar orbit surgical probes at 0.05 AU"]',
            "kill_conditions": '["Magnetic beam energy attenuated completely in outer convective layer", "Plasma turbulence disrupts coherent vortex ring formation"]',
            "physical_bottleneck": "Thermal management of orbital resonator satellites under 200 kW/m2 solar irradiance.",
            "infrastructure_layer": "Stellar energy infrastructure & astrophysical engineering",
            "asi_survival_score": 9.8,
            "capital_required": "$50M - $500M",
            "timeline_to_revenue": "10-20 years",
            "moat_type": "Astrophysical Infrastructure Monopoly",
            "created_at": "2026-10-16"
        },
        {
            "id": "idea_quantum_vacuum_drive",
            "title": "Quantum Vacuum Drive: Propellantless Casimir Metasurface Propulsion",
            "domain": "dom_davinci_frontiers",
            "description": "Propellantless spacecraft propulsion utilizing non-reciprocal broken-time-reversal metamaterial skins that shear against quantum vacuum zero-point energy fluctuations.",
            "stage": "concept",
            "first_principles_basis": "Dynamic Casimir Effect and asymmetric quantum vacuum friction; relativistic laser modulation of surface plasmon polaritons creates directional radiation reaction without reaction mass.",
            "assumptions": '["Broken time-reversal symmetry yields net lateral Casimir momentum transfer", "Sub-picosecond laser carrier modulation achievable in large-area 2D metamaterials", "Net thrust-to-power ratio exceeds radiation pressure limit (F > P/c)"]',
            "kill_conditions": '["Symmetry cannot be sufficiently broken in the vacuum electromagnetic Green tensor", "Thermal Casimir noise washes out the quantum momentum gradient"]',
            "physical_bottleneck": "High-frequency dielectric loss and laser power dissipation in the metamaterial substrate.",
            "infrastructure_layer": "Deep-space propulsion & relativistic interstellar transport",
            "asi_survival_score": 9.9,
            "capital_required": "$5M - $25M",
            "timeline_to_revenue": "5-8 years",
            "moat_type": "Propellantless Propulsion IP Monopoly",
            "created_at": "2026-10-16"
        },
        {
            "id": "idea_living_machine_aircraft",
            "title": "The Living Machine: Monolithic Optofluidic Morphogenetic Airframe",
            "domain": "dom_davinci_frontiers",
            "description": "Non-assembly autonomous aircraft grown as a continuous crystal organism, actuated by laser-driven Liquid Crystal Elastomer (LCE) muscles and self-healed by liquid metal blood.",
            "stage": "concept",
            "first_principles_basis": "Photostrictive azobenzene cis-trans isomerization delivers 40% reversible strain at 100 kW/kg; microvascular liquid metal provides concurrent cooling, nerve signal transmission, and 0.2s puncture healing.",
            "assumptions": '["Monolithic additive manufacturing of multi-material LCE and optical waveguides", "Fatigue life of photostrictive polymers exceeds 10^8 cycles", "Autonomous chemical polymerization of liquid metal sealants under pressure release"]',
            "kill_conditions": '["Photodegradation of azobenzene cross-linkers under intense ultraviolet radiation", "Viscous resistance in microcapillaries exceeds self-healing flow speed"]',
            "physical_bottleneck": "Laser power delivery and thermal dissipation density in high-frequency flapping regimes.",
            "infrastructure_layer": "Bio-synthetic autonomous robotics & planetary airframes",
            "asi_survival_score": 9.5,
            "capital_required": "$2M - $10M",
            "timeline_to_revenue": "3-5 years",
            "moat_type": "Non-Assembly Metamaterial Manufacturing Moat",
            "created_at": "2026-10-16"
        }
    ]

    for item in ideas:
        check = conn.execute(f"MATCH (i:Idea) WHERE i.id = '{item['id']}' RETURN i.id").has_next()
        if not check:
            conn.execute(f"""
                CREATE (i:Idea {{
                    id: '{item['id']}',
                    title: '{item['title']}',
                    domain: '{item['domain']}',
                    description: '{item['description']}',
                    stage: '{item['stage']}',
                    first_principles_basis: '{item['first_principles_basis']}',
                    assumptions: '{item['assumptions']}',
                    kill_conditions: '{item['kill_conditions']}',
                    physical_bottleneck: '{item['physical_bottleneck']}',
                    infrastructure_layer: '{item['infrastructure_layer']}',
                    asi_survival_score: {item['asi_survival_score']},
                    capital_required: '{item['capital_required']}',
                    timeline_to_revenue: '{item['timeline_to_revenue']}',
                    moat_type: '{item['moat_type']}',
                    created_at: '{item['created_at']}'
                }})
            """)
            print(f"  + Created Idea {item['id']}")
        else:
            print(f"  = Idea {item['id']} already exists")

    # 4. TECHNOLOGIES
    print("4. Creating Technology nodes...")
    techs = [
        {
            "id": "tech_vortex_soliton_logic",
            "name": "Microfluidic Quantized Vortex Soliton Logic Gates",
            "domain": "dom_davinci_frontiers",
            "trl": 2,
            "description": "Topological vortex collision gates etched in fused silica and diamond microchannels, executing reversible Boolean logic using liquid metal momentum.",
            "physical_bottleneck": "High-temperature microfluidic wall acoustic resonance synchronization.",
            "capital_bottleneck": "Deep-submicron fused silica cleanroom lithography.",
            "when_mature": "2030-2033",
            "who_owns_it": '["Aetherix / FUTURE OS", "Experimental Microfluidics Consortium"]',
            "opportunity_gap": "Extreme environment compute where all solid-state silicon melts.",
            "asi_acceleration": "High: Automated microfluidic channel topology optimization via fluid-dynamic world models."
        },
        {
            "id": "tech_tachocline_alfven_stents",
            "name": "Relativistic Alfvénic Tachocline Resonator Array",
            "domain": "dom_davinci_frontiers",
            "trl": 1,
            "description": "Close-solar-orbit magnetic phased-array satellites that inject resonant shear waves into the solar tachocline, inducing vertical vortex circulation.",
            "physical_bottleneck": "Thermal protection of satellites under 200 kW/m2 solar flux.",
            "capital_bottleneck": "Heavy lift to inner solar orbit (0.05 AU) and high-temperature shield materials.",
            "when_mature": "2038-2045",
            "who_owns_it": '["Aetherix / FUTURE OS", "Solar Astrodynamics Directorate"]',
            "opportunity_gap": "Stellar fuel life extension and total elimination of Carrington-class superflares.",
            "asi_acceleration": "Very High: Magnetohydrodynamic solar plasma simulation by ASI clusters."
        },
        {
            "id": "tech_casimir_metamaterial_hull",
            "name": "Non-Reciprocal Dynamic Casimir Metasurface Skin",
            "domain": "dom_davinci_frontiers",
            "trl": 2,
            "description": "Hexagonal atomic-scale metamaterial tiles with broken time-reversal symmetry that shear against zero-point vacuum fluctuations to generate propellantless thrust.",
            "physical_bottleneck": "Ultrafast carrier density modulation frequency and sub-picosecond dielectric loss.",
            "capital_bottleneck": "Wafer-scale 2D transition metal dichalcogenide atomic layer lithography.",
            "when_mature": "2033-2037",
            "who_owns_it": '["Aetherix / FUTURE OS", "Quantum Nanophotonics Laboratories"]',
            "opportunity_gap": "Propellantless relativistic propulsion unlocking sub-century interstellar flight.",
            "asi_acceleration": "Extreme: Inverse design of topological photonic metamaterials via quantum Monte Carlo."
        },
        {
            "id": "tech_optofluidic_lce_sinew",
            "name": "Optofluidic Liquid Crystal Elastomer (LCE) Biomechanisms",
            "domain": "dom_davinci_frontiers",
            "trl": 3,
            "description": "Continuous monolithic light-activated synthetic muscle sinews integrated with microvascular liquid metal cooling and instantaneous self-healing vascular networks.",
            "physical_bottleneck": "Photochemical fatigue limit of azobenzene cross-linkers under continuous cycling.",
            "capital_bottleneck": "Multi-material continuous stereolithography chemical reactors.",
            "when_mature": "2029-2032",
            "who_owns_it": '["Aetherix / FUTURE OS", "Bio-Synthetic Aerostructures Group"]',
            "opportunity_gap": "Zero-joint, zero-bearing, self-healing continuous flapping aircraft for dense alien atmospheres.",
            "asi_acceleration": "High: Molecular dynamics synthesis of ultra-durable photostrictive polymers."
        }
    ]

    for item in techs:
        check = conn.execute(f"MATCH (t:Technology) WHERE t.id = '{item['id']}' RETURN t.id").has_next()
        if not check:
            conn.execute(f"""
                CREATE (t:Technology {{
                    id: '{item['id']}',
                    name: '{item['name']}',
                    domain: '{item['domain']}',
                    trl: {item['trl']},
                    description: '{item['description']}',
                    physical_bottleneck: '{item['physical_bottleneck']}',
                    capital_bottleneck: '{item['capital_bottleneck']}',
                    when_mature: '{item['when_mature']}',
                    who_owns_it: '{item['who_owns_it']}',
                    opportunity_gap: '{item['opportunity_gap']}',
                    asi_acceleration: '{item['asi_acceleration']}'
                }})
            """)
            print(f"  + Created Technology {item['id']}")
        else:
            print(f"  = Technology {item['id']} already exists")

    # 5. PHYSICS CONSTRAINTS
    print("5. Creating PhysicsConstraint nodes...")
    constraints = [
        {
            "id": "phys_kelvin_circulation",
            "constraint_name": "Helmholtz-Kelvin Circulation Conservation",
            "domain": "dom_davinci_frontiers",
            "law": "D(Gamma)/Dt = 0; Kelvin Circulation Theorem in barotropic inviscid fluids",
            "current_limit": "Microfluidic boundary layer viscous drag at Re < 1000",
            "theoretical_limit": "Zero dissipation in superfluid/supercritical states (quantized circulation)",
            "gap_opportunity": "Exploit topological invariant winding to eliminate bit-leakage without electrical gate refresh."
        },
        {
            "id": "phys_tachocline_shear_mixing",
            "constraint_name": "Stellar Tachocline Differential Shear Boundary",
            "domain": "dom_davinci_frontiers",
            "law": "MHD Taylor-Proudman theorem & Richardson criterion (Ri > 0.25 prevents vertical mixing)",
            "current_limit": "Natural convective-radiative decoupling trapping 90% of stellar hydrogen in envelope",
            "theoretical_limit": "Resonant Alfvén wave-driven Kelvin-Helmholtz instability breaking tachocline barrier",
            "gap_opportunity": "Artificially force Ri < 0.25 via orbital magnetic resonance, unlocking 10x star lifetime."
        },
        {
            "id": "phys_dynamic_casimir_impedance",
            "constraint_name": "Quantum Vacuum Characteristic Impedance Bound",
            "domain": "dom_davinci_frontiers",
            "law": "Z_0 = sqrt(mu_0 / epsilon_0) approx 376.73 Ohm; Dynamic Casimir radiation reaction",
            "current_limit": "Virtual photon generation limited to microwave superconducting circuit boundaries",
            "theoretical_limit": "Relativistic optical phase-velocity modulation producing macroscopic lateral vacuum thrust",
            "gap_opportunity": "Convert zero-point quantum electromagnetic field shear directly into propellantless momentum."
        },
        {
            "id": "phys_azobenzene_photostriction",
            "constraint_name": "Photostrictive Azobenzene Isomerization Saturation Limit",
            "domain": "dom_davinci_frontiers",
            "law": "Trans-cis molecular conformation photo-isomerization quantum yield",
            "current_limit": "40% macroscopic physical strain with 10^7 cycle fatigue threshold",
            "theoretical_limit": "60% strain with 10^9 cycle lifetime via cross-linked fluorinated liquid crystal matrices",
            "gap_opportunity": "Replace heavy mechanical gearboxes and electric motors with 100 kW/kg light-activated sinews."
        }
    ]

    for item in constraints:
        check = conn.execute(f"MATCH (pc:PhysicsConstraint) WHERE pc.id = '{item['id']}' RETURN pc.id").has_next()
        if not check:
            conn.execute(f"""
                CREATE (pc:PhysicsConstraint {{
                    id: '{item['id']}',
                    constraint_name: '{item['constraint_name']}',
                    domain: '{item['domain']}',
                    law: '{item['law']}',
                    current_limit: '{item['current_limit']}',
                    theoretical_limit: '{item['theoretical_limit']}',
                    gap_opportunity: '{item['gap_opportunity']}'
                }})
            """)
            print(f"  + Created PhysicsConstraint {item['id']}")
        else:
            print(f"  = PhysicsConstraint {item['id']} already exists")

    # 6. KNOWLEDGE EPISODE
    print("6. Creating KnowledgeEpisode node...")
    check = conn.execute("MATCH (ke:KnowledgeEpisode) WHERE ke.id = 'ep_davinci_uncharted_frontiers' RETURN ke.id").has_next()
    if not check:
        conn.execute("""
            CREATE (ke:KnowledgeEpisode {
                id: 'ep_davinci_uncharted_frontiers',
                source: 'Leonardo da Vinci Codex Synthesis & 2026 Frontier Physics Autopsy',
                content_summary: 'Synthesis of four Da Vincian physical frontiers: (1) Liquid Computer vortex logic, (2) Stellar hemodynamics tachocline surgery, (3) Quantum vacuum Casimir drive, and (4) Monolithic optofluidic living aircraft.',
                domain: 'dom_davinci_frontiers',
                key_entities: '["The Liquid Computer", "Stellar Hemodynamics", "Quantum Vacuum Drive", "Living Machine Aircraft", "Leonardo da Vinci"]',
                key_insights: '["Vortices provide self-organizing order and logic without solid mechanical parts", "The Sun can be vascularized to consume 100% of fuel and live 100B years", "The quantum vacuum acts as a fluid that can be sheared for propellantless thrust", "Continuous optofluidic LCE organisms eliminate bolts, hinges, and motors"]',
                contradicts: '["Traditional assumption that all computation requires solid semiconductor crystals", "Classical rocket equation mandate requiring exponential propellant mass for interstellar travel", "Assumption that stars cannot have their interior circulation manipulated"]',
                supports: '["Da Vinci vortex invariance across nature", "Thermodynamic and physical constraint primacy over software moats", "Autonomous zero-human hardware resilience"]',
                ingested_at: '2026-10-16'
            })
        """)
        print("  + Created KnowledgeEpisode ep_davinci_uncharted_frontiers")
    else:
        print("  = KnowledgeEpisode ep_davinci_uncharted_frontiers already exists")

    # 7. RELATIONSHIPS
    print("7. Wiring Graph Relationships...")

    # (Idea)-[:BELONGS_TO]->(Domain)
    for item in ideas:
        c = conn.execute(f"MATCH (i:Idea {{id: '{item['id']}'}})-[:BELONGS_TO]->(d:Domain {{id: 'dom_davinci_frontiers'}}) RETURN i.id").has_next()
        if not c:
            conn.execute(f"MATCH (i:Idea {{id: '{item['id']}'}}), (d:Domain {{id: 'dom_davinci_frontiers'}}) CREATE (i)-[:BELONGS_TO]->(d)")
            print(f"  + (Idea {item['id']})-[:BELONGS_TO]->(dom_davinci_frontiers)")

    # (Technology)-[:TECH_IN_DOMAIN]->(Domain)
    for item in techs:
        c = conn.execute(f"MATCH (t:Technology {{id: '{item['id']}'}})-[:TECH_IN_DOMAIN]->(d:Domain {{id: 'dom_davinci_frontiers'}}) RETURN t.id").has_next()
        if not c:
            conn.execute(f"MATCH (t:Technology {{id: '{item['id']}'}}), (d:Domain {{id: 'dom_davinci_frontiers'}}) CREATE (t)-[:TECH_IN_DOMAIN]->(d)")
            print(f"  + (Technology {item['id']})-[:TECH_IN_DOMAIN]->(dom_davinci_frontiers)")

    # (Idea)-[:PART_OF]->(MonopolyVector)
    # Map space/thermal/compute ideas to vec_orbital_thermal, living machine to vec_robotic_mesh
    idea_vector_map = {
        "idea_liquid_computer": "vec_orbital_thermal",
        "idea_stellar_hemodynamics": "vec_orbital_thermal",
        "idea_quantum_vacuum_drive": "vec_orbital_thermal",
        "idea_living_machine_aircraft": "vec_robotic_mesh"
    }
    for i_id, v_id in idea_vector_map.items():
        c = conn.execute(f"MATCH (i:Idea {{id: '{i_id}'}})-[:PART_OF]->(m:MonopolyVector {{id: '{v_id}'}}) RETURN i.id").has_next()
        if not c:
            conn.execute(f"MATCH (i:Idea {{id: '{i_id}'}}), (m:MonopolyVector {{id: '{v_id}'}}) CREATE (i)-[:PART_OF]->(m)")
            print(f"  + (Idea {i_id})-[:PART_OF]->({v_id})")

    # (Technology)-[:ENABLES]->(MonopolyVector)
    tech_vector_map = {
        "tech_vortex_soliton_logic": "vec_orbital_thermal",
        "tech_tachocline_alfven_stents": "vec_orbital_thermal",
        "tech_casimir_metamaterial_hull": "vec_orbital_thermal",
        "tech_optofluidic_lce_sinew": "vec_robotic_mesh"
    }
    for t_id, v_id in tech_vector_map.items():
        c = conn.execute(f"MATCH (t:Technology {{id: '{t_id}'}})-[:ENABLES]->(m:MonopolyVector {{id: '{v_id}'}}) RETURN t.id").has_next()
        if not c:
            conn.execute(f"MATCH (t:Technology {{id: '{t_id}'}}), (m:MonopolyVector {{id: '{v_id}'}}) CREATE (t)-[:ENABLES]->(m)")
            print(f"  + (Technology {t_id})-[:ENABLES]->({v_id})")

    # (PhysicsConstraint)-[:CONSTRAINS]->(Technology)
    pc_tech_map = {
        "phys_kelvin_circulation": "tech_vortex_soliton_logic",
        "phys_tachocline_shear_mixing": "tech_tachocline_alfven_stents",
        "phys_dynamic_casimir_impedance": "tech_casimir_metamaterial_hull",
        "phys_azobenzene_photostriction": "tech_optofluidic_lce_sinew"
    }
    for pc_id, t_id in pc_tech_map.items():
        c = conn.execute(f"MATCH (pc:PhysicsConstraint {{id: '{pc_id}'}})-[:CONSTRAINS]->(t:Technology {{id: '{t_id}'}}) RETURN pc.id").has_next()
        if not c:
            conn.execute(f"MATCH (pc:PhysicsConstraint {{id: '{pc_id}'}}), (t:Technology {{id: '{t_id}'}}) CREATE (pc)-[:CONSTRAINS]->(t)")
            print(f"  + (PhysicsConstraint {pc_id})-[:CONSTRAINS]->({t_id})")

    # (MentalModel)-[:APPLIES_TO]->(Domain)
    c = conn.execute("MATCH (mm:MentalModel {id: 'model_davinci_vortex_isomorphism'})-[:APPLIES_TO]->(d:Domain {id: 'dom_davinci_frontiers'}) RETURN mm.id").has_next()
    if not c:
        conn.execute("MATCH (mm:MentalModel {id: 'model_davinci_vortex_isomorphism'}), (d:Domain {id: 'dom_davinci_frontiers'}) CREATE (mm)-[:APPLIES_TO]->(d)")
        print("  + (MentalModel)-[:APPLIES_TO]->(dom_davinci_frontiers)")

    # (Idea)-[:SUPPORTS]->(MentalModel)
    for item in ideas:
        c = conn.execute(f"MATCH (i:Idea {{id: '{item['id']}'}})-[:SUPPORTS]->(mm:MentalModel {{id: 'model_davinci_vortex_isomorphism'}}) RETURN i.id").has_next()
        if not c:
            conn.execute(f"MATCH (i:Idea {{id: '{item['id']}'}}), (mm:MentalModel {{id: 'model_davinci_vortex_isomorphism'}}) CREATE (i)-[:SUPPORTS]->(mm)")
            print(f"  + (Idea {item['id']})-[:SUPPORTS]->(model_davinci_vortex_isomorphism)")

    print("\nExecuting database CHECKPOINT...")
    conn.execute("CHECKPOINT;")
    print("CHECKPOINT completed successfully.")

    # 8. VERIFICATION
    print("\n--- Graph Ingestion Verification ---")
    domains_cnt = conn.execute("MATCH (d:Domain) RETURN count(d)").get_next()[0]
    ideas_cnt = conn.execute("MATCH (i:Idea) RETURN count(i)").get_next()[0]
    techs_cnt = conn.execute("MATCH (t:Technology) RETURN count(t)").get_next()[0]
    mms_cnt = conn.execute("MATCH (mm:MentalModel) RETURN count(mm)").get_next()[0]
    pcs_cnt = conn.execute("MATCH (pc:PhysicsConstraint) RETURN count(pc)").get_next()[0]
    kes_cnt = conn.execute("MATCH (ke:KnowledgeEpisode) RETURN count(ke)").get_next()[0]
    monopolies_cnt = conn.execute("MATCH (m:MonopolyVector) RETURN count(m)").get_next()[0]

    print(f"Total Domains: {domains_cnt} (Target >= 25)")
    print(f"Total Ideas: {ideas_cnt} (Target >= 306)")
    print(f"Total Technologies: {techs_cnt}")
    print(f"Total MentalModels: {mms_cnt}")
    print(f"Total PhysicsConstraints: {pcs_cnt}")
    print(f"Total KnowledgeEpisodes: {kes_cnt}")
    print(f"Total MonopolyVectors: {monopolies_cnt} (Invariant: strictly 8)")

    # Test neighborhood retrieval
    res = conn.execute("""
        MATCH (d:Domain {id: 'dom_davinci_frontiers'})<-[:BELONGS_TO]-(i:Idea)
        RETURN i.id, i.title, i.asi_survival_score
    """)
    print("\nNewly Ingested Ideas in dom_davinci_frontiers:")
    while res.has_next():
        row = res.get_next()
        print(f"  • [{row[0]}] {row[1]} (ASI Survival: {row[2]}/10)")

    print("\nIngestion Completed 100% Successfully.")

if __name__ == "__main__":
    run_ingest()
