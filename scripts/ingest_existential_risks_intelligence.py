#!/usr/bin/env python3
"""Ingest Global Existential Risks, Pandemics, WW3 Escalation, and Geopolitical Intelligence into KùzuDB.

Breakthroughs & Flashpoints Ingested:
1. Oreshnik Hypersonic IRBM (Mach 10-11, 6 MIRVs with 36 penetrators)
2. Fiber-Optic Tethered Strike Drones (Knyaz Vandal class: 10-20km spool, 100% EW jam-proof)
3. Avian Influenza H5N1 Clade 2.3.4.4b (Bovine spillover, PB2 M631L & E627K mammalian adaptations)
4. AMOC Collapse Early Warning Indicator (F_sigma freshwater transport at 34S)
5. Typhon Mid-Range Weapon System (Tomahawk & SM-6 ground-based launcher in Indo-Pacific)
6. Arrow 3 Exo-Atmospheric Hypersonic Ballistic Missile Interceptor (Israel-Germany)
7. Putin Decree No. 991 Nuclear Doctrine (Joint attack classification, critical sovereignty threat)
8. Mossad Cyber-Kinetic Supply-Chain Detonation (AR-924 pagers & radios, 3,500+ casualties)
9. Donald Trump Foreign Policy Platform (Ukraine 24h settlement, 60% China tariffs, NATO 3% demand)
10. CRINK Authoritarian Axis (China-Russia $240B trade, DPRK 10k troops in Kursk under Article 4)
11. Baltic Sea Undersea Fiber Cable Sabotage (Yi Peng 3 anchor dragging across C-Lion1 & BCS East-West)
12. 44-Climate-Scientist Open Letter on AMOC Collapse (Nordic cooling & tropical monsoon disruption)
"""

import asyncio
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path

# Setup paths
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from future.systems.operator import get_safe_engine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ingest-existential-risks")

NEW_TECHNOLOGIES = [
    {
        "id": "tech_oreshnik_hypersonic_irbm",
        "name": "Oreshnik Hypersonic Intermediate-Range Ballistic Missile (IRBM)",
        "domain": "dom_defense",
        "trl": 9,
        "description": "Solid-fueled intermediate-range ballistic missile descending at Mach 10-11 (~3 km/s) equipped with 6 MIRV buses carrying 36 total kinetic/explosive submunitions, capable of destroying deeply buried fortified aerospace and command infrastructure without nuclear warheads while evading existing theater ballistic missile defenses (Patriot PAC-3, SAMP/T).",
        "physical_bottleneck": "Hypersonic aerothermal boundary layer plasma heating and high-g structural separation of multiple reentry submunitions.",
        "capital_bottleneck": "High-rate serial manufacturing of solid-propellant rocket stages and strategic testing facilities.",
        "when_mature": "2024",
        "who_owns_it": "Russian Strategic Rocket Forces (RVSN)",
        "opportunity_gap": "Exo-atmospheric hit-to-kill glide phase interceptors and deep subterranean structural hardening.",
        "asi_acceleration": "High — compresses geopolitical warning times and forces automated retaliatory postures."
    },
    {
        "id": "tech_fiber_optic_tethered_fpv_drone",
        "name": "Fiber-Optic Tethered Strike UAV (Knyaz Vandal Class)",
        "domain": "dom_defense",
        "trl": 9,
        "description": "Tactical strike drone deploying a spooling 10 to 20 km micro-fiber-optic filament for bidirectional data transfer, achieving complete physical immunity to radio-frequency electronic warfare (EW) jamming while delivering uncompressed high-definition video telemetry to terminal impact.",
        "physical_bottleneck": "Fiber filament snagging on terrain/vegetation, tensile breakage during high-g maneuvering, and spool weight penalizing payload capacity.",
        "capital_bottleneck": "High-volume automated fiber winding and low-cost optical transceiver manufacturing.",
        "when_mature": "2024",
        "who_owns_it": "Russian / Ukrainian Defense Developers / Global Tactical Drone Primes",
        "opportunity_gap": "Automated obstacle-avoidance routing software and ultra-high-tensile silica-core micro-filaments.",
        "asi_acceleration": "Medium-High — renders traditional RF electronic warfare obsolete in close combat."
    },
    {
        "id": "tech_avian_flu_h5n1_clade_2_3_4_4b",
        "name": "Avian Influenza H5N1 (Clade 2.3.4.4b Bovine-Adapted Strain)",
        "domain": "dom_longevity",
        "trl": 8,
        "description": "Zoonotic influenza A virus establishing sustained viral replication in domestic dairy cattle and 71+ human occupational cases, exhibiting mammalian polymerase adaptations (PB2 M631L and PB2 E627K) that enhance replication in mammalian and human respiratory cells.",
        "physical_bottleneck": "Hemagglutinin (HA) receptor binding specificity shift from avian alpha-2,3 to human alpha-2,6 sialic acid receptors required for airborne transmission.",
        "capital_bottleneck": "Global biosafety level 3 (BSL-3) containment facilities and commercial mRNA vaccine fill-finish capacity.",
        "when_mature": "2024",
        "who_owns_it": "Natural Evolution / Monitored by CDC, USDA, WHO",
        "opportunity_gap": "Broadly neutralizing universal influenza vaccines, wastewater genomic surveillance arrays, and rapid multiplex PCR field assays.",
        "asi_acceleration": "Critical — represents the highest-probability natural biological pandemic threat to global economic stability."
    },
    {
        "id": "tech_amoc_tipping_early_warning_f_sigma",
        "name": "AMOC Tipping Early Warning Diagnostic Framework (F_sigma)",
        "domain": "dom_adjacent",
        "trl": 7,
        "description": "Physics-based early warning diagnostic indicator measuring net freshwater transport across 34S in the Atlantic Ocean (F_sigma), identifying the bistable hysteresis threshold where salt-advection positive feedback triggers an irreversible collapse of the Atlantic Meridional Overturning Circulation.",
        "physical_bottleneck": "High-resolution multi-decadal ocean salinity and velocity reanalysis and sparse in-situ Argo float coverage in deep abyssal waters.",
        "capital_bottleneck": "Sustained funding for deep-ocean observation arrays (RAPID, SAMBA, OSNAP).",
        "when_mature": "2024",
        "who_owns_it": "Utrecht University / International Oceanographic Consortiums",
        "opportunity_gap": "Autonomous deep-diving glider swarms, predictive oceanographic AI foundational models, and regional agricultural climate-adaptation infrastructure.",
        "asi_acceleration": "High — provides empirical verification of civilizational-scale planetary boundary tipping points."
    },
    {
        "id": "tech_typhon_mid_range_missile_system",
        "name": "Typhon Mid-Range Capability (MRC) Weapon System",
        "domain": "dom_defense",
        "trl": 9,
        "description": "US Army road-mobile containerized vertical launch system (Mark 41 VLS derivative) deployed forward in the Indo-Pacific (Northern Luzon, Philippines), capable of launching Standard Missile-6 (SM-6) and Tomahawk Land Attack Cruise Missiles to strike land and naval targets at ranges exceeding 1,600 km.",
        "physical_bottleneck": "Forward host-nation political basing stability and logistics resupply under anti-access/area-denial (A2/AD) missile envelopes.",
        "capital_bottleneck": "Procurement budgets for multi-million-dollar Tomahawk Block V and SM-6 Block IB missiles.",
        "when_mature": "2024",
        "who_owns_it": "US Army / Lockheed Martin",
        "opportunity_gap": "High-mobility autonomous launcher chassis and decentralized fire-control datalinks.",
        "asi_acceleration": "Medium — anchors forward conventional deterrence along the First Island Chain."
    },
    {
        "id": "tech_arrow_3_exoatmospheric_interceptor",
        "name": "Arrow 3 Exo-Atmospheric Hypersonic Ballistic Missile Interceptor",
        "domain": "dom_defense",
        "trl": 9,
        "description": "Joint Israel-US exo-atmospheric anti-ballistic missile defense system featuring a hit-to-kill kinetic kill vehicle with thrust-vectoring divert attitude control, intercepting medium- and intermediate-range ballistic missiles in space at altitudes exceeding 100 km.",
        "physical_bottleneck": "Exo-atmospheric infrared optical seeker discrimination against penetration aids and decoys during high-velocity closing speeds (>4 km/s).",
        "capital_bottleneck": "High manufacturing cost per interceptor (~$3M) and production rate capacity.",
        "when_mature": "2024",
        "who_owns_it": "Israel Aerospace Industries (IAI) / Boeing / German Bundeswehr (ESSI)",
        "opportunity_gap": "Wide-field space-based infrared cueing constellations and multi-tier integrated air defense command software.",
        "asi_acceleration": "Medium-High — critical defensive pillar against state-on-state hypersonic ballistic barrages."
    }
]

NEW_KNOWLEDGE_EPISODES = [
    {
        "id": "know_putin_decree_991_nuclear_doctrine",
        "source": "http://publication.pravo.gov.ru/document/0001202411190001",
        "content_summary": "On November 19, 2024, Russian President Vladimir Putin signed Decree No. 991 revising the state nuclear deterrence policy, lowering the threshold for nuclear use to conventional attacks creating a critical threat to the sovereignty or territorial integrity of Russia or Belarus, and officially designating conventional attacks supported by a nuclear state as joint attacks.",
        "domain": "dom_defense",
        "key_entities": "Vladimir Putin, Russian Federation, Belarus, NATO, Decree 991, Nuclear Deterrence, Oreshnik",
        "key_insights": "The post-Cold War nuclear taboo has structurally degraded; the legal and operational barrier between conventional proxy support and direct nuclear conflict has been formally dismantled by Russian doctrine.",
        "contradicts": "Assumptions that nuclear weapons are reserved exclusively for existential state destruction; traditional two-party strategic deterrence stability.",
        "supports": "Ultron sovereign air-gapped hardened infrastructure; MIL-STD-188-125-1 EMP protection standards.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_mossad_pager_supply_chain_strike",
        "source": "https://iiss.org/online-analysis/survival-online/2024/09/the-hezbollah-pager-attacks",
        "content_summary": "On September 17–18, 2024, thousands of modified pagers and handheld radios detonated simultaneously across Lebanon and Syria, killing over 40 and blinding/maiming 3,500+ Hezbollah operatives, demonstrating the weaponization of the global commercial electronics supply chain.",
        "domain": "dom_defense",
        "key_entities": "Mossad, Hezbollah, BAC Consulting, Gold Apollo, PETN, Cyber-Kinetic Warfare, Dahieh",
        "key_insights": "Commercial off-the-shelf electronics hardware and supply chains are vulnerable to deep-cover physical interdiction; physical supply-chain sovereign provenance is an absolute national and enterprise security prerequisite.",
        "contradicts": "Belief that consumer electronics supply chains are immune to lethal kinetic weaponization.",
        "supports": "Local sovereign hardware verification, open-source hardware architectures, and air-gapped physical communications.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_trump_foreign_policy_doctrine_2026",
        "source": "https://americafirstpolicy.com/latest/research-report-america-first-russia-ukraine",
        "content_summary": "The national security doctrine of Donald Trump centers on transactional neo-mercantilism: 24-hour coercive Ukraine peace negotiations utilizing aid leverage, demanding NATO allies spend 3% of GDP on defense, imposing universal 10–20% baseline tariffs and 60%+ China tariffs, revoking China's PNTR status, and executing Maximum Pressure 2.0 on Iranian petroleum exports.",
        "domain": "dom_sovereign_capital",
        "key_entities": "Donald Trump, Keith Kellogg, JD Vance, Marco Rubio, Robert Lighthizer, NATO, China PNTR, Iran SHIP Act",
        "key_insights": "The global trade and security architecture is transitioning from multilateral alliances to aggressive bilateral mercantilism; allies must pay for conventional defense or face unilateral US security retrenchment.",
        "contradicts": "Post-Cold War globalization, multilateral free trade, and unconditional Article 5 collective security.",
        "supports": "4 Hard Currencies thesis, European rearmament (Poland 4.8% GDP), and deglobalized sovereign supply chains.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_crink_authoritarian_alliance",
        "source": "https://csis.org/analysis/axis-upheaval-china-russia-iran-and-north-korea",
        "content_summary": "The CRINK axis (China, Russia, Iran, North Korea) consolidated into an operationalized military-industrial alliance: North Korea deployed 10,000–12,000 Storm Corps combat troops and millions of artillery rounds to Russia under Article 4 Mutual Defense; Iran co-manufactures Geran-2 drones in Alabuga; and China supplies over 70% of Russia's dual-use CNC tools and microelectronics in a $240B+ de-dollarized trade corridor.",
        "domain": "dom_sovereign_capital",
        "key_entities": "CRINK Axis, Xi Jinping, Vladimir Putin, Kim Jong Un, Ali Khamenei, Alabuga, Kursk, North Korea Storm Corps",
        "key_insights": "European security and Indo-Pacific security are now an indivisible single global theater; Western sanctions are structurally bypassed by de-dollarized clearing channels and reciprocal military technology exchanges.",
        "contradicts": "View that authoritarian states have incompatible national interests preventing deep military-industrial integration.",
        "supports": "Sovereign compute fortresses, domestic manufacturing resilience, and multi-theater deterrence postures.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_baltic_undersea_cable_sabotage",
        "source": "https://reuters.com/world/europe/baltic-sea-undersea-cable-severed-investigation-2024-11-19",
        "content_summary": "In November 2024, the C-Lion1 and BCS East-West undersea telecommunications cables in the Baltic Sea were severed by the Chinese-flagged bulk carrier Yi Peng 3 dragging its anchor across 180 nautical miles, highlighting the extreme vulnerability of transcontinental subsea data infrastructure to deniable maritime sabotage.",
        "domain": "dom_defense",
        "key_entities": "Yi Peng 3, C-Lion1, BCS East-West, Baltic Sea, Hybrid Warfare, Undersea Telecommunications, Subsea Cables",
        "key_insights": "Global telecommunications infrastructure relies on ~550 undersea cables with concentrated geographic chokepoints vulnerable to deniable civilian vessel sabotage; decentralization and space laser crosslinks (Starlink/Starmind) are critical for redundant continuity of government and commerce.",
        "contradicts": "Assumptions of absolute internet routing redundancy and physical seabed infrastructure security.",
        "supports": "SpaceX Starmind orbital laser mesh compute, local sovereign data replication, and independent wireless mesh architectures.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_amoc_collapse_44_scientists_warning",
        "source": "https://theguardian.com/environment/2024/oct/21/amoc-collapse-climate-scientists-warning-letter",
        "content_summary": "In October 2024, 44 leading climate scientists issued an open letter to the Nordic Council of Ministers warning that the risk of Atlantic Meridional Overturning Circulation (AMOC) collapse is severely underestimated by IPCC models, threatening a catastrophic 10–15C cooling in Northern Europe, tropical monsoon failure across Asia and Africa, and accelerated Atlantic sea-level rise.",
        "domain": "dom_adjacent",
        "key_entities": "AMOC, Stefan Rahmstorf, Michael Mann, Johan Rockstrom, Nordic Council, Climate Tipping Points, van Westen",
        "key_insights": "Planetary boundary tipping points are non-linear and may trigger abrupt regional climate shifts within human generation timelines, accelerating resource competition and geopolitical conflict.",
        "contradicts": "Linear climate projection models assuming gradual, century-scale manageable warming trends.",
        "supports": "Food sovereignty, closed-loop vertical agriculture, energy independence, and off-grid climate resilience.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    }
]

async def main():
    logger.info("Initializing GraphEngine in write mode...")
    engine = get_safe_engine(read_only=False)

    try:
        # 1. Ingest Technologies
        for t in NEW_TECHNOLOGIES:
            check_q = "MATCH (tech:Technology {id: $id}) RETURN tech.id"
            existing = await engine.cypher(check_q, {"id": t["id"]})
            if not existing:
                insert_q = """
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
                await engine.cypher(insert_q, t)
                logger.info(f"Created Technology node: {t['id']}")
            else:
                logger.info(f"Technology node {t['id']} already exists, skipping.")

            # Connect TECH_IN_DOMAIN safely without MERGE on relationship
            rel_check = "MATCH (tech:Technology {id: $id})-[:TECH_IN_DOMAIN]->(dom:Domain {id: $domain}) RETURN tech.id"
            existing_rel = await engine.cypher(rel_check, {"id": t["id"], "domain": t["domain"]})
            if not existing_rel:
                rel_q = """
                MATCH (tech:Technology {id: $id}), (dom:Domain {id: $domain})
                CREATE (tech)-[:TECH_IN_DOMAIN]->(dom)
                """
                await engine.cypher(rel_q, {"id": t["id"], "domain": t["domain"]})
                logger.info(f"Connected {t['id']} -> {t['domain']}")

        # 2. Ingest Knowledge Episodes
        for k in NEW_KNOWLEDGE_EPISODES:
            check_q = "MATCH (ep:KnowledgeEpisode {id: $id}) RETURN ep.id"
            existing = await engine.cypher(check_q, {"id": k["id"]})
            if not existing:
                insert_q = """
                CREATE (ep:KnowledgeEpisode {
                    id: $id,
                    source: $source,
                    content_summary: $content_summary,
                    domain: $domain,
                    key_entities: $key_entities,
                    key_insights: $key_insights,
                    contradicts: $contradicts,
                    supports: $supports,
                    ingested_at: $ingested_at
                })
                """
                await engine.cypher(insert_q, k)
                logger.info(f"Created KnowledgeEpisode node: {k['id']}")
            else:
                logger.info(f"KnowledgeEpisode node {k['id']} already exists, skipping.")

        # Checkpoint graph
        await engine.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        engine.close()
        logger.info("Engine closed cleanly.")

if __name__ == "__main__":
    asyncio.run(main())
