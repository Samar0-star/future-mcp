"""Wave 4 Seed Data for Future OS Knowledge Graph.

Domains Covered:
1. Space: Launch, Satellites & Off-World Expansion
2. Energy: Fusion, Fission & Hyperscaler Power
3. Sovereign Capital & Geopolitics of Frontier Tech
4. Economics of Abundance: Money, Labor & Post-Scarcity
5. Adjacent & Under-Discussed Frontiers
"""

import asyncio
import logging
from typing import Optional

logger = logging.getLogger(__name__)

# ═══════════════════════════════════════════════════════════════
# 1. COMPANIES (22 ENTITIES)
# ═══════════════════════════════════════════════════════════════

COMPANIES = [
    {
        "id": "comp_spacex",
        "name": "Space Exploration Technologies Corp. (SpaceX)",
        "domain": "dom_space",
        "vision": "Make humanity multi-planetary via reusable Starship launch architecture and orbital AI compute infrastructure.",
        "infrastructure_layer": "Orbital Launch & Constellation Transport",
        "monopoly_vector": "Heavy-lift launch volume monopoly (>90% global mass-to-orbit) and Starlink global low-latency LEO network.",
        "moat_type": "Manufacturing scale, full-flow staged combustion engine metallurgy, vertical integration, and Starlink cash flow engine.",
        "founder_leverage": "Elon Musk vertical integration across SpaceXAI, Tesla robotics, and xAI data networks.",
        "terafab_relationship": "Orbital datacenter customer and primary launch vehicle provider for spaceborne compute payloads.",
        "capital_path": "Completed historic Nasdaq IPO on June 12, 2026 (Ticker: SPCX) raising $75B-$86B at ~$1.8T valuation post-xAI merger.",
        "asi_survival": "High - critical sovereign transport link to orbital power, planetary colonization, and extraterrestrial compute redundancy.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_blue_origin",
        "name": "Blue Origin, LLC",
        "domain": "dom_space",
        "vision": "Millions of people living and working in space to benefit Earth, anchored by New Glenn and Blue Moon lunar landers.",
        "infrastructure_layer": "Heavy Launch & Cislunar Transportation",
        "monopoly_vector": "BE-4 engine industrial supply chain and NASA Artemis Human Landing System (HLS) contract lock.",
        "moat_type": "Sustained Bezos equity funding, large-scale Cape Canaveral pad infrastructure, deep NASA institutional integration.",
        "founder_leverage": "Jeff Bezos institutional capitalization backed by Coatue and global institutional syndicates.",
        "terafab_relationship": "Alternative launch provider for orbital manufacturing platforms and cislunar industrial habitats.",
        "capital_path": "Valued at $130B following a $10B private institutional round in July 2026 ($4B Coatue, $2B Bezos, $4B institutions).",
        "asi_survival": "High - massive cislunar cargo capacity and industrial backing ensure permanent presence in planetary orbit.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_rocket_lab",
        "name": "Rocket Lab USA, Inc.",
        "domain": "dom_space",
        "vision": "Provide end-to-end space missions: launch services, spacecraft design, satellite components, and on-orbit management.",
        "infrastructure_layer": "Medium-Lift Launch (Neutron) & Satellite Component Fabrication",
        "monopoly_vector": "Sole high-cadence commercial alternative to SpaceX (Electron small-lift) + Neutron medium-lift constellation launcher.",
        "moat_type": "Flight heritage (50+ Electron launches), vertically integrated space systems (reaction wheels, star trackers, solar panels).",
        "founder_leverage": "Peter Beck visionary aerospace engineering, lean operational execution, relentless cadence.",
        "terafab_relationship": "Satellite bus provider and secondary launch redundancy for private orbital compute constellations.",
        "capital_path": "Public (Nasdaq: RKLB); market capitalization ~$38B-$41B as of Sep 2026; commercial and defense backlog reaching $2.36B.",
        "asi_survival": "Medium-High - essential redundancy against launch monopolies; deep US DoD Space Force contract integration.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_axiom_space",
        "name": "Axiom Space, Inc.",
        "domain": "dom_space",
        "vision": "Build the world's first commercial space station to foster a thriving low-Earth orbit economy as the ISS retires.",
        "infrastructure_layer": "Commercial Low-Earth Orbit Space Station Infrastructure",
        "monopoly_vector": "NASA ISS commercial port docking rights & exclusive astronaut training pipeline for sovereign nations.",
        "moat_type": "NASA Phase 2 docking contract, Thales Alenia module manufacturing contracts, sovereign astronaut mission pipeline.",
        "founder_leverage": "Mike Suffredini (former NASA ISS Program Manager for 10 years) + Kam Ghaffarian (aerospace serial entrepreneur).",
        "terafab_relationship": "Hosts orbital microgravity datacenter nodes, advanced materials fabrication, and bio-printing payloads.",
        "capital_path": "Series C funding raised over $350M; private valuation ~$2.2B with backing from sovereign and Gulf wealth funds.",
        "asi_survival": "Medium - critical physical platform for early orbital microgravity manufacturing and sovereign off-world research.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_vast_space",
        "name": "Vast Space",
        "domain": "dom_space",
        "vision": "Develop artificial-gravity space stations to expand human civilization across the solar system.",
        "infrastructure_layer": "Artificial Gravity & Commercial Space Station Habitats",
        "monopoly_vector": "First commercial single-module space station in orbit (Haven-1) launched via SpaceX Falcon 9.",
        "moat_type": "Jed McCaleb private self-funding, rapid iterative hardware fabrication, Haven-1 single-launch simplicity.",
        "founder_leverage": "Jed McCaleb (crypto/tech billionaire deploying hundreds of millions in personal capital to accelerate space colonization).",
        "terafab_relationship": "Platform for microgravity semiconductor crystal growth and orbital edge compute hardware validation.",
        "capital_path": "Total funding reached $500M in March 2026 (including $300M from Jed McCaleb); Haven-1 commercial station launch targeted for Q1 2027.",
        "asi_survival": "Medium - provides independent commercial habitat and orbital edge compute capability free of NASA bureaucratic drag.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_varda_space",
        "name": "Varda Space Industries, Inc.",
        "domain": "dom_space",
        "vision": "Manufacture life-saving pharmaceuticals and novel high-performance inorganic materials in orbital microgravity.",
        "infrastructure_layer": "Orbital Microgravity Manufacturing & Reentry",
        "monopoly_vector": "Autonomous atmospheric reentry capsule technology and FDA-compliant orbital drug crystallization IP.",
        "moat_type": "Flight-proven hypersonic Mach 25 heat shield reentry physics, FAA orbital return licensing, pharmaceutical polymorph patents.",
        "founder_leverage": "Delian Asparouhov and Will Bruey combining Founders Fund venture velocity with SpaceX avionics rigor.",
        "terafab_relationship": "First commercial producer of space-crystallized biopharma molecules returning to Earth market.",
        "capital_path": "Series B raised $90M led by Caffeinated Capital; cumulative funding ~$145M; valuation ~$500M.",
        "asi_survival": "High - high gross margin unit economics leveraging physics of zero-g convectionless fluid dynamics.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_astroforge",
        "name": "AstroForge, Inc.",
        "domain": "dom_space",
        "vision": "Mine platinum group metals and critical industrial volatiles from deep space near-Earth metallic asteroids.",
        "infrastructure_layer": "Off-World Asteroid Mining & Refining",
        "monopoly_vector": "First-mover commercial exploration rights and vacuum chemical vapor refining technology for M-type asteroids.",
        "moat_type": "Deep-space proprietary satellite propulsion, vacuum refining IP, high-risk deep-space flight heritage.",
        "founder_leverage": "Matt Gialich and Jose Acain executing agile, low-cost commercial deep-space prospecting missions.",
        "terafab_relationship": "Long-term supplier of off-world platinum, iridium, and rare catalytic elements for terrestrial terafabs.",
        "capital_path": "Series A raised $40M led by Nova Aerospace and Initialized; preparing Odin and Vestri deep space target missions.",
        "asi_survival": "High - ultimate supply vector for rare physical elements essential to post-terrestrial superintelligence infrastructure.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_cfs",
        "name": "Commonwealth Fusion Systems (CFS)",
        "domain": "dom_energy",
        "vision": "Deploy clean, limitless commercial fusion power via compact high-field superconducting tokamaks.",
        "infrastructure_layer": "Commercial Fusion Power Generation",
        "monopoly_vector": "Rare-Earth Barium Copper Oxide (REBCO) 20-Tesla magnet architecture and MIT fusion IP rights.",
        "moat_type": "World-leading high-temperature superconducting magnet manufacturing, SPARC net energy demonstration facility, deep patent portfolio.",
        "founder_leverage": "Bob Mumgaard and MIT Plasma Science & Fusion Center spinout team with institutional academic supremacy.",
        "terafab_relationship": "Direct power generator for gigawatt AI training clusters and industrial semiconductor fabs.",
        "capital_path": "Cumulative funding reached $4.0B as of August 2026, anchored by a $1.0B equity round in July/Aug 2026.",
        "asi_survival": "Absolute - primary candidate for post-2032 zero-carbon baseload energy powering terrestrial superintelligence.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_helion",
        "name": "Helion Energy, Inc.",
        "domain": "dom_energy",
        "vision": "Build the world's first commercial fusion power plant using pulsed magneto-inertial aneutronic D-³He fusion.",
        "infrastructure_layer": "Direct Inductive Fusion Generation",
        "monopoly_vector": "Direct electrical conversion from plasma expansion, bypassing steam turbines and Carnot thermal limits.",
        "moat_type": "Patented field-reversed configuration (FRC) colliders, world-first fusion radioactive materials operating license (June 2026).",
        "founder_leverage": "David Kirtley combining advanced plasma physics with rapid iterative hardware building and Sam Altman backing.",
        "terafab_relationship": "Contracted firm clean baseload supplier for Microsoft AI datacenter infrastructure (50 MWe PPA by 2028).",
        "capital_path": "Series G raised $465M in June 2026, bringing total private equity and milestone commitments to ~$1.5B.",
        "asi_survival": "Absolute - near-zero marginal cost direct inductive electricity generation matching AI server power profiles.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_tae",
        "name": "TAE Technologies, Inc.",
        "domain": "dom_energy",
        "vision": "Deliver safe, non-radioactive, aneutronic commercial fusion power using hydrogen-boron (p-B11) fuel cycles.",
        "infrastructure_layer": "Aneutronic High-Temperature Fusion",
        "monopoly_vector": "Field-Reversed Configuration (FRC) p-B11 reactor geometry producing zero neutron activation or meltdown risk.",
        "moat_type": "Over 1,400 granted and pending patents, proprietary high-energy neutral beam injection accelerators, Norman/Copernicus data.",
        "founder_leverage": "Michl Binderbauer long-term physics leadership and institutional bipartisan political alignment.",
        "terafab_relationship": "Clean, unshielded urban baseload generator capable of siting directly adjacent to metropolitan AI hubs.",
        "capital_path": "Announced definitive public merger agreement with TMTG on Dec 18, 2025 in >$6.0B all-stock transaction; pending regulatory closing targeted for Q4 2026.",
        "asi_survival": "High - eliminates radioactive waste and neutron embrittlement issues that plague conventional DT fusion.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_oklo",
        "name": "Oklo Inc.",
        "domain": "dom_energy",
        "vision": "Commercialize fast fission microreactors (Aurora) to provide clean, reliable, decentralized power to datacenters.",
        "infrastructure_layer": "Advanced Fast Fission SMRs",
        "monopoly_vector": "Compact 15-50 MWe metallic-fueled sodium fast reactor design optimized for direct behind-the-meter colocation.",
        "moat_type": "HALEU fuel supply relationships, passive decay heat physics (no operator intervention needed), Sam Altman chair.",
        "founder_leverage": "Jacob DeWitte and Caroline Cochran navigating NRC fast reactor licensing frameworks with Silicon Valley speed.",
        "terafab_relationship": "Direct power source for remote, off-grid AI inference datacenters and industrial facilities.",
        "capital_path": "Public (NYSE: OKLO); market capitalization ~$7.4B-$7.7B as of Sep 2026; pursuing FERC transmission queue disputes and hyperscaler PPAs.",
        "asi_survival": "High - modular, decentralized nuclear power eliminates dependence on congested regional electric grids.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_nuscale",
        "name": "NuScale Power Corporation",
        "domain": "dom_energy",
        "vision": "Scale light-water small modular nuclear reactors to meet global decarbonization and industrial baseload power needs.",
        "infrastructure_layer": "Light-Water Small Modular Fission",
        "monopoly_vector": "First and only SMR design to receive Standard Design Approval and certification from the US Nuclear Regulatory Commission (NRC).",
        "moat_type": "Regulatory NRC certification moats, Fluor engineering backing, standard pressurized light water reactor physics.",
        "founder_leverage": "José Reyes decades of Oregon State nuclear thermal hydraulics and passive safety research.",
        "terafab_relationship": "Multi-module VOYGR plants powering sovereign computing parks and municipal utility grids.",
        "capital_path": "Public (NYSE: SMR); market cap ~$4.0B as of Sep 2026; ENTRA1 collaboration with TVA and RoPower project in Romania.",
        "asi_survival": "Medium-High - regulatory approved light-water design, though constrained by high capital expenditure per kilowatt.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_xenergy",
        "name": "X-energy (X-Energy Reactor Company, LLC)",
        "domain": "dom_energy",
        "vision": "Deploy high-temperature gas-cooled SMRs and meltdown-proof TRISO pebble-bed fuel for electricity and industrial steam.",
        "infrastructure_layer": "High-Temperature Gas-Cooled SMRs & TRISO Fuel",
        "monopoly_vector": "Xe-100 80 MWe modular HTGR design and proprietary TRISO-X nuclear fuel fabrication facility in Oak Ridge.",
        "moat_type": "TRISO fuel containment physics (retains fission products >1,600°C), DOE ARDP cost-share award, Amazon backing.",
        "founder_leverage": "Kam Ghaffarian serial deep tech venture creation (X-energy, Axiom Space, Intuitive Machines).",
        "terafab_relationship": "Contracted provider of 5+ GW of SMR capacity for Amazon Web Services AI datacenters through 2039.",
        "capital_path": "Anchored by a $500M Series C-1 financing round in October 2024 led by Amazon; expanding Energy Northwest 320 MWe site.",
        "asi_survival": "Absolute - TRISO safety physics combined with Amazon balance sheet guarantees large-scale commercial deployment.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_kairos",
        "name": "Kairos Power LLC",
        "domain": "dom_energy",
        "vision": "Accelerate clean energy transition with fluoride salt-cooled high-temperature reactors utilizing low-pressure Flibe salt.",
        "infrastructure_layer": "Molten Salt-Cooled High-Temperature Fission",
        "monopoly_vector": "KP-FHR low-pressure liquid Flibe coolant coupled with TRISO pebble-bed fuel, eliminating high-pressure vessels.",
        "moat_type": "NRC Hermes 2 construction permits, low-pressure safety envelope, Google 500 MW Master Plant Agreement.",
        "founder_leverage": "Mike Laufer and UC Berkeley nuclear engineering department spinout combining thermal salt IP with rapid testing.",
        "terafab_relationship": "Sole advanced nuclear provider selected by Google under a 500 MW fleet agreement through 2035.",
        "capital_path": "Secured August 2025 TVA PPA for 50 MW from Hermes 2; supported by Google offtake and DOE ARDP grants.",
        "asi_survival": "Absolute - high thermodynamic thermal efficiency (42-45%) and low containment cost deliver premier datacenter LCOE.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_terrapower",
        "name": "TerraPower, LLC",
        "domain": "dom_energy",
        "vision": "Develop advanced liquid sodium-cooled fast reactors with integrated molten salt energy storage to reinvent baseload power.",
        "infrastructure_layer": "Sodium-Cooled Fast Reactor & Energy Storage",
        "monopoly_vector": "Natrium 345 MWe sodium-cooled fast reactor with 1 GWh molten salt thermal storage delivering 500 MWe peak power.",
        "moat_type": "Bill Gates founding backing, NRC construction permit granted (March 2026), Kemmerer WY site construction underway.",
        "founder_leverage": "Bill Gates capital backing, Nathan Myhrvold Intellectual Ventures lineage, world-class sodium materials scientists.",
        "terafab_relationship": "Grid-scale baseload and flexible ramping provider for high-intermittent Western datacenter corridors.",
        "capital_path": "Over $1B private capital raised plus $2B DOE ARDP cost-share; nuclear island construction commenced April 2026.",
        "asi_survival": "High - unpressurized sodium cooling and gigawatt-hour thermal storage offer unmatched load-following flexibility.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_climeworks",
        "name": "Climeworks AG",
        "domain": "dom_adjacent",
        "vision": "Capture carbon dioxide directly from the air at gigaton scale to reverse global climate change.",
        "infrastructure_layer": "Direct Air Capture (DAC) Sorbent Systems",
        "monopoly_vector": "Solid amine-functionalized chemical filter matrix and basalt mineralization partnership with Carbfix.",
        "moat_type": "Operational flight heritage on Orca (4k t/yr) and Mammoth (36k t/yr) plants in Iceland; corporate CDR forward contracts.",
        "founder_leverage": "Christoph Gebald and Jan Wurzbacher pioneering commercial DAC engineering from ETH Zurich.",
        "terafab_relationship": "Carbon offset and carbon-neutral certification partner for hyperscaler AI infrastructure operators.",
        "capital_path": "Over $800M in cumulative private equity raised from Partners Group, GIC, and Swiss institutional funds.",
        "asi_survival": "Medium-High - critical civilizational buffer against climate tipping points, though bound by thermal regeneration energy costs.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_charm",
        "name": "Charm Industrial",
        "domain": "dom_adjacent",
        "vision": "Remove gigatons of atmospheric carbon by converting agricultural biomass into bio-oil for permanent deep-well injection.",
        "infrastructure_layer": "Biomass Carbon Removal & Storage (BiCRS)",
        "monopoly_vector": "Fast pyrolysis bio-oil production paired with EPA Class V deep underground injection well permits.",
        "moat_type": "EPA Class V injection permits, proprietary mobile pyrolyzer fleet, high-durability 1,000+ year carbon sequestration math.",
        "founder_leverage": "Peter Reinhardt (former Segment CEO) bringing Silicon Valley SaaS operational discipline to heavy industrial carbon removal.",
        "terafab_relationship": "Leading carbon removal supplier to Frontier syndicate, JPMorgan Chase, and tech hyperscalers.",
        "capital_path": "Secured 61,500-ton removal deal and $20M debt facility from JPMorgan Chase in June 2026; Series B led by General Catalyst.",
        "asi_survival": "High - superior thermodynamic and capital efficiency compared to mechanical DAC, utilizing biological solar energy.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_upside",
        "name": "Upside Foods, Inc.",
        "domain": "dom_adjacent",
        "vision": "Build a more humane, sustainable food system by cultivating high-quality real meat directly from animal cells.",
        "infrastructure_layer": "Cellular Agriculture & Bioreactor Fermentation",
        "monopoly_vector": "Continuous suspension cell-line culture and FDA/USDA regulatory clearances for cultivated chicken meat.",
        "moat_type": "EPIC production facility IP, Lucius Labs life sciences monetization platform, proprietary serum-free growth media.",
        "founder_leverage": "Uma Valeti cardiology surgical background applying tissue engineering to scalable industrial sustenance.",
        "terafab_relationship": "Biological sustenance supplier for post-scarcity urban centers and high-density industrial hubs.",
        "capital_path": "Series C raised $400M valuing the company at over $1B; diversified into Lucius Labs B2B life sciences services in 2025-2026.",
        "asi_survival": "Medium - navigating state-level legislative pushback (Florida/Texas bans) and bioreactor CapEx intensity.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_good_meat",
        "name": "GOOD Meat (Eat Just, Inc.)",
        "domain": "dom_adjacent",
        "vision": "Produce safe, slaughter-free cultivated chicken and beef at parity with conventional livestock meat.",
        "infrastructure_layer": "Cellular Agriculture & High-Volume Cell Cultivation",
        "monopoly_vector": "First commercial seller of cultivated meat in the world (Singapore 2020) and USDA label approval in the US.",
        "moat_type": "International regulatory track record, large-scale bioreactor partnerships, consumer brand equity.",
        "founder_leverage": "Josh Tetrick relentless capital raising and public advocacy for synthetic biotechnology sustenance.",
        "terafab_relationship": "Alternative protein supplier decoupled from land, water, and agricultural antibiotic supply chains.",
        "capital_path": "Raised over $850M across Eat Just and GOOD Meat divisions; expanding commercial pilots in Southeast Asia.",
        "asi_survival": "Medium - high sensitivity to cell culture media input costs and specialized bioprocess vessel availability.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_mgx",
        "name": "MGX (Abu Dhabi Artificial Intelligence & Technology)",
        "domain": "dom_sovereign_capital",
        "vision": "Deploy sovereign capital at planetary scale to lead global artificial intelligence infrastructure and semiconductor ecosystems.",
        "infrastructure_layer": "Sovereign AI Capital Allocation & Mega-Datacenters",
        "monopoly_vector": "Largest dedicated AI infrastructure fund in the world ($49B Fund I) and co-ownership of Aligned Data Centers ($40B).",
        "moat_type": "Abu Dhabi sovereign balance sheet, Mubadala and G42 parentage, US BIS export license compliance clearance.",
        "founder_leverage": "Sheikh Tahnoon bin Zayed Al Nahyan institutional authority and Peng Xiao technological execution.",
        "terafab_relationship": "Primary sovereign financier and co-owner of hyperscale physical datacenter campuses across North America and GCC.",
        "capital_path": "Closed MGX Fund I at $49.0B in July 2026; target AUM exceeding $100B by 2028; led $40B Aligned acquisition with BlackRock.",
        "asi_survival": "Absolute - unrivaled sovereign liquidity converting petrodollars into permanent ownership of physical AI infrastructure.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_humain",
        "name": "HUMAIN (Saudi National AI Champion)",
        "domain": "dom_sovereign_capital",
        "vision": "Establish Saudi Arabia as the premier global sovereign AI superpower across silicon, compute, models, and hardware.",
        "infrastructure_layer": "Sovereign Full-Stack AI Ecosystem",
        "monopoly_vector": "Sovereign mandate from the $925B Public Investment Fund (PIF) and national ownership of the ALLaM foundation model.",
        "moat_type": "PIF unlimited capital backing, national data authority (SDAIA) integration, Microsoft global Copilot alliance.",
        "founder_leverage": "Crown Prince Mohammed bin Salman Vision 2030 mandate and Dr. Esam Al-Wagait technical governance.",
        "terafab_relationship": "Developer of 1.0 Gigawatt sovereign datacenter corridors in Riyadh, Dammam, and NEOM.",
        "capital_path": "Launched May 2025; raising $2.5B datacenter financing in Sep 2026; multi-billion dollar silicon procurement with NVIDIA/AMD.",
        "asi_survival": "Absolute - sovereign-backed national monopoly controlling the linguistic and computational infrastructure of the Arab world.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_constellation",
        "name": "Constellation Energy Corporation",
        "domain": "dom_energy",
        "vision": "Power America's digital and industrial economy with the nation's largest fleet of zero-carbon nuclear baseload generation.",
        "infrastructure_layer": "Utility-Scale Nuclear Fleet Operations",
        "monopoly_vector": "Ownership of 21 commercial nuclear reactors (>22,000 MW capacity) and Three Mile Island (Crane Clean Energy) restart.",
        "moat_type": "NRC operational licenses, nuclear fuel management infrastructure, 20-year exclusive PPA with Microsoft (835 MW).",
        "founder_leverage": "Joe Dominguez navigating FERC power market tariffs and structuring record-breaking corporate hyperscaler PPAs.",
        "terafab_relationship": "Primary firm power utility counterparty for PJM datacenter clusters and AI training campuses.",
        "capital_path": "Public (Nasdaq: CEG); market capitalization ~$101B-$106B as of Sep 2026; investment-grade balance sheet executing $1.6B Crane Clean Energy Center (TMI Unit 1) restart with 20-year Microsoft PPA.",
        "asi_survival": "Absolute - the irreplaceable baseload backbone of North American digital infrastructure through 2040.",
        "created_at": "2026-09"
    }
]

# ═══════════════════════════════════════════════════════════════
# 2. TECHNOLOGIES (18 ENTITIES)
# ═══════════════════════════════════════════════════════════════

TECHNOLOGIES = [
    {
        "id": "tech_ffsc_methalox",
        "name": "Full-Flow Staged Combustion Methalox Engine (Raptor 3)",
        "domain": "dom_space",
        "trl": 8,
        "description": "Dual preburner rocket engine burning liquid methane and oxygen at 350 bar chamber pressure with zero propellant waste.",
        "physical_bottleneck": "Turbopump oxygen-rich metallurgy corrosion and extreme chamber thermal boundary layer erosion.",
        "capital_bottleneck": "Multi-billion dollar test stand infrastructure and rapid iterative destructive flight testing.",
        "when_mature": "2026",
        "who_owns_it": "SpaceX",
        "opportunity_gap": "Enables 100% reusable Starship architecture reducing payload launch cost to <$100/kg.",
        "asi_acceleration": "Extreme"
    },
    {
        "id": "tech_orbital_crystallization",
        "name": "Orbital Microgravity Pharmaceutical Crystallization",
        "domain": "dom_space",
        "trl": 7,
        "description": "Formulating high-purity protein, small molecule, and mRNA crystal lattices in zero-g without sedimentation or convection.",
        "physical_bottleneck": "Capsule atmospheric reentry vibration (g-loading) and micro-gravity crystallization kinetics kinetics.",
        "capital_bottleneck": "High launch and autonomous reentry capsule manufacturing and licensing costs.",
        "when_mature": "2027",
        "who_owns_it": "Varda Space Industries",
        "opportunity_gap": "Creates shelf-stable, high-bioavailability crystalline polymorphs of oncological and antiviral biologics.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_asteroid_refining",
        "name": "Asteroid Volatile & Metallic Flash Vapor Refining",
        "domain": "dom_space",
        "trl": 4,
        "description": "Extracting platinum group metals and volatile water/CO from asteroid regolith in vacuum using solar thermal flash heating.",
        "physical_bottleneck": "Zero-gravity mechanical anchoring, abrasive regolith wear, and vacuum chemical separation dynamics.",
        "capital_bottleneck": "Deep space propulsion transit costs and 24-36 month mission return feedback loops.",
        "when_mature": "2033",
        "who_owns_it": "AstroForge, TransAstra",
        "opportunity_gap": "Access to billions of tons of platinum, iridium, and nickel without terrestrial environmental degradation.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_commercial_leo_station",
        "name": "Commercial LEO Modular Inflatable Space Station",
        "domain": "dom_space",
        "trl": 6,
        "description": "Privately owned, human-rated orbital habitats providing automated laboratory bays and microgravity manufacturing ports.",
        "physical_bottleneck": "Micrometeoroid and orbital debris (MMOD) shielding and closed-loop environmental life support (ECLSS) recycling.",
        "capital_bottleneck": "Human-rating certification capital requirements and dependence on commercial launch providers.",
        "when_mature": "2029",
        "who_owns_it": "Axiom Space, Vast Space, Blue Origin / Sierra Space",
        "opportunity_gap": "Prevents the loss of low Earth orbit laboratory access following planned ISS retirement in 2030.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_hts_rebco_tokamak",
        "name": "High-Temperature Superconducting REBCO Tokamak",
        "domain": "dom_energy",
        "trl": 6,
        "description": "Compact fusion reactor utilizing Rare-Earth Barium Copper Oxide tape magnets generating 20+ Tesla magnetic fields.",
        "physical_bottleneck": "Plasma edge localized modes (ELMs), divertor heat flux limits (>20 MW/m2), and quench protection in HTS tape.",
        "capital_bottleneck": "Global supply constraint and high cost of REBCO superconducting tape ($50-$100/meter).",
        "when_mature": "2031",
        "who_owns_it": "Commonwealth Fusion Systems (CFS), Tokamak Energy",
        "opportunity_gap": "Reduces physical reactor volume by 40x compared to ITER, enabling commercial modular fusion power.",
        "asi_acceleration": "Extreme"
    },
    {
        "id": "tech_pulsed_frc_fusion",
        "name": "Pulsed Field-Reversed Configuration Magneto-Inertial Fusion",
        "domain": "dom_energy",
        "trl": 6,
        "description": "Colliding high-beta plasmoids compressed by magnetic fields to 150M C with direct inductive electric energy recovery.",
        "physical_bottleneck": "High-voltage solid-state switch rise times (<100 ns) and magnetic flux loss during compression.",
        "capital_bottleneck": "Repetitive pulsed capacitor bank fabrication and Helium-3 isotope procurement.",
        "when_mature": "2028",
        "who_owns_it": "Helion Energy",
        "opportunity_gap": "Direct electrical conversion with >85% theoretical recovery efficiency, completely eliminating steam turbines.",
        "asi_acceleration": "Extreme"
    },
    {
        "id": "tech_aneutronic_pb11_fusion",
        "name": "Aneutronic Proton-Boron-11 (p-B11) Beam Fusion",
        "domain": "dom_energy",
        "trl": 5,
        "description": "Clean fusion of protons and boron-11 yielding non-radioactive alpha particles and zero primary neutron radiation.",
        "physical_bottleneck": "Bremsstrahlung radiation energy losses exceeding fusion yield without non-thermal plasma ion distributions.",
        "capital_bottleneck": "Multi-megawatt high-energy neutral beam injection accelerators and large experimental vacuum vessels.",
        "when_mature": "2033",
        "who_owns_it": "TAE Technologies",
        "opportunity_gap": "Zero nuclear waste, zero meltdown risk, and zero reactor vessel neutron activation embrittlement.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_smr_molten_salt",
        "name": "Fluoride Salt-Cooled High-Temperature Pebble-Bed Reactor (KP-FHR)",
        "domain": "dom_energy",
        "trl": 7,
        "description": "Low-pressure liquid Flibe molten salt coolant combined with TRISO fuel pebbles and supercritical CO2 power conversion.",
        "physical_bottleneck": "Tritium generation and retention in Flibe salt; redox potential chemical control to prevent nickel alloy corrosion.",
        "capital_bottleneck": "Lithium-7 isotope enrichment supply chain and beryllium handling regulatory safety standards.",
        "when_mature": "2029",
        "who_owns_it": "Kairos Power",
        "opportunity_gap": "Near-atmospheric operating pressure completely eliminates high-pressure containment vessel explosion risks.",
        "asi_acceleration": "Critical"
    },
    {
        "id": "tech_liquid_sodium_fast_fission",
        "name": "Liquid Sodium-Cooled Fast Reactor with Molten Salt Storage",
        "domain": "dom_energy",
        "trl": 7,
        "description": "Unpressurized pool-type sodium fast neutron reactor paired with gigawatt-hour molten salt thermal energy storage.",
        "physical_bottleneck": "Liquid sodium chemical reactivity with water and air; intermediate heat exchanger leak detection.",
        "capital_bottleneck": "Commercial domestic HALEU fuel enrichment capacity and nuclear-grade sodium supply chains.",
        "when_mature": "2030",
        "who_owns_it": "TerraPower",
        "opportunity_gap": "Extracts energy from U-238, reducing nuclear waste half-life while providing 500 MWe peak grid-ramping flexibility.",
        "asi_acceleration": "Critical"
    },
    {
        "id": "tech_htgr_triso_fission",
        "name": "High-Temperature Gas-Cooled TRISO Reactor (Xe-100)",
        "domain": "dom_energy",
        "trl": 6,
        "description": "Helium-cooled 80 MWe modular reactor fueled by spherical TRISO pebbles delivering 750 C core outlet temperatures.",
        "physical_bottleneck": "Silicon carbide TRISO coating uniformity and fission gas retention under high neutron burnup (>160,000 MWd/MTU).",
        "capital_bottleneck": "Licensed commercial HALEU TRISO fuel fabrication line tooling and NRC standard design approvals.",
        "when_mature": "2030",
        "who_owns_it": "X-energy",
        "opportunity_gap": "Co-generates high-temperature industrial heat for chemical processes alongside firm electricity for hyperscale datacenters.",
        "asi_acceleration": "Critical"
    },
    {
        "id": "tech_dac_solid_sorbent",
        "name": "Direct Air Capture with Solid Amine Sorbent Regeneration",
        "domain": "dom_adjacent",
        "trl": 7,
        "description": "Adsorbing dilute ambient CO2 (425 ppm) onto amine-functionalized chemical matrix and desorbing with 100 C low-grade heat.",
        "physical_bottleneck": "Thermodynamic minimum energy of gas separation (2,200 kJ/kg CO2) and sorbent oxidative chemical degradation.",
        "capital_bottleneck": "High CapEx per ton of capacity ($800-$1,200/ton) and massive air contactor fan metal footprints.",
        "when_mature": "2029",
        "who_owns_it": "Climeworks, Global Thermostat",
        "opportunity_gap": "Provides verified, permanent carbon dioxide removal credits required for corporate net-zero compliance.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_biomass_biooil_sequestration",
        "name": "Agricultural Pyrolysis Bio-Oil Deep Geosequestration",
        "domain": "dom_adjacent",
        "trl": 8,
        "description": "Fast pyrolysis of biomass residues into dense, acidic bio-oil injected into deep EPA Class V underground geological wells.",
        "physical_bottleneck": "Bio-oil viscosity, acidity, and polymerization over time; long-term downhole reservoir rock chemical compatibility.",
        "capital_bottleneck": "Mobile pyrolyzer unit fleet manufacturing and agricultural residue supply chain logistics.",
        "when_mature": "2026",
        "who_owns_it": "Charm Industrial",
        "opportunity_gap": "Leverages biological photosynthesis to capture CO2 at <$500/ton, delivering 1,000+ year permanent geological storage.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_suspension_bioreactor_meat",
        "name": "High-Density Suspension Bioreactor Cultivated Protein",
        "domain": "dom_adjacent",
        "trl": 6,
        "description": "Cultivating animal muscle and fat cells in animal-free suspension media within stirred-tank stainless steel bioreactors.",
        "physical_bottleneck": "Bioreactor shear stress limits, oxygen mass transfer coefficients (kLa), and cost of recombinant growth factors.",
        "capital_bottleneck": "Bespoke cleanroom bioreactor facility capital expenditure ($100M+ per commercial facility).",
        "when_mature": "2029",
        "who_owns_it": "Upside Foods, GOOD Meat (Eat Just)",
        "opportunity_gap": "Produces real meat with 90% less land and water consumption and zero slaughterhouse biosecurity risks.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_swro_isobaric_desal",
        "name": "Seawater Reverse Osmosis with Isobaric Energy Recovery",
        "domain": "dom_adjacent",
        "trl": 9,
        "description": "High-pressure membrane desalination utilizing isobaric pressure exchangers to recycle reject brine mechanical energy.",
        "physical_bottleneck": "Membrane biofouling and scaling; thermodynamic osmotic pressure limit (~1.0 kWh/m3 theoretical minimum).",
        "capital_bottleneck": "Titanium piping, high-pressure pump Capex, and hyper-saline environmental brine discharge mitigation.",
        "when_mature": "2025",
        "who_owns_it": "Energy Recovery Inc., IDE Technologies, Veolia",
        "opportunity_gap": "Enables gigawatt-scale AI datacenter campuses and semiconductor fabs in hyper-arid Gulf and desert environments.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_c2pa_provenance_watermark",
        "name": "C2PA JUMBF Cryptographic Content Provenance Manifest",
        "domain": "dom_adjacent",
        "trl": 8,
        "description": "Hardware-signed cryptographic metadata manifests (C2PA v2.3) binding media capture to optical sensors and AI pipelines.",
        "physical_bottleneck": "Metadata stripping during social web transcoding and secure hardware enclave tamper resistance.",
        "capital_bottleneck": "Global firmware standardization across competing camera hardware manufacturers and browser operating systems.",
        "when_mature": "2027",
        "who_owns_it": "C2PA Coalition (Adobe, Microsoft, Google, OpenAI, Sony, Leica)",
        "opportunity_gap": "Preserves epistemic legal and journalistic truth in an internet saturated with hyper-realistic synthetic media.",
        "asi_acceleration": "Critical"
    },
    {
        "id": "tech_compute_dividend_ledger",
        "name": "Post-Labor Sovereign Compute Dividend Ledger",
        "domain": "dom_abundance",
        "trl": 4,
        "description": "Smart-contract protocol redistributing autonomous compute output and energy royalties as universal citizen basic compute vouchers.",
        "physical_bottleneck": "Real-time tokenized scheduling of heterogeneous GPU/TPU cluster workloads without throughput latency.",
        "capital_bottleneck": "National legislative enactment and tax policy integration with sovereign wealth fund revenues.",
        "when_mature": "2030",
        "who_owns_it": "Sovereign States, OpenResearch Consortium",
        "opportunity_gap": "Replaces collapsing payroll tax welfare systems with automated dividends derived from machine intelligence capital.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_sic_waveguide_spatial",
        "name": "Silicon Carbide Optical Waveguide Spatial Micro-Display",
        "domain": "dom_adjacent",
        "trl": 6,
        "description": "High-refractive-index (n>2.6) SiC diffractive waveguides channeling micro-LED photons into ultra-compact, lightweight AR glasses.",
        "physical_bottleneck": "Optical rainbow artifacting, waveguide light leakage efficiency (<5%), and nanoscale etching precision.",
        "capital_bottleneck": "Specialized semiconductor nano-imprint lithography (NIL) fabrication tooling.",
        "when_mature": "2028",
        "who_owns_it": "Meta Reality Labs, Apple",
        "opportunity_gap": "Unlocks true consumer all-day wearable spatial computing without bulky glass prisms or heavy thermal visors.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_swcnt_ballistic_interconnect",
        "name": "Ballistic Single-Walled Carbon Nanotube (SWCNT) Interconnect",
        "domain": "dom_semiconductors",
        "trl": 5,
        "description": "Replacing copper wiring in sub-1nm advanced microprocessors with ballistic carbon nanotubes to bypass electro-migration.",
        "physical_bottleneck": "Chirality control (achieving 99.999% metallic nanotubes) and low-resistance contact interface resistance.",
        "capital_bottleneck": "Integration into standard CMOS cleanroom fab chemical vapor deposition tooling.",
        "when_mature": "2031",
        "who_owns_it": "TSMC, IMEC, Intel",
        "opportunity_gap": "Reduces inter-chip RC delay and heat dissipation by 40%, breaking the copper resistivity scaling wall.",
        "asi_acceleration": "Extreme"
    }
]

# ═══════════════════════════════════════════════════════════════
# 3. PREDICTIONS (15 ENTITIES)
# ═══════════════════════════════════════════════════════════════

PREDICTIONS = [
        {
        "id": "pred_commercial_leo_station_iss",
        "claim": "At least one private commercial space station (Axiom or Vast) will be continuously crewed before the ISS is decommissioned in 2030.",
        "domain": "dom_space",
        "confidence": 0.82,
        "timeframe": "2028-2030",
        "evidence_for": "Axiom module fabrication at Thales Alenia; Vast Haven-1 hardware assembly; NASA Commercial LEO Destinations (CLD) funding.",
        "evidence_against": "Axiom capital expenditure burn rate; life support system orbital validation risks; human-rating safety certification hurdles.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_helion_microsoft_grid_delivery",
        "claim": "Helion Energy will deliver commercial net-electricity from fusion power to the electrical grid under its Microsoft PPA by year-end 2028.",
        "domain": "dom_energy",
        "confidence": 0.65,
        "timeframe": "2028",
        "evidence_for": "Secured world-first fusion operating licenses in June 2026; Series G $465M financing; Orion prototype construction underway in Malaga, WA.",
        "evidence_against": "Plasma compression stability at 150M C; repetitive high-speed solid-state switch fatigue; Helium-3 fuel availability limits.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_cfs_sparc_net_energy",
        "claim": "Commonwealth Fusion Systems SPARC tokamak will achieve scientific net fusion energy (Q > 2) generating >50 MW of fusion power.",
        "domain": "dom_energy",
        "confidence": 0.78,
        "timeframe": "2026-2027",
        "evidence_for": "Demonstrated 20-Tesla REBCO magnet coils; Devens MA facility assembly near completion; $4B in cumulative equity backing.",
        "evidence_against": "Plasma turbulence and edge localized mode (ELM) heat spikes; vacuum vessel structural tolerances under extreme magnetic stresses.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_first_smr_hyperscaler_baseload",
        "claim": "The first commercial Small Modular Reactor (SMR) will achieve full commercial operation providing dedicated behind-the-meter datacenter power.",
        "domain": "dom_energy",
        "confidence": 0.80,
        "timeframe": "2029-2031",
        "evidence_for": "Google-Kairos 500 MW agreement; Amazon-X-energy $500M financing and Washington site; TerraPower Natrium NRC permit granted.",
        "evidence_against": "NRC licensing review timelines; HALEU domestic supply chain shortages; first-of-a-kind (FOAK) construction cost overruns.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
        {
        "id": "pred_gulf_swf_compute_share_2031",
        "claim": "Gulf Sovereign Wealth Funds (UAE MGX, Saudi HUMAIN/PIF) will control over 15% of global high-performance frontier AI accelerator capacity.",
        "domain": "dom_sovereign_capital",
        "confidence": 0.76,
        "timeframe": "2030-2032",
        "evidence_for": "Closing of $49B MGX Fund I; Aligned Data Centers $40B acquisition; Saudi HUMAIN gigawatt buildouts; ultra-cheap solar baseload ($0.012/kWh).",
        "evidence_against": "US Department of Commerce BIS export restrictions; cooling water stress in arid climates; geopolitical scrutiny over non-aligned diplomacy.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_allam_mena_enterprise_standard",
        "claim": "Saudi Arabia's ALLaM foundation model will capture over 60% of all sovereign and enterprise Arabic NLP market share across the GCC.",
        "domain": "dom_sovereign_capital",
        "confidence": 0.84,
        "timeframe": "2027-2029",
        "evidence_for": "August 2026 Microsoft strategic alliance integrating ALLaM into M365 Copilot and Azure; SDAIA government deployment mandates.",
        "evidence_against": "Open-weight models (DeepSeek, Llama 4, Qwen) offering multilingual Arabic support; UAE Falcon model competition.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
        {
        "id": "pred_post_money_refuted_positional_scarcity",
        "claim": "Elon Musk's thesis that 'money won't matter by 2036' will be refuted by hyper-inflation in rival positional assets (prime land, firm energy).",
        "domain": "dom_abundance",
        "confidence": 0.90,
        "timeframe": "2036",
        "evidence_for": "Vinod Khosla rival goods critique; physical limits of metropolitan land; finite baseload electrical generation capacity; human status signaling.",
        "evidence_against": "Mass virtual reality migration reducing physical space demand; orbital habitat expansion; radical material abundance.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_g7_ai_dividend_2030",
        "claim": "At least one G7 nation will formally enact an 'AI Compute Dividend' funded by sovereign compute wealth funds or compute infrastructure royalties.",
        "domain": "dom_abundance",
        "confidence": 0.72,
        "timeframe": "2028-2030",
        "evidence_for": "US Federal Compute Royalty proposals; UK National Algorithmic Wealth Fund green paper; collapse of traditional payroll tax revenues.",
        "evidence_against": "Tech industry lobbying against innovation taxes; fears of capital flight to China or non-regulated jurisdictions.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_dac_cost_reduction_2032",
        "claim": "Direct Air Capture (DAC) levelized carbon removal costs will fall below $300 per metric ton of sequestered CO2.",
        "domain": "dom_adjacent",
        "confidence": 0.68,
        "timeframe": "2030-2033",
        "evidence_for": "Climeworks Mammoth scaling lessons; co-location with waste heat from advanced nuclear SMRs; factory mass manufacturing of air contactors.",
        "evidence_against": "Fundamental thermodynamic dilution limit (425 ppm); solid sorbent oxidative chemical degradation; high fan parasitic electric loads.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_cultivated_meat_bans_overturned",
        "claim": "US federal courts will strike down state-level commercial bans on cultivated meat (Florida and Texas) under federal preemption and Commerce Clause.",
        "domain": "dom_adjacent",
        "confidence": 0.86,
        "timeframe": "2027-2028",
        "evidence_for": "Upside Foods Dormant Commerce Clause lawsuit; USDA/FDA statutory authority over meat inspection; interstate commerce interference precedents.",
        "evidence_against": "States' rights judicial conservative jurisprudence; state agricultural health police powers.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    {
        "id": "pred_c2pa_legal_evidence_mandate",
        "claim": "C2PA cryptographic provenance watermarks will become legally mandatory for digital video admissibility in US federal criminal proceedings.",
        "domain": "dom_adjacent",
        "confidence": 0.84,
        "timeframe": "2028-2030",
        "evidence_for": "Proliferation of real-time synthetic deepfakes; adoption of C2PA by major camera makers (Leica, Sony, Nikon); Federal Rules of Evidence revisions.",
        "evidence_against": "Legacy media compatibility; risk of excluding authentic non-watermarked bystander smartphone recordings.",
        "resolved": False,
        "resolution": "",
        "created_at": "2026-09"
    },
    ]

# ═══════════════════════════════════════════════════════════════
# 4. PHYSICS CONSTRAINTS (7 ENTITIES)
# ═══════════════════════════════════════════════════════════════

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_carnot_efficiency_smr",
        "constraint_name": "Carnot Thermodynamic Thermal Efficiency Limit",
        "domain": "dom_energy",
        "law": "Second Law of Thermodynamics (Maximum thermal efficiency eta = 1 - T_cold / T_hot)",
        "current_limit": "Light-water SMRs achieve 33-37% thermal efficiency (T_hot ~300 C); Advanced HTGRs achieve 42-45% (T_hot ~750 C).",
        "theoretical_limit": "Theoretical Carnot limit for 750 C heat source rejected to 25 C ambient: eta_max = 1 - (298K / 1023K) = 70.8%.",
        "gap_opportunity": "Transition from Rankine steam cycles to closed-loop supercritical CO2 (sCO2) Brayton cycles, increasing thermal efficiency to >50%."
    },
    {
        "id": "phys_lawson_beta_limit",
        "constraint_name": "Lawson Criterion & Magnetic Beta Confinement Limit",
        "domain": "dom_energy",
        "law": "Troyon Beta Limit (beta = <p> / (B^2 / 2*mu0)) and Lawson Triple Product (n * T * tau_E >= 3x10^21 keV*s/m3)",
        "current_limit": "Conventional tokamaks limited to beta < 3-5%; high plasma pressure induces disruptive magnetohydrodynamic (MHD) ballooning modes.",
        "theoretical_limit": "Field-Reversed Configurations (FRCs) theoretical beta approaching 80-90%; high magnetic fields (B > 20T) scale fusion power as B^4.",
        "gap_opportunity": "Utilize 20T+ REBCO HTS magnets to compress volume by 40x, or utilize FRC pulsed compression to achieve high-beta direct energy conversion."
    },
    {
        "id": "phys_tsiolkovsky_exhaust_velocity",
        "constraint_name": "Tsiolkovsky Chemical Rocket Exhaust Velocity Wall",
        "domain": "dom_space",
        "law": "Tsiolkovsky Rocket Equation (Delta-v = v_e * ln(m0 / mf)) and Chemical Enthalpy of Reaction",
        "current_limit": "Methalox chemical exhaust velocity v_e ~3,600-3,800 m/s (Specific impulse Isp ~380s in vacuum; 330s sea level).",
        "theoretical_limit": "Theoretical maximum chemical Isp for H2/O2 ~465s (v_e ~4,560 m/s); physical molecular bond dissociation limit.",
        "gap_opportunity": "Full reusability, orbital propellant refilling (Starship tankers), and transition to nuclear thermal propulsion (NTP, Isp >900s) for deep space."
    },
    {
        "id": "phys_dac_dilution_minimum_work",
        "constraint_name": "Minimum Thermodynamic Work of Gas Separation (DAC Dilution)",
        "domain": "dom_adjacent",
        "law": "Gibbs Free Energy of Mixing (Delta-G = -R * T * sum(n_i * ln(x_i)))",
        "current_limit": "Commercial solid-sorbent DAC consumes 6.0-9.0 Gigajoules (GJ) of thermal and electrical energy per metric ton of CO2 captured.",
        "theoretical_limit": "Thermodynamic absolute minimum work to separate CO2 from 425 ppm ambient air to 100% purity is ~497 kJ/kg CO2 (~0.50 GJ/ton).",
        "gap_opportunity": "Exploit waste industrial heat from SMR nuclear plants and advanced electrochemical pH-swing systems to approach <3.0 GJ/ton."
    },
    {
        "id": "phys_swro_osmotic_minimum",
        "constraint_name": "Seawater Osmotic Pressure & Theoretical Desalination Energy",
        "domain": "dom_adjacent",
        "law": "Van 't Hoff Law of Osmotic Pressure (Pi = sum(M_i * R * T))",
        "current_limit": "Modern commercial SWRO facilities with isobaric energy recovery operate at 2.5-3.5 kWh per cubic meter of potable water.",
        "theoretical_limit": "Theoretical thermodynamic minimum energy for 50% recovery of standard seawater (35,000 ppm TDS) is ~1.06 kWh/m3.",
        "gap_opportunity": "Biomimetic aquaporin membrane channels and high-recovery multi-stage reverse osmosis approaching 1.8-2.0 kWh/m3."
    },
    {
        "id": "phys_copper_resistivity_landauer_limit",
        "constraint_name": "Copper Nanoscale Resistivity Wall & Landauer Erasure Limit",
        "domain": "dom_semiconductors",
        "law": "Fuchs-Sondheimer Surface Scattering and Landauer's Principle (E_min = k_B * T * ln(2))",
        "current_limit": "Copper wire resistivity spikes exponentially below 10nm wire width (exceeding 10x bulk resistivity due to grain boundary reflection).",
        "theoretical_limit": "Ballistic quantum conductance in single-walled carbon nanotubes (G0 = 2e^2 / h) with zero electron scattering.",
        "gap_opportunity": "Replace copper interconnects with aligned single-walled carbon nanotubes and silicon photonics to slash chip interconnect power draw."
    },
    {
        "id": "phys_orbital_radiative_cooling",
        "constraint_name": "Radiative Heat Dissipation in Orbital Vacuum",
        "domain": "dom_space",
        "law": "Stefan-Boltzmann Radiation Law (P / A = epsilon * sigma * (T^4 - T_ambient^4))",
        "current_limit": "Orbital space radiators operating at 300K reject only ~300-400 Watts per square meter of radiator panel surface area.",
        "theoretical_limit": "Radiative rejection scales strictly with T^4; cooling a 10 MW space datacenter at 300K requires >25,000 m2 of radiator surface.",
        "gap_opportunity": "High-temperature silicon photonics/gallium oxide chips operating at 450K+, increasing radiative rejection efficiency by 5x (T^4 scaling)."
    }
]

# ═══════════════════════════════════════════════════════════════
# 5. RESOURCE NODES (9 ENTITIES)
# ═══════════════════════════════════════════════════════════════

RESOURCE_NODES = [
    {
        "id": "res_gulf_swf_liquid_capital",
        "name": "Gulf Sovereign Wealth Fund Liquid AI Capital Pool",
        "type": "Sovereign Financial Reserves",
        "why_scarce": "Massive concentration of deployable, unencumbered liquid capital ($6.2T aggregate AUM) seeking post-hydrocarbon assets.",
        "current_controller": "Governments of Abu Dhabi (ADIA/Mubadala/MGX), Saudi Arabia (PIF), Qatar (QIA), and Kuwait (KIA).",
        "access_path": "Bilateral state partnerships, clean room geopolitical decoupling pacts, and co-investment joint ventures.",
        "value_2040": "$12.0 Trillion deployed across global compute and automated industrial infrastructure."
    },
    {
        "id": "res_haleu_fuel_stockpile",
        "name": "High-Assay Low-Enriched Uranium (HALEU: 5-20% U-235)",
        "type": "Nuclear Fission Fuel",
        "why_scarce": "Historically monopolized by Russian state enricher Tenex; domestic Western commercial centrifuge cascades in early scale-up.",
        "current_controller": "Centrus Energy (Piketon, OH cascade), Urenco, and US Department of Energy (DOE) reserve stockpile.",
        "access_path": "DOE ARDP allocation contracts, long-term commercial enrichment offtake agreements with Centrus/Urenco.",
        "value_2040": "$45 Billion cumulative annual commercial market value powering global SMR fleets."
    },
    {
        "id": "res_rebco_superconducting_tape",
        "name": "Rare-Earth Barium Copper Oxide (REBCO) High-Temperature Superconducting Tape",
        "type": "Advanced Electromagnetic Material",
        "why_scarce": "Complex multi-layer epitaxial vacuum deposition (IBAD/MOCVD) on thin Hastelloy metal tapes with low production yields.",
        "current_controller": "SuperPower Inc. (Furukawa Electric), Fujikura, Western Superconducting Technologies, Commonwealth Fusion Systems supply lock.",
        "access_path": "Long-term multi-year forward supply purchase agreements and dedicated manufacturing line co-financing.",
        "value_2040": "$25 Billion annual market critical for fusion power reactors, compact MRI systems, and maglev transport."
    },
    {
        "id": "res_helium3_reserves",
        "name": "Helium-3 Non-Radioactive Fusion Isotope Reserves",
        "type": "Aneutronic Nuclear Isotope",
        "why_scarce": "Extremely rare on Earth (<0.0001% of atmospheric helium); primarily harvested as byproduct of tritium radioactive decay in nuclear weapons.",
        "current_controller": "US National Nuclear Security Administration (NNSA), Canadian Candu reactors, lunar surface regolith reserves.",
        "access_path": "Government decay byproduct allocations, heavy-water reactor tritium extraction, and future lunar regolith mining.",
        "value_2040": "$5.0 Million per kilogram; primary fuel for aneutronic D-3He commercial fusion power."
    },
    {
        "id": "res_heavy_launch_pad_slots",
        "name": "Super-Heavy Launch Pad Infrastructure Slots (Cape Canaveral & Starbase)",
        "type": "Orbital Real Estate & Range Infrastructure",
        "why_scarce": "Extremely limited coastal geography with open downrange flight corridors, strict blast danger zones, and environmental permits.",
        "current_controller": "US Space Force 45th Space Wing (Cape Canaveral / KSC), SpaceX (Starbase Boca Chica).",
        "access_path": "FAA Commercial Space Transportation licenses, NASA Launch Complex leases, and Space Force range scheduling.",
        "value_2040": "$80 Billion cumulative economic throughput value anchoring global orbital supply lines."
    },
    {
        "id": "res_heavy_rare_earth_elements",
        "name": "Heavy Rare Earth Elements: Dysprosium (Dy) & Neodymium (Nd)",
        "type": "Critical Strategic Minerals",
        "why_scarce": "Refining and separation dominated by Chinese state state foundries (>85% global processing); essential for high-heat permanent magnets.",
        "current_controller": "China Northern Rare Earth Group, MP Materials (Mountain Pass), Lynas Rare Earths.",
        "access_path": "Bilateral critical mineral security pacts, domestic refining incentives (Defense Production Act), recycling innovation.",
        "value_2040": "$60 Billion annual market powering humanoid robot actuators, EV drive units, and wind turbine generators."
    },
    {
        "id": "res_nuclear_grade_sic",
        "name": "High-Purity Silicon Carbide (SiC) for TRISO Nuclear Fuel",
        "type": "Specialized Reactor Containment Material",
        "why_scarce": "Requires ultra-high purity chemical vapor deposition (CVD) to maintain structural integrity under high-dose neutron bombardment (>100 dpa).",
        "current_controller": "Ultratron, Specialty Coatings, Showa Denko, X-energy TRISO-X division.",
        "access_path": "Nuclear safety grade supply chain qualification and long-term exclusive supply agreements with SMR fuel fabricators.",
        "value_2040": "$15 Billion cumulative market anchoring meltdown-proof fourth-generation SMR reactors."
    },
    {
        "id": "res_geological_pore_space_sequestration",
        "name": "Deep Saline Aquifer & Basalt CO2 Sequestration Pore Space",
        "type": "Geological Sequestration Capacity",
        "why_scarce": "Specific subterranean geology required: permeable storage layer capped by impermeable shale seals; stringent EPA Class VI well permits.",
        "current_controller": "US Gulf Coast landowners, Carbfix (Iceland basalt reserves), North Sea energy consortiums.",
        "access_path": "EPA Class VI carbon injection permits, pore space mineral leases, state regulatory mineral right poolings.",
        "value_2040": "$120 Billion global market for permanent, verifiable carbon dioxide removal and sequestration."
    },
    {
        "id": "res_marine_desalination_intake_rights",
        "name": "Coastal Marine Desalination Intake & Brine Discharge Rights",
        "type": "Thermodynamic Water Rights",
        "why_scarce": "Coastal environmental regulations, marine life entrainment restrictions, and coastal real estate competition.",
        "current_controller": "State coastal commissions, Gulf municipal water authorities (Saline Water Conversion Corporation - SWCC).",
        "access_path": "Environmental impact permits, co-location with coastal power plants, subsurface intake well engineering.",
        "value_2040": "$35 Billion annual value ensuring industrial water supply for coastal mega-fabs and AI compute hubs."
    }
]

# ═══════════════════════════════════════════════════════════════
# 6. ASI SCENARIOS (6 ENTITIES)
# ═══════════════════════════════════════════════════════════════

ASI_SCENARIOS = [
    {
        "id": "asi_terrestrial_energy_wall",
        "world": "slowdown",
        "trigger": "Electrical transmission queues (4-5 year transformer backlogs) and FERC behind-the-meter regulatory freezes block new gigawatt AI clusters.",
        "probability": 0.35,
        "timeline": "2026-2032",
        "impact_on_labor": "Temporary slowing of white-collar cognitive labor automation as compute hardware deployment stalls against grid bottlenecks.",
        "impact_on_capital": "Hyper-valuation of companies controlling permitted power (nuclear utilities, SMR vendors, private gas peakers); tech CapEx rerouted into energy infrastructure.",
        "impact_on_humanity": "Delay in Artificial Superintelligence deployment prevents abrupt macroeconomic shocks, granting institutional buffer time.",
        "winners": "Nuclear utility operators (Constellation, Vistra), SMR vendors (Kairos, X-energy, Oklo), geothermal firms (Fervo).",
        "losers": "Pure-play cloud hyperscalers without captive power assets; high-burn foundational AI labs unable to train next-gen models.",
        "recommended_position": "Overweight independent power producers, SMR hardware innovators, and behind-the-meter microgrid developers."
    },
    {
        "id": "asi_sovereign_compute_cartel",
        "world": "hard_asi",
        "trigger": "Gulf sovereign wealth funds (MGX, HUMAIN) and select sovereign states capture dominant share of global compute capacity via boundless energy and liquid capital.",
        "probability": 0.40,
        "timeline": "2029-2035",
        "impact_on_labor": "Nationalization of key intellectual labor categories; sovereign AI tools deployed to administer citizen services and state-owned enterprises.",
        "impact_on_capital": "Global technological capital flows centralize in Abu Dhabi, Riyadh, and sovereign alliances; private venture capital marginalized.",
        "impact_on_humanity": "Bifurcation of global civilization into compute-rich sovereign enclaves and compute-dependent client states.",
        "winners": "UAE (MGX/G42), Saudi Arabia (HUMAIN/PIF), mega-infrastructure private equity (BlackRock/GIP), NVIDIA/AMD.",
        "losers": "Mid-sized non-aligned nation states without sovereign compute; Western tech startups lacking state-level backing.",
        "recommended_position": "Partner directly with sovereign compute infrastructure vehicles and build localized sovereign model architectures."
    },
    {
        "id": "asi_post_labor_abundance",
        "world": "soft_asi",
        "trigger": "Deflationary robotics explosion combined with frontier cognitive models reduces the marginal cost of physical goods and intellectual services by >80%.",
        "probability": 0.45,
        "timeline": "2032-2038",
        "impact_on_labor": "Decoupling of human survival from economic wage labor; obsolescence of traditional hourly compensation and payroll taxation.",
        "impact_on_capital": "Capital yields collapse for commoditized replicable goods; astronomical appreciation for rival positional assets (prime land, pristine nature).",
        "impact_on_humanity": "Transition to universal basic compute vouchers and energy dividends; cultural renegotiation of human purpose and status signaling.",
        "winners": "Owners of prime metropolitan real estate, critical physical resources, sovereign compute wealth funds, humanoid robotics monopolies.",
        "losers": "Traditional white-collar service professionals, payroll-dependent sovereign tax authorities, legacy industrial manufacturers.",
        "recommended_position": "Accumulate non-replicable rival physical assets (land, baseload clean energy equity) and sovereign compute dividend tokens."
    },
    {
        "id": "asi_white_collar_collapse",
        "world": "hard_asi",
        "trigger": "Frontier automated reasoning models achieve autonomous multi-agent software engineering, financial modeling, and legal drafting parity.",
        "probability": 0.55,
        "timeline": "2026-2030",
        "impact_on_labor": "Rapid 40-50% displacement of entry-level knowledge workers; structural unemployment spikes to 12-18% in developed economies.",
        "impact_on_capital": "Corporate profit margins expand dramatically in the near term as SG&A labor overhead is eradicated, before suffering consumer demand crises.",
        "impact_on_humanity": "Acute societal crisis of purpose for the educated middle class; political upheaval demanding immediate sovereign basic income dividends.",
        "winners": "Frontier AI lab founders, hyper-lean autonomous enterprises (10-person billion-dollar firms), compute infrastructure owners.",
        "losers": "Junior corporate professionals, corporate office real estate holders, traditional universities, payroll tax bases.",
        "recommended_position": "Position as a high-leverage autonomous enterprise operator utilizing multi-agent swarms; avoid pure labor-arbitrage service firms."
    },
    {
        "id": "asi_offworld_compute_exodus",
        "world": "hard_asi",
        "trigger": "Terrestrial thermal and environmental cooling limits compel hyperscalers to migrate massive AI training clusters to low Earth orbit and the lunar poles.",
        "probability": 0.30,
        "timeline": "2033-2040",
        "impact_on_labor": "Terrestrial labor decoupled from the primary cognitive engines of civilization; emergence of off-world autonomous robotic maintenance swarms.",
        "impact_on_capital": "Trillions of dollars in capital expenditure reallocated from terrestrial real estate into orbital launch, orbital solar, and space radiator arrays.",
        "impact_on_humanity": "Planetary surface becomes a biological garden sanctuary while machine superintelligence expands outward across cislunar space.",
        "winners": "SpaceX (Starship architecture), orbital space station builders (Axiom, Vast), high-temperature semiconductor developers, space mining firms.",
        "losers": "Terrestrial electric utilities that failed to build nuclear baseload; legacy land-locked datacenter operators.",
        "recommended_position": "Invest aggressively in heavy launch infrastructure, in-space manufacturing, high-temperature silicon photonics, and space logistics."
    },
    {
        "id": "asi_epistemic_collapse",
        "world": "slowdown",
        "trigger": "Uncontrolled proliferation of real-time synthetic media destroys public trust in recorded video, audio, and digital legal evidence without C2PA verification.",
        "probability": 0.50,
        "timeline": "2026-2029",
        "impact_on_labor": "Collapse of traditional remote video-interview hiring; rise of mandatory in-person biometrics and cryptographic identity proofing professions.",
        "impact_on_capital": "Massive capital migration into cryptographic verification protocols, hardware security modules (HSMs), and physical-world live experiences.",
        "impact_on_humanity": "Balkanization of the public sphere into isolated cryptographic trust enclaves; inability to verify geopolitical events without physical presence.",
        "winners": "Cryptographic hardware roots of trust (Leica, Sony, Nikon), C2PA coalition platforms, zero-knowledge identity protocols, physical event venues.",
        "losers": "Unverified social media platforms, digital journalism reliant on unauthenticated user-generated video, purely digital remote legal proceedings.",
        "recommended_position": "Own the cryptographic root-of-trust chokepoints in hardware and identity verification standards."
    }
]

# ═══════════════════════════════════════════════════════════════
# 7. SEED FUNCTION
# ═══════════════════════════════════════════════════════════════

async def seed_wave4(engine=None):
    """Seed Wave 4 entities into KùzuDB knowledge graph."""
    if engine is None:
        from future.graph.engine import GraphEngine
        engine = GraphEngine()

    total_added = 0
    errors = 0

    logger.info("Starting Wave 4 Knowledge Graph Seeding...")

    # 1. Companies
    for comp in COMPANIES:
        try:
            await engine.add_node("Company", comp)
            total_added += 1
        except Exception as e:
            logger.debug(f"Company {comp.get('id')} node insert notice: {e}")
            errors += 1

    # 2. Technologies
    for tech in TECHNOLOGIES:
        try:
            await engine.add_node("Technology", tech)
            total_added += 1
        except Exception as e:
            logger.debug(f"Technology {tech.get('id')} node insert notice: {e}")
            errors += 1

    # 3. Predictions
    for pred in PREDICTIONS:
        try:
            await engine.add_node("Prediction", pred)
            total_added += 1
        except Exception as e:
            logger.debug(f"Prediction {pred.get('id')} node insert notice: {e}")
            errors += 1

    # 4. Physics Constraints
    for phys in PHYSICS_CONSTRAINTS:
        try:
            await engine.add_node("PhysicsConstraint", phys)
            total_added += 1
        except Exception as e:
            logger.debug(f"PhysicsConstraint {phys.get('id')} node insert notice: {e}")
            errors += 1

    # 5. Resource Nodes
    for res in RESOURCE_NODES:
        try:
            await engine.add_node("ResourceNode", res)
            total_added += 1
        except Exception as e:
            logger.debug(f"ResourceNode {res.get('id')} node insert notice: {e}")
            errors += 1

    # 6. ASI Scenarios
    for asi in ASI_SCENARIOS:
        try:
            await engine.add_node("ASIScenario", asi)
            total_added += 1
        except Exception as e:
            logger.debug(f"ASIScenario {asi.get('id')} node insert notice: {e}")
            errors += 1

    logger.info(f"Wave 4 Seeding Complete. Entities processed: {len(COMPANIES) + len(TECHNOLOGIES) + len(PREDICTIONS) + len(PHYSICS_CONSTRAINTS) + len(RESOURCE_NODES) + len(ASI_SCENARIOS)} | Successfully Added: {total_added}")
    return total_added

if __name__ == "__main__":
    asyncio.run(seed_wave4())
