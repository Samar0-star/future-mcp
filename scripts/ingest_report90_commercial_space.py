#!/usr/bin/env python3
"""Ingest Report 90: Commercial Space Industrialization, In-Orbit Cryogenic Refueling,
Lunar Surface Infrastructure, and Asteroid Metallurgy (Late 2026) into KùzuDB Graph.

Nodes:
- 1 Domain: dom_commercial_space_industrialization
- 8 Technologies:
    - tech_raptor3_full_flow_staged_combustion
    - tech_cryogenic_orbital_propellant_depot
    - tech_lunar_fission_surface_power_40kwe
    - tech_regolith_microwave_sintering_landing_pad
    - tech_commercial_leo_free_flying_station
    - tech_zblan_microgravity_optical_fiber_drawing
    - tech_nea_in_situ_deep_space_refining_vestri
    - tech_optical_mining_inflatable_canopy_volatiles
- 3 New Companies (and domain link for 4 existing companies):
    - comp_lunar_outpost
    - comp_venturi_astrolab
    - comp_flawless_photonics
    (linked: comp_spacex, comp_vast_space, comp_axiom_space, comp_astroforge)
- 3 Predictions:
    - pred_starship_orbital_refueling_depot_2027
    - pred_commercial_leo_station_haven1_2027
    - pred_asteroid_in_situ_landing_vestri_2027
- 4 PhysicsConstraints:
    - phys_microgravity_cryogenic_bond_number
    - phys_stefan_boltzmann_space_radiator_sizing
    - phys_regolith_nanophase_iron_dielectric_loss
    - phys_zblan_rayleigh_benard_crystallization
- 3 Challenges:
    - chal_cryogenic_slosh_boiloff_instability
    - chal_lunar_plume_ejecta_sandblast
    - chal_asteroid_microgravity_recoil_dispersion
- 3 Constraints (Macro table):
    - "Microgravity Boil-Off & Cryogenic Slosh"
    - "Plume-Surface Vacuum Ejecta Blast"
    - "ZBLAN Convective Crystallization Barrier"
- 3 Ideas:
    - idea_autonomous_orbital_propellant_depot_tug
    - idea_mobile_microwave_regolith_paving_rover
    - idea_inspace_zblan_fiber_pulling_foundry

Preserves Invariants:
- MonopolyVectors remains strictly 8.
- Safe CHECKPOINT execution.
- Updates db_stats.json.
"""

import sys
import json
import logging
import shutil
from pathlib import Path
from datetime import datetime, timezone

ROOT_DIR = Path(".")
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import kuzu

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report90")

DB_PATH = "./asi_graph_db"

def main():
    logger.info(f"Connecting to KùzuDB at {DB_PATH} with write permissions...")
    db = kuzu.Database(DB_PATH)
    conn = kuzu.Connection(db)
    logger.info("Connected to KùzuDB successfully.")

    try:
        # 1. DOMAIN
        logger.info("--- 1. Ingesting Domain ---")
        dom_id = "dom_commercial_space_industrialization"
        check = conn.execute(f"MATCH (d:Domain {{id: '{dom_id}'}}) RETURN d.id").has_next()
        if not check:
            conn.execute("""
                CREATE (d:Domain {
                    id: 'dom_commercial_space_industrialization',
                    name: 'Commercial Space Industrialization, Orbital Refueling & Off-World Metallurgy',
                    current_state_2026: 'Starship V3 flight testing and in-orbit cryogenic propellant transfer demonstrations; Artemis commercial lunar terrain vehicles (LTV) downselection; Vast Haven-1 station integration for Falcon 9 launch; NASA/DOE 40 kWe nuclear micro-reactor designs; and AstroForge deep-space asteroid landing mission (Vestri).',
                    physical_constraints: '["Bond Number & Microgravity Cryogenic Fluid Separation", "Stefan-Boltzmann Radiative Space Heat Rejection Limit", "Plume-Surface Interaction Hypervelocity Ejecta Blast", "Rayleigh-Benard Convection & ZBLAN Micro-Crystallization"]',
                    capital_constraints: '["Starbase multi-billion dollar launch tower infrastructure CapEx", "HALEU nuclear fuel enrichment availability", "Commercial space station CapEx vs long-term commercial utilization revenue", "Interplanetary deep-space mission transit cycle investment horizon"]',
                    key_players: '["SpaceX", "Vast Space", "Axiom Space", "AstroForge", "Lunar Outpost", "Venturi Astrolab", "Flawless Photonics", "NASA / DOE"]',
                    prediction_2030: 'First commercial zero-boil-off orbital propellant depot operational with regular Starship V3 tanker flights; commercial lunar landing pad sintered; Vast Haven-2 and Axiom autonomous stations operational; first commercial platinum group metal returned from near-Earth asteroid.',
                    prediction_2035: 'Over 100,000 metric tons of bulk propellant and structural steel refined off-world annually; megawatt-scale lunar nuclear power grid; routine space-manufactured ZBLAN optical fiber supplying global telecom backbones.',
                    prediction_2040: 'Self-sustaining industrial orbital and lunar economy with zero reliance on terrestrial structural mass; multi-kilometer Dyson swarm precursor mirrors fabricated from asteroid nickel-iron.',
                    asi_impact: 'Provides physical superintelligence with mass-unconstrained compute fabrics, off-world energy harvesting (space-based solar and asteroid metallurgy), and multi-planetary existential redundancy.',
                    opportunity_windows: '["Orbital cryogenic zero-boil-off propellant storage and quick-disconnect couplings", "Autonomous 2.45 GHz microwave regolith sintering rovers for lunar landing pads", "Microgravity ZBLAN optical fiber drawing and GaN semiconductor crystal growth", "In-situ Mond carbonyl vapor-phase asteroid metal powder extraction"]',
                    dead_zones: '["Expendable single-use launch vehicles", "Terrestrial-mass-dependent lunar base construction", "Small-scale chemical battery storage for 14-day lunar nights", "Uncoated manual mining on tumbling microgravity asteroids"]'
                })
            """)
            logger.info(f"Created Domain: {dom_id}")
        else:
            logger.info(f"Domain already exists: {dom_id}")

        # 2. TECHNOLOGIES
        logger.info("--- 2. Ingesting Technologies ---")
        technologies = [
            {
                "id": "tech_raptor3_full_flow_staged_combustion",
                "name": "Raptor 3 Monolithic Full-Flow Staged Combustion Engine",
                "domain": "dom_commercial_space_industrialization",
                "trl": 8,
                "description": "350 bar chamber pressure, 280 tf sea-level thrust full-flow staged combustion methane-LOX engine with integrated additively manufactured cooling channels eliminating external plumbing and heat shields (TWR 184).",
                "physical_bottleneck": "Hot-gas oxygen-rich and fuel-rich turbopump impeller metallurgy under 350 bar oxidizing and carburizing environments.",
                "capital_bottleneck": "Large-scale laser powder bed fusion (LPBF) additive manufacturing machines and automated test stand firing throughput.",
                "when_mature": "2026",
                "who_owns_it": "SpaceX",
                "opportunity_gap": "Powers Starship V3 with 100-150 ton reusable payload capacity at marginal launch costs under $200/kg.",
                "asi_acceleration": "High — establishes low-cost heavy logistics rail to orbit and deep space."
            },
            {
                "id": "tech_cryogenic_orbital_propellant_depot",
                "name": "Microgravity Cryogenic LOX/LCH4 Fluid Transfer & Zero-Boil-Off Depot",
                "domain": "dom_commercial_space_industrialization",
                "trl": 7,
                "description": "In-orbit transfer of hundreds of tons of densified liquid oxygen and methane via ullage settling acceleration, screen-channel liquid acquisition devices, hermaphroditic quick-disconnect couplings, and active pulse-tube cryocoolers.",
                "physical_bottleneck": "Low-gravity liquid-vapor phase separation (Bond number Bo << 1) and parasitic radiative heat leaks.",
                "capital_bottleneck": "Multi-vehicle orbital flight demonstration campaigns and cryogenic vacuum test chambers.",
                "when_mature": "2027",
                "who_owns_it": "SpaceX / NASA / Future OS",
                "opportunity_gap": "Decouples payload mass from Earth launch limits, enabling multi-hundred-ton payloads to lunar surface and Mars.",
                "asi_acceleration": "Foundational — fuels autonomous interplanetary fleets and orbital megastructure staging."
            },
            {
                "id": "tech_lunar_fission_surface_power_40kwe",
                "name": "40 kWe HALEU Closed Brayton Lunar Fission Surface Power System",
                "domain": "dom_commercial_space_industrialization",
                "trl": 6,
                "description": "10-year design life 40 kWe nuclear micro-reactor utilizing 19.75% HALEU fuel, liquid NaK heat pipes, Closed Brayton Cycle He-Xe gas turbines, and deployable carbon-composite radiators (<6,000 kg dry mass).",
                "physical_bottleneck": "Stefan-Boltzmann space radiative heat rejection sizing and high-temperature radiation damage in reactor core materials.",
                "capital_bottleneck": "HALEU domestic enrichment infrastructure and terrestrial nuclear launch safety licensing.",
                "when_mature": "2028",
                "who_owns_it": "NASA / DOE / Lockheed Martin / Westinghouse / IX (Intuitive Machines & X-energy)",
                "opportunity_gap": "Provides continuous, non-intermittent baseload power surviving the 14-day lunar night and permanently shadowed craters.",
                "asi_acceleration": "High — powers autonomous lunar robotic mining, communications hubs, and propellant factories."
            },
            {
                "id": "tech_regolith_microwave_sintering_landing_pad",
                "name": "2.45 GHz Nanophase-Iron Coupled Regolith Microwave Sintering System",
                "domain": "dom_commercial_space_industrialization",
                "trl": 6,
                "description": "Autonomous robotic mobile paver exploiting dielectric loss coupling with native nanophase iron (np-Fe0) and ilmenite to trigger thermal runaway and melt lunar regolith at 1,200°C into high-strength vitrified basalt landing pads (>80 MPa).",
                "physical_bottleneck": "Non-uniform dielectric permittivity depth gradients and thermal cracking during cooling in lunar vacuum.",
                "capital_bottleneck": "Space-qualified high-power 2.45 GHz magnetron/solid-state RF amplifiers and lunar surface mobility integration.",
                "when_mature": "2028",
                "who_owns_it": "Lunar Outpost / NASA / Academic ISRU Consortia",
                "opportunity_gap": "Completely eliminates destructive plume-surface rocket exhaust blast ejecta (1-3 km/s) scouring lunar base assets.",
                "asi_acceleration": "High — secures durable physical infrastructure for heavy-lift Starship landing nodes."
            },
            {
                "id": "tech_commercial_leo_free_flying_station",
                "name": "Modular Autonomous Commercial LEO Station Architecture (Haven-1 / Haven-2)",
                "domain": "dom_commercial_space_industrialization",
                "trl": 7,
                "description": "Single-launch and modular commercial astronaut habitats featuring spin-stabilized artificial gravity demonstrations (0.1-0.3g), international docking systems, and high-power microgravity manufacturing bays.",
                "physical_bottleneck": "Atmospheric drag orbital decay compensation, micrometeorite/orbital debris (MMOD) shielding, and internal environmental life support closed-loop efficiency.",
                "capital_bottleneck": "Private flight vehicle construction, crew training, and SpaceX Dragon mission launch contracts.",
                "when_mature": "2027",
                "who_owns_it": "Vast Space / Axiom Space",
                "opportunity_gap": "Replaces retiring International Space Station with low-cost commercial research and orbital manufacturing habitats.",
                "asi_acceleration": "Medium — provides testbed for autonomous orbital laboratories and off-world life-support robotics."
            },
            {
                "id": "tech_zblan_microgravity_optical_fiber_drawing",
                "name": "Convection-Free Heavy Metal Fluoride (ZBLAN) Space-Drawn Optical Fiber",
                "domain": "dom_commercial_space_industrialization",
                "trl": 7,
                "description": "Microgravity optical fiber pulling of ZrF4-BaF2-LaF3-AlF3-NaF glass suppressing buoyancy-driven convection and micro-crystallite nucleation, achieving theoretical attenuation <0.001 dB/km and 80% higher tensile strength.",
                "physical_bottleneck": "Preform purity limits from trace transition metal contaminants and automated vacuum draw speed regulation.",
                "capital_bottleneck": "Miniaturized space-certified glovebox drawing hardware and pressurized downmass return capsule capacity.",
                "when_mature": "2026",
                "who_owns_it": "Flawless Photonics / FOMS / Fiberlabs",
                "opportunity_gap": "Unlocks $10,000+/kg high-margin commercial space manufacturing product that obsoletes silica fiber across transoceanic telecom trunks.",
                "asi_acceleration": "High — expands global ultra-low-loss fiber bandwidth for distributed planetary AI compute."
            },
            {
                "id": "tech_nea_in_situ_deep_space_refining_vestri",
                "name": "Deep-Space Asteroid Touchdown & In-Situ Metallurgical Assay (Vestri Architecture)",
                "domain": "dom_commercial_space_industrialization",
                "trl": 6,
                "description": "200 kg deep-space commercial exploration spacecraft executing autonomous optical navigation, proximity operations, soft touchdown, and vacuum thermal metallurgical extraction on near-Earth metallic asteroids.",
                "physical_bottleneck": "Microgravity anchoring in near-zero-g rubble piles, reaction torque management, and autonomous deep-space comms delay (10-30 min light time).",
                "capital_bottleneck": "Deep-space rideshare launches, high-reliability radiation-hardened avionics, and multi-year mission runway.",
                "when_mature": "2026",
                "who_owns_it": "AstroForge Inc",
                "opportunity_gap": "Validates first commercial extraction of platinum-group metals (PGMs) and structural nickel-iron outside the Earth-Moon system.",
                "asi_acceleration": "Foundational — establishes resource supply chains for off-world Dyson swarm fabrication."
            },
            {
                "id": "tech_optical_mining_inflatable_canopy_volatiles",
                "name": "Concentrated Solar Optical Asteroid Volatile Dehydroxylation & Canopy Trapping",
                "domain": "dom_commercial_space_industrialization",
                "trl": 6,
                "description": "High-temperature polymer inflatable canopy enclosing carbonaceous asteroids, using 1,000x concentrated solar thermal flux to induce thermal spallation and flash-sublimate 8-20 wt% bound water from serpentine silicates into cold-trap condensers.",
                "physical_bottleneck": "Optical window dust coating from volatile outgassing and erratic asteroid tumbling dynamics inside canopy.",
                "capital_bottleneck": "Ultra-thin high-temperature polymer membrane manufacturing and deep-space capture deployment tests.",
                "when_mature": "2027",
                "who_owns_it": "TransAstra Corporation / Colorado School of Mines",
                "opportunity_gap": "Produces off-world water and cryogenic propellants at <$300/kg in LEO/EML-1, cutting deep-space mission launch mass by 80%.",
                "asi_acceleration": "High — fuels automated interplanetary mining fleets and orbital logistics depots."
            }
        ]

        for t in technologies:
            check = conn.execute(f"MATCH (tech:Technology {{id: '{t['id']}'}}) RETURN tech.id").has_next()
            if not check:
                q = """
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
                conn.execute(q, t)
                logger.info(f"Created Technology: {t['id']}")
            else:
                logger.info(f"Technology already exists: {t['id']}")

        # 3. COMPANIES
        logger.info("--- 3. Ingesting Companies ---")
        new_companies = [
            {
                "id": "comp_lunar_outpost",
                "name": "Lunar Outpost Inc",
                "domain": "dom_commercial_space_industrialization",
                "vision": "Enable sustainable lunar industrial infrastructure via autonomous planetary rovers and mobility services.",
                "infrastructure_layer": "Surface Logistics & Robotic Mobility",
                "monopoly_vector": "vec_robotic_mesh",
                "moat_type": "NASA LTVS Lunar Dawn Flight Contract + Extreme Cold Mobility Avionics IP",
                "founder_leverage": "High — leading autonomous mobility provider partnering with GM, Goodyear, and Leidos.",
                "terafab_relationship": "Robotic Infrastructure — deploys mobile sensor and manipulation nodes for off-world extraction.",
                "capital_path": "Venture funding ($50M+ raised) and multi-hundred-million-dollar NASA commercial service task orders.",
                "asi_survival": "High — establishes resilient planetary mobility networks for autonomous resource gathering.",
                "created_at": "2026-10"
            },
            {
                "id": "comp_venturi_astrolab",
                "name": "Venturi Astrolab",
                "domain": "dom_commercial_space_industrialization",
                "vision": "Provide standardized, heavy-utility planetary rover platforms (FLEX) for commercial and crewed surface logistics.",
                "infrastructure_layer": "Heavy Planetary Mobility & Payload Handling",
                "monopoly_vector": "vec_robotic_mesh",
                "moat_type": "FLEX Modular Payload Architecture + Venturi Electric Powertrain & Extreme Battery IP",
                "founder_leverage": "Medium — veteran NASA JPL and SpaceX robotic engineering leadership.",
                "terafab_relationship": "Physical Transport — moves multi-ton cargo pallets and micro-reactors across lunar terrain.",
                "capital_path": "Private aerospace capital, commercial payload reservations, and NASA LTVS awards.",
                "asi_survival": "High — critical physical freight layer for extraterrestrial industrial nodes.",
                "created_at": "2026-10"
            },
            {
                "id": "comp_flawless_photonics",
                "name": "Flawless Photonics Inc",
                "domain": "dom_commercial_space_industrialization",
                "vision": "Commercialize microgravity-manufactured optical materials, setting the global standard for low-loss ZBLAN fiber.",
                "infrastructure_layer": "Orbital Advanced Materials Manufacturing",
                "monopoly_vector": "vec_cpo_optical_interconnect",
                "moat_type": "Automated Microgravity Fiber Drawing Patents + ISS Flight Heritage (>12 km drawn)",
                "founder_leverage": "High — lean specialized photonics engineering team with commercial space access agreements.",
                "terafab_relationship": "Optical Compute Interconnects — supplies ultra-low-loss fiber for planetary and datacenter interconnects.",
                "capital_path": "Seed/Series A venture backing and commercial fiber pre-orders from telecommunications consortia.",
                "asi_survival": "High — manufactures foundational optical conduits that break terrestrial attenuation limits.",
                "created_at": "2026-10"
            }
        ]

        for c in new_companies:
            check = conn.execute(f"MATCH (comp:Company {{id: '{c['id']}'}}) RETURN comp.id").has_next()
            if not check:
                q = """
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
                conn.execute(q, c)
                logger.info(f"Created Company: {c['id']}")
            else:
                logger.info(f"Company already exists: {c['id']}")

        # 4. PREDICTIONS
        logger.info("--- 4. Ingesting Predictions ---")
        predictions = [
            {
                "id": "pred_starship_orbital_refueling_depot_2027",
                "claim": "SpaceX will demonstrate full-scale ship-to-ship cryogenic propellant transfer in LEO and deploy the first commercial orbital propellant depot by late 2026/early 2027, validating the core Artemis HLS refueling architecture.",
                "domain": "dom_commercial_space_industrialization",
                "confidence": 0.92,
                "timeframe": "2026-2027",
                "evidence_for": "Successful internal tank-to-tank LOX transfer on Starship Flight 3; Raptor 3 mass production at Starfactory; NASA Artemis III contract milestone validation.",
                "evidence_against": "FAA environmental review cadence; cryogenic slosh boil-off thermal management complexity.",
                "resolved": False,
                "resolution": "",
                "resolution_date": "",
                "created_at": "2026-10"
            },
            {
                "id": "pred_commercial_leo_station_haven1_2027",
                "claim": "Vast Space will successfully launch and commission Haven-1 on a Falcon 9 by Q1 2027, docking the Vast-1 crewed Dragon mission as the first private free-flying commercial space station in human history.",
                "domain": "dom_commercial_space_industrialization",
                "confidence": 0.88,
                "timeframe": "2027",
                "evidence_for": "Hardware qualification completed late 2026; SpaceX launch manifest finalized; Falcon 9 high launch reliability.",
                "evidence_against": "Commercial astronaut training delays; life support integration testing anomalies.",
                "resolved": False,
                "resolution": "",
                "resolution_date": "",
                "created_at": "2026-10"
            },
            {
                "id": "pred_asteroid_in_situ_landing_vestri_2027",
                "claim": "AstroForge will achieve the first commercial soft touchdown on a near-Earth metallic asteroid with its Vestri spacecraft by 2027, returning spectroscopic assay data of platinum-group metal concentrations.",
                "domain": "dom_commercial_space_industrialization",
                "confidence": 0.75,
                "timeframe": "2026-2027",
                "evidence_for": "Vestri ~200kg spacecraft integration incorporating Odin telemetry lessons; commercial electric propulsion maturity.",
                "evidence_against": "High deep-space navigation risks; microgravity anchoring challenges on uncharacterized asteroid surfaces.",
                "resolved": False,
                "resolution": "",
                "resolution_date": "",
                "created_at": "2026-10"
            }
        ]

        for p in predictions:
            check = conn.execute(f"MATCH (pred:Prediction {{id: '{p['id']}'}}) RETURN pred.id").has_next()
            if not check:
                q = """
                    CREATE (pred:Prediction {
                        id: $id,
                        claim: $claim,
                        domain: $domain,
                        confidence: $confidence,
                        timeframe: $timeframe,
                        evidence_for: $evidence_for,
                        evidence_against: $evidence_against,
                        resolved: $resolved,
                        resolution: $resolution,
                        resolution_date: $resolution_date,
                        created_at: $created_at
                    })
                """
                conn.execute(q, p)
                logger.info(f"Created Prediction: {p['id']}")
            else:
                logger.info(f"Prediction already exists: {p['id']}")

        # 5. PHYSICS CONSTRAINTS
        logger.info("--- 5. Ingesting Physics Constraints ---")
        physics_constraints = [
            {
                "id": "phys_microgravity_cryogenic_bond_number",
                "constraint_name": "Bond Number Microgravity Surface Tension & Pump Cavitation Limit",
                "domain": "dom_commercial_space_industrialization",
                "law": "Bond Number Scaling: Bo = (rho * a * L^2) / sigma; liquid settling requires Bo > 10^3 to avoid surface tension droplet frothing and pump cavitation.",
                "current_limit": "In free-fall orbital drift (Bo << 1), liquid propellants wet tank walls unpredictably, causing vapor ingestion into cryogenic turbopumps.",
                "theoretical_limit": "Continuous low-thrust ullage burns (0.01-0.05 m/s2) and capillary screen channel liquid acquisition devices (LADs) enforce deterministic phase separation.",
                "gap_opportunity": "Automated orbital propellant transfer manifolds and bubble-free zero-leak quick-disconnect couplings."
            },
            {
                "id": "phys_stefan_boltzmann_space_radiator_sizing",
                "constraint_name": "Stefan-Boltzmann T^4 Vacuum Thermal Rejection Area Scaling",
                "domain": "dom_commercial_space_industrialization",
                "law": "Stefan-Boltzmann Radiative Rejection: Q_dot = epsilon * sigma * A * (T_rad^4 - T_space^4); radiator area scales inversely with T^4.",
                "current_limit": "Low-temperature waste heat rejection (e.g. from 90K cryocoolers or 300K habitat electronics) requires enormous radiator surface areas per kilowatt rejected.",
                "theoretical_limit": "High-temperature Closed Brayton cycles (500-600K rejection) and deployable carbon-composite potassium heat-pipe radiators maximize specific heat rejection (W/kg).",
                "gap_opportunity": "Multi-kilowatt deployable heat-pipe radiator wings for lunar nuclear reactors and orbital compute datacenters."
            },
            {
                "id": "phys_regolith_nanophase_iron_dielectric_loss",
                "constraint_name": "Maxwell-Wagner Dielectric Loss & Thermal Runaway in Regolith Sintering",
                "domain": "dom_commercial_space_industrialization",
                "law": "Volumetric Microwave Heating: P_v = 2 * pi * f * epsilon_0 * epsilon_r'' * |E|^2; loss factor epsilon_r'' spikes exponentially above 800°C.",
                "current_limit": "Poor cold thermal conductivity of loose lunar dust (k ~ 0.002 W/m-K in vacuum) impedes uniform heating using conductive or convective methods.",
                "theoretical_limit": "2.45 GHz microwave radiation directly excites nanophase iron (np-Fe0) inclusions, achieving volumetric thermal runaway and melting basalt regolith at 1,200°C.",
                "gap_opportunity": "Autonomous microwave paver rovers constructing blast-proof vitrified lunar landing pads (>80 MPa compressive strength) without terrestrial binders."
            },
            {
                "id": "phys_zblan_rayleigh_benard_crystallization",
                "constraint_name": "Rayleigh-Benard Convection Suppression & Glass Crystallization Kinetics",
                "domain": "dom_commercial_space_industrialization",
                "law": "Rayleigh Number Convective Threshold: Ra = (g * beta * Delta-T * L^3) / (nu * alpha); buoyancy convection requires Ra > 1,708.",
                "current_limit": "Under 1g, draw-temperature convection induces shear-driven nucleation of beta-BaZrF6 micro-crystallites, degrading ZBLAN fiber loss to 1.0 dB/km.",
                "theoretical_limit": "In orbital microgravity (g ~ 10^-5 g0), Ra << 1 suppresses convection completely, unlocking theoretical ZBLAN minimum attenuation <0.001 dB/km.",
                "gap_opportunity": "Space-manufactured heavy metal fluoride optical fibers delivering 100x lower attenuation than terrestrial silica for global optical trunks."
            }
        ]

        for pc in physics_constraints:
            check = conn.execute(f"MATCH (c:PhysicsConstraint {{id: '{pc['id']}'}}) RETURN c.id").has_next()
            if not check:
                q = """
                    CREATE (c:PhysicsConstraint {
                        id: $id,
                        constraint_name: $constraint_name,
                        domain: $domain,
                        law: $law,
                        current_limit: $current_limit,
                        theoretical_limit: $theoretical_limit,
                        gap_opportunity: $gap_opportunity
                    })
                """
                conn.execute(q, pc)
                logger.info(f"Created PhysicsConstraint: {pc['id']}")
            else:
                logger.info(f"PhysicsConstraint already exists: {pc['id']}")

        # 6. CHALLENGES
        logger.info("--- 6. Ingesting Challenges ---")
        challenges = [
            {
                "id": "chal_cryogenic_slosh_boiloff_instability",
                "target": "idea_autonomous_orbital_propellant_depot_tug",
                "challenge_type": "Thermodynamic Phase Instability",
                "steel_man": "Orbital cryogenic propellant depots will experience catastrophic boil-off pressure spikes or liquid slosh detachment during uncoordinated docking operations.",
                "destruction_argument": "Active pulse-tube cryocoolers with multi-layer insulation and continuous low-g RCS settling enforce deterministic hydrostatic stability and zero boil-off mass loss.",
                "severity": 8,
                "survival_condition": "Demonstrate closed-loop reliquefaction and zero propellant mass loss over a continuous 30-day LEO orbital depot loiter test."
            },
            {
                "id": "chal_lunar_plume_ejecta_sandblast",
                "target": "idea_mobile_microwave_regolith_paving_rover",
                "challenge_type": "Gas-Dynamic Structural Abrasion",
                "steel_man": "Multi-engine rocket exhaust plumes from 100-ton landers will scour regolith and blast abrasive hypervelocity particles (1-3 km/s) across lunar surface infrastructure.",
                "destruction_argument": "Pre-landing deployment of 2.45 GHz microwave sintered interlocking paver pads (>80 MPa compressive strength) eliminates loose dust scour and suppresses ejecta velocity.",
                "severity": 9,
                "survival_condition": "Autonomous robotic construction of a 50-meter diameter sintered basalt pad prior to crewed Starship HLS touchdown."
            },
            {
                "id": "chal_asteroid_microgravity_recoil_dispersion",
                "target": "idea_inspace_zblan_fiber_pulling_foundry",
                "challenge_type": "Microgravity Mechanical Interaction",
                "steel_man": "Mechanical contact, drilling, or thermal spallation on rubble-pile asteroids will induce spacecraft rebound and generate dense particulate clouds that obscure optics.",
                "destruction_argument": "Non-contact optical mining inside high-strength containment canopies and cold-gas electrostatic dust collection isolate reaction dynamics from the spacecraft bus.",
                "severity": 8,
                "survival_condition": "Vestri executes proximity hover and sample contact with autonomous reaction-wheel torque cancellation and clean optical return."
            }
        ]

        for ch in challenges:
            check = conn.execute(f"MATCH (chal:Challenge {{id: '{ch['id']}'}}) RETURN chal.id").has_next()
            if not check:
                q = """
                    CREATE (chal:Challenge {
                        id: $id,
                        target: $target,
                        challenge_type: $challenge_type,
                        steel_man: $steel_man,
                        destruction_argument: $destruction_argument,
                        severity: $severity,
                        survival_condition: $survival_condition
                    })
                """
                conn.execute(q, ch)
                logger.info(f"Created Challenge: {ch['id']}")
            else:
                logger.info(f"Challenge already exists: {ch['id']}")

        # 7. MACRO CONSTRAINTS (Table Constraint)
        logger.info("--- 7. Ingesting Macro Constraints ---")
        macro_constraints = [
            ("Microgravity Boil-Off & Cryogenic Slosh", "Thermodynamics"),
            ("Plume-Surface Vacuum Ejecta Blast", "Fluid Dynamics"),
            ("ZBLAN Convective Crystallization Barrier", "Materials Science")
        ]
        for name, dom in macro_constraints:
            check = conn.execute(f"MATCH (c:Constraint {{name: '{name}'}}) RETURN c.name").has_next()
            if not check:
                conn.execute(f"CREATE (c:Constraint {{name: '{name}', domain: '{dom}'}})")
                logger.info(f"Created Macro Constraint: {name}")
            else:
                logger.info(f"Macro Constraint already exists: {name}")

        # 8. IDEAS
        logger.info("--- 8. Ingesting Ideas ---")
        ideas = [
            {
                "id": "idea_autonomous_orbital_propellant_depot_tug",
                "title": "Starship V3-Derived Autonomous LEO Cryogenic Propellant Depot & Trans-Lunar Tug",
                "domain": "dom_commercial_space_industrialization",
                "description": "Dedicated 1,200-ton capacity orbital LOX/LCH4 propellant depot equipped with 8 kWe pulse-tube cryocoolers, 80-layer MLI sunshields, and automated hermaphroditic quick-disconnect booms for high-cadence refueling of deep-space stages.",
                "stage": "Engineering Architecture",
                "first_principles_basis": "Decouples trans-lunar and trans-Mars payloads from single-launch limits; active cryocooling operates at COP 0.12, maintaining zero boil-off using 3.5 kWe continuous power.",
                "assumptions": "Starship V3 tanker flights achieve marginal cost <$20M per flight; docking alignment precision <5mm in LEO.",
                "kill_conditions": "Thermal short-circuit through structural mounts causes boil-off rates exceeding cryocooler liquefaction capacity.",
                "physical_bottleneck": "Microgravity liquid-vapor phase boundary maintenance during unmanned tanker docking impacts.",
                "infrastructure_layer": "Orbital Propellant Logistics & Fuel Depots",
                "asi_survival_score": 9.7,
                "capital_required": "$150M (depot flight article and cryogenic qualification)",
                "timeline_to_revenue": "2-3 years",
                "moat_type": "Zero-Boil-Off Cryogenic Fluid Coupling Patents + Starship Docking Standard",
                "created_at": "2026-10"
            },
            {
                "id": "idea_mobile_microwave_regolith_paving_rover",
                "title": "Autonomous 2.45 GHz Microwave Regolith Sintering Lunar Landing Pad Paver",
                "domain": "dom_commercial_space_industrialization",
                "description": "Robotic tracked rover deploying a 15 kW 2.45 GHz microwave horn antenna that couples with native nanophase iron to melt lunar regolith into interlocking 80 MPa vitrified basalt landing pads at 2 m2/hour.",
                "stage": "Prototype Design",
                "first_principles_basis": "Regolith dielectric loss factor epsilon'' spikes non-linearly above 800°C due to superparamagnetic np-Fe0 inclusions, allowing direct volumetric melting without imported chemical binders.",
                "assumptions": "Lunar South Pole surface soil contains >0.5 wt% nanophase metallic iron in agglutinitic fractions.",
                "kill_conditions": "Thermal shock cracking along paver boundaries during extreme lunar night thermal contraction (-180°C to +120°C).",
                "physical_bottleneck": "RF magnetron heat dissipation in lunar vacuum and cathode lifetime under continuous operation.",
                "infrastructure_layer": "Off-World Civil Infrastructure & Pad Construction",
                "asi_survival_score": 9.5,
                "capital_required": "$45M (lunar qualification rover and microwave horn assembly)",
                "timeline_to_revenue": "3-5 years",
                "moat_type": "Dielectric Microwave Thermal Runaway Control Algorithms + Basalt Paver Geometry IP",
                "created_at": "2026-10"
            },
            {
                "id": "idea_inspace_zblan_fiber_pulling_foundry",
                "title": "Autonomous Orbital High-Purity ZBLAN Optical Fiber Pulling Facility",
                "domain": "dom_commercial_space_industrialization",
                "description": "Pressurized orbital manufacturing module hosted on commercial stations (Haven-1/Axiom) pulling continuous 100-kilometer spools of ultra-low-loss (<0.001 dB/km) ZBLAN fiber in microgravity with targeted cargo downmass return.",
                "stage": "Commercial Scaling",
                "first_principles_basis": "Suppression of buoyancy-driven Rayleigh-Bénard convection (Ra << 1,708) in microgravity eliminates micro-crystallite scattering defects, enabling theoretical minimum fluoride glass attenuation.",
                "assumptions": "Terrestrial telecommunications carriers pay $20,000/km for transoceanic subsea repeaterless fiber; regular downmass capsule recovery costs <$2,000/kg.",
                "kill_conditions": "Trace iron/nickel impurities in fluoride chemical precursors limit attenuation above 0.05 dB/km regardless of microgravity.",
                "physical_bottleneck": "Preform raw material purification to sub-ppb transition metal impurity levels.",
                "infrastructure_layer": "In-Space Advanced Materials Manufacturing",
                "asi_survival_score": 9.6,
                "capital_required": "$30M (space-qualified multi-spool automated drawing rack and preform supply)",
                "timeline_to_revenue": "1-2 years",
                "moat_type": "Microgravity Draw Speed/Tension Feedback Control IP + Preform Extrusion Patents",
                "created_at": "2026-10"
            }
        ]

        for idea in ideas:
            check = conn.execute(f"MATCH (i:Idea {{id: '{idea['id']}'}}) RETURN i.id").has_next()
            if not check:
                q = """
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
                conn.execute(q, idea)
                logger.info(f"Created Idea: {idea['id']}")
            else:
                logger.info(f"Idea already exists: {idea['id']}")

        # 9. RELATIONSHIPS
        logger.info("--- 9. Wiring Graph Relationships ---")

        # A. (Idea)-[:BELONGS_TO]->(Domain)
        for item in ideas:
            c = conn.execute(f"MATCH (i:Idea {{id: '{item['id']}'}})-[:BELONGS_TO]->(d:Domain {{id: '{dom_id}'}}) RETURN i.id").has_next()
            if not c:
                conn.execute(f"MATCH (i:Idea {{id: '{item['id']}'}}), (d:Domain {{id: '{dom_id}'}}) CREATE (i)-[:BELONGS_TO]->(d)")
                logger.info(f"Wired BELONGS_TO: {item['id']} -> {dom_id}")

        # B. (Technology)-[:TECH_IN_DOMAIN]->(Domain)
        for item in technologies:
            c = conn.execute(f"MATCH (t:Technology {{id: '{item['id']}'}})-[:TECH_IN_DOMAIN]->(d:Domain {{id: '{dom_id}'}}) RETURN t.id").has_next()
            if not c:
                conn.execute(f"MATCH (t:Technology {{id: '{item['id']}'}}), (d:Domain {{id: '{dom_id}'}}) CREATE (t)-[:TECH_IN_DOMAIN]->(d)")
                logger.info(f"Wired TECH_IN_DOMAIN: {item['id']} -> {dom_id}")

        # C. (Company)-[:COMP_IN_DOMAIN]->(Domain)
        all_comps = ["comp_lunar_outpost", "comp_venturi_astrolab", "comp_flawless_photonics",
                     "comp_spacex", "comp_vast_space", "comp_axiom_space", "comp_astroforge"]
        for comp in all_comps:
            c = conn.execute(f"MATCH (comp:Company {{id: '{comp}'}})-[:COMP_IN_DOMAIN]->(d:Domain {{id: '{dom_id}'}}) RETURN comp.id").has_next()
            if not c:
                conn.execute(f"MATCH (comp:Company {{id: '{comp}'}}), (d:Domain {{id: '{dom_id}'}}) CREATE (comp)-[:COMP_IN_DOMAIN]->(d)")
                logger.info(f"Wired COMP_IN_DOMAIN: {comp} -> {dom_id}")

        # D. (Company)-[:COMP_BUILDS_TECH]->(Technology)
        comp_tech_pairs = [
            ("comp_spacex", "tech_raptor3_full_flow_staged_combustion"),
            ("comp_spacex", "tech_cryogenic_orbital_propellant_depot"),
            ("comp_vast_space", "tech_commercial_leo_free_flying_station"),
            ("comp_axiom_space", "tech_commercial_leo_free_flying_station"),
            ("comp_flawless_photonics", "tech_zblan_microgravity_optical_fiber_drawing"),
            ("comp_lunar_outpost", "tech_regolith_microwave_sintering_landing_pad"),
            ("comp_astroforge", "tech_nea_in_situ_deep_space_refining_vestri")
        ]
        for comp, tech in comp_tech_pairs:
            c = conn.execute(f"MATCH (c:Company {{id: '{comp}'}})-[:COMP_BUILDS_TECH]->(t:Technology {{id: '{tech}'}}) RETURN c.id").has_next()
            if not c:
                conn.execute(f"MATCH (c:Company {{id: '{comp}'}}), (t:Technology {{id: '{tech}'}}) CREATE (c)-[:COMP_BUILDS_TECH]->(t)")
                logger.info(f"Wired COMP_BUILDS_TECH: {comp} -> {tech}")

        # E. (Prediction)-[:PRED_IN_DOMAIN]->(Domain)
        for p in predictions:
            c = conn.execute(f"MATCH (p:Prediction {{id: '{p['id']}'}})-[:PRED_IN_DOMAIN]->(d:Domain {{id: '{dom_id}'}}) RETURN p.id").has_next()
            if not c:
                conn.execute(f"MATCH (p:Prediction {{id: '{p['id']}'}}), (d:Domain {{id: '{dom_id}'}}) CREATE (p)-[:PRED_IN_DOMAIN]->(d)")
                logger.info(f"Wired PRED_IN_DOMAIN: {p['id']} -> {dom_id}")

        # F. (PhysicsConstraint)-[:CONSTRAINS]->(Technology)
        pc_tech_map = [
            ("phys_microgravity_cryogenic_bond_number", "tech_cryogenic_orbital_propellant_depot"),
            ("phys_stefan_boltzmann_space_radiator_sizing", "tech_lunar_fission_surface_power_40kwe"),
            ("phys_regolith_nanophase_iron_dielectric_loss", "tech_regolith_microwave_sintering_landing_pad"),
            ("phys_zblan_rayleigh_benard_crystallization", "tech_zblan_microgravity_optical_fiber_drawing")
        ]
        for pc_id, t_id in pc_tech_map:
            c = conn.execute(f"MATCH (pc:PhysicsConstraint {{id: '{pc_id}'}})-[:CONSTRAINS]->(t:Technology {{id: '{t_id}'}}) RETURN pc.id").has_next()
            if not c:
                conn.execute(f"MATCH (pc:PhysicsConstraint {{id: '{pc_id}'}}), (t:Technology {{id: '{t_id}'}}) CREATE (pc)-[:CONSTRAINS]->(t)")
                logger.info(f"Wired CONSTRAINS: {pc_id} -> {t_id}")

        # G. (Challenge)-[:CHALLENGES]->(Idea)
        for ch in challenges:
            c = conn.execute(f"MATCH (ch:Challenge {{id: '{ch['id']}'}})-[:CHALLENGES]->(i:Idea {{id: '{ch['target']}'}}) RETURN ch.id").has_next()
            if not c:
                conn.execute(f"MATCH (ch:Challenge {{id: '{ch['id']}'}}), (i:Idea {{id: '{ch['target']}'}}) CREATE (ch)-[:CHALLENGES]->(i)")
                logger.info(f"Wired CHALLENGES: {ch['id']} -> {ch['target']}")

        # H. (Idea)-[:PART_OF]->(MonopolyVector)
        # Preserve 8 canonical MonopolyVectors (mapping to vec_orbital_thermal, vec_robotic_mesh, and vec_cpo_optical_interconnect)
        idea_vector_map = [
            ("idea_autonomous_orbital_propellant_depot_tug", "vec_orbital_thermal"),
            ("idea_mobile_microwave_regolith_paving_rover", "vec_robotic_mesh"),
            ("idea_inspace_zblan_fiber_pulling_foundry", "vec_cpo_optical_interconnect")
        ]
        for i_id, v_id in idea_vector_map:
            c = conn.execute(f"MATCH (i:Idea {{id: '{i_id}'}})-[:PART_OF]->(m:MonopolyVector {{id: '{v_id}'}}) RETURN i.id").has_next()
            if not c:
                conn.execute(f"MATCH (i:Idea {{id: '{i_id}'}}), (m:MonopolyVector {{id: '{v_id}'}}) CREATE (i)-[:PART_OF]->(m)")
                logger.info(f"Wired PART_OF: {i_id} -> {v_id}")

        # I. (Technology)-[:ENABLES]->(MonopolyVector)
        tech_vector_map = [
            ("tech_cryogenic_orbital_propellant_depot", "vec_orbital_thermal"),
            ("tech_lunar_fission_surface_power_40kwe", "vec_smr_power"),
            ("tech_regolith_microwave_sintering_landing_pad", "vec_robotic_mesh"),
            ("tech_zblan_microgravity_optical_fiber_drawing", "vec_cpo_optical_interconnect"),
            ("tech_nea_in_situ_deep_space_refining_vestri", "vec_orbital_thermal")
        ]
        for t_id, v_id in tech_vector_map:
            c = conn.execute(f"MATCH (t:Technology {{id: '{t_id}'}})-[:ENABLES]->(m:MonopolyVector {{id: '{v_id}'}}) RETURN t.id").has_next()
            if not c:
                conn.execute(f"MATCH (t:Technology {{id: '{t_id}'}}), (m:MonopolyVector {{id: '{v_id}'}}) CREATE (t)-[:ENABLES]->(m)")
                logger.info(f"Wired ENABLES: {t_id} -> {v_id}")

        # J. (Technology)-[:DEPENDS_ON]->(Technology)
        dep_pairs = [
            ("tech_cryogenic_orbital_propellant_depot", "tech_raptor3_full_flow_staged_combustion"),
            ("tech_nea_in_situ_deep_space_refining_vestri", "tech_cryogenic_orbital_propellant_depot")
        ]
        for t1, t2 in dep_pairs:
            c = conn.execute(f"MATCH (a:Technology {{id: '{t1}'}})-[:DEPENDS_ON]->(b:Technology {{id: '{t2}'}}) RETURN a.id").has_next()
            if not c:
                conn.execute(f"MATCH (a:Technology {{id: '{t1}'}}), (b:Technology {{id: '{t2}'}}) CREATE (a)-[:DEPENDS_ON]->(b)")
                logger.info(f"Wired DEPENDS_ON: {t1} -> {t2}")

        # Execute CHECKPOINT
        logger.info("Executing KùzuDB CHECKPOINT...")
        conn.execute("CHECKPOINT;")
        logger.info("CHECKPOINT completed cleanly.")

    finally:
        del conn
        del db
        logger.info("Database closed.")

    # Verification Census & db_stats.json update
    logger.info("Verifying Census and updating db_stats.json...")
    db_ro = kuzu.Database(DB_PATH, read_only=True)
    conn_ro = kuzu.Connection(db_ro)

    nodes_census = {}
    relationships_census = {}

    res = conn_ro.execute("CALL SHOW_TABLES() RETURN name, type")
    tables = []
    while res.has_next():
        tables.append(res.get_next())

    for name, typ in tables:
        if typ == "NODE":
            count_res = conn_ro.execute(f"MATCH (n:{name}) RETURN count(n) AS c")
            nodes_census[name] = count_res.get_next()[0]
        elif typ == "REL":
            count_res = conn_ro.execute(f"MATCH ()-[r:{name}]->() RETURN count(r) AS c")
            relationships_census[name] = count_res.get_next()[0]

    del conn_ro
    del db_ro

    stats = {
        "nodes": dict(sorted(nodes_census.items())),
        "relationships": dict(sorted(relationships_census.items())),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    stats_path = ROOT_DIR / "db_stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)

    logger.info(f"CENSUS AUDIT: {sum(nodes_census.values())} total nodes, {sum(relationships_census.values())} total relationships across {len(tables)} tables.")
    logger.info(f"Domain count: {nodes_census.get('Domain', 0)}")
    logger.info(f"Technology count: {nodes_census.get('Technology', 0)}")
    logger.info(f"Company count: {nodes_census.get('Company', 0)}")
    logger.info(f"Prediction count: {nodes_census.get('Prediction', 0)}")
    logger.info(f"PhysicsConstraint count: {nodes_census.get('PhysicsConstraint', 0)}")
    logger.info(f"Challenge count: {nodes_census.get('Challenge', 0)}")
    logger.info(f"Idea count: {nodes_census.get('Idea', 0)}")
    logger.info(f"MonopolyVector invariant: {nodes_census.get('MonopolyVector', 0)} (strictly 8)")

    # Backup safe checkpoint
    backup_path = ROOT_DIR / "asi_graph_db.safe_checkpoint.bak"
    logger.info(f"Creating safe checkpoint backup at {backup_path}...")
    if backup_path.exists():
        if backup_path.is_dir():
            shutil.rmtree(backup_path)
        else:
            backup_path.unlink()
    shutil.copy2(DB_PATH, backup_path)
    logger.info("Safe checkpoint backup created successfully.")

if __name__ == "__main__":
    main()
