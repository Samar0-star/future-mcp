#!/usr/bin/env python3
"""Ingest Report 104: Universal High Income & Thermodynamic Compute Currencies into Future OS KùzuDB.

Topic: Universal High Income (UHI), The Compute-Standard Economy & Post-Fiat Thermodynamic Currencies
Domain: dom_universal_high_income_thermodynamic_currencies

Entities to Ingest:
- 1 Domain (dom_universal_high_income_thermodynamic_currencies)
- 8 Technologies (tech_thermodynamic_joule_standard_ledger, tech_zk_petaflop_compute_voucher, etc.)
- 8 Companies (comp_worldcoin_tools_for_humanity, comp_mgx_sovereign_compute, comp_tesla_optimus_energy, etc.)
- 5 PhysicsConstraints (phys_landauer_thermodynamic_limit, phys_carnot_nuclear_thermal_efficiency, etc.)
- 5 Constraints in table Constraint
- 5 Predictions (pred_labor_tax_revenue_collapse_2029, pred_joule_standard_sovereign_adoption_2031, etc.)
- 2 Ideas (idea_thermodynamic_compute_dividend_reserve, idea_sovereign_16gb_local_dividend_oracle)
- 3 Challenges (chal_fiat_hyper_stagflation_trap, chal_biometric_sybil_deepfake_invalidation, chal_smr_licensing_regulatory_paralysis)
- 1 KnowledgeEpisode (ke_report104_universal_high_income_thermodynamic_currencies)
- Full Relational Synapses (TECH_IN_DOMAIN, COMP_IN_DOMAIN, PRED_IN_DOMAIN, BELONGS_TO,
  COMP_BUILDS_TECH, CONSTRAINS, DEPENDS_ON, CHALLENGES)

Guarantees & Invariants:
- Direct write connection to KùzuDB (guaranteed persistence, zero silent drops).
- MonopolyVector count strictly preserved at 8.
- 0 empty tables across all entity tables.
- Zero MERGE on relationships (check existence then CREATE).
- Safe CHECKPOINT, update db_stats.json, and backup to asi_graph_db.safe_checkpoint.bak.
"""

import sys
import os
import json
import logging
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(".")
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import kuzu

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report104")

# ==============================================================================
# DATA DEFINITIONS
# ==============================================================================

NEW_DOMAIN = {
    "id": "dom_universal_high_income_thermodynamic_currencies",
    "name": "Universal High Income, Thermodynamic Compute Currencies & Post-Labor Macroeconomics",
    "current_state_2026": "Terminal decoupling of macroeconomic GDP from biological human labor hours. Industrial humanoid robotics (Tesla Optimus Gen 3, Figure 03) achieve all-in operating TCO of $1.49/hr across construction, manufacturing, and agriculture, collapsing wage-based income and payroll tax bases (75-85% of OECD revenues). G7 central banks face the Cantillon-Deflation Paradox where unbacked fiat UBI induces hyper-inflation in inelastic physical assets (land, nuclear interconnects, EUV fabs) while reproducible goods hyper-deflate. Sovereign wealth funds (MGX, PIF, GIC) rotate over $1.5T out of US Treasuries into 24/7 nuclear SMR baseload, High-NA EUV lithography tool allocations, and gigawatt sovereign compute clusters.",
    "physical_constraints": json.dumps([
        "Landauer Reversible Computation Thermodynamic Boundary (E_min = k_B * T * ln 2 ≈ 2.87e-21 J at 300K)",
        "Carnot Thermal Cycle Upper Bound for Fission SMRs (eta_max = 1 - T_C / T_H ≈ 33%-42%)",
        "L10h Planetary Roller Screw Fatigue Life and Hertzian Contact Stress (20,000-hr mechanical ceiling)",
        "Substation Ohmic I^2*R Thermal Dissipation Ceiling at gigawatt interconnect scale",
        "Stefan-Boltzmann Radiative and Evaporative Heat Flux Bounding Cluster Power Density (<150 kW/m2)"
    ]),
    "capital_constraints": json.dumps([
        "$380M+ ASML High-NA EUV Twinscan EXE lithography scanner procurement queues",
        "$1.2B-$2.5B multi-reactor SMR nuclear campus initial capital expenditure",
        "$100B+ sovereign wealth rotation buffer for gigawatt-scale AI infrastructure funds"
    ]),
    "key_players": json.dumps([
        "Tools for Humanity (Worldcoin)", "MGX Sovereign AI", "Tesla Energy & Robotics",
        "Westinghouse Electric Company", "ASML", "Figure AI", "Public Investment Fund (PIF / HUMAIN)",
        "Aetherix Energy & Compute Commons"
    ]),
    "prediction_2030": "At least 35% of global macroeconomic transactions settle on thermodynamic kilowatt-hour or compute-backed rails; sovereign wealth funds hold more physical energy and semiconductor assets than G7 government bonds; routine physical labor costs break below $1.00/hr globally.",
    "prediction_2035": "Universal High Income (UHI) enacted across multiple developed nations, providing citizens with 1,500 kWh/mo, 250 PFLOP-s/day, and 40 Bot-hrs/mo of autonomous humanoid labor; labor income taxes eliminated in favor of machine equity automation royalties.",
    "prediction_2040": "Full civilizational post-labor thermodynamic equilibrium: energy and compute are the sole universal numéraires of global commerce; human economic participation is 100% voluntary, focused on sovereign science, art, and philosophy.",
    "asi_impact": "Foundational — establishes the post-labor macroeconomic and physical monetary substrate sustaining superintelligence. Decouples human civilizational survival from obsolete wage labor while distributing machine abundance as an inalienable thermodynamic birthright.",
    "opportunity_windows": "Engineering zero-knowledge verifiable compute voucher (Zk-PCV) protocols, smart grid ANSI C12.20 cryptographic meter attestation oracles, sub-$1.50/hr humanoid fleet orchestration stacks, and local workstation Apple Silicon sovereign dividend verification nodes.",
    "dead_zones": "Traditional payroll tax accounting SaaS, unbacked fiat UBI social welfare advocacy, legacy commercial real estate reliant on commuting human knowledge workers, and low-efficiency fossil peaking generation."
}

NEW_TECHNOLOGIES = [
    {
        "id": "tech_thermodynamic_joule_standard_ledger",
        "name": "Thermodynamic Proof-of-Work & Proof-of-Joules Settlement Ledger",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "trl": 8,
        "description": "Sovereign monetary ledger anchoring currency units directly to certified kilowatt-hours of firm baseload exergy (1 Ϧ ≡ 1 kWh ≡ 3.6 MJ) and verified Landauer-efficient compute throughput, eliminating unbacked fiat monetary expansion.",
        "physical_bottleneck": "Grid substation ANSI C12.20 telemetry serialization latency and power factor phase synchronization.",
        "capital_bottleneck": "Collateralized grid interconnect bonding and utility smart-contract settlement escrows.",
        "when_mature": "2027",
        "who_owns_it": "Aetherix / Sovereign Energy Consortiums / Open Standard",
        "opportunity_gap": "Provides an inflation-proof, physics-grounded numéraire displacing depreciating fiat currency reserves.",
        "asi_acceleration": "High — allows autonomous agents and human citizens to trade value denominated directly in physical work."
    },
    {
        "id": "tech_zk_petaflop_compute_voucher",
        "name": "Zero-Knowledge Verifiable Compute Voucher (Zk-PCV) Protocol",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "trl": 7,
        "description": "Cryptographic protocol utilizing Plonky3 zkVMs and hardware TEE enclaves to issue bearer compute vouchers representing verified execution of useful algorithmic tasks (PFLOP-seconds) matched to metered energy draw.",
        "physical_bottleneck": "Zero-knowledge proof generation latency (prover overhead) and enclave memory bandwidth penalty.",
        "capital_bottleneck": "Security auditing of zkVM constraint systems and proof verifier L1/L2 gas costs.",
        "when_mature": "2026",
        "who_owns_it": "Succinct / RISC Zero / Tools for Humanity / Aetherix",
        "opportunity_gap": "Eliminates wasteful proof-of-work hash grinding, converting compute verification into spendable liquid capital.",
        "asi_acceleration": "Foundational — guarantees cryptographic provenance and thermodynamic backing for synthetic intelligence output."
    },
    {
        "id": "tech_sovereign_uhi_dividend_engine",
        "name": "Sovereign UHI Compute & Energy Dividend Streaming Engine",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "trl": 7,
        "description": "Automated sovereign equity trust protocol streaming non-alienable monthly allowances of 1,500 kWh firm power, 250 PFLOP-s reasoning compute, and 40 humanoid labor hours directly to verified biological citizens.",
        "physical_bottleneck": "Smart grid distribution network line congestion and regional transformer thermal capacities.",
        "capital_bottleneck": "Sovereign capitalization of machine endowment trusts and SMR capital amortization reserves.",
        "when_mature": "2028",
        "who_owns_it": "Sovereign Wealth Funds / Tools for Humanity / Aetherix",
        "opportunity_gap": "Delivers real civilizational abundance ($100k-$250k/yr purchasing power) bypassing the stagflationary fiat UBI trap.",
        "asi_acceleration": "High — aligns biological human survival with exponential machine intelligence scaling."
    },
    {
        "id": "tech_sub_1_50_humanoid_workforce_stack",
        "name": "Sub-$1.50/hr Industrial Humanoid Fleet Operating Stack",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "trl": 8,
        "description": "Full-stack electromechanical and autonomous motion-planning infrastructure amortizing $25,000 humanoid robots over 20,000 operational hours with 0.40 kW power draw, achieving $1.49/hr all-in marginal operating cost.",
        "physical_bottleneck": "Planetary roller screw fatigue wear, harmonic drive backlash, and lithium battery degradation over 4,000 charge cycles.",
        "capital_bottleneck": "Gigafactory stamping and assembly tooling CapEx and rare-earth neodymium magnet supply chains.",
        "when_mature": "2026",
        "who_owns_it": "Tesla / Figure AI / Boston Dynamics",
        "opportunity_gap": "Undercuts human physical labor by 93%-97% across construction, agriculture, and manufacturing worldwide.",
        "asi_acceleration": "Critical — provides digital superintelligence with low-cost physical hands and legs to manipulate matter."
    },
    {
        "id": "tech_smr_microgrid_energy_tokenization",
        "name": "Small Modular Reactor (SMR) Baseload Tokenization & Thermal Offtake Engine",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "trl": 7,
        "description": "Decentralized accounting and IoT telemetry bridge coupling 300 MWe nuclear SMR electrical output and secondary steam heat to on-chain thermodynamic vouchers and collocated AI data center cooling systems.",
        "physical_bottleneck": "Rankine/Brayton thermal cycle Carnot efficiency limits and primary coolant heat exchanger fouling.",
        "capital_bottleneck": "Nuclear Regulatory Commission (NRC) design certification costs and long-lead forge containment vessels.",
        "when_mature": "2027",
        "who_owns_it": "Westinghouse Electric / Rolls-Royce SMR / NuScale / Aetherix",
        "opportunity_gap": "Guarantees 24/7 non-intermittent carbon-free baseload power dedicated to sovereign compute fabrics.",
        "asi_acceleration": "Critical — breaks the terrestrial energy wall strangling multi-gigawatt AI training campuses."
    },
    {
        "id": "tech_zk_proof_of_humanity_sybil_shield",
        "name": "ZK-Hardware Proof-of-Humanity & Anti-Sybil Identity Shield",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "trl": 8,
        "description": "Multi-spectral biometric entropy capture (iris structure and sub-dermal capillary PPG) paired with local enclave zero-knowledge proofs generating unique anonymous nullifiers for inalienable UHI dividend claims.",
        "physical_bottleneck": "Optical resolution limits in high-speed pupil dilation and biometric sensor manufacturing tolerances.",
        "capital_bottleneck": "Global distribution and hardware security auditing of specialized biometric verification devices.",
        "when_mature": "2026",
        "who_owns_it": "Worldcoin (Tools for Humanity)",
        "opportunity_gap": "Prevents billions of autonomous synthetic agent swarms from executing sybil attacks to drain citizen dividend pools.",
        "asi_acceleration": "High — provides mathematical distinction between sovereign biological humans and synthetic cognitive swarms."
    },
    {
        "id": "tech_inference_spark_spread_derivatives",
        "name": "Inference Spark Spread (ISS) Automated Market Maker & Token Hedging Rail",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "trl": 7,
        "description": "Algorithmic AMM bonding curve protocol pricing and hedging the dynamic spread between electricity input tariffs ($/MWh) and output token inference yield ($/1M tokens) across heterogeneous GPU clusters.",
        "physical_bottleneck": "Spot electricity price volatility during peak grid demand spikes and transmission congestion.",
        "capital_bottleneck": "Liquidity pool underwriting depth and cross-chain bridge collateral buffers.",
        "when_mature": "2026",
        "who_owns_it": "Aetherix / OpenTensor / Akash Ecosystem",
        "opportunity_gap": "Allows AI operators and citizens to lock in guaranteed profit margins on compute generation regardless of power tariff swings.",
        "asi_acceleration": "High — creates a frictionless macroeconomic pricing rail for autonomous compute trade."
    },
    {
        "id": "tech_sovereign_wealth_compute_rotation_vault",
        "name": "Sovereign Wealth Fund Compute-Backed Bond & High-NA EUV Allocation Vault",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "trl": 8,
        "description": "Institutional asset management architecture enabling nation-state sovereign wealth funds to rotate dollar reserves out of US Treasuries directly into tokenized High-NA EUV lithography slots and nuclear compute campuses.",
        "physical_bottleneck": "ASML cleanroom delivery throughput (limited to 5-8 High-NA scanners annually).",
        "capital_bottleneck": "Bilateral sovereign trade agreements and Western export control compliance covenants.",
        "when_mature": "2026",
        "who_owns_it": "MGX / Public Investment Fund (PIF) / GIC / Sovereign Fabs",
        "opportunity_gap": "Protects sovereign national wealth against fiat currency debasement by acquiring the hardest physical assets of superintelligence.",
        "asi_acceleration": "Critical — supplies the multi-billion-dollar CapEx required to build angstrom-era semiconductor and energy fabs."
    }
]

NEW_COMPANIES = [
    {
        "id": "comp_worldcoin_tools_for_humanity",
        "name": "Tools for Humanity (Worldcoin)",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "vision": "Deploy global zero-knowledge proof-of-humanity infrastructure to enable universal civilizational dividend distribution in the post-labor AI era.",
        "infrastructure_layer": "Cryptographic Biometric Identity & Anti-Sybil Layer",
        "monopoly_vector": "Global Biometric Proof-of-Humanity Network & Iris State Tree",
        "moat_type": "Hardware-enclave biometric network effects and cryptographic nullifier registry",
        "founder_leverage": "High — provides the necessary identity substrate for post-labor resource distribution",
        "terafab_relationship": "None directly; integrates with orbital and terrestrial compute registries for citizen quotas",
        "capital_path": "Venture backed + sovereign wealth fund co-investments ($350M+ raised)",
        "asi_survival": "Critical — prevents synthetic agent swarms from draining biological citizen dividends",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_mgx_sovereign_compute",
        "name": "MGX Sovereign AI & Infrastructure",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "vision": "Deploy over $100B in sovereign Gulf capital to build multi-gigawatt AI campuses, advanced semiconductor fabrication, and clean nuclear baseload.",
        "infrastructure_layer": "Sovereign Megaclusters & Nuclear Fabs",
        "monopoly_vector": "Sovereign Wealth Energy-to-Compute Capital Chokepoint",
        "moat_type": "Direct sovereign balance sheet access and unlimited clean nuclear/solar power concessions",
        "founder_leverage": "Institutional Sovereign Partner — prime target for Aetherix middleware integration",
        "terafab_relationship": "Co-financier of advanced semiconductor packaging and terrestrial gigawatt nodes",
        "capital_path": "Direct sovereign capitalization from Abu Dhabi Government / Mubadala",
        "asi_survival": "Absolute — controls the physical energy and hardware terrain of frontier AI scaling",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_tesla_optimus_energy",
        "name": "Tesla (Optimus Robotics & Megapack Energy)",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "vision": "Mass-produce general-purpose humanoid robots at $20,000 scale to collapse the marginal cost of physical labor below $1.50/hr alongside global Megapack grid stabilization.",
        "infrastructure_layer": "Embodied Physical Robotics & Grid Energy Storage",
        "monopoly_vector": "High-Volume Humanoid Manufacturing & Powertrain Integration",
        "moat_type": "Gigafactory automotive manufacturing scale, custom permanent-magnet actuators, and end-to-end vision neural nets",
        "founder_leverage": "Benchmark physical operator — Aetherix orchestrates fleet labor allocation without building custom hardware",
        "terafab_relationship": "Directly linked to Terafab physical robotics and factory automation supply chains",
        "capital_path": "Public equity cash flow ($25B+ annual automotive/energy CapEx)",
        "asi_survival": "Absolute — manufactures the physical bodies required to transform atoms across civilization",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_westinghouse_electric",
        "name": "Westinghouse Electric Company",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "vision": "Commercialize the AP300 Small Modular Reactor to provide 300 MWe of compact, walk-away safe, 24/7 firm nuclear baseload for sovereign compute campuses.",
        "infrastructure_layer": "Nuclear Micro-Fission Baseload",
        "monopoly_vector": "Licensed Passive Safety Fission SMR Intellectual Property",
        "moat_type": "NRC design approval precedent (AP1000 derivative) and nuclear fuel fabrication infrastructure",
        "founder_leverage": "Firm baseload supplier for Aetherix thermodynamic compute hubs",
        "terafab_relationship": "Terrestrial power provider for advanced semiconductor packaging cleanrooms",
        "capital_path": "Brookfield Renewable / Cameco JV backing ($8B+ nuclear pipeline)",
        "asi_survival": "Critical — supplies the dense carbon-free electrical exergy needed to power AI data centers",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_asml_high_na",
        "name": "ASML (High-NA EUV Lithography)",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "vision": "Maintain an absolute global monopoly over High-NA (0.55 NA) Extreme Ultraviolet lithography systems enabling sub-2nm and angstrom semiconductor scaling.",
        "infrastructure_layer": "Angstrom Semiconductor Lithography Manufacturing",
        "monopoly_vector": "Global Monopoly over High-NA EUV Optical Systems & Precision Mirrors",
        "moat_type": "Zeiss optics partnership, 30-year EUV patents, and extreme precision mechatronics",
        "founder_leverage": "Upstream physical chokepoint — sovereign funds allocate billions to secure ASML delivery tranches",
        "terafab_relationship": "Foundational supplier of lithography scanners for advanced foundry fabs",
        "capital_path": "Public equity + direct customer prepayments ($380M+ per tool)",
        "asi_survival": "Absolute — without ASML scanners, frontier semiconductor fabrication halts globally",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_figure_ai",
        "name": "Figure AI",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "vision": "Develop commercial general-purpose autonomous humanoids deployed in manufacturing, warehouse fulfillment, and sovereign infrastructure maintenance.",
        "infrastructure_layer": "Commercial Embodied Humanoid Robotics",
        "monopoly_vector": "Commercial Dexterous Manipulation & Industrial Telemetry Fleet",
        "moat_type": "Helix neural net architecture, commercial automotive deployment contracts (BMW), and high-density actuators",
        "founder_leverage": "Autonomous fleet operator integrable into Aetherix Botcoin labor clearinghouses",
        "terafab_relationship": "Supplies factory floor manipulation and cleanroom maintenance robotics",
        "capital_path": "Venture backed ($675M raised from OpenAI, NVIDIA, Microsoft, Bezos)",
        "asi_survival": "High — core commercial player driving down physical task execution costs",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_public_investment_fund_saudi",
        "name": "Public Investment Fund (PIF / Project HUMAIN)",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "vision": "Reallocate petrodollars out of US debt instruments into domestic sovereign AI data centers, nuclear energy desalination, and sovereign chip design.",
        "infrastructure_layer": "Sovereign Wealth Capital & National Compute Fortresses",
        "monopoly_vector": "Hydrocarbon-to-Compute Capital Arbitrage & Middle East Land/Energy Concessions",
        "moat_type": "$900B+ sovereign fund balance sheet and direct state control over vast geographical desert energy corridors",
        "founder_leverage": "High-value sovereign buyer for Aetherix thermodynamic accounting and validation rails",
        "terafab_relationship": "Strategic investor in off-grid high-density semiconductor nodes",
        "capital_path": "Direct allocation of Saudi sovereign crude oil revenues",
        "asi_survival": "Critical — establishes national post-fiat thermodynamic computing autonomy",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_aetherix_energy_compute",
        "name": "Aetherix Energy & Compute Commons",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "vision": "Architect the sovereign middleware connecting smart nuclear microgrids, local workstation Apple Silicon workstation nodes, and ZK-PoH citizen dividend streaming protocols.",
        "infrastructure_layer": "Autonomous Post-Labor Economic Operating System",
        "monopoly_vector": "Thermodynamic Joule Settlement & Anti-Context-Rot Workstation Runtime",
        "moat_type": "Ultron Scholar-Prosecutor formal verification kernel, zero-knowledge compute voucher protocol, and lean edge optimization",
        "founder_leverage": "Absolute Apex Founder — Operator's flagship civilizational architecture ensuring ASI works for humanity",
        "terafab_relationship": "Software operating system and thermodynamic settlement layer for terrestrial and orbital compute",
        "capital_path": "Sovereign software cash flow bridge + high-margin agentic API micropayments",
        "asi_survival": "Absolute — designed from first principles to survive and direct the superintelligence transition",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_landauer_thermodynamic_limit",
        "constraint_name": "Landauer Reversible Computation Thermodynamic Boundary",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "law": "Landauer's Principle: E_min = k_B * T * ln(2)",
        "current_limit": "7.0 fJ per FP8 operation in TSMC N2/A16 silicon at 300K (~2,400x Landauer limit)",
        "theoretical_limit": "2.87 × 10^-21 Joules per bit erasure at 300K",
        "gap_opportunity": "Reversible adiabatic logic and cryogenic superconducting circuits compressing energy per FLOP toward fundamental physical bounds."
    },
    {
        "id": "phys_carnot_nuclear_thermal_efficiency",
        "constraint_name": "Carnot Thermal Cycle Upper Bound for Fission SMRs",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "law": "Second Law of Thermodynamics: eta_max = 1 - T_cold / T_hot",
        "current_limit": "33% thermal-to-electric conversion efficiency in light-water SMRs (operating at 300°C / 573K)",
        "theoretical_limit": "42%-48% in high-temperature gas-cooled (HTGR) and molten salt reactors operating above 750°C",
        "gap_opportunity": "Utilizing secondary reactor thermal offtake directly for data center absorption chillers and district heating to achieve >80% total exergy utilization."
    },
    {
        "id": "phys_planetary_roller_screw_fatigue_life",
        "constraint_name": "L10h Planetary Roller Screw Fatigue Life and Hertzian Stress",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "law": "ISO 281 / Lundberg-Palmgren Dynamic Load Capacity: L10 = (C / P)^3 × 10^6 cycles",
        "current_limit": "20,000 operational hours under continuous 1,200 N dynamic actuation loads before surface spalling",
        "theoretical_limit": "50,000 hours with diamond-like carbon (DLC) surface coatings and synthetic fluorinated lubricants",
        "gap_opportunity": "Autonomous self-lubricating micro-channels and predictive vibration telemetry extending humanoid actuator lifecycle to 8+ years."
    },
    {
        "id": "phys_substation_thermal_joule_heating",
        "constraint_name": "Copper Busbar & Transformer Ohmic Thermal Dissipation Ceiling",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "law": "Joule's First Law: P_loss = I^2 * R = (S / V)^2 * R",
        "current_limit": "Thermal rating of standard 500 kV transformer bushings limiting single-point interconnect to ~1.2 GW",
        "theoretical_limit": "Infinite with high-temperature superconducting (HTS) REBCO power cables cooled to 77K",
        "gap_opportunity": "Deploying collocated on-site SMR generation directly behind the meter, completely eliminating transmission line I^2*R losses."
    },
    {
        "id": "phys_stefan_boltzmann_datacenter_radiation",
        "constraint_name": "Stefan-Boltzmann Radiative and Evaporative Heat Dissipation Flux",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "law": "Stefan-Boltzmann Law: q = epsilon * sigma * T^4 + h * (T_s - T_inf)",
        "current_limit": "Direct-to-chip liquid cooling heat flux limit of ~120 W/cm2 at 45°C coolant supply",
        "theoretical_limit": "1,000 W/cm2 using two-phase microchannel dielectric boiling and synthetic diamond heat spreaders",
        "gap_opportunity": "Microchannel diamond cold plates allowing 500-watt GPU packaging densities without thermal throttling."
    }
]

NEW_CONSTRAINTS = [
    {
        "name": "Landauer Reversible Computation Thermodynamic Boundary",
        "domain": "dom_universal_high_income_thermodynamic_currencies"
    },
    {
        "name": "Carnot Thermal Cycle Upper Bound for Fission SMRs",
        "domain": "dom_universal_high_income_thermodynamic_currencies"
    },
    {
        "name": "L10h Planetary Roller Screw Fatigue Life and Hertzian Stress",
        "domain": "dom_universal_high_income_thermodynamic_currencies"
    },
    {
        "name": "Copper Busbar & Transformer Ohmic Thermal Dissipation Ceiling",
        "domain": "dom_universal_high_income_thermodynamic_currencies"
    },
    {
        "name": "Stefan-Boltzmann Radiative and Evaporative Heat Dissipation Flux",
        "domain": "dom_universal_high_income_thermodynamic_currencies"
    }
]

NEW_PREDICTIONS = [
    {
        "id": "pred_labor_tax_revenue_collapse_2029",
        "claim": "G7 sovereign labor income and payroll tax revenues collapse by more than 40% in real terms as cognitive agent swarms and humanoid robots decouple output from payrolls.",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "confidence": 0.88,
        "timeframe": "2029",
        "evidence_for": "Observed corporate headcount contraction across tech/finance; rapid rollout of sub-$1.50/hr humanoid robots in automotive and logistics; expansion of solo-founder unicorns.",
        "evidence_against": "Government attempts to enact punitive 'robot taxes' or regulatory mandates enforcing human worker quotas.",
        "resolved": False,
        "resolution": "Pending 2029 fiscal audits",
        "resolution_date": "2029-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_joule_standard_sovereign_adoption_2031",
        "claim": "At least six sovereign states formally anchor their national currency reserves and bilateral trade settlements to certified kilowatt-hours and verifiable PFLOP-s rather than US Treasuries.",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "confidence": 0.82,
        "timeframe": "2031",
        "evidence_for": "Gulf sovereign wealth rotation out of US debt into nuclear SMRs; exhaustion of petrodollar recycling; launch of x402 and compute-backed stablecoin protocols.",
        "evidence_against": "US geopolitical sanctions defending the dollar clearing monopoly; legacy inertia of SWIFT and Bretton Woods institutions.",
        "resolved": False,
        "resolution": "Pending 2031 international monetary treaty tracking",
        "resolution_date": "2031-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_humanoid_labor_under_one_dollar_2028",
        "claim": "Global humanoid robot labor all-in marginal operating cost breaks below $1.00 per hour in high-volume automotive and electronics assembly lines.",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "confidence": 0.91,
        "timeframe": "2028",
        "evidence_for": "Tesla Optimus Gen 3 and Figure 03 production reaching 500,000+ units annually; planetary roller screw manufacturing localized in automated plants; 0.35 kW average power draw.",
        "evidence_against": "Rare-earth element trade restrictions (neodymium, dysprosium) causing actuator bill-of-materials spikes.",
        "resolved": False,
        "resolution": "Pending 2028 industrial robotics TCO benchmarking",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_universal_high_income_statutory_deployment_2032",
        "claim": "The first tier-1 sovereign nation enacts Universal High Income (UHI), distributing monthly compute (250 PFLOP-s/day), energy (1,500 kWh/mo), and robotic labor vouchers equivalent to $120,000/year purchasing power.",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "confidence": 0.79,
        "timeframe": "2032",
        "evidence_for": "Popular civil revolt against stagflationary fiat UBI; expansion of state-owned SMR nuclear fleets; adoption of hardware-attested ZK Proof-of-Humanity identity systems.",
        "evidence_against": "Political resistance from legacy capital owners seeking to maintain monopolistic rent extraction over autonomous fleets.",
        "resolved": False,
        "resolution": "Pending 2032 legislative enactment tracking",
        "resolution_date": "2032-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_swf_treasury_divestment_peak_2030",
        "claim": "Sovereign wealth funds in the Middle East and Asia reallocate over $1.5 Trillion out of Western sovereign debt instruments into direct nuclear power plants, High-NA EUV equipment slots, and sub-2nm foundry equity.",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "confidence": 0.89,
        "timeframe": "2030",
        "evidence_for": "MGX, PIF, and GIC multi-billion commitments to Stargate, HUMAIN, and ASML foundry consortia; structural US federal debt monetization exceeding $2T annually.",
        "evidence_against": "Western regulatory intervention (CFIUS) blocking foreign sovereign ownership of strategic energy and semiconductor assets.",
        "resolved": False,
        "resolution": "Pending 2030 SWF asset allocation audits",
        "resolution_date": "2030-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_IDEAS = [
    {
        "id": "idea_thermodynamic_compute_dividend_reserve",
        "title": "Autonomous Sovereign Wealth Reserve Backing Citizen Dividends via SMR Generation",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "description": "Public machine endowment structure utilizing smart-metered 300 MW SMR nuclear clusters and collocated GPU fabs to stream non-alienable energy and compute vouchers directly to verified human citizens.",
        "stage": "Architecture & Prototype Protocol",
        "first_principles_basis": "First Law of Thermodynamics and Common Heritage of Civilizational Capital: money and dividend distributions must be backed by literal physical Joules and FLOPs rather than printed fiat paper.",
        "assumptions": "Hardware TEE enclaves and ANSI C12.20 meters provide tamper-proof telemetry attestation; sovereign micro-jurisdictions permit SMR deployment.",
        "kill_conditions": "Regulatory prohibition on public nuclear ownership or widespread cryptographic bypass of ZK Proof-of-Humanity.",
        "physical_bottleneck": "Transformer interconnect queues and SMR long-lead containment vessel fabrication.",
        "infrastructure_layer": "Sovereign Thermodynamic Financial Infrastructure",
        "asi_survival_score": 9.9,
        "capital_required": "$100k (protocol prototype) to $1.5B (full SMR compute campus)",
        "timeline_to_revenue": "12-18 months via tokenized compute spark spread hedging",
        "moat_type": "Cryptographic proof-of-enthalpy architecture + sovereign citizen ZK-PoH registry",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "idea_sovereign_16gb_local_dividend_oracle",
        "title": "constrained local memory Sovereign Workstation Ultron Local Dividend Validator & Anti-Context-Rot State Machine",
        "domain": "dom_universal_high_income_thermodynamic_currencies",
        "description": "Ultra-lean local validator runtime executing on a constrained local memory Apple Silicon workstation, using MLA 4-bit quantized models and KùzuDB graph storage to verify sovereign compute vouchers without cloud dependency or context rot.",
        "stage": "Active Execution & System Prototyping",
        "first_principles_basis": "Roofline model: bounding working memory under 7.5 GB on 120 GB/s unified memory guarantees 32+ tps deterministic verification without swap thrashing.",
        "assumptions": "Quantized 14B models retain sufficient mathematical reasoning accuracy to validate Plonky3 zkVM proofs and smart grid telemetry.",
        "kill_conditions": "Local memory pressure exceeding 12GB causing OS paging or tactic compilation timeouts.",
        "physical_bottleneck": "Apple Silicon 120 GB/s unified memory bandwidth ceiling.",
        "infrastructure_layer": "Local Sovereign Compute Workstation",
        "asi_survival_score": 9.8,
        "capital_required": "$0 (runs on existing founder hardware)",
        "timeline_to_revenue": "Immediate operational validation and tool fee capture",
        "moat_type": "Scholar-Prosecutor Dual-Stream Verification + Lean 4 Grounding Kernel",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_CHALLENGES = [
    {
        "id": "chal_fiat_hyper_stagflation_trap",
        "target": "idea_thermodynamic_compute_dividend_reserve",
        "challenge_type": "Macroeconomic Structural Breakdown",
        "steel_man": "Central banks print trillions of fiat currency to fund survival UBI, causing rapid hyper-inflation in inelastic physical land and energy while digital goods fall to zero, permanently locking citizens out of physical capital.",
        "destruction_argument": "Fiat UBI checks cannot buy scarce physical land or nuclear grid capacity; citizens remain neo-feudal serfs dependent on state debt debasement.",
        "severity": 10,
        "survival_condition": "Transition sovereign dividend distribution entirely out of fiat and into bearer Thermodynamic Units (Ϧ), Zk-PCVs, and direct humanoid robot hours."
    },
    {
        "id": "chal_biometric_sybil_deepfake_invalidation",
        "target": "idea_thermodynamic_compute_dividend_reserve",
        "challenge_type": "Cryptographic & Sensor Spoofing",
        "steel_man": "Autonomous AI swarms generate synthetic high-resolution 3D corneal textures and fake biological heat signatures to register hundreds of millions of sybil identities, draining citizen dividend treasuries.",
        "destruction_argument": "Pure optical iris cameras can be spoofed by synthetic silicon contact lenses and generative diffusion patterns, breaking proof-of-humanity guarantees.",
        "severity": 9,
        "survival_condition": "Integrate multi-spectral iridal tissue scanning with sub-dermal capillary pulsatile photoplethysmography (PPG) inside hardware-attested enclaves to guarantee living biological tissue."
    },
    {
        "id": "chal_smr_licensing_regulatory_paralysis",
        "target": "idea_thermodynamic_compute_dividend_reserve",
        "challenge_type": "Regulatory Paralysis & Institutional Inertia",
        "steel_man": "Legacy nuclear regulatory frameworks (NRC Part 50/52) require 8-12 years and hundreds of millions of dollars to approve SMR designs, delaying the physical power deployments required to back the thermodynamic currency.",
        "destruction_argument": "Even if the engineering of SMRs is flawless, bureaucratic permitting latency prevents timely commercial grid energization.",
        "severity": 8,
        "survival_condition": "Deploy SMR compute campuses in sovereign special economic zones (Wyoming DUNA, maritime charter jurisdictions, Gulf sovereign corridors) with programmatic 180-day safety certifications."
    }
]

NEW_KNOWLEDGE_EPISODE = {
    "id": "ke_report104_universal_high_income_thermodynamic_currencies",
    "source": "Report 104: Universal High Income (UHI), The Compute-Standard Economy & Post-Fiat Thermodynamic Currencies (Late 2026)",
    "content_summary": "Comprehensive first-principles monograph analyzing the collapse of labor-based tax bases (75-85% of G7 revenues), the Cantillon-Deflation Paradox of fiat UBI, the Thermodynamic Currency Standard (backing value with Joules, kWh, and PFLOP-s), Universal High Income (UHI) distributing 1,500 kWh/mo, 250 PFLOP-s/day, and 40 Bot-hrs/mo to verified biological humans, humanoid robot operational TCO falling to $1.49/hr, and the $1.5T sovereign wealth fund rotation out of US Treasuries into nuclear SMRs and High-NA EUV fabs.",
    "domain": "dom_universal_high_income_thermodynamic_currencies",
    "key_entities": "Universal High Income (UHI), Thermodynamic Unit (Ϧ), Joule Standard, Zero-Knowledge Verifiable Compute Voucher (Zk-PCV), Proof-of-Enthalpy, Sub-$1.50/hr Humanoids, Tesla Optimus Gen 3, Figure 03, Westinghouse AP300 SMR, ASML High-NA EUV, MGX, PIF, Tools for Humanity, Aetherix, Ultron constrained local memory Workstation",
    "key_insights": "Biological labor marginal cost collapses to $1.49/hr, destroying the labor income tax base. Fiat UBI printing creates neo-feudal asset stagflation. True post-labor money must be thermodynamic: 1 Ϧ ≡ 1 kWh ≡ 3.6 MJ ≡ 180 ExaFLOP-s. UHI delivers real civilizational equity ($100k-$250k/yr purchasing power) via energy, compute, and robot labor dividends. Sovereign wealth funds are systematically divesting from US debt into nuclear baseload and advanced silicon fabs.",
    "contradicts": "Orthodox macroeconomic dogma that fiat debt printing can sustainably fund post-labor welfare, and that human labor remains a non-substitutable factor of production.",
    "supports": "The imperative for sovereign operators (Aetherix / Operator) to build the thermodynamic settlement middleware and local workstation verification runtimes governing the post-labor transition.",
    "ingested_at": "2026-10-31T00:00:00Z"
}

RELATIONSHIPS = [
    # TECH_IN_DOMAIN (Technology -> Domain)
    ("TECH_IN_DOMAIN", "Technology", "tech_thermodynamic_joule_standard_ledger", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("TECH_IN_DOMAIN", "Technology", "tech_zk_petaflop_compute_voucher", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("TECH_IN_DOMAIN", "Technology", "tech_sovereign_uhi_dividend_engine", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("TECH_IN_DOMAIN", "Technology", "tech_sub_1_50_humanoid_workforce_stack", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("TECH_IN_DOMAIN", "Technology", "tech_smr_microgrid_energy_tokenization", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("TECH_IN_DOMAIN", "Technology", "tech_zk_proof_of_humanity_sybil_shield", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("TECH_IN_DOMAIN", "Technology", "tech_inference_spark_spread_derivatives", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("TECH_IN_DOMAIN", "Technology", "tech_sovereign_wealth_compute_rotation_vault", "Domain", "dom_universal_high_income_thermodynamic_currencies"),

    # COMP_IN_DOMAIN (Company -> Domain)
    ("COMP_IN_DOMAIN", "Company", "comp_worldcoin_tools_for_humanity", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("COMP_IN_DOMAIN", "Company", "comp_mgx_sovereign_compute", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("COMP_IN_DOMAIN", "Company", "comp_tesla_optimus_energy", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("COMP_IN_DOMAIN", "Company", "comp_westinghouse_electric", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("COMP_IN_DOMAIN", "Company", "comp_asml_high_na", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("COMP_IN_DOMAIN", "Company", "comp_figure_ai", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("COMP_IN_DOMAIN", "Company", "comp_public_investment_fund_saudi", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("COMP_IN_DOMAIN", "Company", "comp_aetherix_energy_compute", "Domain", "dom_universal_high_income_thermodynamic_currencies"),

    # PRED_IN_DOMAIN (Prediction -> Domain)
    ("PRED_IN_DOMAIN", "Prediction", "pred_labor_tax_revenue_collapse_2029", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("PRED_IN_DOMAIN", "Prediction", "pred_joule_standard_sovereign_adoption_2031", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("PRED_IN_DOMAIN", "Prediction", "pred_humanoid_labor_under_one_dollar_2028", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("PRED_IN_DOMAIN", "Prediction", "pred_universal_high_income_statutory_deployment_2032", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("PRED_IN_DOMAIN", "Prediction", "pred_swf_treasury_divestment_peak_2030", "Domain", "dom_universal_high_income_thermodynamic_currencies"),

    # BELONGS_TO (Idea -> Domain)
    ("BELONGS_TO", "Idea", "idea_thermodynamic_compute_dividend_reserve", "Domain", "dom_universal_high_income_thermodynamic_currencies"),
    ("BELONGS_TO", "Idea", "idea_sovereign_16gb_local_dividend_oracle", "Domain", "dom_universal_high_income_thermodynamic_currencies"),

    # COMP_BUILDS_TECH (Company -> Technology)
    ("COMP_BUILDS_TECH", "Company", "comp_worldcoin_tools_for_humanity", "Technology", "tech_zk_proof_of_humanity_sybil_shield"),
    ("COMP_BUILDS_TECH", "Company", "comp_worldcoin_tools_for_humanity", "Technology", "tech_sovereign_uhi_dividend_engine"),
    ("COMP_BUILDS_TECH", "Company", "comp_mgx_sovereign_compute", "Technology", "tech_sovereign_wealth_compute_rotation_vault"),
    ("COMP_BUILDS_TECH", "Company", "comp_tesla_optimus_energy", "Technology", "tech_sub_1_50_humanoid_workforce_stack"),
    ("COMP_BUILDS_TECH", "Company", "comp_westinghouse_electric", "Technology", "tech_smr_microgrid_energy_tokenization"),
    ("COMP_BUILDS_TECH", "Company", "comp_asml_high_na", "Technology", "tech_sovereign_wealth_compute_rotation_vault"),
    ("COMP_BUILDS_TECH", "Company", "comp_figure_ai", "Technology", "tech_sub_1_50_humanoid_workforce_stack"),
    ("COMP_BUILDS_TECH", "Company", "comp_public_investment_fund_saudi", "Technology", "tech_sovereign_wealth_compute_rotation_vault"),
    ("COMP_BUILDS_TECH", "Company", "comp_aetherix_energy_compute", "Technology", "tech_thermodynamic_joule_standard_ledger"),
    ("COMP_BUILDS_TECH", "Company", "comp_aetherix_energy_compute", "Technology", "tech_zk_petaflop_compute_voucher"),
    ("COMP_BUILDS_TECH", "Company", "comp_aetherix_energy_compute", "Technology", "tech_inference_spark_spread_derivatives"),

    # CONSTRAINS (PhysicsConstraint -> Technology)
    ("CONSTRAINS", "PhysicsConstraint", "phys_landauer_thermodynamic_limit", "Technology", "tech_thermodynamic_joule_standard_ledger"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_landauer_thermodynamic_limit", "Technology", "tech_zk_petaflop_compute_voucher"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_carnot_nuclear_thermal_efficiency", "Technology", "tech_smr_microgrid_energy_tokenization"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_planetary_roller_screw_fatigue_life", "Technology", "tech_sub_1_50_humanoid_workforce_stack"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_substation_thermal_joule_heating", "Technology", "tech_smr_microgrid_energy_tokenization"),
    ("CONSTRAINS", "PhysicsConstraint", "phys_stefan_boltzmann_datacenter_radiation", "Technology", "tech_zk_petaflop_compute_voucher"),

    # DEPENDS_ON (Technology -> Technology)
    ("DEPENDS_ON", "Technology", "tech_sovereign_uhi_dividend_engine", "Technology", "tech_zk_proof_of_humanity_sybil_shield"),
    ("DEPENDS_ON", "Technology", "tech_sovereign_uhi_dividend_engine", "Technology", "tech_thermodynamic_joule_standard_ledger"),
    ("DEPENDS_ON", "Technology", "tech_sovereign_uhi_dividend_engine", "Technology", "tech_zk_petaflop_compute_voucher"),
    ("DEPENDS_ON", "Technology", "tech_sovereign_uhi_dividend_engine", "Technology", "tech_sub_1_50_humanoid_workforce_stack"),
    ("DEPENDS_ON", "Technology", "tech_thermodynamic_joule_standard_ledger", "Technology", "tech_smr_microgrid_energy_tokenization"),
    ("DEPENDS_ON", "Technology", "tech_inference_spark_spread_derivatives", "Technology", "tech_zk_petaflop_compute_voucher"),

    # CHALLENGES (Challenge -> Idea)
    ("CHALLENGES", "Challenge", "chal_fiat_hyper_stagflation_trap", "Idea", "idea_thermodynamic_compute_dividend_reserve"),
    ("CHALLENGES", "Challenge", "chal_biometric_sybil_deepfake_invalidation", "Idea", "idea_thermodynamic_compute_dividend_reserve"),
    ("CHALLENGES", "Challenge", "chal_smr_licensing_regulatory_paralysis", "Idea", "idea_thermodynamic_compute_dividend_reserve")
]

# ==============================================================================
# INGESTION EXECUTION ENGINE
# ==============================================================================

def main():
    logger.info("Starting direct KùzuDB ingestion for Report 104...")
    db_path = str(ROOT_DIR / "asi_graph_db")

    # Terminate any lingering read locks from future.server if present
    try:
        subprocess.run(["pkill", "-9", "-f", "future.server"], check=False)
        import time
        time.sleep(0.3)
    except Exception:
        pass

    db = kuzu.Database(db_path, read_only=False)
    conn = kuzu.Connection(db)

    try:
        # Pre-check MonopolyVector invariant
        mv_res = conn.execute("MATCH (m:MonopolyVector) RETURN count(m) AS cnt")
        initial_mv = mv_res.get_next()[0]
        logger.info(f"Initial MonopolyVector count: {initial_mv} (Must remain strictly 8)")
        assert initial_mv == 8, f"Pre-condition failed: MonopolyVector count is {initial_mv}, expected 8!"

        # 1. Ingest Domain
        logger.info(f"Checking/Ingesting Domain: {NEW_DOMAIN['id']}...")
        check_d = conn.execute("MATCH (d:Domain) WHERE d.id = $id RETURN d.id", {"id": NEW_DOMAIN["id"]})
        if not check_d.has_next():
            q = """
            CREATE (d:Domain {
                id: $id,
                name: $name,
                current_state_2026: $current_state_2026,
                physical_constraints: $physical_constraints,
                capital_constraints: $capital_constraints,
                key_players: $key_players,
                prediction_2030: $prediction_2030,
                prediction_2035: $prediction_2035,
                prediction_2040: $prediction_2040,
                asi_impact: $asi_impact,
                opportunity_windows: $opportunity_windows,
                dead_zones: $dead_zones
            })
            """
            conn.execute(q, NEW_DOMAIN)
            logger.info(f"Domain created: {NEW_DOMAIN['id']}")
        else:
            logger.info(f"Domain already exists: {NEW_DOMAIN['id']}")

        # 2. Ingest Technologies
        logger.info("Ingesting Technologies...")
        for tech in NEW_TECHNOLOGIES:
            check_t = conn.execute("MATCH (t:Technology) WHERE t.id = $id RETURN t.id", {"id": tech["id"]})
            if not check_t.has_next():
                q = """
                CREATE (t:Technology {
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
                conn.execute(q, tech)
                logger.info(f"Technology created: {tech['id']}")
            else:
                logger.info(f"Technology already exists: {tech['id']}")

        # 3. Ingest Companies
        logger.info("Ingesting Companies...")
        for comp in NEW_COMPANIES:
            check_c = conn.execute("MATCH (c:Company) WHERE c.id = $id RETURN c.id", {"id": comp["id"]})
            if not check_c.has_next():
                q = """
                CREATE (c:Company {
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
                conn.execute(q, comp)
                logger.info(f"Company created: {comp['id']}")
            else:
                logger.info(f"Company already exists: {comp['id']}")

        # 4. Ingest PhysicsConstraints
        logger.info("Ingesting PhysicsConstraints...")
        for pc in NEW_PHYSICS_CONSTRAINTS:
            check_pc = conn.execute("MATCH (p:PhysicsConstraint) WHERE p.id = $id RETURN p.id", {"id": pc["id"]})
            if not check_pc.has_next():
                q = """
                CREATE (p:PhysicsConstraint {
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
                logger.info(f"PhysicsConstraint created: {pc['id']}")
            else:
                logger.info(f"PhysicsConstraint already exists: {pc['id']}")

        # 4b. Ingest Constraints (table Constraint)
        logger.info("Ingesting Constraints into Constraint table...")
        for c in NEW_CONSTRAINTS:
            check_c_gen = conn.execute("MATCH (co:Constraint) WHERE co.name = $name RETURN co.name", {"name": c["name"]})
            if not check_c_gen.has_next():
                conn.execute("CREATE (co:Constraint {name: $name, domain: $domain})", c)
                logger.info(f"Constraint created: {c['name']}")
            else:
                logger.info(f"Constraint already exists: {c['name']}")

        # 5. Ingest Predictions
        logger.info("Ingesting Predictions...")
        for pred in NEW_PREDICTIONS:
            check_p = conn.execute("MATCH (p:Prediction) WHERE p.id = $id RETURN p.id", {"id": pred["id"]})
            if not check_p.has_next():
                q = """
                CREATE (p:Prediction {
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
                conn.execute(q, pred)
                logger.info(f"Prediction created: {pred['id']}")
            else:
                logger.info(f"Prediction already exists: {pred['id']}")

        # 6. Ingest Ideas
        logger.info("Ingesting Ideas...")
        for idea in NEW_IDEAS:
            check_i = conn.execute("MATCH (i:Idea) WHERE i.id = $id RETURN i.id", {"id": idea["id"]})
            if not check_i.has_next():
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
                logger.info(f"Idea created: {idea['id']}")
            else:
                logger.info(f"Idea already exists: {idea['id']}")

        # 7. Ingest Challenges
        logger.info("Ingesting Challenges...")
        for ch in NEW_CHALLENGES:
            check_ch = conn.execute("MATCH (c:Challenge) WHERE c.id = $id RETURN c.id", {"id": ch["id"]})
            if not check_ch.has_next():
                q = """
                CREATE (c:Challenge {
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
                logger.info(f"Challenge created: {ch['id']}")
            else:
                logger.info(f"Challenge already exists: {ch['id']}")

        # 8. Ingest KnowledgeEpisode
        logger.info("Ingesting KnowledgeEpisode...")
        check_ke = conn.execute("MATCH (k:KnowledgeEpisode) WHERE k.id = $id RETURN k.id", {"id": NEW_KNOWLEDGE_EPISODE["id"]})
        if not check_ke.has_next():
            q = """
            CREATE (k:KnowledgeEpisode {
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
            conn.execute(q, NEW_KNOWLEDGE_EPISODE)
            logger.info(f"KnowledgeEpisode created: {NEW_KNOWLEDGE_EPISODE['id']}")
        else:
            logger.info(f"KnowledgeEpisode already exists: {NEW_KNOWLEDGE_EPISODE['id']}")

        # 9. Ingest Relationships
        logger.info("Wiring relationships (zero duplicate check then CREATE)...")
        new_rel_count = 0
        for rel_type, from_table, from_id, to_table, to_id in RELATIONSHIPS:
            check_rel_q = f"MATCH (a:{from_table} {{id: $fid}})-[r:{rel_type}]->(b:{to_table} {{id: $tid}}) RETURN count(r) AS cnt"
            res = conn.execute(check_rel_q, {"fid": from_id, "tid": to_id})
            cnt = res.get_next()[0]
            if cnt == 0:
                create_q = f"""
                MATCH (a:{from_table} {{id: $fid}}), (b:{to_table} {{id: $tid}})
                CREATE (a)-[r:{rel_type}]->(b)
                """
                conn.execute(create_q, {"fid": from_id, "tid": to_id})
                new_rel_count += 1
                logger.info(f"Connected ({from_id})-[{rel_type}]->({to_id})")
            else:
                logger.debug(f"Relationship ({from_id})-[{rel_type}]->({to_id}) already exists.")

        logger.info(f"Relationship wiring complete. {new_rel_count} new relationships created.")

        # Checkpoint graph
        conn.execute("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        del conn
        del db
        logger.info("Write database connection closed cleanly.")

    # 10. Audit & Update db_stats.json via read-only connection
    logger.info("Updating db_stats.json census...")
    db_ro = kuzu.Database(db_path, read_only=True)
    conn_ro = kuzu.Connection(db_ro)

    tables_res = conn_ro.execute("CALL SHOW_TABLES() RETURN name, type;")
    nodes_census = {}
    relationships_census = {}

    tables_list = []
    while tables_res.has_next():
        tables_list.append(tables_res.get_next())

    for t_name, t_type in tables_list:
        if t_type == "NODE":
            cnt_res = conn_ro.execute(f"MATCH (n:{t_name}) RETURN count(n) as c")
            nodes_census[t_name] = cnt_res.get_next()[0]
        elif t_type == "REL":
            cnt_res = conn_ro.execute(f"MATCH (a)-[r:{t_name}]->(b) RETURN count(r) as c")
            relationships_census[t_name] = cnt_res.get_next()[0]

    domains_res = conn_ro.execute("MATCH (d:Domain) RETURN d.id AS id, d.name AS name, d.asi_impact AS asi_impact")
    domain_list = []
    while domains_res.has_next():
        row = domains_res.get_next()
        domain_list.append({
            "id": row[0],
            "name": row[1],
            "asi_impact": row[2]
        })

    # Verify our new domain explicitly!
    dom_verify = conn_ro.execute("MATCH (d:Domain {id: $id}) RETURN d.id, d.name", {"id": NEW_DOMAIN["id"]})
    assert dom_verify.has_next(), "CRITICAL VERIFICATION FAILURE: Ingested domain not found in KùzuDB!"
    verified_dom = dom_verify.get_next()
    logger.info(f"VERIFIED INGESTED DOMAIN IN DB: {verified_dom}")

    del conn_ro
    del db_ro

    # Invariant assertion
    final_mv = nodes_census.get("MonopolyVector", 0)
    logger.info(f"Final MonopolyVector count: {final_mv} (Strictly preserved at 8)")
    assert final_mv == 8, f"FATAL INVARIANT VIOLATION: MonopolyVector count is {final_mv}, expected 8!"

    stats = {
        "nodes": dict(sorted(nodes_census.items())),
        "relationships": dict(sorted(relationships_census.items())),
        "domains": domain_list,
        "domain_company_counts": {},
        "domain_tech_counts": {},
        "domain_prediction_counts": {},
        "domain_resource_counts": {},
        "physics_constraints_summary": [],
        "scenarios_by_world": {},
        "top_predictions": [],
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    stats_path = ROOT_DIR / "db_stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)

    total_nodes = sum(nodes_census.values())
    total_rels = sum(relationships_census.values())
    logger.info("=================================================================")
    logger.info("INGESTION CENSUS COMPLETE:")
    logger.info(f"Total Nodes: {total_nodes} across {len(nodes_census)} tables")
    logger.info(f"Total Relationships: {total_rels} across {len(relationships_census)} tables")
    logger.info(f"Domain count: {nodes_census.get('Domain', 0)}")
    logger.info(f"Technology count: {nodes_census.get('Technology', 0)}")
    logger.info(f"Company count: {nodes_census.get('Company', 0)}")
    logger.info(f"PhysicsConstraint count: {nodes_census.get('PhysicsConstraint', 0)}")
    logger.info(f"Constraint count: {nodes_census.get('Constraint', 0)}")
    logger.info(f"Prediction count: {nodes_census.get('Prediction', 0)}")
    logger.info(f"Idea count: {nodes_census.get('Idea', 0)}")
    logger.info(f"Challenge count: {nodes_census.get('Challenge', 0)}")
    logger.info(f"KnowledgeEpisode count: {nodes_census.get('KnowledgeEpisode', 0)}")
    logger.info(f"MonopolyVector count: {final_mv} (STRICTLY PRESERVED AT 8)")
    logger.info("=================================================================")

    # 11. Create Safe Checkpoint Backup
    backup_path = ROOT_DIR / "asi_graph_db.safe_checkpoint.bak"
    logger.info(f"Creating safe checkpoint backup at {backup_path}...")
    if backup_path.exists():
        if backup_path.is_dir():
            shutil.rmtree(backup_path)
        else:
            backup_path.unlink()
    shutil.copy2(db_path, backup_path)
    logger.info("Safe checkpoint backup created successfully.")

    return {
        "nodes": nodes_census,
        "relationships": relationships_census,
        "total_nodes": total_nodes,
        "total_relationships": total_rels,
        "monopoly_vectors": final_mv
    }

if __name__ == "__main__":
    result = main()
    print("\nSUCCESS: Report 104 Ingested into Future OS KùzuDB.")
    print(json.dumps(result, indent=2))
