"""Comprehensive Ingestion Script for Report 16:
The Terrestrial Energy Wall & Hyperscaler Power Architectures (2026-2035).
Ingests Companies, Technologies, PhysicsConstraints, ResourceNodes, Predictions, MonopolyVectors, and Relationships into KùzuDB.
"""

import time
import sys
import uuid
import kuzu
from datetime import datetime

db_path = "./asi_graph_db"
success = False
attempts = 0

print("Starting Report 16 KùzuDB Ingestion...")

while not success and attempts < 1000:
    try:
        db = kuzu.Database(db_path)
        conn = kuzu.Connection(db)
        print("Acquired exclusive lock on KùzuDB.")

        now_str = datetime.now().isoformat()

        # 1. COMPANIES (12 entries)
        companies = [
            {
                "id": "comp_oklo",
                "name": "Oklo Inc.",
                "domain": "Nuclear Energy / SMR",
                "vision": "Deploy compact metallic-fueled fast reactors (Aurora 15-50 MWe) with 10-20 year refueling intervals for BTM datacenter power.",
                "infrastructure_layer": "Decentralized Fission Microreactors",
                "monopoly_vector": "Fast Sodium Heat-Pipe Microgrids",
                "moat_type": "Metallic fuel fabrication IP, passive safety NRC COL docket.",
                "founder_leverage": "Sam Altman backed, pure-play microreactor public equity.",
                "terafab_relationship": "Terrestrial micro-power supplier prototype for modular compute.",
                "capital_path": "Public SPAC (ALCC), DOE INL site use permit.",
                "asi_survival": "High - provides decentralized power independent of public grid queues.",
                "created_at": now_str
            },
            {
                "id": "comp_terrapower",
                "name": "TerraPower",
                "domain": "Nuclear Energy / SMR",
                "vision": "345 MWe Natrium sodium fast reactor paired with 1 GWh molten salt storage for flexible baseload and 500 MWe peak boost.",
                "infrastructure_layer": "Utility-Scale SMR with Thermal Storage",
                "monopoly_vector": "Sodium Fast Reactor & Thermal Storage Integration",
                "moat_type": "Sodium coolant thermal mechanics, Gates Foundation balance sheet, DOE ARDP award.",
                "founder_leverage": "Bill Gates backing, deep nuclear engineering cluster.",
                "terafab_relationship": "Terrestrial baseload provider for gigawatt hyperscale campuses.",
                "capital_path": "$2B+ DOE cost-share, private equity syndication (SK Inc.).",
                "asi_survival": "High - baseload stability with dynamic peaking capability.",
                "created_at": now_str
            },
            {
                "id": "comp_xenergy",
                "name": "X-Energy Inc.",
                "domain": "Nuclear Energy / HTGR",
                "vision": "Deploy Xe-100 80 MWe helium-cooled high-temperature gas reactors using melt-proof TRISO pebble bed fuel.",
                "infrastructure_layer": "High-Temperature Industrial Gas Fission",
                "monopoly_vector": "TRISO Pebble Bed High-Temp Heat & Power",
                "moat_type": "Proprietary TRISO-X fuel fabrication facility, 750°C helium thermodynamic cycle.",
                "founder_leverage": "Kam Ghaffarian serial deep-tech founder (Axiom Space, Intuitive Machines).",
                "terafab_relationship": "Potential heat source for high-temperature absorption cooling and electricity.",
                "capital_path": "Amazon AWS multi-hundred MW offtake commitment, Energy Northwest consortium, DOE ARDP.",
                "asi_survival": "High - meltdown-proof physics eliminates catastrophic containment liabilities.",
                "created_at": now_str
            },
            {
                "id": "comp_kairos",
                "name": "Kairos Power",
                "domain": "Nuclear Energy / Molten Salt",
                "vision": "Fluoride salt-cooled high-temperature reactor (KP-FHR) utilizing low-pressure Flibe and TRISO fuel for low-cost containment.",
                "infrastructure_layer": "Low-Pressure Molten Salt Fission",
                "monopoly_vector": "Flibe Molten Salt Passive Safety Architecture",
                "moat_type": "Near-atmospheric operating pressure, 44-47% sCO2 Brayton cycle efficiency.",
                "founder_leverage": "UC Berkeley nuclear engineering faculty spinout.",
                "terafab_relationship": "Google primary SMR procurement partner (500 MW framework agreement).",
                "capital_path": "Google corporate PPA, DOE ARDP Hermes demonstration cost-share.",
                "asi_survival": "High - modular factory assembly without heavy-forging pressure vessels.",
                "created_at": now_str
            },
            {
                "id": "comp_nuscale",
                "name": "NuScale Power",
                "domain": "Nuclear Energy / SMR",
                "vision": "Deploy VOYGR 77 MWe integral pressurized water reactors (iPWR) utilizing natural circulation.",
                "infrastructure_layer": "Light Water Small Modular Fission",
                "monopoly_vector": "NRC Certified SMR Design",
                "moat_type": "First and only NRC standard design approval for SMRs.",
                "founder_leverage": "Oregon State University spinout, Fluor Corporation backing.",
                "terafab_relationship": "Traditional LEU supply chain bridging technology.",
                "capital_path": "Public equity (NYSE: SMR), international utility partnerships.",
                "asi_survival": "Moderate - vulnerable to FOAK capital escalation ($8,900/kWe).",
                "created_at": now_str
            },
            {
                "id": "comp_centrus",
                "name": "Centrus Energy",
                "domain": "Nuclear Fuel / Enrichment",
                "vision": "Rebuild domestic United States HALEU enrichment capacity via advanced AC100M centrifuge cascades in Piketon, Ohio.",
                "infrastructure_layer": "Advanced Fissile Fuel Enrichment Infrastructure",
                "monopoly_vector": "Sole US Commercial HALEU Enrichment Monopoly",
                "moat_type": "NRC Class 1 Special Nuclear Material license for >5% enrichment, DOE Piketon site agreement.",
                "founder_leverage": "Legacy USEC enrichment operational infrastructure.",
                "terafab_relationship": "Fuel feedstock supplier for all non-LWR SMRs.",
                "capital_path": "$2.7B DOE HALEU Availability Program awards, long-term hyperscaler offtakes.",
                "asi_survival": "Critical Chokepoint - without Centrus, Gen IV SMRs cannot fuel initial cores.",
                "created_at": now_str
            },
            {
                "id": "comp_fervo",
                "name": "Fervo Energy",
                "domain": "Geothermal / EGS",
                "vision": "Scale Enhanced Geothermal Systems (EGS) using horizontal multistage hydraulic stimulation in deep granite for 24/7 firm baseload.",
                "infrastructure_layer": "Subsurface Deep Basalt/Granite Thermal Harvesters",
                "monopoly_vector": "Horizontal Multistage Geothermal Drilling",
                "moat_type": "Fiber-optic downhole telemetry, oil/gas horizontal drilling technology transfer.",
                "founder_leverage": "Tim Latimer Stanford/former petroleum drilling engineer.",
                "terafab_relationship": "Google clean firm baseload supplier (Cape Station 400 MW Utah).",
                "capital_path": "Google corporate PPA, DCVC, Breakthrough Energy Ventures, $200M+ Series D.",
                "asi_survival": "High - zero fuel supply chain dependencies, 95% baseload capacity factor.",
                "created_at": now_str
            },
            {
                "id": "comp_eavor",
                "name": "Eavor Technologies",
                "domain": "Geothermal / Closed Loop",
                "vision": "Closed-loop conduction-based geothermal systems (Eavor-Loop) with zero fracking, zero water loss, and thermosiphon circulation.",
                "infrastructure_layer": "Closed Subsurface Conduction Radiators",
                "monopoly_vector": "Closed-Loop Thermosiphon Geothermal Extraction",
                "moat_type": "Proprietary multilateral drilling and acoustic magnetic intersection steering patents.",
                "founder_leverage": "Calgary energy engineering cluster.",
                "terafab_relationship": "Zero-water baseload power for arid datacenter corridors.",
                "capital_path": "BP Ventures, Temasek, OMV corporate equity.",
                "asi_survival": "High - eliminates induced seismicity and local water consumption liabilities.",
                "created_at": now_str
            },
            {
                "id": "comp_bloom",
                "name": "Bloom Energy",
                "domain": "Distributed Power / Fuel Cells",
                "vision": "Deploy modular Solid Oxide Fuel Cells (SOFC) running on natural gas/hydrogen with 50-day deployment timelines to bypass 5-year grid queues.",
                "infrastructure_layer": "Behind-the-Meter Fast Electrochemical Power",
                "monopoly_vector": "Direct-Reforming High-Efficiency Solid Oxide Generation",
                "moat_type": "Yttria-Stabilized Zirconia (YSZ) high-temperature electrolyte manufacturing scale.",
                "founder_leverage": "KR Sridhar NASA Mars fuel cell heritage.",
                "terafab_relationship": "Immediate bridging power (10-50 MW) while waiting for nuclear deployments.",
                "capital_path": "Public equity (NYSE: BE), hyperscaler direct capital leases (Intel, Equinix).",
                "asi_survival": "High - fastest time-to-power mechanism for gigawatt clusters.",
                "created_at": now_str
            },
            {
                "id": "comp_form_energy",
                "name": "Form Energy",
                "domain": "Long-Duration Energy Storage",
                "vision": "Commercialize low-cost multi-day iron-air batteries (100-hour duration, <$20/kWh cell cost) to firm renewable corridors.",
                "infrastructure_layer": "Planetary Multi-Day Chemical Storage",
                "monopoly_vector": "Reversible Rusting 100-Hour Grid Storage",
                "moat_type": "Abundant iron/air chemistry, eliminating lithium/cobalt supply chains.",
                "founder_leverage": "Yet-Ming Chiang (MIT) & Mateo Jaramillo (Tesla Energy architect).",
                "terafab_relationship": "Multi-day resilience buffer against renewable lulls and transmission outages.",
                "capital_path": "$800M+ venture funding, Breakthrough Energy, TPG Rise, Georgia Power contracts.",
                "asi_survival": "High - resolves multi-day Dunkelflaute renewable reliability limits.",
                "created_at": now_str
            },
            {
                "id": "comp_helion",
                "name": "Helion Energy",
                "domain": "Fusion Energy",
                "vision": "Pulsed magneto-inertial fusion using Deuterium-Helium-3 (D-3He) with direct electromagnetic inductive energy recovery bypassing steam cycles.",
                "infrastructure_layer": "Direct Inductive High-Efficiency Fusion",
                "monopoly_vector": "Aneutronic Direct Energy Conversion Fusion",
                "moat_type": "Polaris FRC accelerator, direct Faraday recovery (>90% conversion efficiency), He-3 breeding.",
                "founder_leverage": "David Kirtley plasma physics team, Sam Altman $375M personal investment.",
                "terafab_relationship": "Microsoft commercial PPA (50 MWe by 2028).",
                "capital_path": "Sam Altman lead, Microsoft binding power purchase agreement.",
                "asi_survival": "Transformative - clean gigawatt power with zero long-lived radioactive waste.",
                "created_at": now_str
            },
            {
                "id": "comp_cfs",
                "name": "Commonwealth Fusion Systems",
                "domain": "Fusion Energy",
                "vision": "High-magnetic-field compact tokamaks utilizing Rare-Earth Barium Copper Oxide (REBCO) high-temperature superconducting magnets.",
                "infrastructure_layer": "High-Field Magnetic Confinement Fusion",
                "monopoly_vector": "REBCO Superconducting Fusion Magnet Hegemony",
                "moat_type": "20 Tesla high-temperature superconducting magnet tape manufacturing and winding IP.",
                "founder_leverage": "MIT Plasma Science and Fusion Center spinout (Bob Mumgaard).",
                "terafab_relationship": "Long-term grid-level baseload provider for post-2030 ASI clusters.",
                "capital_path": "$2B+ private funding (Eni, Google, Gates, Tiger Global).",
                "asi_survival": "Transformative - compact high-Q fusion power.",
                "created_at": now_str
            }
        ]

        for c in companies:
            check_c = f"MATCH (comp:Company) WHERE comp.name = '{c['name']}' RETURN comp.id"
            res_c = conn.execute(check_c)
            if not res_c.has_next():
                ins_c = f"""
                CREATE (comp:Company {{
                    id: '{c["id"]}',
                    name: '{c["name"]}',
                    domain: '{c["domain"]}',
                    vision: '{c["vision"]}',
                    infrastructure_layer: '{c["infrastructure_layer"]}',
                    monopoly_vector: '{c["monopoly_vector"]}',
                    moat_type: '{c["moat_type"]}',
                    founder_leverage: '{c["founder_leverage"]}',
                    terafab_relationship: '{c["terafab_relationship"]}',
                    capital_path: '{c["capital_path"]}',
                    asi_survival: '{c["asi_survival"]}',
                    created_at: '{c["created_at"]}'
                }})
                """
                conn.execute(ins_c)
        print("Ingested Report 16 Companies.")

        # 2. TECHNOLOGIES (12 entries)
        technologies = [
            {
                "id": "tech_oklo_aurora",
                "name": "Oklo Aurora Metallic Fuel",
                "domain": "Nuclear SMR",
                "trl": 6,
                "description": "U-10Zr metallic alloy fuel with liquid sodium heat pipes, passive safety, and 20-year core lifetime.",
                "physical_bottleneck": "Fuel fabrication scale-up and sodium bond wetting in stainless steel pins.",
                "capital_bottleneck": "FOAK regulatory licensing review cycles at NRC.",
                "when_mature": "2027",
                "who_owns_it": '["Oklo Inc."]',
                "opportunity_gap": "Automated microreactor mass fabrication tooling.",
                "asi_acceleration": "High - enables localized microgrid power for remote compute nodes."
            },
            {
                "id": "tech_terrapower_natrium",
                "name": "TerraPower Natrium Sodium Systems",
                "domain": "Nuclear SMR",
                "trl": 7,
                "description": "345 MWe sodium-cooled fast reactor paired with 1 GWh molten nitrate salt energy storage.",
                "physical_bottleneck": "Sodium chemical reactivity with air/water; cold trap oxide/hydride purification.",
                "capital_bottleneck": "HALEU fuel sourcing delay; FOAK civil engineering in Kemmerer, WY.",
                "when_mature": "2028",
                "who_owns_it": '["TerraPower", "GE Vernova"]',
                "opportunity_gap": "Sodium electromagnetic pump maintenance and molten salt heat exchangers.",
                "asi_acceleration": "High - provides dynamic thermal load-following for fluctuating AI inference loads."
            },
            {
                "id": "tech_xenergy_triso",
                "name": "XE-100 TRISO Fuel Performance",
                "domain": "Nuclear HTGR",
                "trl": 6,
                "description": "Triple-coated isotropic UCO fuel kernels inside 35um SiC barrier layers, retaining fission products up to 1,600°C.",
                "physical_bottleneck": "SiC fluid bed chemical vapor deposition (FBCVD) layer thickness uniformity and defect density.",
                "capital_bottleneck": "Centrus HALEU supply ramp; commercial-scale TRISO-X fabrication plant CapEx.",
                "when_mature": "2029",
                "who_owns_it": '["X-Energy Inc."]',
                "opportunity_gap": "High-temperature gas turbines and helium purification systems.",
                "asi_acceleration": "High - delivers 750°C industrial heat for combined power and thermal absorption chilling."
            },
            {
                "id": "tech_kairos_flibe",
                "name": "Kairos Power Flibe Salt Chemistry",
                "domain": "Nuclear Molten Salt",
                "trl": 7,
                "description": "Low-pressure 2LiF-BeF2 molten salt coolant operating at 600-650°C with passive radiant panel decay heat removal.",
                "physical_bottleneck": "Tritium generation and permeation through structural alloy heat exchangers; redox beryllium control.",
                "capital_bottleneck": "Enriched Lithium-7 separation availability; beryllium toxicity containment protocols.",
                "when_mature": "2029",
                "who_owns_it": '["Kairos Power"]',
                "opportunity_gap": "Supercritical CO2 Brayton power conversion skids and molten salt pumps.",
                "asi_acceleration": "High - near-atmospheric pressure eliminates heavy-forging reactor vessel constraints."
            },
            {
                "id": "tech_nuscale_voygr",
                "name": "NuScale VOYGR Natural Circulation",
                "domain": "Nuclear SMR",
                "trl": 8,
                "description": "77 MWe integral pressurized water reactor operating on natural convective primary circulation without pumps.",
                "physical_bottleneck": "Thermal-hydraulic stability during low-pressure natural circulation startup transients.",
                "capital_bottleneck": "FOAK CapEx cost escalation ($8,900/kWe) requiring standardized series manufacturing.",
                "when_mature": "2026",
                "who_owns_it": '["NuScale Power", "Fluor Corp."]',
                "opportunity_gap": "Modular factory assembly and standardized balance-of-plant integration.",
                "asi_acceleration": "Medium - near-term LEU fuel certainty balances lower thermodynamic outlet temperatures."
            },
            {
                "id": "tech_centrus_haleu",
                "name": "Centrus AC100M HALEU Cascade",
                "domain": "Nuclear Fuel",
                "trl": 7,
                "description": "Advanced gas centrifuge cascade enriching UF6 to 10-20% U-235 for Gen IV advanced reactors.",
                "physical_bottleneck": "Centrifuge rotor carbon-fiber composite tensile stress limits at extreme rotational velocities.",
                "capital_bottleneck": "$2.7B capital investment required to expand from 900 kg/yr to 10,000+ kg/yr.",
                "when_mature": "2027",
                "who_owns_it": '["Centrus Energy", "US Department of Energy"]',
                "opportunity_gap": "Automated centrifuge balancing and uranium hexafluoride deconversion facilities.",
                "asi_acceleration": "Critical - sole non-Russian gateway for advanced reactor deployments."
            },
            {
                "id": "tech_fervo_egs",
                "name": "Fervo Multistage Stimulation",
                "domain": "Geothermal",
                "trl": 6,
                "description": "Multistage horizontal hydraulic stimulation in deep 3,000m granitic basement rock at 300°C for 24/7 firm baseload.",
                "physical_bottleneck": "Proppant degradation under 300°C reservoir temperatures; microseismic stress triggers.",
                "capital_bottleneck": "Hard-rock drilling rig availability and horizontal drilling costs ($500-$800/meter).",
                "when_mature": "2028",
                "who_owns_it": '["Fervo Energy"]',
                "opportunity_gap": "High-temperature downhole electronics and non-water stimulation fluids.",
                "asi_acceleration": "High - provides 95% capacity factor baseload power without fuel supply chains."
            },
            {
                "id": "tech_eavor_loop",
                "name": "Eavor-Loop Thermo-Siphon",
                "domain": "Geothermal",
                "trl": 7,
                "description": "Closed-loop conduction geothermal system circulating proprietary fluids via natural thermosiphon density differentials.",
                "physical_bottleneck": "Pure conduction thermal conductivity limits in low-porosity crystalline rock formations.",
                "capital_bottleneck": "High initial drilling CapEx across 8-12 km of multilateral subterranean pipes.",
                "when_mature": "2027",
                "who_owns_it": '["Eavor Technologies"]',
                "opportunity_gap": "Autonomous multilateral drilling steering tools and enhanced conduction working fluids.",
                "asi_acceleration": "High - zero water consumption and zero induced seismicity enables urban datacenter co-location."
            },
            {
                "id": "tech_bloom_sofc",
                "name": "Bloom Energy SOFC Stack",
                "domain": "Electrochemical",
                "trl": 8,
                "description": "Solid oxide fuel cells operating at 600-800°C with internal reforming of natural gas/hydrogen at 55-60% electrical efficiency.",
                "physical_bottleneck": "Chromium volatile poisoning from metallic interconnects onto LSM cathodes; thermal cycling fatigue.",
                "capital_bottleneck": "Yttria-stabilized zirconia (YSZ) ceramic manufacturing scale and natural gas interconnect pipelines.",
                "when_mature": "2025",
                "who_owns_it": '["Bloom Energy"]',
                "opportunity_gap": "Carbon capture integration on SOFC exhaust and 100% green hydrogen fuel conversion.",
                "asi_acceleration": "Critical - 50-day deployment speed bridges 5-year transmission grid connection delays."
            },
            {
                "id": "tech_form_iron_air",
                "name": "Form Energy Iron-Air Electrode",
                "domain": "Energy Storage",
                "trl": 6,
                "description": "Reversible iron rusting/electrolysis batteries delivering 100-hour multi-day discharge duration at <$20/kWh.",
                "physical_bottleneck": "Air-breathing gas diffusion electrode catalytic degradation and parasitic hydrogen evolution.",
                "capital_bottleneck": "Automated roll-to-roll electrode manufacturing scale-up in Weirton, WV.",
                "when_mature": "2026",
                "who_owns_it": '["Form Energy"]',
                "opportunity_gap": "High-efficiency alkaline electrolytes and balance-of-system thermal management.",
                "asi_acceleration": "High - eliminates multi-day renewable intermittency (Dunkelflaute) for off-grid datacenters."
            },
            {
                "id": "tech_helion_fusion",
                "name": "Helion Pulsed Fusion Engine",
                "domain": "Fusion Energy",
                "trl": 5,
                "description": "Pulsed field-reversed configuration (FRC) accelerator colliding D-3He plasmoids at 1M mph with direct inductive Faraday recovery.",
                "physical_bottleneck": "Solid-state current switch rise time (<100 ns at gigawatt pulse powers); Helium-3 breeding cycles.",
                "capital_bottleneck": "Engineering scale-up of repetitive 1 Hz pulsing systems and high-flux divertor materials.",
                "when_mature": "2028",
                "who_owns_it": '["Helion Energy"]',
                "opportunity_gap": "Commercial Helium-3 lunar/terrestrial sourcing and high-voltage pulse-power capacitors.",
                "asi_acceleration": "Transformative - direct electricity output bypassing thermal steam turbine loops."
            },
            {
                "id": "tech_cfs_rebco",
                "name": "CFS REBCO Magnet Systems",
                "domain": "Fusion Energy",
                "trl": 7,
                "description": "Rare-Earth Barium Copper Oxide high-temperature superconducting magnets generating 20 Tesla magnetic fields at 20K.",
                "physical_bottleneck": "Superconducting tape joint resistance; quench detection and protection in ultra-high B-fields.",
                "capital_bottleneck": "Global supply of high-uniformity REBCO coated conductor tape.",
                "when_mature": "2025",
                "who_owns_it": '["Commonwealth Fusion Systems", "MIT"]',
                "opportunity_gap": "Automated magnet coil winding lines and low-loss high-current detachable joints.",
                "asi_acceleration": "Transformative - enables compact, net-energy-producing SPARC/ARC fusion tokamaks."
            }
        ]

        for t in technologies:
            check_t = f"MATCH (tech:Technology) WHERE tech.name = '{t['name']}' RETURN tech.id"
            res_t = conn.execute(check_t)
            if not res_t.has_next():
                ins_t = f"""
                CREATE (tech:Technology {{
                    id: '{t["id"]}',
                    name: '{t["name"]}',
                    domain: '{t["domain"]}',
                    trl: {t["trl"]},
                    description: '{t["description"]}',
                    physical_bottleneck: '{t["physical_bottleneck"]}',
                    capital_bottleneck: '{t["capital_bottleneck"]}',
                    when_mature: '{t["when_mature"]}',
                    who_owns_it: '{t["who_owns_it"]}',
                    opportunity_gap: '{t["opportunity_gap"]}',
                    asi_acceleration: '{t["asi_acceleration"]}'
                }})
                """
                conn.execute(ins_t)
        print("Ingested Report 16 Technologies.")

        # 3. PHYSICS CONSTRAINTS (10 entries)
        constraints = [
            {
                "id": "const_carnot_heat_engines",
                "constraint_name": "Carnot Efficiency Limit (Heat Engines)",
                "domain": "Thermodynamics",
                "law": "Second Law of Thermodynamics (eta = 1 - T_cold / T_hot)",
                "current_limit": "33-37% thermal efficiency in LWRs (T_hot ~300°C); 44-47% in HTGRs/KP-FHR (T_hot 650-750°C).",
                "theoretical_limit": "67% theoretical maximum under ambient sink temperatures (300K / 900K).",
                "gap_opportunity": "Supercritical CO2 Brayton power conversion loops and direct inductive fusion bypass."
            },
            {
                "id": "const_neutron_moderation",
                "constraint_name": "Fast vs Thermal Neutron Moderation",
                "domain": "Nuclear Physics",
                "law": "Neutron Capture vs Fission Cross-Section (sigma_f / sigma_gamma)",
                "current_limit": "LWRs require massive water moderators to thermalize neutrons; fast reactors require zero moderator and high HALEU enrichment.",
                "theoretical_limit": "Fast fission cross-section optimization at >100 keV neutron energies.",
                "gap_opportunity": "U-10Zr metallic fuels and liquid sodium/helium cooling for ultra-compact reactor cores."
            },
            {
                "id": "const_triso_sic_failure",
                "constraint_name": "TRISO SiC Particle Failure Temperature",
                "domain": "Materials Science",
                "law": "Silicon Carbide Phase Stability and Sublimation Dynamics",
                "current_limit": "TRISO SiC layers retain fission products up to 1,600°C; failure accelerates exponentially above 1,620°C.",
                "theoretical_limit": "SiC sublimation at ~2,700°C under vacuum/inert atmospheres.",
                "gap_opportunity": "Zirconium Carbide (ZrC) diffusion barrier coatings capable of surviving 2,000°C+ accident transients."
            },
            {
                "id": "const_steel_creep_limit",
                "constraint_name": "Structural Steel High-Temperature Creep Limit",
                "domain": "Materials Science",
                "law": "Dislocation Climb and Grain Boundary Diffusion (Nabarro-Herring Creep)",
                "current_limit": "Austenitic stainless steels degrade rapidly above 550°C; ferritic-martensitic steels (HT9) cap at ~650°C.",
                "theoretical_limit": "Theoretical bond strength of iron crystal lattice.",
                "gap_opportunity": "Oxide Dispersion Strengthened (ODS) alloys containing Y2O3 nanoparticles surviving >750°C."
            },
            {
                "id": "const_cooling_water_availability",
                "constraint_name": "Consumptive Cooling Water Availability",
                "domain": "Thermodynamics / Hydrology",
                "law": "Latent Heat of Vaporization of Water (2,260 kJ/kg)",
                "current_limit": "Evaporative cooling towers consume 1.0 to 3.0 million gallons of water daily per 100 MW of compute load.",
                "theoretical_limit": "Zero water consumption in dry air-cooling systems.",
                "gap_opportunity": "Hybrid wet/dry adiabatic systems, closed-loop geothermal sinks, and orbital vacuum heat rejection."
            },
            {
                "id": "const_npdes_thermal_discharge",
                "constraint_name": "NPDES Aquatic Thermal Effluent Regulations",
                "domain": "Environmental Regulatory",
                "law": "Clean Water Act Section 316(a) Thermal Pollution Standards",
                "current_limit": "Cooling water discharge delta-T strictly capped at 2.8°C to 5.0°C above natural river/lake ambient.",
                "theoretical_limit": "Zero thermal discharge into public surface water bodies.",
                "gap_opportunity": "Closed-loop secondary absorption cooling and industrial heat reuse for district heating."
            },
            {
                "id": "const_dry_cooling_penalty",
                "constraint_name": "Dry-Cooling Condenser Approach Temperature Penalty",
                "domain": "Thermodynamics",
                "law": "Sensible Heat Transfer and Carnot COP Degradation",
                "current_limit": "Dry-bulb ambient air temperatures in hot corridors (Phoenix 44°C, Virginia 35°C) inflate datacenter PUE by +0.25 to +0.45.",
                "theoretical_limit": "Wet-bulb theoretical thermodynamic limit.",
                "gap_opportunity": "Subsurface geothermal conduction heat dumps and microchannel two-phase liquid metal heat exchangers."
            },
            {
                "id": "const_haleu_swu_deficit",
                "constraint_name": "HALEU Centrifuge Separative Work Capacity",
                "domain": "Nuclear Fuel Physics",
                "law": "Centrifugal Isotope Separation Equations (Dirac-Peierls Function)",
                "current_limit": "Western commercial HALEU capacity is <1,500 kg/year against projected demand of >10,000 kg/year by 2029.",
                "theoretical_limit": "Thermodynamic minimum work of isotope separation (~450 SWU/kg for 20% enrichment).",
                "gap_opportunity": "Rapid deployment of domestic gas centrifuge cascades (Centrus, Urenco) and laser enrichment (SILEX)."
            },
            {
                "id": "const_fusion_triple_product",
                "constraint_name": "Fusion Lawson Criterion / Triple Product",
                "domain": "Plasma Physics",
                "law": "Lawson Criterion for Net Energy Gain (n * T * tau_E >= 5x10^21 m^-3 * keV * s)",
                "current_limit": "State-of-the-art tokamaks operate at ~1x10^21 m^-3 * keV * s (Q ~ 1-1.5).",
                "theoretical_limit": "Ignition threshold with self-heating alpha particles maintaining steady-state plasma.",
                "gap_opportunity": "High-temperature superconducting 20 Tesla REBCO magnets enabling 10x magnetic pressure (B^4 scaling)."
            },
            {
                "id": "const_grid_transformer_leadtime",
                "constraint_name": "High-Voltage Transformer Lead Time & GOES Deficit",
                "domain": "Electrical Grid Infrastructure",
                "law": "Electromagnetic Induction & Grain-Oriented Magnetic Domain Annealing",
                "current_limit": "Manufacturing lead times for 345/500 kV transformers stretch to 4-5 years; 70% deficit in GOES electrical steel.",
                "theoretical_limit": "Standardized automated transformer winding production within 6-12 months.",
                "gap_opportunity": "Behind-the-meter generation (SMR, SOFC) completely bypassing high-voltage utility interconnects."
            }
        ]

        for cst in constraints:
            check_cst = f"MATCH (p:PhysicsConstraint) WHERE p.constraint_name = '{cst['constraint_name']}' RETURN p.id"
            res_cst = conn.execute(check_cst)
            if not res_cst.has_next():
                ins_cst = f"""
                CREATE (p:PhysicsConstraint {{
                    id: '{cst["id"]}',
                    constraint_name: '{cst["constraint_name"]}',
                    domain: '{cst["domain"]}',
                    law: '{cst["law"]}',
                    current_limit: '{cst["current_limit"]}',
                    theoretical_limit: '{cst["theoretical_limit"]}',
                    gap_opportunity: '{cst["gap_opportunity"]}'
                }})
                """
                conn.execute(ins_cst)
        print("Ingested Report 16 Physics Constraints.")

        # 4. RESOURCE NODES (9 entries)
        resources = [
            {
                "id": "res_haleu_uranium",
                "name": "HALEU (10-20% U-235)",
                "type": "Fissile Nuclear Fuel",
                "why_scarce": "Historical Russian state monopoly (Tenex); 5-7 year lead time to build commercial centrifuge cascades.",
                "current_controller": "Tenex (Russia) transitioning to Centrus Energy / Urenco / DOE (US)",
                "access_path": "DOE HALEU Availability Program allocations, multi-year commercial offtake contracts.",
                "value_2040": "Critical Sovereign Asset ($50B+ market) - fuels all compact high-temperature terrestrial and space reactors."
            },
            {
                "id": "res_nuclear_graphite",
                "name": "Nuclear-Grade High-Purity Graphite",
                "type": "Moderator & Reflector Material",
                "why_scarce": "Requires extreme purity (<5 ppm boron equivalent) to prevent neutron absorption; high radiation damage threshold (>100 dpa).",
                "current_controller": "SGL Carbon, Tokai Carbon, Mersen",
                "access_path": "Long-term specialized synthetic graphite procurement and precision machining agreements.",
                "value_2040": "High - critical structural material for HTGR pebble bed cores and fusion blankets."
            },
            {
                "id": "res_triso_sic",
                "name": "Silicon Carbide (SiC) for TRISO",
                "type": "Ceramic Diffusion Barrier",
                "why_scarce": "Fluidized Bed Chemical Vapor Deposition (FBCVD) process requires atomic coating uniformity to retain fission products.",
                "current_controller": "Specialty Coatings, Showa Denko, Ultratron",
                "access_path": "Turnkey reactor fuel fabrication agreements (TRISO-X).",
                "value_2040": "Critical - fundamental material barrier enabling walk-away safe nuclear power."
            },
            {
                "id": "res_goes_steel",
                "name": "Grain-Oriented Electrical Steel (GOES)",
                "type": "Magnetic Core Metallurgy",
                "why_scarce": "Specialized high-temperature annealing required to align crystal grain boundaries; only 3-4 global foundries.",
                "current_controller": "AK Steel (Cleveland-Cliffs), ThyssenKrupp, JFE Steel",
                "access_path": "Tier-1 electrical equipment supplier long-term contracts.",
                "value_2040": "High - essential magnetic material for every step-up substation transformer on Earth."
            },
            {
                "id": "res_etp_copper",
                "name": "High-Conductivity Copper (ETP)",
                "type": "Electrolytic Conductor",
                "why_scarce": "Declining ore grades, 15-year mine permitting timelines, unprecedented simultaneous global electrification demand.",
                "current_controller": "Codelco, Freeport-McMoRan, BHP, Jiangxi Copper",
                "access_path": "Direct mining offtake agreements and secondary scrap recycling pipelines.",
                "value_2040": "Critical ($100B+ deficit) - non-substitutable for high-efficiency transformer windings and busbars."
            },
            {
                "id": "res_rebco_superconductor",
                "name": "Rare-Earth Barium Copper Oxide (REBCO)",
                "type": "High-Temperature Superconductor",
                "why_scarce": "Complex epitaxial deposition of thin YBCO/REBCO films on Hastelloy substrates with artificial pinning centers.",
                "current_controller": "SuperPower Inc (Furukawa), Fujikura, Western Superconducting Technologies",
                "access_path": "Long-term manufacturing capacity reservations.",
                "value_2040": "Critical - foundational technological enabler for high-field fusion power plants and magnetic launch systems."
            },
            {
                "id": "res_flibe_salt",
                "name": "Lithium & Beryllium for Flibe Salt",
                "type": "Molten Salt Coolant",
                "why_scarce": "Requires highly enriched Lithium-7 (>99.99%) to eliminate tritium generation from Li-6 neutron capture; toxic beryllium handling.",
                "current_controller": "Global chemical producers, Tianqi, Albemarle, Materion",
                "access_path": "DOE national lab supply partnerships and commercial isotope separation facilities.",
                "value_2040": "High - primary heat transfer fluid for advanced molten salt fission and fusion blankets."
            }
        ]

        for r in resources:
            check_r = f"MATCH (res:ResourceNode) WHERE res.name = '{r['name']}' RETURN res.id"
            res_r = conn.execute(check_r)
            if not res_r.has_next():
                ins_r = f"""
                CREATE (res:ResourceNode {{
                    id: '{r["id"]}',
                    name: '{r["name"]}',
                    type: '{r["type"]}',
                    why_scarce: '{r["why_scarce"]}',
                    current_controller: '{r["current_controller"]}',
                    access_path: '{r["access_path"]}',
                    value_2040: '{r["value_2040"]}'
                }})
                """
                conn.execute(ins_r)
        print("Ingested Report 16 Resource Nodes.")

        # 5. PREDICTIONS (10 entries)
        predictions = [
            {
                "claim": "US AI datacenter power demand will exceed 100 GW by 2032.",
                "domain": "Energy & Compute Economics",
                "confidence": 90.0,
                "timeframe": "2030-2032",
                "evidence_for": "Hyperscaler CapEx trends ($500B+ aggregate), Dennard scaling collapse, frontier cluster scaling to 1M accelerators.",
                "evidence_against": "Potential AI investment pause, extreme algorithmic efficiency leaps, municipal building moratoria.",
                "resolved": False,
                "resolution": ""
            },
            {
                "claim": "First commercial SMR (Oklo Aurora or Natrium) will achieve commercial operation by 2028.",
                "domain": "Nuclear Energy",
                "confidence": 75.0,
                "timeframe": "2028",
                "evidence_for": "NRC pre-application approvals, DOE INL site use permits, Kemmerer WY construction progress.",
                "evidence_against": "Nuclear Regulatory Commission FOAK safety review delays, initial HALEU core delivery bottlenecks.",
                "resolved": False,
                "resolution": ""
            },
            {
                "claim": "Domestic US HALEU production will meet >80% of advanced reactor demand by 2030.",
                "domain": "Nuclear Fuel Cycle",
                "confidence": 65.0,
                "timeframe": "2029-2031",
                "evidence_for": "$2.7B DOE HALEU Availability Program awards, Centrus Piketon expansion, Urenco New Mexico centrifuge expansion.",
                "evidence_against": "Centrifuge composite rotor manufacturing failures, delays in UF6 deconversion facility construction.",
                "resolved": False,
                "resolution": ""
            },
            {
                "claim": "Fervo Cape Station 400 MW Enhanced Geothermal System will achieve commercial operation by 2028.",
                "domain": "Geothermal Energy",
                "confidence": 70.0,
                "timeframe": "2028",
                "evidence_for": "Successful multi-well horizontal stimulation in Utah, Google 400 MW corporate PPA, established drilling permits.",
                "evidence_against": "Deep granitic reservoir fracture conductivity degradation, microseismic litigation.",
                "resolved": False,
                "resolution": ""
            },
            {
                "claim": "Behind-the-meter nuclear co-location will provide >30 GW of firm power to hyperscalers by 2030.",
                "domain": "Datacenter Microgrids",
                "confidence": 60.0,
                "timeframe": "2028-2030",
                "evidence_for": "AWS-Talen Susquehanna 960 MW precedent, Microsoft-Constellation TMI-1 restart, multi-module SMR campuses.",
                "evidence_against": "FERC transmission tariff cost-shifting rulings, utility litigation in federal circuit courts.",
                "resolved": False,
                "resolution": ""
            },
            {
                "claim": "Solid oxide fuel cells will deliver >10 GW of behind-the-meter power to datacenters by 2027.",
                "domain": "Distributed Energy",
                "confidence": 80.0,
                "timeframe": "2026-2027",
                "evidence_for": "50-day deployment speed, 55-60% electrical efficiency, Bloom Energy multi-hundred MW pipeline.",
                "evidence_against": "Natural gas pipeline transmission capacity constraints, local air quality board permitting delays.",
                "resolved": False,
                "resolution": ""
            },
            {
                "claim": "Form Energy iron-air batteries will achieve <$150/kWh system CapEx by 2030.",
                "domain": "Long-Duration Energy Storage",
                "confidence": 75.0,
                "timeframe": "2029-2030",
                "evidence_for": "Abundant low-cost iron/air raw materials, Weirton automated factory scaling, multi-utility commercial contracts.",
                "evidence_against": "Low round-trip efficiency (40-45%) limiting economic arbitrage, air electrode catalytic degradation.",
                "resolved": False,
                "resolution": ""
            },
            {
                "claim": "First commercial fusion power plant (Helion or CFS) will deliver >100 MW of net electricity by 2032.",
                "domain": "Fusion Energy",
                "confidence": 40.0,
                "timeframe": "2031-2033",
                "evidence_for": "CFS 20 Tesla magnet demonstrations, Helion direct inductive recovery engineering, Microsoft binding PPA.",
                "evidence_against": "Unsolved plasma turbulent transport instabilities, materials neutron embrittlement, complex tritium breeding.",
                "resolved": False,
                "resolution": ""
            },
            {
                "claim": "Dry-cooling parasitic load will increase average datacenter PUE by 0.25 points in major corridors by 2030.",
                "domain": "Datacenter Thermodynamics",
                "confidence": 85.0,
                "timeframe": "2028-2030",
                "evidence_for": "Extreme summer ambient dry-bulb temperatures in Virginia, Texas, and Phoenix; municipal municipal water restrictions.",
                "evidence_against": "Widespread adoption of adiabatic pre-cooling pads and closed-loop ground-source geothermal heat dumps.",
                "resolved": False,
                "resolution": ""
            },
            {
                "claim": "The economic value of 99.99% firm power reliability will exceed $50/MWh premium over wholesale power by 2028.",
                "domain": "Energy Economics",
                "confidence": 90.0,
                "timeframe": "2028",
                "evidence_for": "Idle GPU depreciation loss of $1M+/day per 100k accelerators, 5-year transmission queue opportunity cost of $1.8B+.",
                "evidence_against": "Rapid transmission interconnection reform (FERC Order 2023), massive buildout of 4-hour battery storage.",
                "resolved": False,
                "resolution": ""
            }
        ]

        for pred in predictions:
            check_pred = f"MATCH (p:Prediction) WHERE p.claim = '{pred['claim']}' RETURN p.id"
            res_pred = conn.execute(check_pred)
            if not res_pred.has_next():
                new_pid = str(uuid.uuid4())
                ins_pred = f"""
                CREATE (p:Prediction {{
                    id: '{new_pid}',
                    claim: '{pred["claim"]}',
                    domain: '{pred["domain"]}',
                    confidence: {pred["confidence"]},
                    timeframe: '{pred["timeframe"]}',
                    evidence_for: '{pred["evidence_for"]}',
                    evidence_against: '{pred["evidence_against"]}',
                    resolved: {pred["resolved"]},
                    resolution: '{pred["resolution"]}',
                    created_at: '{now_str}'
                }})
                """
                conn.execute(ins_pred)
        print("Ingested Report 16 Predictions.")

        # 6. MONOPOLY VECTORS (3 entries)
        monopolies = [
            {
                "id": "monopoly_btm_nuclear",
                "name": "Behind-the-Meter Nuclear Datacenter Campus",
                "description": "Co-locating gigawatt-scale AI computing directly behind the generator busbar of licensed nuclear facilities, entirely bypassing regional RTO transmission queues and distribution fees.",
                "why_scarce": "Strict physical scarcity of existing operational nuclear sites, NRC licensed containment boundaries, and 10-mile emergency planning zones.",
                "market_size_2035": "$100B+ annual baseload power contracts.",
                "who_to_beat": '["Constellation Energy", "Talen Energy", "NextEra Energy", "Vistra Corp"]',
                "entry_strategy": "Direct acquisition of retiring coal/industrial sites with high-voltage switchyards paired with turnkey SMR deployments.",
                "chokepoint": "Existing high-voltage transmission interconnect rights and dual-feed cooling water allocations.",
                "build_sequence": '["Secure site control with grandfathered interconnection", "Contract SMR vendor capacity", "Execute long-term hyperscaler offtake PPA"]'
            },
            {
                "id": "monopoly_haleu_enrichment",
                "name": "Western Commercial HALEU Enrichment Hegemony",
                "description": "Controlling the sole non-Russian supply chain for High-Assay Low-Enriched Uranium (10-20% U-235) required to fuel Generation IV fast reactors, HTGRs, and spaceborne nuclear propulsion.",
                "why_scarce": "Centrifuge cascade manufacturing requires specialized high-tensile carbon-fiber rotors and 5-7 year NRC Class 1 licensing reviews.",
                "market_size_2035": "$15B+ annual nuclear fuel supply market.",
                "who_to_beat": '["Tenex (Russia)", "Centrus Energy", "Urenco Group", "Orano"]',
                "entry_strategy": "Back Centrus / Urenco domestic cascade expansions via long-term supply agreements and DOE loan guarantees.",
                "chokepoint": "Licensed centrifuge enrichment cascades and UF6 to UCO/U-Zr chemical deconversion facilities.",
                "build_sequence": '["Secure NRC Part 70 category 1 license", "Erect AC-100 gas centrifuge cascades", "Lock in 10-year utility feedstock contracts"]'
            },
            {
                "id": "monopoly_egs_geothermal",
                "name": "Advanced EGS Geothermal Firm Baseload",
                "description": "Harvesting continuous 300°C subterranean thermal energy via horizontal multistage stimulation in deep granitic formations, delivering 95% capacity factor baseload power without fuel supply chains.",
                "why_scarce": "Hard-rock directional drilling expertise, deep subsurface microseismic telemetry, and exclusive high-temperature resource rights.",
                "market_size_2035": "$40B+ annual baseload power market.",
                "who_to_beat": '["Fervo Energy", "Eavor Technologies", "Ormat Technologies"]',
                "entry_strategy": "Deploy automated high-temperature drilling rigs in West Texas and Great Basin adjacent to major AI datacenter fiber corridors.",
                "chokepoint": "Deep subsurface granite fracture network conductivity and water-free closed-loop working fluids.",
                "build_sequence": '["Acquire deep geothermal mineral leases", "Drill 3,000m horizontal laterals", "Execute 20-year firm clean power PPA with hyperscalers"]'
            }
        ]

        for m in monopolies:
            check_m = f"MATCH (mv:MonopolyVector) WHERE mv.name = '{m['name']}' RETURN mv.id"
            res_m = conn.execute(check_m)
            if not res_m.has_next():
                ins_m = f"""
                CREATE (mv:MonopolyVector {{
                    id: '{m["id"]}',
                    name: '{m["name"]}',
                    description: '{m["description"]}',
                    why_scarce: '{m["why_scarce"]}',
                    market_size_2035: '{m["market_size_2035"]}',
                    who_to_beat: '{m["who_to_beat"]}',
                    entry_strategy: '{m["entry_strategy"]}',
                    chokepoint: '{m["chokepoint"]}',
                    build_sequence: '{m["build_sequence"]}'
                }})
                """
                conn.execute(ins_m)
        print("Ingested Report 16 Monopoly Vectors.")

        # 7. RELATIONSHIPS (ENABLES and CONSTRAINS)
        rel_enables = [
            ("tech_oklo_aurora", "monopoly_btm_nuclear"),
            ("tech_terrapower_natrium", "monopoly_btm_nuclear"),
            ("tech_xenergy_triso", "monopoly_btm_nuclear"),
            ("tech_kairos_flibe", "monopoly_btm_nuclear"),
            ("tech_centrus_haleu", "monopoly_haleu_enrichment"),
            ("tech_fervo_egs", "monopoly_egs_geothermal"),
            ("tech_eavor_loop", "monopoly_egs_geothermal")
        ]

        for tech_id, mv_id in rel_enables:
            try:
                rel_q = f"""
                MATCH (t:Technology {{id: '{tech_id}'}}), (m:MonopolyVector {{id: '{mv_id}'}})
                CREATE (t)-[:ENABLES]->(m)
                """
                conn.execute(rel_q)
            except Exception as e:
                pass # Relationship might already exist

        rel_constrains = [
            ("const_carnot_heat_engines", "tech_nuscale_voygr"),
            ("const_neutron_moderation", "tech_oklo_aurora"),
            ("const_triso_sic_failure", "tech_xenergy_triso"),
            ("const_triso_sic_failure", "tech_kairos_flibe"),
            ("const_steel_creep_limit", "tech_terrapower_natrium"),
            ("const_haleu_swu_deficit", "tech_centrus_haleu"),
            ("const_grid_transformer_leadtime", "tech_bloom_sofc"),
            ("const_cooling_water_availability", "tech_nuscale_voygr"),
            ("const_dry_cooling_penalty", "tech_eavor_loop"),
            ("const_fusion_triple_product", "tech_helion_fusion"),
            ("const_fusion_triple_product", "tech_cfs_rebco")
        ]

        for const_id, tech_id in rel_constrains:
            try:
                rel_qc = f"""
                MATCH (c:PhysicsConstraint {{id: '{const_id}'}}), (t:Technology {{id: '{tech_id}'}})
                CREATE (c)-[:CONSTRAINS]->(t)
                """
                conn.execute(rel_qc)
            except Exception as e:
                pass # Relationship might already exist

        print("Established ENABLES and CONSTRAINS Relationships.")

        # CENSUS VERIFICATION
        print("\n--- KÙZUDB CENSUS POST-REPORT-16 INGESTION ---")
        tables = ["Company", "Technology", "PhysicsConstraint", "ResourceNode", "Prediction", "MonopolyVector", "Founder", "MentalModel", "Decision"]
        for t in tables:
            try:
                cnt = conn.execute(f"MATCH (n:{t}) RETURN count(n)").get_next()[0]
                print(f"  {t.ljust(20)} : {cnt} nodes")
            except Exception as e:
                print(f"  {t.ljust(20)} : {e}")

        # Relationship Census
        rel_tables = ["ENABLES", "CONSTRAINS"]
        for r in rel_tables:
            try:
                cnt_r = conn.execute(f"MATCH ()-[rel:{r}]->() RETURN count(rel)").get_next()[0]
                print(f"  Rel {r.ljust(16)} : {cnt_r} edges")
            except Exception as e:
                print(f"  Rel {r.ljust(16)} : {e}")

        print("\nSUCCESS: Report 16 fully extracted, ingested, and linked in KùzuDB!")
        success = True

    except RuntimeError as e:
        if "lock" in str(e).lower():
            attempts += 1
            time.sleep(0.01)
        else:
            print("Database Error:", e)
            sys.exit(1)

if not success:
    print("Failed to acquire lock after 1000 attempts.")
    sys.exit(1)
