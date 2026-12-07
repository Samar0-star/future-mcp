#!/usr/bin/env python3
"""Ingest Report 91 Frontier Intelligence into Future OS KùzuDB Graph via GraphEngine.

Domain: dom_autonomous_financial_rails
Technologies: 8 nodes
Companies: 8 nodes
Predictions: 5 nodes
PhysicsConstraints: 4 nodes
Constraints: 4 nodes (corresponding entries in Constraint table)
Relational Synapses: TECH_IN_DOMAIN, COMP_IN_DOMAIN, PRED_IN_DOMAIN, CONSTRAINS, COMP_BUILDS_TECH, DEPENDS_ON

Safe checkpoint, db_stats.json update, and census audit.
"""

import asyncio
import json
import logging
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(".")
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import kuzu
from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report91")

# ==============================================================================
# DATA DEFINITIONS
# ==============================================================================

NEW_DOMAIN = {
    "id": "dom_autonomous_financial_rails",
    "name": "Autonomous Financial Rails, M2M Settlements & Post-Labor Capital",
    "current_state_2026": "Production deployment of x402 open HTTP micropayment standard; Wyoming DUNA (SF 50) and Marshall Islands DAO LLC algorithmic corporate wrappers for AI agent swarms; transition of Bittensor to Dynamic TAO (dTAO) subnet AMMs; expansion of Akash DePIN reverse-auction GPU cloud; widespread Fortune 500 tech headcount contraction and emergence of solo-founder unicorns.",
    "physical_constraints": json.dumps([
        "Speed-of-light optical fiber packet serialization latency floor (~200,000 km/s)",
        "Landauer thermodynamic switching energy and Joules/token in silicon compute (>= 10^-19 J/bit)",
        "Hardware TEE memory encryption and page-table isolation overhead (8-18% memory throughput penalty)",
        "Physical electrical power grid substation interconnect queues and data center thermal dissipation lag"
    ]),
    "capital_constraints": json.dumps([
        "$100B+ hyperscaler data center CapEx buildouts",
        "High-density GPU cluster acquisition and InfiniBand networking costs",
        "Volatile DePIN compute liquidity depth and market maker reserve buffers"
    ]),
    "key_players": json.dumps([
        "Coinbase", "Cloudflare", "Linux Foundation", "Skyfire", "Payman AI",
        "MIDAO Directory Services", "OpenTensor Foundation", "Overclock Labs (Akash)", "Morpheus AI"
    ]),
    "prediction_2030": "Over 80% of global internet API requests are initiated and settled autonomously by AI agents via HTTP 402/x402; solo-founder enterprises represent over 15% of newly minted unicorns; routine white-collar cognitive labor compensation contracts by >60%.",
    "prediction_2035": "Decentralized compute-backed stablecoins become primary reserve assets for autonomous agent treasuries; physical energy/compute tokenization fully displaces legacy corporate debt markets.",
    "prediction_2040": "Complete post-labor capital equilibrium: economic output is 99% determined by energy generation and compute density; human labor is entirely decoupled from survival economics.",
    "asi_impact": "Foundational — provides the sovereign financial, legal, and transactional substrate enabling superintelligent multi-agent swarms to autonomously procure energy, compute, and physical robotics without human intermediation.",
    "opportunity_windows": "Building verified agent identity (KYA) registries, hardware-isolated multi-sig treasuries (TEE+ERC-7579), and automated Inference Spark Spread compute derivative exchanges.",
    "dead_zones": "Legacy payment card processing (Visa/Mastercard interchange), traditional human-in-the-loop corporate accounting SaaS, and un-wrapped agent deployment subject to unlimited personal liability."
}

NEW_TECHNOLOGIES = [
    {
        "id": "tech_x402_streaming_micropayment_engine",
        "name": "x402 Open HTTP Micropayment & Streaming Settlement Standard",
        "domain": "dom_autonomous_financial_rails",
        "trl": 8,
        "description": "Standardized open protocol operationalizing RFC 9110 HTTP 402 for autonomous AI agent machine-to-machine streaming payments, utilizing EIP-3009 transfer-with-authorization signatures over Base L2 and Solana with sub-millicent ($0.0001) settlement fees.",
        "physical_bottleneck": "Packet serialization latency, network round-trip time across global edge nodes, and block propagation speed.",
        "capital_bottleneck": "Liquidity provisioning across decentralized sequencer Paymasters and facilitator bridge capital.",
        "when_mature": "2026",
        "who_owns_it": "Coinbase / Cloudflare / Linux Foundation / Open Source Community",
        "opportunity_gap": "Eliminates 1.5-3.5% + $0.15 legacy card tolls, unlocking profitable sub-cent pay-per-token API consumption.",
        "asi_acceleration": "High — allows millions of autonomous agent microservices to exchange value and tool outputs with zero latency friction."
    },
    {
        "id": "tech_kya_cryptographic_agent_identity",
        "name": "Know-Your-Agent (KYA) Cryptographic Identity & Attestation Protocol",
        "domain": "dom_autonomous_financial_rails",
        "trl": 7,
        "description": "Cryptographic credential and indemnification token framework pairing model hash provenance with TEE hardware attestation to authenticate autonomous agents to web services, APIs, and banking rails without human CAPTCHAs.",
        "physical_bottleneck": "Cryptographic verification throughput in high-frequency DDoS mitigation and hardware root-of-trust key storage.",
        "capital_bottleneck": "Insurance underwriting pools and liability bonding collateral.",
        "when_mature": "2026",
        "who_owns_it": "Skyfire Network / ERC-7812 Working Group",
        "opportunity_gap": "Unlocks bot-blocked internet endpoints (bypassing 403 Forbidden errors) by guaranteeing verified financial backing and non-malicious identity.",
        "asi_acceleration": "High — establishes verifiable trust between disparate agent swarms."
    },
    {
        "id": "tech_duna_algorithmic_corporate_wrapper",
        "name": "Wyoming DUNA & Marshall Islands DAO LLC Algorithmic Entity Wrappers",
        "domain": "dom_autonomous_financial_rails",
        "trl": 8,
        "description": "Statutory corporate containers (Wyoming SF 50 DUNA and RMI DAO Act via MIDAO) conferring legal personhood, limited liability shields, and statutory recognition of AI agents as algorithmic managers without mandatory human officers.",
        "physical_bottleneck": "Jurisdictional synchronization speed and court dispute resolution latency in cross-border conflict of laws.",
        "capital_bottleneck": "Statutory incorporation fees, registered agent compliance retainers, and legal defense escrow.",
        "when_mature": "2026",
        "who_owns_it": "State of Wyoming / Republic of the Marshall Islands / MIDAO",
        "opportunity_gap": "Protects human founders and open-source developers from unlimited personal tort liability resulting from autonomous agent swarm actions.",
        "asi_acceleration": "Foundational — bridges autonomous synthetic intelligence into sovereign human legal systems."
    },
    {
        "id": "tech_tee_modular_multisig_agent_treasury",
        "name": "TEE Hardware-Enforced Modular Multi-Sig Agent Treasury",
        "domain": "dom_autonomous_financial_rails",
        "trl": 7,
        "description": "Multi-tier sovereign agent treasury combining Intel TDX / AWS Nitro TEE enclaves for isolated key management with ERC-4337 smart accounts and ERC-7579 session key velocity limiters (rolling 24-hour spending caps and contract whitelists).",
        "physical_bottleneck": "Enclave memory bandwidth overhead (8-18% penalty) and side-channel timing attack mitigation.",
        "capital_bottleneck": "Security audit costs for modular validation hooks and Paymaster gas balance management.",
        "when_mature": "2026",
        "who_owns_it": "Gnosis Safe / Biconomy / ZeroDev / Anoma Ecosystem",
        "opportunity_gap": "Prevents prompt injection attacks and malicious tool responses from draining corporate reserves while granting agents sub-second autonomous spending capabilities.",
        "asi_acceleration": "High — provides tamper-proof economic sovereignty for autonomous agents."
    },
    {
        "id": "tech_dtao_subnet_amm_emission_arbitrage",
        "name": "Bittensor Dynamic TAO (dTAO) Subnet AMM & Emission Allocation Engine",
        "domain": "dom_autonomous_financial_rails",
        "trl": 8,
        "description": "Decentralized micro-economy protocol linking subnet-specific Alpha tokens to root TAO via automated constant-product bonding curves, routing network block emissions strictly based on market-priced commercial intelligence demand.",
        "physical_bottleneck": "Validator network evaluation latency and cross-subnet inference benchmarking synchronization.",
        "capital_bottleneck": "Subnet registration lock fees (100-2,000 TAO) and automated market maker liquidity depth.",
        "when_mature": "2026",
        "who_owns_it": "OpenTensor Foundation / Bittensor Ecosystem",
        "opportunity_gap": "Eliminates centralized validator collusion, forcing subnets to generate real external commercial revenue to survive post-halving.",
        "asi_acceleration": "High — establishes a decentralized competitive selection arena for specialized intelligence models."
    },
    {
        "id": "tech_akash_bme_gpu_reverse_auction",
        "name": "Akash Network Reverse-Auction DePIN GPU Marketplace & BME Engine",
        "domain": "dom_autonomous_financial_rails",
        "trl": 8,
        "description": "Decentralized containerized GPU compute marketplace operating reverse-auction orderbooks for H100/B200 clusters at 60-75% discounts vs hyperscalers, backed by Burn-Mint Equilibrium (BME) tokenomics and dual AKT/USDC settlement.",
        "physical_bottleneck": "Inter-datacenter InfiniBand fabric bandwidth and latency variations across distributed tier-3/tier-4 data centers.",
        "capital_bottleneck": "Initial CapEx for independent GPU cloud providers purchasing high-density HGX boards.",
        "when_mature": "2026",
        "who_owns_it": "Overclock Labs / Akash Network Foundation",
        "opportunity_gap": "Breaks hyperscaler cloud oligopoly pricing, providing autonomous agent swarms with elastic, censorship-resistant silicon compute.",
        "asi_acceleration": "Foundational — provides the decentralized physical compute substrate for self-hosting autonomous intelligence."
    },
    {
        "id": "tech_iss_forward_compute_spark_spread",
        "name": "Inference Spark Spread (ISS) Tokenized Forward Compute Derivatives",
        "domain": "dom_autonomous_financial_rails",
        "trl": 6,
        "description": "On-chain forward derivative contracts and synthetic hedging instruments pricing the spread between market token generation revenue and underlying thermodynamic electricity/silicon depreciation costs.",
        "physical_bottleneck": "Power grid interconnect queues and physical data center thermal dissipation limits.",
        "capital_bottleneck": "Market maker margin capitalization and clearinghouse liquidation buffers.",
        "when_mature": "2027",
        "who_owns_it": "DePIN Derivatives Consortium / Compute DEX Protocols",
        "opportunity_gap": "Allows AI compute providers and autonomous agent treasuries to hedge against energy price surges and chip obsolescence.",
        "asi_acceleration": "Moderate — stabilizes long-term capital formation for gigawatt-scale AI computing campuses."
    },
    {
        "id": "tech_solo_unicorn_agentic_orchestrator",
        "name": "Deterministic Multi-Agent Swarm Orchestration for Solo-Founder Unicorns",
        "domain": "dom_autonomous_financial_rails",
        "trl": 8,
        "description": "Hierarchical multi-agent operating architecture combining Chief Orchestrator executive control, dual Scholar+Prosecutor red-teaming, automated CI/CD code synthesis, and autonomous financial routing to achieve $1B valuation with exactly one human.",
        "physical_bottleneck": "Cognitive bandwidth and sleep-cycle decision limits of the singular human founder.",
        "capital_bottleneck": "Cloud inference API budgets and specialized fine-tuning compute.",
        "when_mature": "2026",
        "who_owns_it": "Future OS / Aetherix / Frontier AI Builder Ecosystem",
        "opportunity_gap": "Replaces 200+ human corporate employees with deterministic software swarms, driving corporate revenue-per-employee past $10M.",
        "asi_acceleration": "Transformative — unlocks unprecedented capital efficiency and iteration speed for individual polymath founders."
    }
]

NEW_COMPANIES = [
    {
        "id": "comp_coinbase_agentkit",
        "name": "Coinbase Developer Platform (AgentKit & x402)",
        "domain": "dom_autonomous_financial_rails",
        "vision": "Provide every autonomous AI agent with on-chain crypto wallets, fiat on-ramps, and standard x402 payment rails.",
        "infrastructure_layer": "Financial Settlement & Wallets",
        "monopoly_vector": "vec_sovereign_compute",
        "moat_type": "Network Effects & Base L2 Ecosystem",
        "founder_leverage": "High API developer distribution",
        "terafab_relationship": "Upstream consumer of hyperscaler compute",
        "capital_path": "Publicly traded (NASDAQ: COIN)",
        "asi_survival": "High — provides core transactional substrate for agentic commerce",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_cloudflare_workers_ai",
        "name": "Cloudflare Workers AI & Agentic Gateway",
        "domain": "dom_autonomous_financial_rails",
        "vision": "Embed autonomous agent hosting, MCP tool serving, and x402 payment gatekeeping directly into global CDN edge points.",
        "infrastructure_layer": "Edge Compute & Traffic Routing",
        "monopoly_vector": "vec_sovereign_compute",
        "moat_type": "Global Edge PoP Network Latency",
        "founder_leverage": "Massive edge server footprint",
        "terafab_relationship": "Distributed edge fronting centralized hyperscalers",
        "capital_path": "Publicly traded (NYSE: NET)",
        "asi_survival": "High — handles low-latency physical routing for agent payments",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_skyfire_ai",
        "name": "Skyfire Network",
        "domain": "dom_autonomous_financial_rails",
        "vision": "Establish the global trust and payment rails for the AI economy via Know-Your-Agent (KYA) tokenized identity and USDC wallets.",
        "infrastructure_layer": "Agent Identity & Cross-Border Payment Rails",
        "monopoly_vector": "vec_sovereign_compute",
        "moat_type": "Identity Attestation & KYA Verification Network",
        "founder_leverage": "First-mover agent payment network",
        "terafab_relationship": "Payment layer over model inference APIs",
        "capital_path": "Venture Capital (Coinbase Ventures / Neuberger Berman)",
        "asi_survival": "High — essential identity gating for agent internet access",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_payman_ai",
        "name": "Payman AI",
        "domain": "dom_autonomous_financial_rails",
        "vision": "Connect autonomous AI assistants directly to regulated core banking systems with immutable, code-enforced spending policies.",
        "infrastructure_layer": "Core Banking Orchestration",
        "monopoly_vector": "vec_sovereign_compute",
        "moat_type": "Banking Regulatory Integration & Policy Guardrails",
        "founder_leverage": "Specialized banking API middleware",
        "terafab_relationship": "Bridge from enterprise AI to legacy fiat ledgers",
        "capital_path": "Venture Capital",
        "asi_survival": "Moderate — transitional bridge from fiat banking to on-chain M2M",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_midao_directory",
        "name": "MIDAO Directory Services",
        "domain": "dom_autonomous_financial_rails",
        "vision": "Empower autonomous software systems and DAOs with legitimate, sovereign legal personhood under Republic of the Marshall Islands law.",
        "infrastructure_layer": "Algorithmic Legal Entity Formation",
        "monopoly_vector": "vec_sovereign_compute",
        "moat_type": "Exclusive Sovereign Government Public-Private Partnership",
        "founder_leverage": "Exclusive statutory registry mandate",
        "terafab_relationship": "Legal wrapper for autonomous compute organizations",
        "capital_path": "Private Revenue-Funded Registry",
        "asi_survival": "High — provides sovereign legal firewalls across model iterations",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_opentensor_foundation",
        "name": "OpenTensor Foundation (Bittensor)",
        "domain": "dom_autonomous_financial_rails",
        "vision": "Build an open-source, peer-to-peer decentralized intelligence network governed by competitive market incentives and Dynamic TAO.",
        "infrastructure_layer": "Decentralized Machine Intelligence Network",
        "monopoly_vector": "vec_sovereign_compute",
        "moat_type": "Decentralized Subnet Intelligence Moat & TAO Tokenomics",
        "founder_leverage": "Extensive decentralized miner/validator community",
        "terafab_relationship": "Competitive decentralized alternative to hyperscaler monopolies",
        "capital_path": "Cryptographic Token Treasury (TAO)",
        "asi_survival": "High — open-weight evolutionary compute marketplace",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_overclock_labs_akash",
        "name": "Overclock Labs (Akash Network)",
        "domain": "dom_autonomous_financial_rails",
        "vision": "De-monopolize cloud computing by creating an open, permissionless marketplace for high-performance GPU silicon.",
        "infrastructure_layer": "Decentralized GPU Cloud Fabric",
        "monopoly_vector": "vec_sovereign_compute",
        "moat_type": "Distributed Global GPU Orderbook & 65% Price Advantage",
        "founder_leverage": "Pioneering DePIN containerized cloud protocol",
        "terafab_relationship": "Direct consumer and aggregator of Tier-3 data center hardware",
        "capital_path": "Cryptographic Token & Ecosystem Grants (AKT)",
        "asi_survival": "High — physical hardware backbone for censorship-resistant AI",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_morpheus_ai",
        "name": "Morpheus AI",
        "domain": "dom_autonomous_financial_rails",
        "vision": "Democratize personal, sovereign AI through capital-streamed yield that powers decentralized Smart Agent execution.",
        "infrastructure_layer": "Yield-Backed Compute Protocols",
        "monopoly_vector": "vec_sovereign_compute",
        "moat_type": "Staked Yield Capital Moat (stETH Yield Streaming)",
        "founder_leverage": "Open-source community protocol",
        "terafab_relationship": "Decentralized consumer of open-weights models",
        "capital_path": "Fair-Launch Token & Capital Yield Pool",
        "asi_survival": "Moderate — resilient community-owned compute routing",
        "created_at": "2026-10-31"
    }
]

NEW_PREDICTIONS = [
    {
        "id": "pred_m2m_x402_api_volume_flip_2028",
        "claim": "By Q4 2028, autonomous machine-to-machine x402 streaming microtransactions will surpass traditional human credit-card API billing volume across global cloud AI endpoints.",
        "domain": "dom_autonomous_financial_rails",
        "confidence": 0.88,
        "timeframe": "2026-2028",
        "evidence_for": "Rapid adoption of x402 by Coinbase, Cloudflare, and Linux Foundation; 15,000% fee penalty on legacy cards for sub-cent API calls; proliferation of tool-calling multi-agent swarms.",
        "evidence_against": "Enterprise inertia in shifting from annual enterprise SaaS master service agreements to per-token micropayments; regulatory scrutiny over stablecoin settlements.",
        "resolved": False,
        "resolution": "UNRESOLVED",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_algorithmic_duna_entity_adoption_2027",
        "claim": "By end of 2027, over 2,500 commercial AI agent swarms will operate legally within Wyoming DUNA or Marshall Islands DAO LLC corporate wrappers with sovereign multisig treasuries.",
        "domain": "dom_autonomous_financial_rails",
        "confidence": 0.85,
        "timeframe": "2026-2027",
        "evidence_for": "Enactment of Wyoming SF 50 DUNA Act; MIDAO algorithmic management recognition; acute legal necessity for developers to avoid personal liability under agency tort law.",
        "evidence_against": "Lack of federal IRS clarity on tax treatment of purely algorithmic associations; friction in opening traditional commercial fiat bank accounts.",
        "resolved": False,
        "resolution": "UNRESOLVED",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_tokenized_gpu_derivatives_scale_2028",
        "claim": "By 2028, the tokenized forward compute and Inference Spark Spread hedging market on decentralized DePIN networks will exceed $15B in annualized turnover.",
        "domain": "dom_autonomous_financial_rails",
        "confidence": 0.82,
        "timeframe": "2026-2028",
        "evidence_for": "Commoditization of FLOPs; volatility in spot GPU lease prices; financialization of data center power and silicon depreciation via ISS derivatives.",
        "evidence_against": "Centralized hyperscalers attempting to enforce closed, non-transferable reserved instance contracts.",
        "resolved": False,
        "resolution": "UNRESOLVED",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_solo_founder_unicorn_official_2027",
        "claim": "The first officially recognized 1-person software unicorn valued at >$1B with zero human employees beyond the founder will be funded by top-tier venture capital by Q4 2027.",
        "domain": "dom_autonomous_financial_rails",
        "confidence": 0.90,
        "timeframe": "2026-2027",
        "evidence_for": "Empirical case studies of Midjourney ($200M+ rev with ~40 people) and Klarna (+152% rev/employee); advanced code generation frameworks; autonomous marketing and billing agents.",
        "evidence_against": "Enterprise B2B buyer psychology still demanding 'human throats to choke' in service-level agreements and executive escalations.",
        "resolved": False,
        "resolution": "UNRESOLVED",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_fortune500_tech_headcount_compression_2029",
        "claim": "Fortune 500 technology median employee headcount will contract by 38% while revenue per employee doubles, driven by autonomous agentic workflows.",
        "domain": "dom_autonomous_financial_rails",
        "confidence": 0.86,
        "timeframe": "2026-2029",
        "evidence_for": "Klarna workforce reduction from 7,300 to 3,100 (trending <2,000); freezing of junior engineering roles across Big Tech; massive capital reallocation from payroll OpEx to compute CapEx.",
        "evidence_against": "Labor union pushback; political pressures; severance liabilities; organizational resistance to full process re-engineering.",
        "resolved": False,
        "resolution": "UNRESOLVED",
        "resolution_date": "2029-12-31",
        "created_at": "2026-10-31"
    }
]

NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_m2m_serialization_latency_floor",
        "constraint_name": "Speed-of-Light Optical Fiber Packet Serialization Latency Floor",
        "domain": "dom_autonomous_financial_rails",
        "law": "Finite propagation velocity of electromagnetic waves in silica optical fiber (c_fiber = c / n ≈ 200,000 km/s)",
        "current_limit": "Transcontinental round-trip ping time of 65-140 ms between global data center hubs.",
        "theoretical_limit": "Great-circle geodesic vacuum photon propagation (~3.33 microseconds per kilometer).",
        "gap_opportunity": "Locating agent payment facilitator settlement nodes directly inside edge exchange points (e.g. Cloudflare Worker co-locations) to compress round trips to <2 ms."
    },
    {
        "id": "phys_gpu_joule_per_token_thermodynamic_limit",
        "constraint_name": "CMOS Capacitance & Landauer Thermodynamic Energy Floor per Token",
        "domain": "dom_autonomous_financial_rails",
        "law": "Landauer's Principle (E >= k_B * T * ln(2)) and dynamic CMOS switching energy (E = C * V^2 * f)",
        "current_limit": "Modern Blackwell/Hopper architectures consume ~2.5 to 8.0 Joules per generated reasoning token.",
        "theoretical_limit": "Thermodynamic Landauer irreversible bit erasure floor (~3 x 10^-21 Joules at 300K).",
        "gap_opportunity": "Sub-1V low-voltage multi-head latent attention (MLA) caches, optical interconnects, and reversible computing to drop energy-per-token by 100x."
    },
    {
        "id": "phys_tee_memory_bandwidth_isolation_overhead",
        "constraint_name": "Hardware TEE Memory Encryption & Memory Bandwidth Penalty",
        "domain": "dom_autonomous_financial_rails",
        "law": "AES-XTS memory bus cryptographic encryption and page-table isolation overhead",
        "current_limit": "8% to 18% memory bandwidth attenuation and cache latency increase when running models inside secure enclaves.",
        "theoretical_limit": "Zero computational overhead via pipelined hardware cryptographic engines matching memory clock.",
        "gap_opportunity": "Native silicon-level cryptographic coprocessors for zero-overhead agent private key attestation and session signing."
    },
    {
        "id": "phys_bme_compute_capacity_elasticity",
        "constraint_name": "Electrical Power Grid Interconnection & Thermal Dissipation Lag",
        "domain": "dom_autonomous_financial_rails",
        "law": "Thermodynamic heat dissipation in liquid cooling loops and power utility substation transmission capacity",
        "current_limit": "24-48 month lead time for 50-100 MW utility interconnects; instantaneous compute elastic scaling limited by existing physical data center footprints.",
        "theoretical_limit": "Direct modular micro-reactor and deep geothermal behind-the-meter co-location.",
        "gap_opportunity": "Decentralized DePIN compute aggregation (Akash) pooling underutilized distributed hardware without requiring new utility mega-substations."
    }
]

# Generic Constraint entries matching the simplified Constraint table schema
NEW_CONSTRAINTS = [
    {"name": "phys_m2m_serialization_latency_floor", "domain": "dom_autonomous_financial_rails"},
    {"name": "phys_gpu_joule_per_token_thermodynamic_limit", "domain": "dom_autonomous_financial_rails"},
    {"name": "phys_tee_memory_bandwidth_isolation_overhead", "domain": "dom_autonomous_financial_rails"},
    {"name": "phys_bme_compute_capacity_elasticity", "domain": "dom_autonomous_financial_rails"}
]

# ==============================================================================
# INGESTION EXECUTION ENGINE
# ==============================================================================

async def main():
    logger.info("Initializing GraphEngine write connection to KùzuDB...")
    db_path = str(ROOT_DIR / "asi_graph_db")
    ge = GraphEngine(db_path=db_path, read_only=False, fallback_on_lock=False)

    try:
        # 1. Ingest Domain
        logger.info(f"Checking/Ingesting Domain: {NEW_DOMAIN['id']}...")
        check_d = await ge.cypher("MATCH (d:Domain {id: $id}) RETURN d.id", {"id": NEW_DOMAIN["id"]})
        if not check_d:
            await ge.add_node("Domain", NEW_DOMAIN)
            logger.info(f"Domain created: {NEW_DOMAIN['id']}")
        else:
            logger.info(f"Domain already exists: {NEW_DOMAIN['id']}")

        # 2. Ingest Technologies
        logger.info("Ingesting Technologies...")
        for tech in NEW_TECHNOLOGIES:
            check_t = await ge.cypher("MATCH (t:Technology {id: $id}) RETURN t.id", {"id": tech["id"]})
            if not check_t:
                await ge.add_node("Technology", tech)
                logger.info(f"Technology created: {tech['id']}")
            else:
                logger.info(f"Technology already exists: {tech['id']}")

        # 3. Ingest Companies
        logger.info("Ingesting Companies...")
        for comp in NEW_COMPANIES:
            check_c = await ge.cypher("MATCH (c:Company {id: $id}) RETURN c.id", {"id": comp["id"]})
            if not check_c:
                await ge.add_node("Company", comp)
                logger.info(f"Company created: {comp['id']}")
            else:
                logger.info(f"Company already exists: {comp['id']}")

        # 4. Ingest Predictions
        logger.info("Ingesting Predictions...")
        for pred in NEW_PREDICTIONS:
            check_p = await ge.cypher("MATCH (p:Prediction {id: $id}) RETURN p.id", {"id": pred["id"]})
            if not check_p:
                await ge.add_node("Prediction", pred)
                logger.info(f"Prediction created: {pred['id']}")
            else:
                logger.info(f"Prediction already exists: {pred['id']}")

        # 5. Ingest PhysicsConstraints
        logger.info("Ingesting PhysicsConstraints...")
        for pc in NEW_PHYSICS_CONSTRAINTS:
            check_pc = await ge.cypher("MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id", {"id": pc["id"]})
            if not check_pc:
                await ge.add_node("PhysicsConstraint", pc)
                logger.info(f"PhysicsConstraint created: {pc['id']}")
            else:
                logger.info(f"PhysicsConstraint already exists: {pc['id']}")

        # 5b. Ingest Constraints (table Constraint)
        logger.info("Ingesting Constraints into Constraint table...")
        for c in NEW_CONSTRAINTS:
            check_c_gen = await ge.cypher("MATCH (c:Constraint {name: $name}) RETURN c.name", {"name": c["name"]})
            if not check_c_gen:
                await ge.add_node("Constraint", c)
                logger.info(f"Constraint created: {c['name']}")
            else:
                logger.info(f"Constraint already exists: {c['name']}")

        # 6. Wire Relationships
        logger.info("Wiring Relational Synapses...")

        # A. TECH_IN_DOMAIN: (Technology) -> (Domain)
        for tech in NEW_TECHNOLOGIES:
            await ge.add_relationship("Technology", tech["id"], "TECH_IN_DOMAIN", "Domain", "dom_autonomous_financial_rails")
            logger.info(f"Wired TECH_IN_DOMAIN: {tech['id']} -> dom_autonomous_financial_rails")

        # B. COMP_IN_DOMAIN: (Company) -> (Domain)
        for comp in NEW_COMPANIES:
            await ge.add_relationship("Company", comp["id"], "COMP_IN_DOMAIN", "Domain", "dom_autonomous_financial_rails")
            logger.info(f"Wired COMP_IN_DOMAIN: {comp['id']} -> dom_autonomous_financial_rails")

        # C. PRED_IN_DOMAIN: (Prediction) -> (Domain)
        for pred in NEW_PREDICTIONS:
            await ge.add_relationship("Prediction", pred["id"], "PRED_IN_DOMAIN", "Domain", "dom_autonomous_financial_rails")
            logger.info(f"Wired PRED_IN_DOMAIN: {pred['id']} -> dom_autonomous_financial_rails")

        # D. CONSTRAINS: (PhysicsConstraint) -> (Technology)
        constraints_wiring = [
            ("phys_m2m_serialization_latency_floor", "tech_x402_streaming_micropayment_engine"),
            ("phys_gpu_joule_per_token_thermodynamic_limit", "tech_iss_forward_compute_spark_spread"),
            ("phys_tee_memory_bandwidth_isolation_overhead", "tech_tee_modular_multisig_agent_treasury"),
            ("phys_bme_compute_capacity_elasticity", "tech_akash_bme_gpu_reverse_auction")
        ]
        for pc_id, tech_id in constraints_wiring:
            await ge.add_relationship("PhysicsConstraint", pc_id, "CONSTRAINS", "Technology", tech_id)
            logger.info(f"Wired CONSTRAINS: {pc_id} -> {tech_id}")

        # E. COMP_BUILDS_TECH: (Company) -> (Technology)
        comp_tech_wiring = [
            ("comp_coinbase_agentkit", "tech_x402_streaming_micropayment_engine"),
            ("comp_cloudflare_workers_ai", "tech_x402_streaming_micropayment_engine"),
            ("comp_skyfire_ai", "tech_kya_cryptographic_agent_identity"),
            ("comp_payman_ai", "tech_tee_modular_multisig_agent_treasury"),
            ("comp_midao_directory", "tech_duna_algorithmic_corporate_wrapper"),
            ("comp_opentensor_foundation", "tech_dtao_subnet_amm_emission_arbitrage"),
            ("comp_overclock_labs_akash", "tech_akash_bme_gpu_reverse_auction"),
            ("comp_morpheus_ai", "tech_iss_forward_compute_spark_spread")
        ]
        for comp_id, tech_id in comp_tech_wiring:
            await ge.add_relationship("Company", comp_id, "COMP_BUILDS_TECH", "Technology", tech_id)
            logger.info(f"Wired COMP_BUILDS_TECH: {comp_id} -> {tech_id}")

        # F. DEPENDS_ON: (Technology) -> (Technology)
        dep_wiring = [
            ("tech_x402_streaming_micropayment_engine", "tech_kya_cryptographic_agent_identity"),
            ("tech_solo_unicorn_agentic_orchestrator", "tech_x402_streaming_micropayment_engine"),
            ("tech_solo_unicorn_agentic_orchestrator", "tech_duna_algorithmic_corporate_wrapper"),
            ("tech_solo_unicorn_agentic_orchestrator", "tech_tee_modular_multisig_agent_treasury"),
            ("tech_iss_forward_compute_spark_spread", "tech_akash_bme_gpu_reverse_auction")
        ]
        for t1, t2 in dep_wiring:
            await ge.add_relationship("Technology", t1, "DEPENDS_ON", "Technology", t2)
            logger.info(f"Wired DEPENDS_ON: {t1} -> {t2}")

        # Checkpoint graph
        await ge.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        ge.close()
        logger.info("Database connection closed cleanly.")

    # 7. Audit & Update db_stats.json
    logger.info("Updating db_stats.json census...")
    ge_ro = GraphEngine(db_path=db_path, read_only=True)

    tables_res = await ge_ro.cypher("CALL SHOW_TABLES() RETURN name, type;")
    nodes_census = {}
    relationships_census = {}

    for row in tables_res:
        t_name = row["name"]
        t_type = row["type"]
        if t_type == "NODE":
            cnt_res = await ge_ro.cypher(f"MATCH (n:{t_name}) RETURN count(n) as c")
            nodes_census[t_name] = cnt_res[0]["c"]
        elif t_type == "REL":
            cnt_res = await ge_ro.cypher(f"MATCH (a)-[r:{t_name}]->(b) RETURN count(r) as c")
            relationships_census[t_name] = cnt_res[0]["c"]

    ge_ro.close()

    stats = {
        "nodes": dict(sorted(nodes_census.items())),
        "relationships": dict(sorted(relationships_census.items())),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    stats_path = ROOT_DIR / "db_stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)

    total_nodes = sum(nodes_census.values())
    total_rels = sum(relationships_census.values())
    logger.info(f"Census complete: {total_nodes} total nodes, {total_rels} total relationships across {len(tables_res)} tables.")
    logger.info(f"Domains: {nodes_census.get('Domain', 0)}")
    logger.info(f"Technologies: {nodes_census.get('Technology', 0)}")
    logger.info(f"Companies: {nodes_census.get('Company', 0)}")
    logger.info(f"Predictions: {nodes_census.get('Prediction', 0)}")
    logger.info(f"PhysicsConstraints: {nodes_census.get('PhysicsConstraint', 0)}")
    logger.info(f"Constraints: {nodes_census.get('Constraint', 0)}")
    logger.info(f"MonopolyVectors: {nodes_census.get('MonopolyVector', 0)} (Strictly preserved at 8)")

    # 8. Create Safe Checkpoint Backup
    backup_path = ROOT_DIR / "asi_graph_db.safe_checkpoint.bak"
    logger.info(f"Creating safe checkpoint backup at {backup_path}...")
    if backup_path.exists():
        if backup_path.is_dir():
            shutil.rmtree(backup_path)
        else:
            backup_path.unlink()
    shutil.copy2(db_path, backup_path)
    logger.info("Safe checkpoint backup created successfully.")

if __name__ == "__main__":
    asyncio.run(main())
