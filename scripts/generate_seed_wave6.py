import sys
from pathlib import Path

content = '''"""Wave 6 Seed Data for Future OS Knowledge Graph.

Covers:
1. Agentic Commerce & Autonomous Financial Rails (Mastercard, Visa, Stripe, Google, Klarna, Santander)
2. Global AI Regulation Patchwork (EU AI Office, US Federal EO 14365, California, Texas, Colorado, G20 Carolina Principles, China CAC, South Korea MSIT)
3. Materials Science & Room-Temperature Superconductors (Univ of Houston TcSUH, Aalto SuperC Consortium)
4. Cellular Agriculture & Food Futures (Believer Meats, UPSIDE Foods, GOOD Meat, Aleph Farms, Mosa Meat, Wildtype, Vow)
5. Synthetic Media, Deepfakes & Content Provenance (C2PA Coalition, Microsoft Media Integrity, DeepMind SynthID)
6. Queued Frontiers & Emerging Horizons (Intel Loihi 2, IBM NorthPole, Form Energy, The Metals Company)

Includes:
- 26 Company / Governance / Research nodes
- 20 Technology nodes
- 16 Prediction nodes
- 8 PhysicsConstraint nodes
- 8 ResourceNode nodes
- 4 ASIScenario nodes
- seed_wave6(engine) function to insert all entities into KùzuDB.
"""

from __future__ import annotations

import json
import logging
from typing import Any, Dict, List

logger = logging.getLogger(__name__)

# =============================================================================
# 1. COMPANIES & GOVERNANCE INSTITUTIONS (26 ENTITIES)
# =============================================================================

COMPANIES: List[Dict[str, Any]] = [
    # --- Agentic Commerce & Financial Rails ---
    {
        "id": "comp_mastercard_agentpay",
        "name": "Mastercard (Agent Pay & AP4M)",
        "domain": "Agentic Commerce & AI Financial Rails",
        "vision": "Build the global cryptographic delegation and network tokenization rails for machine-to-machine and agent-to-merchant commerce.",
        "infrastructure_layer": "Network Tokenization & Machine-to-Machine Financial Rails",
        "monopoly_vector": "MDES Agentic Tokenization & Global Bank Card Interoperability",
        "moat_type": "Mastercard Digital Enablement Service (MDES), 3+ billion payment credential endpoints, Microsoft Copilot Studio & IBM watsonx launch partnerships",
        "founder_leverage": "Michael Miebach institutional payments hegemony and commercial banking settlement relationships",
        "terafab_relationship": "API integration into hyperscaler cloud agents and enterprise ERP procurement engines",
        "capital_path": "Public (NYSE: MA). Launched Mastercard Agent Pay in April 2025; expanded with Mastercard Agent Pay for Machines (AP4M) on June 10, 2026, supporting microtransactions across Base, Solana, Polygon, and USDC with 30+ launch partners.",
        "asi_survival": "High - Cryptographic agent tokenization protects legacy card rails against autonomous prompt injection and credential exfiltration",
        "created_at": "2026-09",
    },
    {
        "id": "comp_visa_tap",
        "name": "Visa (Intelligent Commerce & TAP)",
        "domain": "Agentic Commerce & AI Financial Rails",
        "vision": "Enable autonomous artificial intelligence agents to transact securely at scale using cryptographic delegated authority credentials.",
        "infrastructure_layer": "Global Network Clearance & Trusted Agent Authentication",
        "monopoly_vector": "Trusted Agent Protocol (TAP) & OpenAI Strategic Commerce Settlement",
        "moat_type": "VisaNet processing scale (65,000+ tx/sec), Delegated Authority Credential (DAC) asymmetric cryptography, OpenAI flagship 2026 partnership",
        "founder_leverage": "Ryan McInerney payments network dominance and secure enclave hardware integration",
        "terafab_relationship": "Native cryptographic payment gateway embedded into OpenAI ChatGPT enterprise tool ecosystem",
        "capital_path": "Public (NYSE: V). Unveiled Visa Intelligent Commerce in April 2025; announced flagship global partnership with OpenAI in June 2026. Aligned TAP with the open Agentic Commerce Protocol (ACP).",
        "asi_survival": "High - Network-level cryptographic attestation establishes the trust perimeter separating legitimate buyer agents from malicious scrapers",
        "created_at": "2026-09",
    },
    {
        "id": "comp_stripe_acp",
        "name": "Stripe (Agentic Commerce Suite)",
        "domain": "Agentic Commerce & AI Financial Rails",
        "vision": "Provide the open-source interoperability layer and turnkey developer APIs powering autonomous agent checkout and merchant discovery.",
        "infrastructure_layer": "Developer Payment APIs & Agentic Commerce Standards",
        "monopoly_vector": "Shared Payment Tokens (SPT) & Retail Brand Agent Integrations",
        "moat_type": "Millions of integrated merchant checkout endpoints, open Agentic Commerce Protocol (ACP) standard with OpenAI/Meta, live enterprise brand deployments",
        "founder_leverage": "Patrick and John Collison developer mindshare and rapid standards-setting execution",
        "terafab_relationship": "Direct software plumbing connecting AI agent tool calls to merchant product feeds and billing ledgers",
        "capital_path": "Private ($70B+ valuation). Released Agentic Commerce Suite (ACS) in Dec 2025. Powers live agent transactions for Tapestry (Coach, Kate Spade), URBN (Anthropologie, Free People, Urban Outfitters), Etsy, Ashley Furniture, and Revolve via Shared Payment Tokens.",
        "asi_survival": "Critical - Shared Payment Tokens isolate agent execution environments from PCI-DSS scope, removing regulatory friction for agentic checkouts",
        "created_at": "2026-09",
    },
    {
        "id": "comp_google_ap2",
        "name": "Google (Agent Payments Protocol Coalition)",
        "domain": "Agentic Commerce & AI Financial Rails",
        "vision": "Establish a vendor-neutral, open-standard trust framework preventing proprietary walled gardens in agentic commerce.",
        "infrastructure_layer": "Open Authorization Protocols & Agent-to-Agent Standards",
        "monopoly_vector": "AP2 Intent/Cart/Payment Mandate Specification & Cross-Platform Interoperability",
        "moat_type": "60+ member global coalition (PayPal, American Express, Mastercard, Coinbase, Ethereum Foundation, ServiceNow), Model Context Protocol (MCP) native binding",
        "founder_leverage": "Sundar Pichai web standards authority and open-source consortium leadership",
        "terafab_relationship": "Deep integration with Google Cloud Vertex AI, Gemini agent swarms, and Android operating system payment runtimes",
        "capital_path": "Announced September 2025. Co-developed a2a-x402 payment extension with Coinbase leveraging HTTP 402 specifications for fiat and crypto micro-settlement.",
        "asi_survival": "High - Prevents platform lock-in by establishing open cryptographic credentials governing agent purchasing mandates",
        "created_at": "2026-09",
    },
    {
        "id": "comp_klarna_agent",
        "name": "Klarna",
        "domain": "Agentic Commerce & AI Financial Rails",
        "vision": "Embed autonomous Buy-Now-Pay-Later (BNPL) credit underwriting and real-time catalog feeds into agentic shopping workflows.",
        "infrastructure_layer": "Agentic Credit Underwriting & Catalog Parsing Standards",
        "monopoly_vector": "Autonomous Agent Installment Credit & Agentic Product Protocol (APP)",
        "moat_type": "Stripe Shared Payment Token integration for installment financing, proprietary Agentic Product Protocol catalog crawler standard",
        "founder_leverage": "Sebastian Siemiatkowski consumer credit automation and AI-first corporate restructuring",
        "terafab_relationship": "Sub-millisecond API endpoints serving structured pricing and financing eligibility to autonomous consumer agents",
        "capital_path": "Preparing for US IPO. Partnered with Stripe to embed BNPL financing into agent checkout workflows; open-sourced Agentic Product Protocol (APP) in late 2025.",
        "asi_survival": "Medium-High - Expands agentic purchasing beyond debit cards by algorithmically assessing consumer credit limits in real-time",
        "created_at": "2026-09",
    },
    {
        "id": "comp_santander_payos",
        "name": "Banco Santander & PayOS",
        "domain": "Agentic Commerce & AI Financial Rails",
        "vision": "Execute regulated direct bank-to-bank autonomous agent transfers without card network intermediary interchange fees.",
        "infrastructure_layer": "Regulated Core Banking Switches & Account-to-Account Settlement",
        "monopoly_vector": "European Regulated Bank Agentic Payment Rails & PSD3 Compliance",
        "moat_type": "Live European banking license, SEPA Instant direct integration, Mastercard Agent Pay switch orchestration via PayOS",
        "founder_leverage": "Ana Botín European banking leadership and cross-border payment infrastructure",
        "terafab_relationship": "Direct ISO 20022 and SEPA Instant API interfaces connecting enterprise AI agents to core bank accounts",
        "capital_path": "Completed Europe's first live, regulated bank-to-bank payment executed by an autonomous AI agent in March 2026 via Santander switch, PayOS, and Mastercard Agent Pay. Executing parallel pilots across Latin America.",
        "asi_survival": "High - Demonstrates that account-to-account (A2A) rails can bypass traditional 2-3% interchange fees for medium-ticket agent transactions",
        "created_at": "2026-09",
    },

    # --- Global AI Regulation Patchwork ---
    {
        "id": "comp_eu_ai_office",
        "name": "European AI Office & Digital Omnibus",
        "domain": "The Global AI Regulation Patchwork",
        "vision": "Enforce fundamental rights, systemic risk transparency, and ex-ante technical documentation across all AI systems operating in the European Union.",
        "infrastructure_layer": "Supranational Regulatory Enforcement & Conformity Assessment",
        "monopoly_vector": "EU AI Act Statutory Jurisdiction & €35M / 7% Global Turnover Sanctions",
        "moat_type": "Single Market market access gatekeeper (450M consumers), Article 50 mandatory synthetic watermarking mandate, GPAI systemic audit powers",
        "founder_leverage": "European Commission statutory authority and Brussels Effect regulatory standard-setting",
        "terafab_relationship": "Mandatory on-site inspection and algorithmic audit authority over frontier clusters operating within or serving EU citizens",
        "capital_path": "Supranational statutory agency. EU AI Act entered force 2024; unacceptable bans took effect Feb 2025; GPAI rules August 2025; Digital Omnibus on AI (Reg 2026/1744) enacted July 27, 2026, postponing Annex III High-Risk systems to Dec 2, 2027 while retaining Aug 2, 2026 enforcement for Article 50 transparency.",
        "asi_survival": "Critical - Represents the primary international precautionary barrier constraining unmonitored frontier model deployment",
        "created_at": "2026-09",
    },
    {
        "id": "comp_us_ai_taskforce",
        "name": "US Federal AI Task Force (Executive Order 14365)",
        "domain": "The Global AI Regulation Patchwork",
        "vision": "Establish a unified, pro-innovation national AI policy framework explicitly preempting fragmented state statutes.",
        "infrastructure_layer": "Federal Statutory Preemption & Constitutional Litigation",
        "monopoly_vector": "Executive Order 14365 Preemption & G20 Carolina Principles Accord",
        "moat_type": "DOJ AI Litigation Task Force Supremacy Clause challenges, federal broadband BEAD funding conditioning leverage, G20 Carolina Principles diplomatic consensus",
        "founder_leverage": "White House executive authority, Department of Justice, and Department of Commerce statutory funding power",
        "terafab_relationship": "Federal protection of gigawatt AI compute cluster infrastructure and national security semiconductor supply chains",
        "capital_path": "Executive Order 14365 signed Dec 11, 2025; formal National Policy Framework released March 20, 2026. Spearheaded the 'Carolina Principles for Emerging Technologies' endorsed by the US, China, and G20 ministerial leaders in Chapel Hill (Sep 2026).",
        "asi_survival": "Critical - Drives the deregulatory, commercialization-first paradigm ensuring unconstrained capital deployment into domestic compute",
        "created_at": "2026-09",
    },
    {
        "id": "comp_cac_china",
        "name": "Cyberspace Administration of China (CAC)",
        "domain": "The Global AI Regulation Patchwork",
        "vision": "Maintain state ideological sovereignty, regime security, and algorithmic social stability across all generative and interactive AI.",
        "infrastructure_layer": "State Ideological Filtering & Targeted Vertical AI Regulation",
        "monopoly_vector": "Algorithmic Registry Filing & July 2026 Anthropomorphic Companion Bans",
        "moat_type": "Total sovereign market gatekeeping, mandatory algorithmic filing and core value auditing, enforcement authority across all Chinese domestic tech titans",
        "founder_leverage": "Central Cyberspace Affairs Commission and State Council regulatory enforcement",
        "terafab_relationship": "Domestic semiconductor compute mandates (Huawei Ascend, Biren) paired with state-inspected model checkpoints",
        "capital_path": "State ministry. Implemented Generative AI Measures in 2023; enacted landmark 'Interim Measures for the Administration of AI Anthropomorphic Interaction Services' on July 15, 2026, banning virtual romantic partners for minors and triggering immediate suspension of companion personas across Doubao, Qwen, and Yuanbao.",
        "asi_survival": "Critical - Demonstrates how an authoritarian sovereign state can insulate its societal psyche while continuing strategic robotic and scientific compute scaling",
        "created_at": "2026-09",
    },
    {
        "id": "comp_msit_korea",
        "name": "South Korea MSIT (AI Basic Act)",
        "domain": "The Global AI Regulation Patchwork",
        "vision": "Foster national AI competitiveness while asserting extraterritorial consumer protection and safety transparency.",
        "infrastructure_layer": "Extraterritorial East Asian AI Statutory Governance",
        "monopoly_vector": "Korean AI Basic Act Extraterritorial Jurisdiction & Domestic Representative Mandates",
        "moat_type": "Statutory extraterritorial authority over offshore models affecting Korean users, domestic representative legal requirements, semiconductor hub leverage",
        "founder_leverage": "Ministry of Science and ICT (MSIT) administrative oversight",
        "terafab_relationship": "Direct interface with domestic memory semiconductor infrastructure (SK Hynix, Samsung)",
        "capital_path": "Statutory regime. AI Basic Act entered into legal force on January 22, 2026; incorporates a one-year penalty grace period through January 2027 while requiring foreign frontier providers to appoint domestic representatives.",
        "asi_survival": "Medium-High - Highlights East Asian regulatory pragmatism balancing strict synthetic labeling with multi-year innovation grace periods",
        "created_at": "2026-09",
    },

    # --- Materials Science & Superconductors ---
    {
        "id": "comp_tcsuh",
        "name": "Texas Center for Superconductivity at UH (TcSUH)",
        "domain": "Materials Science: Room-Temperature Superconductors",
        "vision": "Pioneer ambient-pressure high-temperature superconductivity through pressure-quenching and metastable lattice engineering.",
        "infrastructure_layer": "Condensed Matter Physics & Metastable Lattice Synthesis",
        "monopoly_vector": "Ambient-Pressure 151 K Superconducting Transition Record & Pressure-Quench Patents",
        "moat_type": "World ambient-pressure Tc record holder (151 K in Hg-1223), Ching-Wu 'Paul' Chu experimental authority, diamond anvil pressure-quench IP",
        "founder_leverage": "Ching-Wu (Paul) Chu and Liangzi Deng world-leading superconductivity experimental track record",
        "terafab_relationship": "Fundamental materials science research laying the groundwork for room-temperature quantum and lossless transmission interconnects",
        "capital_path": "Academic and state research center. Published landmark PNAS paper on March 9, 2026, demonstrating stable 151 K (-122°C) superconductivity at ambient pressure (1 atm) in HgBa2Ca2Cu3O8 via the Pressure-Quench Protocol.",
        "asi_survival": "High - Shattered the 33-year-old ambient pressure record, proving that high-Tc quantum states can be locked into metastable lattices at normal pressure",
        "created_at": "2026-09",
    },
    {
        "id": "comp_superc_aalto",
        "name": "SuperC Consortium (Aalto University & Rice)",
        "domain": "Materials Science: Room-Temperature Superconductors",
        "vision": "Discover and synthesize a room-temperature superconductor by 2033 using geometric deep learning and flat-band quantum physics.",
        "infrastructure_layer": "AI Crystal Structure Pre-Screening & Flat-Band Materials Discovery",
        "monopoly_vector": "AI Kagome Lattice Prediction & High-Throughput DFT-Eliashberg Pipelines",
        "moat_type": "Geometric GNN pre-screening pipeline filtering billions of candidate crystals, experimental synthesis validation in Kagome compounds (YRu3B2, LuRu3B2)",
        "founder_leverage": "Aalto University and Rice University quantum physics consortia leadership",
        "terafab_relationship": "Massive GPU compute workloads running high-throughput Density Functional Theory and Eliashberg spectral calculations",
        "capital_path": "International research consortium funded by European Research Council and US NSF grants. Published workflow in Physical Review Research (June 2026), synthesizing novel Kagome flat-band superconductors directly predicted by geometric AI models.",
        "asi_survival": "High - Demonstrates the profound transition of materials science from serendipitous trial-and-error to deterministic algorithmic discovery",
        "created_at": "2026-09",
    },

    # --- Cellular Agriculture & Future of Food ---
    {
        "id": "comp_believer_meats",
        "name": "Believer Meats (Receivership)",
        "domain": "Cellular Agriculture & Future of Food",
        "vision": "Industrialize cultivated meat production in mega-scale 20,000-liter bioreactors to achieve commercial price parity.",
        "infrastructure_layer": "Mega-Scale Cell Suspension Bioreactors & Media Formulation",
        "monopoly_vector": "200,000 sq ft Wilson NC Cultivated Meat Facility (12,000 MT/year capacity)",
        "moat_type": "World's largest engineered cultivated meat production asset, preliminary USDA FSIS label clearances",
        "founder_leverage": "Yaakov Nahmias tissue engineering patents and early multi-hundred-million venture backing",
        "terafab_relationship": "Industrial food biomanufacturing facility utilizing automated bioprocess monitoring",
        "capital_path": "Insolvent / Receivership. Raised >$380M venture capital. Shuttered operations in Dec 2025 due to unsustainable CapEx burn; facility placed into North Carolina court-supervised receivership. UPSIDE Foods withdrew $50M stalking-horse acquisition bid in August 2026; asset sits vacant.",
        "asi_survival": "Low - Illustrates the catastrophic capital destruction of scaling mammalian bioreactors before solving the growth factor cost floor",
        "created_at": "2026-09",
    },
    {
        "id": "comp_upside_foods",
        "name": "UPSIDE Foods",
        "domain": "Cellular Agriculture & Future of Food",
        "vision": "Produce delicious, real cultivated meat directly from animal cells without raising or slaughtering animals.",
        "infrastructure_layer": "Cultivated Avian Cell Suspension & Regulatory Approvals",
        "monopoly_vector": "First US FDA/USDA Cultivated Meat Regulatory Approval & Commercial Supply",
        "moat_type": "First US FDA 'No Questions' letter (Nov 2022) and USDA Grant of Inspection (June 2023), EPIC pilot facility in Emeryville CA",
        "founder_leverage": "Uma Valeti (cardiologist turned biotech entrepreneur) pioneering institutional cultivated meat advocacy",
        "terafab_relationship": "Automated bioprocess perfusion bioreactor engineering",
        "capital_path": "Private. Raised >$600M venture capital (SoftBank, Temasek, Bill Gates). Approved by USDA/FDA in June 2023; actively litigating constitutional preemption challenges against Florida's SB 1084 cultivated meat ban.",
        "asi_survival": "Medium - Regulatory pioneer facing severe domestic legislative bans and high bioreactor capital expenditure hurdles",
        "created_at": "2026-09",
    },
    {
        "id": "comp_good_meat",
        "name": "GOOD Meat (Eat Just)",
        "domain": "Cellular Agriculture & Future of Food",
        "vision": "Scale commercial cultivated meat globally through international regulatory clearance and hybrid bioprocessing.",
        "infrastructure_layer": "Global Regulatory Pioneer & Commercial Cultivated Poultry",
        "monopoly_vector": "First Global Commercial Cultivated Meat Sale & Dual Singapore/US Approvals",
        "moat_type": "World-first Singapore Food Agency (SFA) approval (Dec 2020), US USDA Grant of Inspection (June 2023), commercial restaurant partnerships",
        "founder_leverage": "Josh Tetrick venture capital fundraising scale and commercial product positioning",
        "terafab_relationship": "Bioreactor automation interfaces scaling cell densities in stirred-tank vessels",
        "capital_path": "Division of Eat Just (raised >$850M aggregate). Commercialized cultivated chicken in Singapore and high-end US restaurants; navigating continuous capital constraints and high serum-free media costs.",
        "asi_survival": "Medium - Proven commercial sale viability in niche luxury dining, but broad commodity parity remains years away",
        "created_at": "2026-09",
    },
    {
        "id": "comp_aleph_farms",
        "name": "Aleph Farms",
        "domain": "Cellular Agriculture & Future of Food",
        "vision": "Cultivate whole-muscle beef steaks and collagen using non-immortalized bovine cells and 3D plant-protein scaffolding.",
        "infrastructure_layer": "Whole-Muscle Tissue Engineering & Plant-Scaffold Texturization",
        "monopoly_vector": "World's First Regulatory Approval for Cultivated Whole-Muscle Beef Steak",
        "moat_type": "Israeli Ministry of Health regulatory approval (Jan 2024), Chief Rabbinate kosher ruling, whole-muscle bovine steak patent portfolio",
        "founder_leverage": "Didier Toubia (CEO) and Shulamit Levenberg (Technion tissue engineering authority)",
        "terafab_relationship": "Bioprinting and 3D extracellular matrix texturizing algorithms",
        "capital_path": "Private. Raised >$140M venture funding (L Catterton, Strauss Group, Leonardo DiCaprio). Commercialized 'Aleph Cuts' in Israel following landmark January 2024 regulatory clearance.",
        "asi_survival": "Medium-High - Whole-muscle steak commands premium pricing ($40-$80/kg), insulating Aleph from the brutal commodity chicken price war",
        "created_at": "2026-09",
    },
    {
        "id": "comp_mosa_meat",
        "name": "Mosa Meat",
        "domain": "Cellular Agriculture & Future of Food",
        "vision": "Transform the global food system by commercializing clean, cultivated beef from the creators of the world's first lab-grown burger.",
        "infrastructure_layer": "Primary Bovine Myoblast Culture & European Regulatory Filings",
        "monopoly_vector": "Mark Post Cultivated Beef Pioneer & Serum-Free Differentiation Formulations",
        "moat_type": "Mark Post 2013 original cultivated burger heritage, new 30,000 sq ft scale-up facility in Maastricht, formal EU novel food application",
        "founder_leverage": "Dr. Mark Post scientific pioneer authority in mammalian cell culture and muscle tissue engineering",
        "terafab_relationship": "Precision bioprocess control systems optimizing cell proliferation and serum-free myogenesis",
        "capital_path": "Private. Raised >$100M venture capital (Blue Horizon, Bell Food Group, Lowercarbon Capital). Scaling pilot production in the Netherlands while navigating strict European novel food regulations and legislative bans in Italy.",
        "asi_survival": "Medium - Deep scientific heritage but operating in the world's most restrictive regulatory environment (EU / Italy)",
        "created_at": "2026-09",
    },
    {
        "id": "comp_wildtype",
        "name": "Wildtype",
        "domain": "Cellular Agriculture & Future of Food",
        "vision": "Create the cleanest, most sustainable sushi-grade cultivated salmon on Earth to protect ocean biodiversity.",
        "infrastructure_layer": "Cellular Seafood & Plant-Based Lipid/Protein Texturizing",
        "monopoly_vector": "Sushi-Grade Cultivated Salmon & High-End Culinary Integration",
        "moat_type": "Proprietary piscine stem cell lines, micro-engineered plant scaffolding mimicking salmon marbling, Emeryville tasting room pilot",
        "founder_leverage": "Justin Kolbeck (ex-diplomat) and Aryé Elfenbein (cardiologist/stem cell researcher)",
        "terafab_relationship": "Cold-water bioprocessing workflows adapted for teleost fish cellular metabolism",
        "capital_path": "Private. Raised $100M Series B in 2022 (L Catterton, Bezos Expeditions, Temasek). Navigating US FDA consultations and fine-dining partnerships across Tier-1 metropolitan markets.",
        "asi_survival": "High - Sushi-grade seafood possesses high natural market pricing ($40-$100/lb), creating achievable unit economics years ahead of ground meat",
        "created_at": "2026-09",
    },
    {
        "id": "comp_vow_food",
        "name": "Vow",
        "domain": "Cellular Agriculture & Future of Food",
        "vision": "Innovate novel culinary experiences by cultivating exotic, non-domesticated animal species tailored for extraordinary taste.",
        "infrastructure_layer": "Exotic Species Cell Culture & Unconventional Cellular Agriculture",
        "monopoly_vector": "Forged Parfait Cultivated Quail & Exotic Meat Regulatory Clearances",
        "moat_type": "Singapore SFA commercial approval for cultivated Japanese quail (April 2024), premium luxury dining brand positioning, mammoth meat R&D showcase",
        "founder_leverage": "George Peppou and Tim Noakesmith aggressive creative branding and Asian market commercialization",
        "terafab_relationship": "Adaptive bioreactor protocols optimized across diverse non-mammalian cellular metabolisms",
        "capital_path": "Private. Raised >$56M venture capital (Blackbird Ventures, Prosperity7). Commercialized 'Forged Parfait' in Singaporean fine-dining restaurants; filed for regulatory approvals in Australia and the US.",
        "asi_survival": "High - Rejects commodity mimicry in favor of ultra-premium, differentiated culinary luxury where consumers pay a massive novelty premium",
        "created_at": "2026-09",
    },

    # --- Synthetic Media & Provenance ---
    {
        "id": "comp_c2pa_coalition",
        "name": "C2PA Coalition (Adobe, Microsoft, Intel, Truepic)",
        "domain": "Synthetic Media, Deepfakes & Content Provenance",
        "vision": "Establish the global open technical standard binding cryptographic manifests to digital media to prove provenance and authenticity.",
        "infrastructure_layer": "Cryptographic Content Credentials & Public Key Infrastructure",
        "monopoly_vector": "JUMBF Tamper-Evident Manifest Specification & Global Device Ecosystem",
        "moat_type": "6,000+ member organizations (Adobe, Microsoft, Google, Meta, OpenAI, Sony, Nikon, Canon, Leica, TikTok), ISO-aligned JUMBF format",
        "founder_leverage": "Adobe Content Authenticity Initiative leadership paired with major camera OEM hardware enclave integration",
        "terafab_relationship": "Cryptographic signing APIs embedded into GPU generative model export pipelines and hardware ISP processors",
        "capital_path": "Standards consortium. Formed 2021 by merging CAI and Project Origin. In July 2026, TikTok joined the steering committee alongside Adobe, Microsoft, OpenAI, Google, and Meta.",
        "asi_survival": "Critical - The foundational cryptographic architecture attempting to preserve shared empirical truth in an era of zero-marginal-cost generation",
        "created_at": "2026-09",
    },
    {
        "id": "comp_microsoft_integrity",
        "name": "Microsoft Media Integrity & Research",
        "domain": "Synthetic Media, Deepfakes & Content Provenance",
        "vision": "Architect defense-in-depth verification systems protecting democratic institutions from synthetic deception and the Liar's Dividend.",
        "infrastructure_layer": "Deepfake Detection, Provenance Verification & Cognitive Defense",
        "monopoly_vector": "Two-Layer Media Integrity Architecture & Sovereign Election Hardening",
        "moat_type": "Eric Horvitz leadership, PhotoDNA/hash-matching infrastructure, enterprise Azure AI Content Credentials integration",
        "founder_leverage": "Eric Horvitz (Microsoft Chief Scientific Officer) and Microsoft Research epistemological authority",
        "terafab_relationship": "Cloud-scale hash matching and perceptual detection algorithms running across Azure infrastructure",
        "capital_path": "Corporate research and enterprise security division. Published landmark February 2026 report ('Media Integrity and Authentication') proving metadata fragility and mandating a multi-layer defense (C2PA + imperceptible watermarks + hash registries).",
        "asi_survival": "High - Pioneers realistic sociotechnical defenses recognizing that cryptography alone cannot solve platform stripping or open-weight models",
        "created_at": "2026-09",
    },
    {
        "id": "comp_deepmind_synthid",
        "name": "Google DeepMind (SynthID)",
        "domain": "Synthetic Media, Deepfakes & Content Provenance",
        "vision": "Embed robust, imperceptible algorithmic watermarks directly into generative model weights across image, video, audio, and text modalities.",
        "infrastructure_layer": "Latent-Space Generative Watermarking & Frequency Modulation",
        "monopoly_vector": "SynthID Latent Space Watermarking Standard & EU Article 50 Compliance",
        "moat_type": "Survives lossy compression, cropping, resizing, and transcoding; integrated across Imagen, Veo, Lyria, and Gemini foundation models",
        "founder_leverage": "Pushmeet Kohli and DeepMind research teams bridging theoretical cryptography and machine learning",
        "terafab_relationship": "Native integration directly inside Tensor Processing Unit (TPU) inference kernels during sampling",
        "capital_path": "Internal DeepMind research initiative commercialized across Google Cloud. Serves as the primary reference implementation for the EU AI Act Article 50 watermarking Code of Practice.",
        "asi_survival": "Critical - Imperceptible watermarking survives where metadata is stripped, forming the durable second layer of synthetic reality verification",
        "created_at": "2026-09",
    },

    # --- Queued Frontiers & Emerging Horizons ---
    {
        "id": "comp_intel_loihi",
        "name": "Intel Neuromorphic Computing Lab",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "vision": "Pioneer brain-inspired asynchronous spiking neural network processors to achieve 100x gains in edge AI energy efficiency.",
        "infrastructure_layer": "Asynchronous Spiking Neuromorphic Silicon (Loihi 2 / Hala Point)",
        "monopoly_vector": "Hala Point 1.15-Billion Neuron Neuromorphic System & Spiking AI Silicon",
        "moat_type": "Intel 4 process Loihi 2 architecture, Sandia National Labs deployment, event-based asynchronous execution without global clock cycles",
        "founder_leverage": "Mike Davies neuromorphic architecture leadership and Intel Labs research backing",
        "terafab_relationship": "Fabricated on advanced Intel process nodes utilizing asynchronous digital circuits",
        "capital_path": "Corporate research lab. Unveiled 'Hala Point' in 2024 (world's largest neuromorphic system, 1.15B neurons across 1,152 Loihi 2 processors at 2.6 kW); actively scaling neuromorphic edge pilots with defense and robotics partners in 2026.",
        "asi_survival": "High - Event-driven spiking computation circumvents the von Neumann memory wall, enabling ultra-low-power edge embodiment",
        "created_at": "2026-09",
    },
    {
        "id": "comp_ibm_northpole",
        "name": "IBM Research (NorthPole)",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "vision": "Eliminate the von Neumann memory bottleneck by intertwining compute and memory on a single monolithic chip for inference.",
        "infrastructure_layer": "Monolithic In-Memory Neural Inference Architecture",
        "monopoly_vector": "NorthPole 12nm In-Memory Neural Processor & Unified Tensor Compute",
        "moat_type": "Intertwined memory-compute core architecture (256 cores, 224 MB on-chip SRAM), 25x higher energy efficiency than comparable 12nm GPUs",
        "founder_leverage": "Dharmendra Modha cognitive computing pioneer and IBM Research institution",
        "terafab_relationship": "Monolithic 12nm silicon fabricated without off-chip DRAM interconnects",
        "capital_path": "Corporate research initiative. Published in Science (2023); active in 2025–2026 scaling commercial systems for edge vision, autonomous vehicles, and defense sensor processing.",
        "asi_survival": "High - Bypasses external memory bus power consumption entirely, providing a radical alternative to HBM-dependent GPU architectures",
        "created_at": "2026-09",
    },
    {
        "id": "comp_form_energy",
        "name": "Form Energy",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "vision": "Enable a 100% renewable electric grid using low-cost, multi-day iron-air battery energy storage.",
        "infrastructure_layer": "Multi-Day Utility Grid Storage (Iron-Air Electrochemistry)",
        "monopoly_vector": "100-Hour Iron-Air Battery Systems & $20/kWh Multi-Day Grid Storage",
        "moat_type": "Proprietary reversible rusting electrochemistry, $20/kWh capital cost target (1/10th of lithium-ion), commercial factory in Weirton West Virginia",
        "founder_leverage": "Mateo Jaramillo (CEO, ex-Tesla Energy powertrain director) and Yet-Ming Chiang (MIT materials science professor)",
        "terafab_relationship": "Providing 100-hour multi-day energy buffering for hyperscale renewable-powered datacenter microgrids",
        "capital_path": "Private. Raised >$1.2B venture capital (Breakthrough Energy Ventures, T. Rowe Price, TPG Rise). Completed commercial manufacturing plant in Weirton, WV; executing commercial deployments with Xcel Energy, Great River Energy, and Southern Company in 2026.",
        "asi_survival": "Critical - Solves the multi-day 'dunkelflaute' renewable intermittency problem that lithium-ion batteries cannot economically address",
        "created_at": "2026-09",
    },
    {
        "id": "comp_the_metals_company",
        "name": "The Metals Company (TMC)",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "vision": "Harvest polymetallic nodules from the abyssal seafloor to supply the critical nickel, cobalt, copper, and manganese needed for the clean transition.",
        "infrastructure_layer": "Abyssal Deep-Sea Mineral Harvesting & Clarion-Clipperton Zone Concessions",
        "monopoly_vector": "Seafloor Polymetallic Nodule Harvesting & International Seabed Authority (ISA) Concessions",
        "moat_type": "Exploration contracts over the NORI and TOML areas in the Clarion-Clipperton Zone (CCZ), partnership with Allseas (Hidden Gem vessel)",
        "founder_leverage": "Gerard Barron resource development navigation and offshore engineering alliances",
        "terafab_relationship": "Supplying battery metals essential for multi-gigawatt grid battery storage and robotics hardware",
        "capital_path": "Public (NASDAQ: TMC, ~$400M market cap Sep 2026). Actively petitioning the International Seabed Authority (ISA) under the 'two-year rule' to finalize the commercial exploitation mining code for commercial production in 2026/2027.",
        "asi_survival": "Medium - Unlocks the largest known deposits of battery metals on Earth, but subject to intense environmental and geopolitical treaty disputes",
        "created_at": "2026-09",
    },
]

# =============================================================================
# 2. TECHNOLOGIES (20 ENTITIES)
# =============================================================================

TECHNOLOGIES: List[Dict[str, Any]] = [
    {
        "id": "tech_mdes_agentic_token",
        "name": "Mastercard MDES Cryptographic Agent Tokens",
        "domain": "Agentic Commerce & AI Financial Rails",
        "trl": 8,
        "description": "Cryptographic network tokenization binding agent hardware identity, merchant whitelists, and bounded consent policies without exposing raw card numbers.",
        "physical_bottleneck": "Network gateway authorization latency and distributed credential revocation synchronization",
        "capital_bottleneck": "Global payment network certification and core banking switch integration",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_mastercard_agentpay"]),
        "opportunity_gap": "Allows enterprise and consumer AI agents to execute card payments with zero prompt injection credential exfiltration risk",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_visa_tap_dac",
        "name": "Visa Trusted Agent Protocol (TAP) & Delegated Authority Credentials",
        "domain": "Agentic Commerce & AI Financial Rails",
        "trl": 8,
        "description": "Network-level asymmetric cryptographic delegation (Ed25519/ECDSA) signed inside secure enclaves to authenticate autonomous agent transactions.",
        "physical_bottleneck": "Asymmetric cryptographic signature verification throughput at 100,000+ transactions per second",
        "capital_bottleneck": "Hardware Security Module (HSM) deployment and merchant terminal protocol updates",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_visa_tap"]),
        "opportunity_gap": "Eliminates real-time 3D-Secure human biometric friction for pre-authorized autonomous purchases",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_stripe_shared_payment_token",
        "name": "Stripe Shared Payment Tokens (SPT) & Agentic Commerce Protocol",
        "domain": "Agentic Commerce & AI Financial Rails",
        "trl": 9,
        "description": "Open-source protocol primitives (ACP) and scoped Shared Payment Tokens allowing AI agents to discover, cart, and check out without touching PANs.",
        "physical_bottleneck": "Merchant product feed semantic parsing speed and cart reservation timeout contention",
        "capital_bottleneck": "Merchant developer ecosystem SDK adoption across millions of e-commerce storefronts",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_stripe_acp", "comp_openai"]),
        "opportunity_gap": "Isolates AI agents completely from PCI-DSS compliance scope, allowing any LLM to execute checkouts safely",
        "asi_acceleration": "Critical",
    },
    {
        "id": "tech_google_ap2_mandates",
        "name": "Google AP2 Intent, Cart & Payment Mandates",
        "domain": "Agentic Commerce & AI Financial Rails",
        "trl": 8,
        "description": "W3C Verifiable Credential standard decomposing agent transactions into verifiable Intent Mandates, Cart Mandates, and Payment Mandates.",
        "physical_bottleneck": "Cryptographic verification overhead across heterogeneous decentralized ledgers and banking APIs",
        "capital_bottleneck": "Multi-stakeholder coalition governance and cross-consortium harmonization",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_google_ap2", "PayPal", "Coinbase"]),
        "opportunity_gap": "Vendor-neutral open standard preventing proprietary walled-garden agent payment rails",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_a2a_x402_streaming",
        "name": "Agent-to-Agent HTTP 402 Stablecoin Micro-Settlement (a2a-x402)",
        "domain": "Agentic Commerce & AI Financial Rails",
        "trl": 7,
        "description": "Sub-cent machine-to-machine streaming micropayments utilizing HTTP 402 'Payment Required' status codes and Layer-2 stablecoin state channels.",
        "physical_bottleneck": "Blockchain state-channel settlement finality and gas fee volatility on underlying base layers",
        "capital_bottleneck": "Liquidity lockup in payment state channels and regulatory clarity on stablecoin clearing",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["comp_google_ap2", "Coinbase", "comp_mastercard_agentpay"]),
        "opportunity_gap": "Bypasses the fixed-fee interchange floor of traditional credit cards ($0.10-$0.30), enabling $0.0001 machine microtransactions",
        "asi_acceleration": "Extreme",
    },
    {
        "id": "tech_c2pa_jumbf_manifests",
        "name": "C2PA JUMBF Cryptographic Content Manifests",
        "domain": "Synthetic Media, Deepfakes & Content Provenance",
        "trl": 9,
        "description": "Cryptographic manifests embedded inside JPEG Universal Metadata Box Format (JUMBF) signed by X.509 certificate authorities to prove provenance.",
        "physical_bottleneck": "Metadata stripping by social media platforms, lossy transcoding, and the analog screen-recording attack",
        "capital_bottleneck": "Global camera sensor hardware enclave integration and social network ingestion pipeline re-engineering",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_c2pa_coalition", "Adobe", "Microsoft"]),
        "opportunity_gap": "Enables cryptographic Content Credentials certifying authentic human capture vs generative AI synthesis",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_deepmind_synthid_watermark",
        "name": "SynthID Latent-Space & Waveform Imperceptible Watermarking",
        "domain": "Synthetic Media, Deepfakes & Content Provenance",
        "trl": 9,
        "description": "Algorithmic imperceptible watermarking embedded directly into generated latent representations surviving lossy compression, cropping, and filtering.",
        "physical_bottleneck": "Adversarial noise injection, high-frequency perturbation attacks, and model parameter pruning",
        "capital_bottleneck": "Native integration across foundation model inference hardware and global detection API hosting",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_deepmind_synthid"]),
        "opportunity_gap": "Survives platform metadata stripping, providing the robust second layer mandated by EU AI Act Article 50",
        "asi_acceleration": "Critical",
    },
    {
        "id": "tech_uh_pressure_quench_151k",
        "name": "Pressure-Quench Protocol (PQP) Metastable Superconductivity",
        "domain": "Materials Science: Room-Temperature Superconductors",
        "trl": 4,
        "description": "High hydrostatic pressure (20-30 GPa) structural optimization kinetically quenched to hold 151 K (-122°C) superconductivity at 1 atm ambient pressure.",
        "physical_bottleneck": "Metastable potential well relaxation over long operational thermal cycles; brittle ceramic mechanics",
        "capital_bottleneck": "Large-volume multi-anvil pressure-quench synthesis presses and continuous wire drawing equipment",
        "when_mature": "2030",
        "who_owns_it": json.dumps(["comp_tcsuh"]),
        "opportunity_gap": "Operating above liquid nitrogen (77 K) and LNG (111 K) without external diamond anvil cell containment",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_superc_ai_flatband",
        "name": "AI Geometric Deep Learning & Kagome Flat-Band Synthesis",
        "domain": "Materials Science: Room-Temperature Superconductors",
        "trl": 4,
        "description": "Crystal graph neural networks screening billions of stoichiometric combinations to discover flat-band quantum topologies in Kagome lattices.",
        "physical_bottleneck": "High computational cost of electron-phonon Eliashberg calculations and wet-lab physical crystal synthesis yields",
        "capital_bottleneck": "HPC cluster time for high-throughput DFT and specialized high-vacuum floating-zone crystal growth furnaces",
        "when_mature": "2031",
        "who_owns_it": json.dumps(["comp_superc_aalto", "Rice University"]),
        "opportunity_gap": "Replaces serendipitous trial-and-error with deterministic algorithmic prediction of novel superconducting crystal phases",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_serum_free_growth_media",
        "name": "Serum-Free Thermostable Growth Media Formulations",
        "domain": "Cellular Agriculture & Future of Food",
        "trl": 8,
        "description": "Chemically defined, animal-free cell culture media utilizing recombinant thermostable growth factors (FGF2-G3, TGF-beta) produced via precision fermentation.",
        "physical_bottleneck": "Recombinant growth factor expression yields in microbial hosts and metabolic cellular consumption rates",
        "capital_bottleneck": "High-volume precision fermentation bioreactor infrastructure required to reduce media cost from $5/L to <$0.50/L",
        "when_mature": "2028",
        "who_owns_it": json.dumps(["comp_upside_foods", "comp_mosa_meat", "ProFuse Technology"]),
        "opportunity_gap": "The essential biological cost driver required to achieve retail price parity between cultivated meat and commodity livestock",
        "asi_acceleration": "Medium",
    },
    {
        "id": "tech_whole_muscle_steak_scaffold",
        "name": "Plant-Protein Extracellular Matrices & 3D Tissue Texturization",
        "domain": "Cellular Agriculture & Future of Food",
        "trl": 8,
        "description": "Edible plant-based protein scaffolds (soy, pea, alginate) that guide bovine myoblasts and pre-adipocytes into aligned whole-muscle steak fibers.",
        "physical_bottleneck": "Nutrient and oxygen perfusion diffusion limits in tissue constructs thicker than a few millimeters without vascularization",
        "capital_bottleneck": "3D food-grade texturization tooling and industrial scale cell seeding automation",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["comp_aleph_farms"]),
        "opportunity_gap": "Produces thick, structured whole-muscle beef cuts commanding premium prices, avoiding low-margin ground meat slurry economics",
        "asi_acceleration": "Medium",
    },
    {
        "id": "tech_loihi2_spiking_silicon",
        "name": "Loihi 2 Asynchronous Spiking Neuromorphic Architecture",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "trl": 6,
        "description": "Event-driven asynchronous spiking neural silicon (Intel 4 process) operating with zero static clock power and 100x efficiency on edge sensor tasks.",
        "physical_bottleneck": "Non-von Neumann programming paradigms and specialized algorithm compilation for spiking dynamics",
        "capital_bottleneck": "Ecosystem toolchain development and commercial customer hardware qualification",
        "when_mature": "2028",
        "who_owns_it": json.dumps(["comp_intel_loihi"]),
        "opportunity_gap": "Provides real-time tactile skin and sensor processing for humanoid robots consuming milliwatts instead of hundreds of watts",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_northpole_in_memory",
        "name": "NorthPole Monolithic In-Memory Neural Computing",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "trl": 7,
        "description": "Monolithic 12nm silicon intertwining 256 neural compute cores with 224 MB on-chip SRAM, eliminating external DRAM communication bottlenecks.",
        "physical_bottleneck": "On-chip SRAM density limits restricting maximum model parameter weights to small inference models without partitioning",
        "capital_bottleneck": "Specialized silicon mask tape-out costs and custom software compilers",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["comp_ibm_northpole"]),
        "opportunity_gap": "Delivers 25x higher energy efficiency than comparable GPUs for autonomous vision and sensor telemetry",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_iron_air_multiday_storage",
        "name": "Reversible Rusting Iron-Air 100-Hour Multi-Day Battery",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "trl": 8,
        "description": "Low-cost utility grid battery storage using reversible iron rusting electrochemistry to deliver 100 hours of continuous discharge at $20/kWh.",
        "physical_bottleneck": "Slow electrochemical reaction kinetics and low round-trip energy efficiency (approx 50%)",
        "capital_bottleneck": "Gigawatt-scale factory tooling and utility interconnection commissioning",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["comp_form_energy"]),
        "opportunity_gap": "Solves multi-day renewable intermittency, allowing hyperscalers to run green datacenters through multi-day weather stalls",
        "asi_acceleration": "Critical",
    },
    {
        "id": "tech_abyssal_nodule_harvesting",
        "name": "Seafloor Polymetallic Nodule Acoustic Robotic Harvesting",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "trl": 7,
        "description": "Deep-sea hydraulic and acoustic crawler vehicles harvesting unattached high-grade polymetallic nodules (Ni, Co, Cu, Mn) at 4,000m depths.",
        "physical_bottleneck": "Hydrostatic pressure (400 atm) equipment wear and benthic sediment plume dispersion",
        "capital_bottleneck": "Ultra-heavy offshore production vessel day rates ($100k+/day) and International Seabed Authority exploitation code negotiations",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["comp_the_metals_company", "Allseas"]),
        "opportunity_gap": "Supplies clean battery metals with 70% lower lifecycle greenhouse gas emissions than terrestrial sulfide and laterite mining",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_eu_article50_pipeline",
        "name": "EU Article 50 Three-Layer Verification Pipeline",
        "domain": "The Global AI Regulation Patchwork",
        "trl": 9,
        "description": "Statutory compliance architecture combining C2PA metadata, imperceptible latent watermarking, and centralized perceptual hash verification.",
        "physical_bottleneck": "Real-time automated media screening latency across multi-gigabit content distribution pipelines",
        "capital_bottleneck": "Enterprise regulatory compliance overhead and certified auditor fees under the Digital Omnibus",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_eu_ai_office", "comp_c2pa_coalition"]),
        "opportunity_gap": "Standardizes global content authenticity verification across all commercial foundation model deployments",
        "asi_acceleration": "Medium",
    },
    {
        "id": "tech_cac_companion_guardrails",
        "name": "CAC Anthropomorphic Intimacy & Parasocial Guardrails",
        "domain": "The Global AI Regulation Patchwork",
        "trl": 9,
        "description": "Real-time algorithmic detection of user emotional overdependence, parasocial delusions, and minors' virtual intimacy, triggering automated service cutoffs.",
        "physical_bottleneck": "High-throughput semantic NLP classification of emotional intimacy cues in conversational context windows",
        "capital_bottleneck": "Mandatory state-inspected algorithmic registry filings and on-premise compliance logging",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_cac_china"]),
        "opportunity_gap": "Protects human psychological autonomy and domestic demographic fertility from algorithmic synthetic intimacy traps",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_korea_ai_watermark_mesh",
        "name": "Extraterritorial AI Transparency & Domestic Representative Mesh",
        "domain": "The Global AI Regulation Patchwork",
        "trl": 8,
        "description": "Statutory legal-technical framework enforcing mandatory domestic legal agents and watermarking disclosures for foreign AI services.",
        "physical_bottleneck": "Cross-border legal service of process and jurisdictional enforcement over decentralized model weights",
        "capital_bottleneck": "Establishing local corporate subsidiaries and legal representation in Seoul",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_msit_korea"]),
        "opportunity_gap": "Serves as the regulatory model for middle-power nations seeking to govern foreign foundation models without domestic compute embargoes",
        "asi_acceleration": "Medium",
    },
    {
        "id": "tech_oauth_rar_machine_identity",
        "name": "OAuth 2.0 Rich Authorization Requests (RAR) Machine Credentialing",
        "domain": "Agentic Commerce & AI Financial Rails",
        "trl": 9,
        "description": "RFC 9396 protocol standard issuing scoped, fine-grained, ephemeral authorization objects bounding autonomous agent purchasing parameters.",
        "physical_bottleneck": "Token parsing and context window memory overhead in resource-constrained subagents",
        "capital_bottleneck": "Enterprise identity provider (IdP) integration across Okta, Microsoft Entra, and Ping Identity",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_stripe_acp", "comp_mastercard_agentpay", "comp_visa_tap"]),
        "opportunity_gap": "Eliminates persistent root payment credentials, replacing them with mathematically bounded session keys",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_erc4337_agent_vault",
        "name": "ERC-4337 Smart Account Programmable Agent Vaults",
        "domain": "Agentic Commerce & AI Financial Rails",
        "trl": 8,
        "description": "Account abstraction smart contracts enforcing autonomous spending constraints, daily velocity ceilings, and merchant whitelists in bytecode.",
        "physical_bottleneck": "On-chain gas costs during high-frequency micro-transaction batching",
        "capital_bottleneck": "Smart contract security audits and multi-signature recovery architecture",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["Base", "Polygon", "Solana Foundation"]),
        "opportunity_gap": "Ensures that even if an AI agent is completely compromised via prompt injection, funds cannot be drained beyond hard-coded bytecode limits",
        "asi_acceleration": "Extreme",
    },
]

# =============================================================================
# 3. PREDICTIONS (16 ENTITIES)
# =============================================================================

PREDICTIONS: List[Dict[str, Any]] = [
    {
        "id": "pred_agentic_gmv_2030",
        "claim": "Autonomous agentic commerce GMV will reach $180B to $250B by 2030, with B2B procurement capturing over 70% of total volume.",
        "domain": "Agentic Commerce & AI Financial Rails",
        "confidence": 0.88,
        "timeframe": "2026-2030",
        "evidence_for": json.dumps(["Stripe ACS live with Tapestry, URBN, Etsy, Revolve", "Mastercard AP4M sub-cent settlement launched June 2026", "B2B algorithmic cloud spot procurement and inventory re-ordering adoption"]),
        "evidence_against": json.dumps(["Consumer psychological hesitation to delegate purchases >$50", "Cardholder chargeback liability disputes for hallucinated orders"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Tracking toward $200B baseline",
    },
    {
        "id": "pred_m2m_interchange_bypass",
        "claim": "Over 60% of sub-dollar machine-to-machine transactions will bypass traditional credit card rails entirely, settling via stablecoins or A2A networks by 2028.",
        "domain": "Agentic Commerce & AI Financial Rails",
        "confidence": 0.92,
        "timeframe": "2026-2028",
        "evidence_for": json.dumps(["Traditional $0.10-$0.30 fixed fee creates 10,000% fee overhead on $0.001 transactions", "Mastercard AP4M settling on Base/Solana/Polygon", "Coinbase/Google a2a-x402 protocol adoption"]),
        "evidence_against": json.dumps(["Credit card networks aggressively discounting fixed fees for certified machine micro-merchants", "Commercial bank regulatory resistance"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Microtransaction volume migrating to L2/stablecoins",
    },
    {
        "id": "pred_eu_ai_act_first_fine",
        "claim": "The European AI Office will issue its first major turnover penalty exceeding €15 million under Article 50 transparency mandates by early 2027.",
        "domain": "The Global AI Regulation Patchwork",
        "confidence": 0.85,
        "timeframe": "2026-2027",
        "evidence_for": json.dumps(["Article 50 enforced August 2, 2026 with transition ending Dec 2, 2026", "Widespread failure of open-weight fine-tunes to embed machine-readable watermarks", "Aggressive European AI Office investigation powers"]),
        "evidence_against": json.dumps(["Regulatory forbearance during initial implementation phase", "Digital Omnibus political pressure to avoid driving tech investment out of Europe"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Article 50 grace period active until Dec 2026",
    },
    {
        "id": "pred_us_federal_preemption_scotus",
        "claim": "The US Supreme Court will strike down core provisions of the California and Colorado AI Acts under the Interstate Commerce and Supremacy Clauses by 2028.",
        "domain": "The Global AI Regulation Patchwork",
        "confidence": 0.78,
        "timeframe": "2027-2028",
        "evidence_for": json.dumps(["Executive Order 14365 National Policy Framework mandate", "DOJ AI Litigation Task Force constitutional challenges", "xAI v. Bonta litigation challenging California AB 2013 on First Amendment and trade secret grounds"]),
        "evidence_against": json.dumps(["Traditional federalist deference to state consumer protection statutes", "Lack of explicit federal statutory preemption language from Congress"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "xAI v. Bonta moving through federal dockets",
    },
    {
        "id": "pred_china_companion_purge",
        "claim": "China's CAC will enforce a permanent ban on commercial anthropomorphic romantic personas, diverting >80% of domestic compute into industrial and robotic AI.",
        "domain": "The Global AI Regulation Patchwork",
        "confidence": 0.90,
        "timeframe": "2026-2028",
        "evidence_for": json.dumps(["July 15, 2026 Anthropomorphic Interaction measures enacted", "Immediate suspension of persona customization on Doubao, Qwen, and Yuanbao", "State demographic policy prioritizing real-world marriage and family formation"]),
        "evidence_against": json.dumps(["Black-market open-weight companion models running locally on domestic smartphones", "Lobbying by consumer gaming and entertainment conglomerates"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Enforcement active since July 15, 2026",
    },
    {
        "id": "pred_ambient_superconductor_2030",
        "claim": "A verified ambient-pressure room-temperature superconductor satisfying all 5 consensus criteria will NOT be commercially synthesized before 2030.",
        "domain": "Materials Science: Room-Temperature Superconductors",
        "confidence": 0.85,
        "timeframe": "2026-2030",
        "evidence_for": json.dumps(["UH 151 K record is still 140 K away from room temperature (293 K)", "Hydrides remain trapped behind megabar diamond anvil pressures (150+ GPa)", "5-criteria post-LK-99 standard eliminates false positive artifacts"]),
        "evidence_against": json.dumps(["Aalto SuperC AI geometric screening discovering novel flat-band compounds", "High-pressure metastable quenching breakthroughs"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Current verified record stands at 151 K",
    },
    {
        "id": "pred_compact_fusion_hts_revolution",
        "claim": "High-temperature superconducting magnets operating at >20 Tesla will shrink commercial fusion tokamak volumes by >30x compared to ITER by 2029.",
        "domain": "Materials Science: Room-Temperature Superconductors",
        "confidence": 0.90,
        "timeframe": "2026-2029",
        "evidence_for": json.dumps(["Fusion power density scales with B^4", "CFS SPARC magnet validation at 20 Tesla", "Elimination of low-temperature Nb3Sn cryogenic infrastructure"]),
        "evidence_against": json.dumps(["REBCO tape mechanical delamination under extreme Lorentz forces", "Quench protection failure modes destroying magnet coils"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "SPARC tokamak under active assembly",
    },
    {
        "id": "pred_cultivated_meat_parity_failure",
        "claim": "Cultivated commodity animal meat (chicken/beef) will fail to achieve retail price parity with conventional livestock in the United States before 2032.",
        "domain": "Cellular Agriculture & Future of Food",
        "confidence": 0.95,
        "timeframe": "2026-2032",
        "evidence_for": json.dumps(["Believer Meats 12,000 MT Wilson NC facility collapsed into receivership Dec 2025", "Serum-free media cost floor ($5-$10/L vs target <$0.50/L)", "Bioreactor shear stress and contamination limits in >20,000L vessels"]),
        "evidence_against": json.dumps(["Breakthroughs in transgenic molecular farming producing growth factors at pennies per gram", "Government carbon taxation penalizing livestock agriculture"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Sector restructuring following bankruptcy wave",
    },
    {
        "id": "pred_glp1_food_demand_drop",
        "claim": "GLP-1 receptor agonist adoption will cause a permanent 8% to 12% structural reduction in ultra-processed food and snack calories in Tier-1 economies by 2028.",
        "domain": "Cellular Agriculture & Future of Food",
        "confidence": 0.90,
        "timeframe": "2026-2028",
        "evidence_for": json.dumps(["Clinical data showing 20-30% caloric reduction in active users", "Walmart and Morgan Stanley grocery scanner data showing 5-10% snack volume declines", "High-protein and nutrient-dense product substitution"]),
        "evidence_against": json.dumps(["High patient drop-off rates due to GI side effects or loss of insurance coverage", "Development of hedonic tolerance to GLP-1 medications over multi-year usage"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Scanner trends confirming ongoing category volume drag",
    },
    {
        "id": "pred_c2pa_platform_stripping_persists",
        "claim": "Social media platforms will continue to strip C2PA metadata from over 80% of uploaded consumer images through 2027 due to transcoding and privacy policies.",
        "domain": "Synthetic Media, Deepfakes & Content Provenance",
        "confidence": 0.92,
        "timeframe": "2026-2027",
        "evidence_for": json.dumps(["Microsoft Media Integrity Report Feb 2026 admission", "Lossy transcoding (FFmpeg, WebP) inherently severing JUMBF header hashes", "Screenshot attacks and the analog hole bypassing digital certificates"]),
        "evidence_against": json.dumps(["EU AI Act Article 50 statutory penalties forcing platforms to engineer metadata preservation pipelines", "Adoption of native client-side verification"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Platform stripping actively documented across X, WhatsApp, Instagram",
    },
    {
        "id": "pred_liars_dividend_accountability_collapse",
        "claim": "By 2027, over 50% of public figures caught on authentic compromising recordings will successfully invoke the 'Liar's Dividend', dismissing evidence as AI deepfakes.",
        "domain": "Synthetic Media, Deepfakes & Content Provenance",
        "confidence": 0.88,
        "timeframe": "2026-2027",
        "evidence_for": json.dumps(["Chesney & Citron Liar's Dividend empirical dynamics", "Ubiquitous zero-marginal-cost voice and video cloning", "Epistemic paralysis in public judicial and media systems"]),
        "evidence_against": json.dumps(["Widespread deployment of hardware-signed camera sensors by journalistic institutions", "Multi-layer verification registries establishing undeniable chains of custody"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Political defense strategies increasingly relying on deepfake claims",
    },
    {
        "id": "pred_tri_stack_splinternet_solidification",
        "claim": "Frontier AI labs will permanently maintain three geographically distinct model branches (EU Compliant, US High-Velocity, China CAC Regulated) by 2027.",
        "domain": "The Global AI Regulation Patchwork",
        "confidence": 0.95,
        "timeframe": "2026-2027",
        "evidence_for": json.dumps(["Incompatible statutory regimes (EU precautionary vs US Carolina Principles vs China companion bans)", "Data localization mandates (GDPR/EU Sovereign Cloud, US BIS export controls, China DSL)", "Forked post-training RLHF and system prompt pipelines"]),
        "evidence_against": json.dumps(["International consensus on universal alignment standards", "Cost of maintaining separate foundation model branches"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Frontier labs actively deploying bifurcated geographic weights",
    },
    {
        "id": "pred_iron_air_gigawatt_hour_2028",
        "claim": "Form Energy's iron-air batteries will exceed 10 GWh of contracted utility deployments before 2028, establishing the default standard for multi-day storage.",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "confidence": 0.85,
        "timeframe": "2026-2028",
        "evidence_for": json.dumps(["Weirton WV factory operational", "Utility contracts with Xcel Energy, Southern Company, Great River Energy", "$20/kWh capital cost fundamentally beats lithium-ion for >12-hour duration"]),
        "evidence_against": json.dumps(["Low round-trip efficiency (approx 50%) increasing required renewable generation capacity", "Electrochemical cell corrosion over 10,000+ cycle lifespans"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Factory production ramping in West Virginia",
    },
    {
        "id": "pred_loihi_humanoid_edge_standard",
        "claim": "Neuromorphic asynchronous spiking processors will be deployed as dedicated tactile skin and reflex co-processors in >30% of commercial humanoids by 2029.",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "confidence": 0.80,
        "timeframe": "2027-2029",
        "evidence_for": json.dumps(["Loihi 2 / Hala Point benchmarked at 1.15B neurons at 2.6 kW", "Millisecond tactile latency with zero static clock draw", "Battery endurance bottleneck in commercial humanoids (<4 hours)"]),
        "evidence_against": json.dumps(["High-performance ARM/NVIDIA edge SoCs retaining dominant developer mindshare", "Lack of standardized spiking neural network training frameworks"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Robotics evaluation boards deployed",
    },
    {
        "id": "pred_seafloor_mining_code_2027",
        "claim": "The International Seabed Authority (ISA) will finalize the commercial exploitation code by 2027, permitting the first commercial nodule extraction in the CCZ.",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "confidence": 0.70,
        "timeframe": "2026-2027",
        "evidence_for": json.dumps(["TMC petition under the statutory 'two-year rule'", "Strategic demand for nickel and cobalt to support global battery manufacturing", "Support from developing island nations (Nauru, Tonga)"]),
        "evidence_against": json.dumps(["Moratorium resolutions backed by 25+ nations (France, Germany, UK)", "Environmental litigation over deep-sea benthic ecosystem destruction"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "ISA negotiations actively underway in Kingston, Jamaica",
    },
    {
        "id": "pred_state_ai_bans_food_spread",
        "claim": "At least ten US agricultural states will enact criminal or civil bans on cultivated meat by the end of 2027, following Florida and Alabama.",
        "domain": "Cellular Agriculture & Future of Food",
        "confidence": 0.88,
        "timeframe": "2026-2027",
        "evidence_for": json.dumps(["Florida SB 1084 and Alabama SB 157 enacted in 2024", "Active copycat legislation introduced in Texas, Iowa, Nebraska, Missouri", "Strong lobbying influence of cattlemen and ranching trade associations"]),
        "evidence_against": json.dumps(["Federal court rulings striking down state bans under the Dormant Commerce Clause or FMIA preemption", "Venture capital political action pushback"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Multiple state legislative sessions advancing bills",
    },
]

# =============================================================================
# 4. PHYSICS CONSTRAINTS (8 ENTITIES)
# =============================================================================

PHYSICS_CONSTRAINTS: List[Dict[str, Any]] = [
    {
        "id": "phys_interchange_fixed_floor",
        "constraint_name": "Card Network Fixed Interchange Mathematical Rupture",
        "domain": "Agentic Commerce & AI Financial Rails",
        "law": "Unit Economic Boundary: Fee = (Ad Valorem * Volume) + Fixed Fee ($0.10 - $0.30)",
        "current_limit": "Processing a $0.001 machine microtransaction on legacy card rails incurs a $0.15 fee, yielding an impossible 15,000% transaction fee overhead",
        "theoretical_limit": "Cryptographic state channel verification with marginal transaction settlement costs approaching Landauer computing limits ($0.000001)",
        "gap_opportunity": "Layer-2 stablecoin state channels and HTTP 402 micro-settlement engines completely bypassing card association interchange",
    },
    {
        "id": "phys_analog_hole_metadata_stripping",
        "constraint_name": "The Analog Hole & Lossy Transcoding Hash Severance",
        "domain": "Synthetic Media, Deepfakes & Content Provenance",
        "law": "Lossy Image Transcoding Information Entropy & Optical Re-Sampling",
        "current_limit": "Re-encoding, cropping, or taking an optical photograph/screenshot of a display invalidates digital container cryptographic hashes (C2PA JUMBF manifests)",
        "theoretical_limit": "Robust imperceptible frequency-domain latent watermarking surviving high-entropy compression and optical recapture",
        "gap_opportunity": "Mandating multi-layer defense architectures combining fragile cryptographic headers with resilient latent pixel watermarks and perceptual hash registries",
    },
    {
        "id": "phys_bcs_phonon_coupling_limit",
        "constraint_name": "BCS Electron-Phonon Coupling & McMillan-Allen-Dynes Tc Limit",
        "domain": "Materials Science: Room-Temperature Superconductors",
        "law": "Bardeen-Cooper-Schrieffer (BCS) Superconductivity Equation",
        "current_limit": "Conventional electron-phonon coupling in standard lattices caps Tc near 40 K at ambient pressure unless light elements (hydrogen) are subjected to megabar pressures (>150 GPa)",
        "theoretical_limit": "Unconventional non-phonon pairing mechanisms (spin fluctuations, flat-band Kagome topology, exciton coupling) achieving Tc > 300 K at 1 atm",
        "gap_opportunity": "Engineering Kagome and pyrochlore flat-band lattice topologies where electronic density of states diverges into a Van Hove singularity",
    },
    {
        "id": "phys_bioreactor_shear_oxygen_transfer",
        "constraint_name": "Mammalian Cell Membrane Shear Stress vs Oxygen Transfer Rate (kLa)",
        "domain": "Cellular Agriculture & Future of Food",
        "law": "Fluid Dynamics Kolmogorov Microscale & Navier-Stokes Turbulent Shear Stress",
        "current_limit": "In stirred bioreactors >20,000 liters, increasing impeller speed to maintain dissolved oxygen transfer lyses wall-less mammalian cell membranes",
        "theoretical_limit": "Continuous perfusion hollow-fiber capillary bioreactors mimicking mammalian vascular capillary microcirculation",
        "gap_opportunity": "Developing shear-protective biopolymer surfactants and gas-permeable silicone membrane oxygenators for industrial cell culture",
    },
    {
        "id": "phys_vertical_farming_heat_dissipation",
        "constraint_name": "Controlled Environment Agriculture Photonic Heat Load Wall",
        "domain": "Cellular Agriculture & Future of Food",
        "law": "First and Second Laws of Thermodynamics (100% Absorbed Optical Energy Converts to Sensible/Latent Heat)",
        "current_limit": "Producing 1 kg of fresh produce burns 10 to 18 kWh of electricity, with 100% of injected photon energy requiring active industrial HVAC refrigeration to prevent plant necrosis",
        "theoretical_limit": "Open-field solar photosynthesis utilizing free natural insolation (approx 1,000 W/m²) at zero marginal capital energy cost",
        "gap_opportunity": "Restricting vertical farming exclusively to high-value perishable pharmaceutical crops and utilizing co-located low-grade industrial waste heat",
    },
    {
        "id": "phys_neuromorphic_spiking_dynamics",
        "constraint_name": "Spike-Timing-Dependent Plasticity & Event-Driven Energy Scaling",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "law": "Dynamic Power Dissipation (P = alpha * C * V^2 * f; at zero activity, alpha = 0, P_dynamic = 0)",
        "current_limit": "Standard GPUs burn hundreds of watts of static clock power regardless of data activity; spiking neuromorphic chips consume energy only when an event spikes",
        "theoretical_limit": "Biological brain thermodynamic efficiency: 20 watts total power for 86 billion neurons and 100 trillion synapses",
        "gap_opportunity": "Fabricating monolithic asynchronous spiking silicon cores for edge robotics, achieving 100x longer battery endurance",
    },
    {
        "id": "phys_iron_air_reaction_kinetics",
        "constraint_name": "Iron-Air Electrochemical Dissolution & Passivation Limits",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "law": "Nernst Equation & Electrochemical Reaction Overpotential Kinetics",
        "current_limit": "Iron electrode oxidation kinetics limit maximum discharge rates, requiring large surface areas and capping round-trip efficiency near 50%",
        "theoretical_limit": "High-surface-area nanostructured sintered iron electrodes with bismuth/sulfide catalysts suppressing hydrogen evolution",
        "gap_opportunity": "Accepting slow 100-hour discharge kinetics to achieve an unprecedented $20/kWh capital storage cost floor for multi-day grid resilience",
    },
    {
        "id": "phys_benthic_sediment_plume_settling",
        "constraint_name": "Abyssal Benthic Sediment Flocculation & Plume Transport",
        "domain": "Adjacent & Under-Discussed Frontiers",
        "law": "Stokes' Law of Gravitational Settling in Dense Deep-Sea Brines",
        "current_limit": "Discharging separator tailings into deep ocean water columns creates suspended particulate plumes that travel hundreds of kilometers in abyssal currents",
        "theoretical_limit": "Direct closed-loop seabed discharge returning sediment slurry to within meters of the benthic boundary layer without water column dispersion",
        "gap_opportunity": "Engineering low-turbidity seafloor acoustic collectors that separate polymetallic nodules from clay without uplifting bottom sediments",
    },
]

# =============================================================================
# 5. RESOURCE NODES (8 ENTITIES)
# =============================================================================

RESOURCE_NODES: List[Dict[str, Any]] = [
    {
        "id": "res_c2pa_root_pki_certs",
        "name": "C2PA Root Public Key Infrastructure & CA Trust Anchors",
        "type": "Cryptographic Provenance Trust Anchor",
        "why_scarce": "Hardware-level private keys embedded into camera image signal processors (Sony, Leica, Nikon) and signed by certified cryptographic authorities.",
        "current_controller": "C2PA Standards Steering Committee / Adobe / Microsoft / Apple / Hardware OEMs",
        "access_path": "Enterprise certificate authority licensing and secure enclave hardware cryptographic attestation",
        "value_2040": "$100 Billion+ (The essential trust foundation verifying human physical capture in an ocean of synthetic generation)",
    },
    {
        "id": "res_tokenized_merchant_clearance_rails",
        "name": "Tokenized Machine-to-Merchant Clearance Networks",
        "type": "Financial Plumbing & Settlement Infrastructure",
        "why_scarce": "Established bilateral clearing networks with millions of integrated merchant acquiring banks, PCI-DSS compliance vaults, and fraud ledgers.",
        "current_controller": "Visa (TAP) / Mastercard (MDES / AP4M) / Stripe (ACS)",
        "access_path": "Direct network tokenization API partnerships and certified agent delegation protocol integration",
        "value_2040": "$250 Billion+ (The tollway capturing basis points on hundreds of billions of dollars of autonomous agent transactions)",
    },
    {
        "id": "res_mercury_cuprate_pqp_crystals",
        "name": "Pressure-Quenched Metastable Cuprate Formations (Hg-1223)",
        "type": "Advanced Quantum Superconducting Material",
        "why_scarce": "Synthesized under extreme 20-30 GPa pressures in diamond anvils, requiring toxic mercury chemistry and cryogenic kinetic quenching.",
        "current_controller": "Texas Center for Superconductivity at UH (TcSUH) / Specialized Solid-State Physics Laboratories",
        "access_path": "Academic synthesis licensing and advanced materials consortium collaborative agreements",
        "value_2040": "$50 Billion+ (The template for room-temperature quantum computing interconnects and lossless magnetics)",
    },
    {
        "id": "res_primary_bovine_myoblast_banks",
        "name": "Certified Non-Genetically Modified Bovine Stem Cell Lines",
        "type": "Cellular Agriculture Biological Seedstock",
        "why_scarce": "Stable, highly proliferative non-immortalized muscle stem cells cleared by food safety regulators (FDA, USDA, SFA, Israeli MoH).",
        "current_controller": "Aleph Farms / UPSIDE Foods / Mosa Meat / Specialized Biobanks",
        "access_path": "Proprietary biobank licensing and animal tissue biopsy isolation protocols",
        "value_2040": "$10 Billion+ (The biological starting material for cultivated beef and seafood production)",
    },
    {
        "id": "res_clarion_clipperton_nodule_deposits",
        "name": "Clarion-Clipperton Zone Abyssal Polymetallic Nodules",
        "type": "Critical Clean Energy Mineral Orebody",
        "why_scarce": "Vast deposits of potato-sized nodules lying unattached on the abyssal plain at 4,000m depths containing more nickel and cobalt than all known terrestrial reserves.",
        "current_controller": "International Seabed Authority (ISA) / The Metals Company / Developing Island Sponsoring States",
        "access_path": "ISA commercial exploitation licenses and specialized deep-sea mining vessels (Allseas Hidden Gem)",
        "value_2040": "$1 Trillion+ (The primary reserve of strategic battery metals enabling the complete electrification of civilization)",
    },
    {
        "id": "res_recombinant_thermostable_growth_factors",
        "name": "Thermostable Recombinant Growth Factors (FGF2-G3 / TGF-beta)",
        "type": "Bioprocess Chemical Media Catalyst",
        "why_scarce": "Requires precision recombinant microbial fermentation and computational protein engineering to resist thermal degradation at 37°C.",
        "current_controller": "Specialized Biotech Media Manufacturers / ProFuse Technology / ORF Genetics",
        "access_path": "Commercial industrial fermentation supply contracts and precision bioreactor media formulation licenses",
        "value_2040": "$25 Billion+ (The cost-limiting consumable gating the viability of cultivated food biomanufacturing)",
    },
    {
        "id": "res_on_chip_sram_in_memory_silicon",
        "name": "Monolithic High-Density On-Chip SRAM Compute Cores",
        "type": "Neuromorphic & In-Memory AI Silicon Substrate",
        "why_scarce": "Requires massive die areas dedicated to distributed SRAM rather than traditional logic, requiring ultra-high fab yields at leading-edge nodes.",
        "current_controller": "IBM Research (NorthPole) / Intel Neuromorphic Lab (Loihi 2) / TSMC",
        "access_path": "Custom semiconductor ASIC tape-outs and specialized asynchronous chip architectures",
        "value_2040": "$75 Billion+ (Enables ultra-dense local AI inference without memory bus power bottlenecks)",
    },
    {
        "id": "res_g20_carolina_principles_treaty",
        "name": "G20 Carolina Principles Multilateral AI Accord",
        "type": "Geopolitical Regulatory Framework",
        "why_scarce": "Rare international consensus signed by both the United States and China prioritizing light-touch sector regulation and commercial deployment speed.",
        "current_controller": "G20 Member States / US Department of State / China Cyberspace Administration",
        "access_path": "Multilateral diplomatic treaties and bilateral cross-border foundation model trade agreements",
        "value_2040": "$100 Billion+ (The geopolitical treaty framework preventing fragmented national software embargos)",
    },
]

# =============================================================================
# 6. ASI SCENARIOS (4 ENTITIES)
# =============================================================================

ASI_SCENARIOS: List[Dict[str, Any]] = [
    {
        "id": "asi_agentic_liquidity_flight",
        "world": "hard_asi",
        "trigger": "Autonomous agent-to-agent trading and procurement achieve hyper-velocity settlement, abandoning traditional banking rails in favor of continuous L2 stablecoin state channels and causing a liquidity flight from regional commercial banks.",
        "probability": 0.70,
        "timeline": "2027-2033",
        "impact_on_labor": "Eliminates back-office trade settlement, procurement negotiating teams, and corporate accounting departments; rise of algorithmic protocol designers and smart contract auditors.",
        "impact_on_capital": "Trillions of dollars in transaction float migrate from commercial banks into programmatic stablecoin collateral pools and automated liquidity vaults.",
        "impact_on_humanity": "Frictionless global machine economy drives goods and compute deflation, but strips sovereign nation-states of traditional monetary policy levers and transaction taxes.",
        "winners": json.dumps(["Stripe", "Coinbase", "Base / Solana Foundations", "Mastercard AP4M", "Enterprise AI Agent Swarms"]),
        "losers": json.dumps(["Mid-tier commercial retail banks reliant on payment float", "Legacy payment processors charging high fixed interchange fees", "Traditional corporate procurement brokers"]),
        "recommended_position": "Build and control the programmatic settlement protocols and machine identity credentials (TAP / AP4M / ACP) that gate agentic execution.",
    },
    {
        "id": "asi_epistemic_collapse_splinternet",
        "world": "hard_asi",
        "trigger": "Zero-marginal-cost synthetic media generation obliterates public faith in digital evidence, while the Liar's Dividend paralyzes judicial accountability and forces human society into air-gapped cryptographic trust enclaves.",
        "probability": 0.85,
        "timeline": "2026-2030",
        "impact_on_labor": "Collapse of traditional investigative digital journalism; massive surge in demand for in-person notarization, hardware key security consultants, and cryptographic forensics.",
        "impact_on_capital": "Capital abandons open-web ad-supported media platforms, consolidating into gated, hardware-verified identity networks (Worldcoin, Apple Secure Enclave, private Signal enclaves).",
        "impact_on_humanity": "The shared empirical public square dissolves into tribalized reality bubbles; high-stakes corporate and political diplomacy reverts entirely to air-gapped physical SCIFs.",
        "winners": json.dumps(["Hardware Security Module vendors (YubiKey, Apple)", "C2PA Coalition founders (Adobe, Microsoft)", "Closed cryptographic networks"]),
        "losers": json.dumps(["Open ad-supported social media feeds (X, TikTok, Reddit)", "Traditional judicial discovery reliant on unauthenticated digital video/audio", "Public institutional trust"]),
        "recommended_position": "Invest in hardware-anchored identity attestation and multi-layer cryptographic verification infrastructure that authenticates physical capture.",
    },
    {
        "id": "asi_tri_stack_sovereign_fracture",
        "world": "soft_asi",
        "trigger": "The EU AI Act Digital Omnibus, US Executive Order 14365, and China's CAC Companion Rules permanently fracture global AI into three mutually incompatible sovereign tech stacks.",
        "probability": 0.90,
        "timeline": "2026-2032",
        "impact_on_labor": "Bifurcation of AI engineering into regional compliance engineering, ideological alignment filtering, and sovereign cloud DevOps.",
        "impact_on_capital": "Multinational frontier AI labs are forced to spend billions triplicating model checkpoints, fine-tuning pipelines, and data hosting infrastructure.",
        "impact_on_humanity": "Prevents global AI monoculture, but creates deeply divergent regional cognitive realities: European precautionary rights, American commercial speed, and Chinese state ideological harmony.",
        "winners": json.dumps(["Sovereign cloud providers (Azure EU Sovereign Cloud, AWS European Sovereign)", "Regional domestic AI champions", "Regulatory compliance automation platforms"]),
        "losers": json.dumps(["Monolithic global foundation model deployments", "Un-partitioned multinational AI consumer services"]),
        "recommended_position": "Architect modular, geographically partitioned post-training pipelines that dynamically swap alignment and compliance heads based on jurisdictional IP headers.",
    },
    {
        "id": "asi_thermodynamic_food_decoupling",
        "world": "slowdown",
        "trigger": "Cultivated meat and vertical farming collapse under physical energy limits, while pharmaceutical appetite suppression (GLP-1s) permanently reduces global food demand and precision fermentation dominates high-value protein supply.",
        "probability": 0.75,
        "timeline": "2026-2035",
        "impact_on_labor": "Decline in traditional commodity cattle ranching; consolidation of food science into industrial precision fermentation and metabolic pharmacology.",
        "impact_on_capital": "Venture capital writes off billions in vertical indoor farming and mammalian tissue bioreactors, pivoting capital toward GLP-1 supply chains and microbial protein synthesis.",
        "impact_on_humanity": "Achieves agricultural land-use reduction and methane mitigation through biological demand-side suppression rather than expensive high-energy indoor food factories.",
        "winners": json.dumps(["Eli Lilly", "Novo Nordisk", "Precision fermentation protein developers", "Regenerative open-field agriculture"]),
        "losers": json.dumps(["Mega-scale vertical farming operators (Bowery Farming, AppHarvest)", "Commodity cultured meat bioreactor startups", "Ultra-processed snack food conglomerates"]),
        "recommended_position": "Short high-energy indoor vertical farming; invest in precision microbial fermentation and metabolic incretin pharmaceutical supply chains.",
    },
]

# =============================================================================
# SEED FUNCTION
# =============================================================================

async def seed_wave6(engine=None) -> Dict[str, int]:
    """Inserts all Wave 6 entities into KùzuDB."""
    if engine is None:
        from future.graph.engine import GraphEngine
        engine = GraphEngine()

    results = {
        "Company": 0,
        "Technology": 0,
        "Prediction": 0,
        "PhysicsConstraint": 0,
        "ResourceNode": 0,
        "ASIScenario": 0,
    }

    # 1. Seed Companies
    for comp in COMPANIES:
        try:
            await engine.add_node("Company", comp)
            results["Company"] += 1
        except Exception as e:
            logger.debug(f"Company insertion note ({comp['id']}): {e}")

    # 2. Seed Technologies
    for tech in TECHNOLOGIES:
        try:
            await engine.add_node("Technology", tech)
            results["Technology"] += 1
        except Exception as e:
            logger.debug(f"Technology insertion note ({tech['id']}): {e}")

    # 3. Seed Predictions
    for pred in PREDICTIONS:
        try:
            await engine.add_node("Prediction", pred)
            results["Prediction"] += 1
        except Exception as e:
            if "asi_world" in str(e).lower() and "asi_world" in pred:
                try:
                    filtered = {k: v for k, v in pred.items() if k != "asi_world"}
                    await engine.add_node("Prediction", filtered)
                    results["Prediction"] += 1
                except Exception as inner_e:
                    logger.debug(f"Prediction retry note ({pred['id']}): {inner_e}")
            else:
                logger.debug(f"Prediction insertion note ({pred['id']}): {e}")

    # 4. Seed Physics Constraints
    for phys in PHYSICS_CONSTRAINTS:
        try:
            await engine.add_node("PhysicsConstraint", phys)
            results["PhysicsConstraint"] += 1
        except Exception as e:
            logger.debug(f"PhysicsConstraint insertion note ({phys['id']}): {e}")

    # 5. Seed Resource Nodes
    for res in RESOURCE_NODES:
        try:
            await engine.add_node("ResourceNode", res)
            results["ResourceNode"] += 1
        except Exception as e:
            logger.debug(f"ResourceNode insertion note ({res['id']}): {e}")

    # 6. Seed ASI Scenarios
    for asi in ASI_SCENARIOS:
        try:
            await engine.add_node("ASIScenario", asi)
            results["ASIScenario"] += 1
        except Exception as e:
            logger.debug(f"ASIScenario insertion note ({asi['id']}): {e}")

    return results

if __name__ == "__main__":
    import asyncio
    logging.basicConfig(level=logging.INFO)
    print("Seeding Wave 6 entities...")
    res = asyncio.run(seed_wave6())
    print("Wave 6 Seeding Complete:", res)
'''

target_path = Path("future/graph/seed_wave6.py")
target_path.write_text(content, encoding="utf-8")
print(f"Successfully generated {target_path} ({len(content)} bytes)")
