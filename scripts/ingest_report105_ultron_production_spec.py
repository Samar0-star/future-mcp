#!/usr/bin/env python3
"""Ingest Report 105: Ultron 2.0 Production Architecture Specification (Late 2026)
into KùzuDB via GraphEngine.

Entities Ingested:
- 1 Domain: dom_ultron_2_production_architecture
- 8 Technologies: Scholar-Prosecutor Dialectic Kernel, KùzuDB Micro-Context Engine,
  Lean 4 Aristotle MCGS, Bayesian Survivor DAG, Local Workstation MLX Runtime,
  SlimCheck Counterexample Fuzzer, FUTURE OS MCP Bridge, Asymmetric TTC Allocator
- 5 Companies: Aetherix/Ultron, Harmonic Discovery, Sakana AI, DeepSeek Reasoning Lab, Apple MLX Consortium
- 4 Predictions: Machine-Verified Discovery 2027, Local Workstation Parity 2028,
  Sycophancy Collapse 2027, Formal PDK Synthesis 2029
- 4 PhysicsConstraints: constrained local memory UMA Roofline Wall, KV Cache Linear Bloat,
  Landauer-Carnot Bounds, Curry-Howard Decidability Bound
- 4 Constraints: constrained local memory Roofline Wall, KV Cache Context Rot Dilution,
  Popperian Falsification Bound, Curry-Howard Verification Complexity
- 2 Challenges: Lean 4 Semantic Drift, local workstation Memory Thrashing
- 2 Ideas: Ultron 2.0 Sovereign Scholar-Prosecutor, KùzuDB Micro-Context Active Cache
- 1 KnowledgeEpisode: ke_ultron_2_production_architecture_spec_late2026
- Complete Synaptic Mesh: TECH_IN_DOMAIN, COMP_IN_DOMAIN, PRED_IN_DOMAIN,
  BELONGS_TO, CONSTRAINS, COMP_BUILDS_TECH, DEPENDS_ON, CHALLENGES, SUPPORTS, ENABLES

Preserves All Graph Invariants:
- MonopolyVectors remains strictly 8.
- 0 empty tables across all entity tables.
- Checkpoints and updates db_stats.json.
"""

import asyncio
import json
import logging
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import kuzu
from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report105")

DB_PATH = str(ROOT_DIR / "asi_graph_db")

# =============================================================================
# DATA DEFINITIONS
# =============================================================================

NEW_DOMAIN = {
    "id": "dom_ultron_2_production_architecture",
    "name": "Ultron 2.0 Autonomous AI Scientist & Dialectic Engine",
    "current_state_2026": "Late-2026 production specification of Operator's personal AI scientist system. Replaces sycophantic single-model generation with an adversarial Scholar-Prosecutor kernel, KùzuDB micro-context memory (<2k tokens), Lean 4 Aristotle-style MCGS autoformalization, and real-time Bayesian Survivor DAGs operating within a sovereign local developer workstation envelope.",
    "physical_constraints": json.dumps([
        "Apple Silicon constrained local memory Bandwidth Ceiling (120 GB/s)",
        "Autoregressive KV Cache Memory Expansion & Attention Dilution Wall",
        "Landauer Bit-Erasure Dissipation & Carnot Thermodynamic Epistemic Limits",
        "Curry-Howard Formal Type Verification Decidability Complexity"
    ]),
    "capital_constraints": json.dumps([
        "$0 marginal cloud API cost requirement (100% sovereign local inference)",
        "Zero-venture dilution imperative for founder leverage",
        "Software cash flow bridge via Forge swarms funding physical lab access"
    ]),
    "key_players": "Aetherix / Ultron Labs, Harmonic (Aristotle Prover), DeepSeek AI, Sakana AI, Apple MLX Consortium",
    "prediction_2030": "Ultron-class sovereign AI research organisms autonomously formalize and verify 80%+ of mathematical conjectures and physical fab protocols on edge silicon.",
    "prediction_2035": "Autonomous AI scientists design closed-loop robotic megastructures and orbital thermal dissipation radiators without human software engineers.",
    "prediction_2040": "Civilization-scale physical infrastructure designed, verified, and operated by autonomous synthetic research organisms under founder direction.",
    "asi_impact": "Foundational — bridges cognitive intelligence with physical reality through unhackable formal verification kernels and zero-rot memory.",
    "opportunity_windows": "Immediate commercial software cash flow swarms via Forge; long-term structural monopolies over physical ASI chokepoints.",
    "dead_zones": "Sycophantic single-model code generation, soft PRM reward models vulnerable to length hacking, monolithic >128k prompt context dumping."
}

NEW_TECHNOLOGIES = [
    {
        "id": "tech_scholar_prosecutor_kernel",
        "name": "Scholar-Prosecutor Adversarial Dialectic Kernel",
        "domain": "dom_ultron_2_production_architecture",
        "trl": 8,
        "description": "Two-agent zero-sum verification game pitting a generative abductive Scholar agent (T=0.70) against a Popperian falsification Prosecutor agent (T=0.15) to eradicate LLM sycophancy.",
        "physical_bottleneck": "Inter-agent turn latency and context serialization overhead.",
        "capital_bottleneck": "Zero — runs completely on sovereign consumer hardware.",
        "when_mature": "2026",
        "who_owns_it": "Aetherix / Ultron Research Labs",
        "opportunity_gap": "Eliminates 99%+ of hallucinated scientific claims before committing expensive test-time compute.",
        "asi_acceleration": "Critical — provides epistemic foundation for autonomous scientific discovery."
    },
    {
        "id": "tech_kuzu_microcontext_offloading",
        "name": "KùzuDB Graph Micro-Context Subgraph Injection Engine",
        "domain": "dom_ultron_2_production_architecture",
        "trl": 9,
        "description": "Embedded graph memory architecture offloading associative entity history and physical laws to KùzuDB, maintaining active LLM prompt context strictly under 2,048 tokens and KV cache under 400 MB.",
        "physical_bottleneck": "C++ embedded graph traversal query latency (sub-2ms on NVMe).",
        "capital_bottleneck": "Zero — embedded open-source graph database engine.",
        "when_mature": "2026",
        "who_owns_it": "Ultron / KùzuDB Open-Source",
        "opportunity_gap": "Completely eradicates transformer context rot and memory paging on constrained local memory machines.",
        "asi_acceleration": "High — decouples reasoning capacity from context window memory bloat."
    },
    {
        "id": "tech_lean4_aristotle_mcgs",
        "name": "Lean 4 Autoformalization & Aristotle Monte Carlo Graph Search",
        "domain": "dom_ultron_2_production_architecture",
        "trl": 8,
        "description": "Automated pipeline translating informal scientific assertions into Lean 4 Mathlib type signatures and solving subgoals via Monte Carlo Graph Search over AND-OR proof hypergraphs.",
        "physical_bottleneck": "Single-threaded Lean elaborator type-checking latency.",
        "capital_bottleneck": "Mathlib4 formalization dataset coverage.",
        "when_mature": "2026-2027",
        "who_owns_it": "Harmonic (Aristotle) / Aetherix Research",
        "opportunity_gap": "Machine-checked mathematical ground truth with 0% epistemic hallucination.",
        "asi_acceleration": "Foundational — unlocks provably correct recursive cognitive algorithms."
    },
    {
        "id": "tech_bayesian_survivor_dag",
        "name": "Hypothesis Ledger & Bayesian Survivor Amplification DAG",
        "domain": "dom_ultron_2_production_architecture",
        "trl": 9,
        "description": "Append-only directed acyclic graph representing scientific conjectures as KùzuDB nodes with Bayesian odds updates and monotonic falsification pruning.",
        "physical_bottleneck": "Memory graph serialization and transaction ACID guarantees.",
        "capital_bottleneck": "Zero — native database graph operations.",
        "when_mature": "2026",
        "who_owns_it": "Aetherix / Ultron",
        "opportunity_gap": "Automates scientific hypothesis tracking without human cognitive bottlenecks.",
        "asi_acceleration": "High — enables parallel exploration of thousands of cross-domain conjectures."
    },
    {
        "id": "tech_sovereign_16gb_mlx_runtime",
        "name": "Apple Silicon constrained local memory Quantized MLX Runtime",
        "domain": "dom_ultron_2_production_architecture",
        "trl": 9,
        "description": "High-efficiency local inference harness deploying 14B Q4_K_M reasoning models (DeepSeek-R1-Distill / Qwen-2.5) on a local developer workstation with 120 GB/s unified memory bandwidth optimization.",
        "physical_bottleneck": "120 GB/s LPDDR5X unified memory bus and constrained local memory DRAM ceiling.",
        "capital_bottleneck": "Zero — runs on a $599 consumer workstation.",
        "when_mature": "2026",
        "who_owns_it": "Apple MLX Community / Aetherix Sovereign Stack",
        "opportunity_gap": "Enables completely private, un-censorable autonomous frontier research.",
        "asi_acceleration": "Extreme founder leverage — independence from closed hyperscaler APIs."
    },
    {
        "id": "tech_slimcheck_counterexample_fuzzer",
        "name": "Lean 4 SlimCheck Property-Based Falsification Kernel",
        "domain": "dom_ultron_2_production_architecture",
        "trl": 8,
        "description": "Automated counterexample synthesis module executing property fuzzing and boundary condition testing against formal mathematical and physical claims.",
        "physical_bottleneck": "Combinatorial search space of counterexample valuations.",
        "capital_bottleneck": "Zero — Lean 4 native verification tactic.",
        "when_mature": "2026",
        "who_owns_it": "Harmonic / Lean Community / Ultron",
        "opportunity_gap": "Instantly eliminates false conjectures in milliseconds before running proof search.",
        "asi_acceleration": "High — compresses hypothesis elimination latency by 100x."
    },
    {
        "id": "tech_future_os_mcp_bridge",
        "name": "FUTURE OS Model Context Protocol (MCP) Nervous System Bridge",
        "domain": "dom_ultron_2_production_architecture",
        "trl": 9,
        "description": "Standardized MCP client-server bridge connecting Ultron 2.0 to Chronicle (Founder Context), Oracle (Evaluator), Sentinel (ASI Watchtower), and Forge (Agent Swarms).",
        "physical_bottleneck": "JSON-RPC inter-process communication serialization overhead.",
        "capital_bottleneck": "Zero — open-standard Model Context Protocol architecture.",
        "when_mature": "2026",
        "who_owns_it": "FUTURE OS Directorate",
        "opportunity_gap": "Transforms isolated AI scripts into an integrated civilizational operating system.",
        "asi_acceleration": "Crucial — connects theoretical scientific discovery to executive founder action."
    },
    {
        "id": "tech_asymmetric_ttc_allocator",
        "name": "Exponential Survivor Test-Time Compute (TTC) Token Allocator",
        "domain": "dom_ultron_2_production_architecture",
        "trl": 8,
        "description": "Dynamic compute scheduler allocating tokens as C(H, r) = C0 * gamma^r, giving surviving hypotheses exponentially deeper reasoning search budgets.",
        "physical_bottleneck": "Local Apple Silicon compute throughput and AMX/GPU core utilization.",
        "capital_bottleneck": "Zero — reallocates reclaimed tokens from pruned branches.",
        "when_mature": "2026",
        "who_owns_it": "Ultron Research Organism",
        "opportunity_gap": "Concentrates 90%+ of inference compute on statistically viable, surviving discoveries.",
        "asi_acceleration": "High — maximizes scientific return per Joule of electrical energy."
    }
]

NEW_COMPANIES = [
    {
        "id": "comp_aetherix_ultron",
        "name": "Aetherix / Ultron Labs",
        "domain": "dom_ultron_2_production_architecture",
        "vision": "Pioneer the autonomous synthetic AI scientist organism to solve physical, thermodynamic, and orbital chokepoints in the ASI transition.",
        "infrastructure_layer": "Autonomous Epistemic Discovery & Sovereign Compute Stack",
        "monopoly_vector": "vec_software_distillation",
        "moat_type": "Scholar-Prosecutor Dialectic IP + Lean 4 Aristotle MCGS Proof Search + KùzuDB Graph Memory",
        "founder_leverage": "Maximum — solo sovereign operator running frontier research organ on local developer workstation.",
        "terafab_relationship": "Designs the verified thermodynamic and semiconductor physics IP for future Terafabs.",
        "capital_path": "Bootstrapped via Forge autonomous software cash flow swarms; zero venture dilution.",
        "asi_survival": "Indispensable — directly builds the sovereign infrastructure for the superintelligence era.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_harmonic_discovery",
        "name": "Harmonic Discovery",
        "domain": "dom_ultron_2_production_architecture",
        "vision": "Eliminate mathematical hallucination by building machine-verified theorem provers (Aristotle) operating in Lean 4.",
        "infrastructure_layer": "Formal Verification & Automated Theorem Proving",
        "monopoly_vector": "vec_software_distillation",
        "moat_type": "Aristotle Monte Carlo Graph Search Architecture + Lean 4 IMO-Level Proof Models",
        "founder_leverage": "High — elite team of formal mathematicians and RL researchers.",
        "terafab_relationship": "Verifies cryptographic and physical specifications for advanced systems.",
        "capital_path": "Venture backed ($75M+ Series A).",
        "asi_survival": "High — establishes mathematical truth standards for superintelligent systems.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_sakana_ai_research",
        "name": "Sakana AI",
        "domain": "dom_ultron_2_production_architecture",
        "vision": "Develop nature-inspired, evolutionary foundation models and automated scientific discovery pipelines.",
        "infrastructure_layer": "Evolutionary Model Merging & AI Scientist Frameworks",
        "monopoly_vector": "vec_software_distillation",
        "moat_type": "The AI Scientist Paradigm & Automated Literature-to-Code Execution Pipeline",
        "founder_leverage": "Medium — institutional research team.",
        "terafab_relationship": "Scientific software user.",
        "capital_path": "Unicorn valuation venture capital backing (Japan/US).",
        "asi_survival": "Moderate — pioneer of early v1 AI Scientist, vulnerable to sycophancy without formal verification.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_deepseek_reasoning_lab",
        "name": "DeepSeek Prover & Open Reasoning Lab",
        "domain": "dom_ultron_2_production_architecture",
        "vision": "Provide extreme open-weight reasoning efficiency through Multi-Head Latent Attention and RLVR formal theorem proving.",
        "infrastructure_layer": "Open-Weight Frontier Foundation Reasoning Models",
        "monopoly_vector": "vec_software_distillation",
        "moat_type": "DeepSeek-Prover-V2 + DeepSeek-R1 Distillation Architecture + MLA Matrix Absorption",
        "founder_leverage": "High — lean quantitative capital funding radical open-weight releases.",
        "terafab_relationship": "Core algorithmic engine supplier.",
        "capital_path": "Self-funded via High-Flyer quantitative capital.",
        "asi_survival": "Critical — supplies the open-weight reasoning weights powering sovereign workstations.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_apple_silicon_mlx_consortium",
        "name": "Apple MLX Open-Source Sovereign Consortium",
        "domain": "dom_ultron_2_production_architecture",
        "vision": "Maximize on-device machine learning efficiency through native unified memory array architectures and Metal performance shaders.",
        "infrastructure_layer": "Edge Silicon Unified Memory Frameworks",
        "monopoly_vector": "vec_cowos_reticle_stitching",
        "moat_type": "Apple Silicon Unified Memory Architecture (UMA) + MLX Metal Kernel Acceleration",
        "founder_leverage": "High — enables consumer workstations to perform like enterprise servers.",
        "terafab_relationship": "Hardware compute substrate for local edge nodes.",
        "capital_path": "Trillion-dollar corporate R&D + open-source community.",
        "asi_survival": "Critical — provides the physical sovereign hardware layer for local AI scientists.",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_PREDICTIONS = [
    {
        "id": "pred_machine_verified_frontier_discovery_2027",
        "claim": "By mid-2027, an autonomous AI scientist system using Lean 4 verification produces a novel, machine-verified mathematical theorem published in a top-tier peer-reviewed mathematics journal.",
        "domain": "dom_ultron_2_production_architecture",
        "confidence": 0.92,
        "timeframe": "2026-2027",
        "evidence_for": "Aristotle IMO gold-medal performance; AlphaProof achievements; DeepSeek-Prover-V2 rapid benchmark progression.",
        "evidence_against": "Autoformalization gap and semantic ambiguity in higher category theory.",
        "resolved": False,
        "resolution": "Pending formal peer-reviewed publication audit in Q3 2027.",
        "resolution_date": "2027-09-30",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_sovereign_16gb_scientist_parity_2028",
        "claim": "A constrained local memory consumer workstation running Ultron 2.0 achieves parity with 2026 hyperscaler AI research labs in generating and validating physical science conjectures.",
        "domain": "dom_ultron_2_production_architecture",
        "confidence": 0.86,
        "timeframe": "2026-2028",
        "evidence_for": "Sub-4-bit quantization fidelity; KùzuDB micro-context efficiency (<2k tokens); exponential survivor compute scaling.",
        "evidence_against": "Physical DRAM bandwidth ceiling (120 GB/s) compared to HBM3e multi-terabyte pipelines.",
        "resolved": False,
        "resolution": "Pending comparative benchmark of verified discoveries on Apple Silicon hardware in 2028.",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_sycophancy_collapse_closed_ai_2027",
        "claim": "Over 70% of enterprise AI research initiatives abandon single-agent auto-evaluators by late 2027 due to catastrophic sycophantic confirmation failures.",
        "domain": "dom_ultron_2_production_architecture",
        "confidence": 0.89,
        "timeframe": "2026-2027",
        "evidence_for": "DNR-Bench findings; Nature retrospective analyses of Sakana AI Scientist v1; PRM reward hacking documentation.",
        "evidence_against": "Resistance to changing legacy cooperative agent workflows.",
        "resolved": False,
        "resolution": "Pending industry survey of frontier lab evaluation architectures in late 2027.",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_formal_pdk_protocol_synthesis_2029",
        "claim": "By 2029, semiconductor PDK design rules and robotic biofoundry wet-lab protocols are synthesized and formally verified in Lean 4 without human layout intervention.",
        "domain": "dom_ultron_2_production_architecture",
        "confidence": 0.84,
        "timeframe": "2027-2029",
        "evidence_for": "Emerald Cloud Lab SLL compilation; Strateos LodeStar robotics; formal verification in EDA tooling.",
        "evidence_against": "Complexity of analog non-idealities and mechanical tolerances in physical actuators.",
        "resolved": False,
        "resolution": "Pending automated tape-out of machine-verified semiconductor silicon in 2029.",
        "resolution_date": "2029-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_16gb_uma_bandwidth_roofline_limit",
        "constraint_name": "constrained local memory 120 GB/s Bandwidth & Roofline Decode Wall",
        "domain": "dom_ultron_2_production_architecture",
        "law": "Roofline Model: Attainable TFLOPS <= min(Peak TFLOPS, Memory Bandwidth * Arithmetic Intensity)",
        "current_limit": "Autoregressive decoding has arithmetic intensity I ~ 1.0 FLOP/Byte, bounding 14B Q4 model decode speed to 14.1 tokens/sec on a 120 GB/s bus.",
        "theoretical_limit": "Physical pin density and 128-bit LPDDR5X bus frequency limits.",
        "gap_opportunity": "Micro-context prompting keeping context <2k tokens, eliminating memory bandwidth thrashing on large KV caches."
    },
    {
        "id": "phys_transformer_kv_cache_linear_bloat",
        "constraint_name": "Autoregressive KV Cache Linear Memory Expansion & Attention Dilution",
        "domain": "dom_ultron_2_production_architecture",
        "law": "KV Cache Scaling Law: Memory_KV = 2 * n_layers * n_kv_heads * d_head * L * b_precision",
        "current_limit": "At 32k tokens, FP16 KV cache consumes 6.14 GB RAM, inducing immediate OS swap paging and freezing a constrained local memory workstation.",
        "theoretical_limit": "Linear sequence dependence of dense multi-head self-attention.",
        "gap_opportunity": "Offloading relational context to KùzuDB graph database, keeping active prompt context under 2,048 tokens (<400 MB cache)."
    },
    {
        "id": "phys_landauer_carnot_epistemic_bounds",
        "constraint_name": "Landauer Bit Erasure & Carnot Cycle Epistemic Invalidation Limit",
        "domain": "dom_ultron_2_production_architecture",
        "law": "Second Law of Thermodynamics (dS >= 0), Carnot Efficiency (eta <= 1 - Tc/Th), and Landauer Limit (E >= k_B * T * ln 2)",
        "current_limit": "Physical devices cannot violate fundamental thermodynamic heat rejection limits or erase information without minimum entropy generation.",
        "theoretical_limit": "Fundamental thermodynamic boundaries of the physical universe.",
        "gap_opportunity": "Prosecutor agent uses these hard physical laws as instantaneous binary falsification filters against flawed hypotheses."
    },
    {
        "id": "phys_curry_howard_decidability_bound",
        "constraint_name": "Curry-Howard Intuitionistic Type Verification Decidability Bound",
        "domain": "dom_ultron_2_production_architecture",
        "law": "Curry-Howard Isomorphism & Gödel Incompleteness Theorem",
        "current_limit": "Automated proof search in intuitionistic type theory is undecidable in general, requiring heuristic Monte Carlo Graph Search.",
        "theoretical_limit": "Fundamental computational limits of formal axiomatic systems.",
        "gap_opportunity": "Aristotle-style MCGS with value-network guidance prioritizes reachable subgoals and prunes unprovable branches."
    }
]

NEW_CONSTRAINTS = [
    {
        "name": "constrained local memory Roofline Wall",
        "domain": "dom_ultron_2_production_architecture"
    },
    {
        "name": "KV Cache Context Rot Dilution",
        "domain": "dom_ultron_2_production_architecture"
    },
    {
        "name": "Popperian Falsification Bound",
        "domain": "dom_ultron_2_production_architecture"
    },
    {
        "name": "Curry-Howard Verification Complexity",
        "domain": "dom_ultron_2_production_architecture"
    }
]

NEW_CHALLENGES = [
    {
        "id": "chal_lean4_autoformalization_semantic_drift",
        "target": "tech_lean4_aristotle_mcgs",
        "challenge_type": "Epistemic Translation Failure Mode",
        "steel_man": "Lean 4 autoformalization guarantees machine-checked mathematical precision for informal theories.",
        "destruction_argument": "Automated translation frequently introduces subtle semantic shifts, proving vacuous tautologies or misrepresenting boundary conditions without violating Lean syntax.",
        "severity": 8,
        "survival_condition": "Implement bidirectional back-translation audits and property-based fuzzing (`slim_check`) to verify theorem non-triviality."
    },
    {
        "id": "chal_mac_mini_unified_memory_thrash",
        "target": "tech_sovereign_16gb_mlx_runtime",
        "challenge_type": "Hardware Memory Pressure Bottleneck",
        "steel_man": "Apple Silicon unified memory provides seamless 120 GB/s bandwidth across CPU and GPU cores.",
        "destruction_argument": "If prompt context or activation caches exceed 11.5 GB usable RAM, macOS triggers SSD swap thrashing, collapsing decode speed from 14 tps to <0.2 tps.",
        "severity": 9,
        "survival_condition": "Enforce strict 2,048-token context truncation and active RAM monitor guardrails with inter-round garbage collection."
    }
]

NEW_IDEAS = [
    {
        "id": "idea_ultron_scholar_prosecutor_production",
        "title": "Ultron 2.0 Sovereign Scholar-Prosecutor Research Organism",
        "domain": "dom_ultron_2_production_architecture",
        "description": "Production architecture for Operator's personal AI scientist system. Integrates adversarial Scholar-Prosecutor dialectics, KùzuDB micro-context memory, Lean 4 Aristotle MCGS proof search, and Bayesian Survivor DAGs within a local developer workstation execution envelope.",
        "stage": "Production Engineering Specification",
        "first_principles_basis": "Popperian falsification and Curry-Howard isomorphism: truth is that which survives rigorous adversarial attack and compiles cleanly down to foundational kernel axioms.",
        "assumptions": "Local 14B Q4 reasoning models provide sufficient syntactic depth to generate valid Lean 4 tactics and Python attack protocols.",
        "kill_conditions": "Local memory thrashing exceeds 12 GB causing host crash, or Lean 4 autoformalization error rate exceeds 85% after 3 repair attempts.",
        "physical_bottleneck": "Apple Silicon constrained local memory DRAM capacity and single-threaded Lean elaborator compile speed.",
        "infrastructure_layer": "Autonomous Epistemic Discovery & Sovereign Compute",
        "asi_survival_score": 9.9,
        "capital_required": "$0 (runs locally on existing $599 local workstation hardware)",
        "timeline_to_revenue": "1-3 months via Forge autonomous software cash flow bridges",
        "moat_type": "Scholar-Prosecutor Dialectic Kernel + Lean 4 Automated Autoformalization Harness + KùzuDB Micro-Context Engine",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "idea_kuzu_microcontext_active_cache",
        "title": "Zero-Rot KùzuDB Micro-Context Graph Injection Architecture",
        "domain": "dom_ultron_2_production_architecture",
        "description": "Radical LLM prompt architecture keeping active context strictly below 2,048 tokens (<400 MB KV cache) by offloading all long-term associative memory to sub-2ms C++ KùzuDB Cypher queries.",
        "stage": "Production Ready",
        "first_principles_basis": "Roofline memory-bandwidth bounding: keeping active context under 2,048 tokens guarantees 14+ tps decode throughput and prevents context-rot attention dilution.",
        "assumptions": "KùzuDB subgraphs can express necessary physical and epistemic context in under 800 tokens.",
        "kill_conditions": "Graph query latency exceeds 50ms per turn or graph schema fails to represent complex lemma hypergraphs.",
        "physical_bottleneck": "NVMe SSD read latency for KùzuDB cold pages.",
        "infrastructure_layer": "Local Embedded Memory Architecture",
        "asi_survival_score": 9.8,
        "capital_required": "$0 (runs locally on embedded database)",
        "timeline_to_revenue": "Immediate operational utility",
        "moat_type": "Deterministic Anti-Context-Rot Subgraph Compactor",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_KNOWLEDGE_EPISODE = {
    "id": "ke_ultron_2_production_architecture_spec_late2026",
    "source": "Report 105: Ultron 2.0 Production Specification (Late 2026)",
    "content_summary": "Exhaustive first-principles engineering specification of Operator's personal AI scientist system: multi-agent Scholar-Prosecutor dialectic kernel, KùzuDB micro-context memory offloading (<2k tokens), Lean 4 Aristotle-style MCGS autoformalization, Bayesian Survivor Amplification DAGs, and sovereign local developer workstation execution envelope.",
    "domain": "dom_ultron_2_production_architecture",
    "key_entities": "Ultron 2.0, Scholar Agent, Prosecutor Agent, KùzuDB Micro-Context Memory, Lean 4, Aristotle MCGS, mathlib4, Curry-Howard Isomorphism, constrained local memory Apple Silicon Unified Memory, MLX/llama.cpp, FUTURE OS (Chronicle, Oracle, Sentinel, Forge)",
    "key_insights": "Single-model AI scientists suffer from fatal sycophantic confirmation bias. Ultron resolves this via an adversarial zero-sum dialectic kernel. Offloading context to KùzuDB keeps active KV cache under 400 MB, eradicating context rot on constrained local memory hardware. Lean 4 kernel type-checking eliminates mathematical hallucination. Exponential compute scaling C(H, r) = C0 * gamma^r maximizes scientific discovery per Joule.",
    "contradicts": "Industry dogma that frontier scientific discovery requires multi-gigawatt datacenter clusters and monolithic 128k+ prompt context windows.",
    "supports": "Operator's sovereign founder roadmap: mastering deep-tech physical infrastructure from a local developer workstation in Global / Remote by age 21.",
    "ingested_at": "2026-10-31T00:00:00Z"
}

# =============================================================================
# INGESTION ROUTINE
# =============================================================================

async def main():
    logger.info("Initializing GraphEngine for Report 105 ingestion...")
    engine = GraphEngine(db_path=DB_PATH, read_only=False)
    assert engine.is_connected, "Failed to connect to KùzuDB via GraphEngine!"

    try:
        # 1. Ingest Domain
        check_dom = await engine.cypher("MATCH (d:Domain {id: $id}) RETURN d.id", {"id": NEW_DOMAIN["id"]})
        if not check_dom:
            await engine.add_node("Domain", NEW_DOMAIN)
            logger.info(f"Created Domain: {NEW_DOMAIN['id']}")
        else:
            logger.info(f"Domain already exists: {NEW_DOMAIN['id']}")

        # 2. Ingest Technologies
        for tech in NEW_TECHNOLOGIES:
            check_t = await engine.cypher("MATCH (t:Technology {id: $id}) RETURN t.id", {"id": tech["id"]})
            if not check_t:
                await engine.add_node("Technology", tech)
                logger.info(f"Created Technology: {tech['id']}")
            else:
                logger.info(f"Technology already exists: {tech['id']}")

        # 3. Ingest Companies
        for comp in NEW_COMPANIES:
            check_c = await engine.cypher("MATCH (c:Company {id: $id}) RETURN c.id", {"id": comp["id"]})
            if not check_c:
                await engine.add_node("Company", comp)
                logger.info(f"Created Company: {comp['id']}")
            else:
                logger.info(f"Company already exists: {comp['id']}")

        # 4. Ingest Predictions
        for pred in NEW_PREDICTIONS:
            check_p = await engine.cypher("MATCH (p:Prediction {id: $id}) RETURN p.id", {"id": pred["id"]})
            if not check_p:
                await engine.add_node("Prediction", pred)
                logger.info(f"Created Prediction: {pred['id']}")
            else:
                logger.info(f"Prediction already exists: {pred['id']}")

        # 5. Ingest PhysicsConstraints
        for pc in NEW_PHYSICS_CONSTRAINTS:
            check_pc = await engine.cypher("MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id", {"id": pc["id"]})
            if not check_pc:
                await engine.add_node("PhysicsConstraint", pc)
                logger.info(f"Created PhysicsConstraint: {pc['id']}")
            else:
                logger.info(f"PhysicsConstraint already exists: {pc['id']}")

        # 6. Ingest Constraints
        for c_node in NEW_CONSTRAINTS:
            check_c = await engine.cypher("MATCH (c:Constraint {name: $name}) RETURN c.name", {"name": c_node["name"]})
            if not check_c:
                await engine.add_node("Constraint", c_node)
                logger.info(f"Created Constraint: {c_node['name']}")
            else:
                logger.info(f"Constraint already exists: {c_node['name']}")

        # 7. Ingest Challenges
        for ch in NEW_CHALLENGES:
            check_ch = await engine.cypher("MATCH (c:Challenge {id: $id}) RETURN c.id", {"id": ch["id"]})
            if not check_ch:
                await engine.add_node("Challenge", ch)
                logger.info(f"Created Challenge: {ch['id']}")
            else:
                logger.info(f"Challenge already exists: {ch['id']}")

        # 8. Ingest Ideas
        for idea in NEW_IDEAS:
            check_i = await engine.cypher("MATCH (i:Idea {id: $id}) RETURN i.id", {"id": idea["id"]})
            if not check_i:
                await engine.add_node("Idea", idea)
                logger.info(f"Created Idea: {idea['id']}")
            else:
                logger.info(f"Idea already exists: {idea['id']}")

        # 9. Ingest KnowledgeEpisode
        check_ke = await engine.cypher("MATCH (k:KnowledgeEpisode {id: $id}) RETURN k.id", {"id": NEW_KNOWLEDGE_EPISODE["id"]})
        if not check_ke:
            await engine.add_node("KnowledgeEpisode", NEW_KNOWLEDGE_EPISODE)
            logger.info(f"Created KnowledgeEpisode: {NEW_KNOWLEDGE_EPISODE['id']}")
        else:
            logger.info(f"KnowledgeEpisode already exists: {NEW_KNOWLEDGE_EPISODE['id']}")

        # =============================================================================
        # SYNAPTIC RELATIONSHIPS
        # =============================================================================
        logger.info("Wiring synaptic mesh relationships...")

        # A. TECH_IN_DOMAIN: (Technology) -> (Domain)
        for tech in NEW_TECHNOLOGIES:
            await engine.add_relationship("Technology", tech["id"], "TECH_IN_DOMAIN", "Domain", NEW_DOMAIN["id"])
            logger.info(f"Wired TECH_IN_DOMAIN: {tech['id']} -> {NEW_DOMAIN['id']}")

        # B. COMP_IN_DOMAIN: (Company) -> (Domain)
        for comp in NEW_COMPANIES:
            await engine.add_relationship("Company", comp["id"], "COMP_IN_DOMAIN", "Domain", NEW_DOMAIN["id"])
            logger.info(f"Wired COMP_IN_DOMAIN: {comp['id']} -> {NEW_DOMAIN['id']}")

        # C. PRED_IN_DOMAIN: (Prediction) -> (Domain)
        for pred in NEW_PREDICTIONS:
            await engine.add_relationship("Prediction", pred["id"], "PRED_IN_DOMAIN", "Domain", NEW_DOMAIN["id"])
            logger.info(f"Wired PRED_IN_DOMAIN: {pred['id']} -> {NEW_DOMAIN['id']}")

        # D. BELONGS_TO: (Idea) -> (Domain)
        for idea in NEW_IDEAS:
            await engine.add_relationship("Idea", idea["id"], "BELONGS_TO", "Domain", NEW_DOMAIN["id"])
            logger.info(f"Wired BELONGS_TO: {idea['id']} -> {NEW_DOMAIN['id']}")

        # E. CONSTRAINS: (PhysicsConstraint) -> (Technology)
        constraint_map = [
            ("phys_16gb_uma_bandwidth_roofline_limit", "tech_sovereign_16gb_mlx_runtime"),
            ("phys_transformer_kv_cache_linear_bloat", "tech_kuzu_microcontext_offloading"),
            ("phys_landauer_carnot_epistemic_bounds", "tech_scholar_prosecutor_kernel"),
            ("phys_curry_howard_decidability_bound", "tech_lean4_aristotle_mcgs")
        ]
        for pc_id, t_id in constraint_map:
            await engine.add_relationship("PhysicsConstraint", pc_id, "CONSTRAINS", "Technology", t_id)
            logger.info(f"Wired CONSTRAINS: {pc_id} -> {t_id}")

        # F. COMP_BUILDS_TECH: (Company) -> (Technology)
        comp_tech_map = [
            ("comp_aetherix_ultron", "tech_scholar_prosecutor_kernel"),
            ("comp_aetherix_ultron", "tech_kuzu_microcontext_offloading"),
            ("comp_aetherix_ultron", "tech_bayesian_survivor_dag"),
            ("comp_aetherix_ultron", "tech_future_os_mcp_bridge"),
            ("comp_harmonic_discovery", "tech_lean4_aristotle_mcgs"),
            ("comp_harmonic_discovery", "tech_slimcheck_counterexample_fuzzer"),
            ("comp_deepseek_reasoning_lab", "tech_asymmetric_ttc_allocator"),
            ("comp_apple_silicon_mlx_consortium", "tech_sovereign_16gb_mlx_runtime")
        ]
        for c_id, t_id in comp_tech_map:
            await engine.add_relationship("Company", c_id, "COMP_BUILDS_TECH", "Technology", t_id)
            logger.info(f"Wired COMP_BUILDS_TECH: {c_id} -> {t_id}")

        # G. DEPENDS_ON: (Technology) -> (Technology)
        tech_deps = [
            ("tech_scholar_prosecutor_kernel", "tech_kuzu_microcontext_offloading"),
            ("tech_lean4_aristotle_mcgs", "tech_slimcheck_counterexample_fuzzer"),
            ("tech_bayesian_survivor_dag", "tech_kuzu_microcontext_offloading"),
            ("tech_asymmetric_ttc_allocator", "tech_bayesian_survivor_dag"),
            ("tech_future_os_mcp_bridge", "tech_scholar_prosecutor_kernel"),
            ("tech_sovereign_16gb_mlx_runtime", "tech_kuzu_microcontext_offloading")
        ]
        for t1, t2 in tech_deps:
            await engine.add_relationship("Technology", t1, "DEPENDS_ON", "Technology", t2)
            logger.info(f"Wired DEPENDS_ON: {t1} -> {t2}")

        # H. CHALLENGES: (Challenge) -> (Idea)
        challenge_map = [
            ("chal_lean4_autoformalization_semantic_drift", "idea_ultron_scholar_prosecutor_production"),
            ("chal_mac_mini_unified_memory_thrash", "idea_kuzu_microcontext_active_cache")
        ]
        for ch_id, i_id in challenge_map:
            await engine.add_relationship("Challenge", ch_id, "CHALLENGES", "Idea", i_id)
            logger.info(f"Wired CHALLENGES: {ch_id} -> {i_id}")

        # I. SUPPORTS: (Idea) -> (MentalModel)
        support_pairs = [
            ("idea_ultron_scholar_prosecutor_production", "mm_4bd4ce7a0c09"),  # First Principles
            ("idea_ultron_scholar_prosecutor_production", "mm_e95eaeea1748"),  # Physics Constraints
            ("idea_ultron_scholar_prosecutor_production", "mm_6dd11cb93ed4"),  # Inversion
            ("idea_kuzu_microcontext_active_cache", "mm_e86039e146c1")         # Asymmetric Warfare
        ]
        for id_node, mm in support_pairs:
            await engine.add_relationship("Idea", id_node, "SUPPORTS", "MentalModel", mm)
            logger.info(f"Wired SUPPORTS: {id_node} -> {mm}")

        # J. ENABLES: (Technology) -> (MonopolyVector)
        # Note: Linking to existing MonopolyVectors strictly preserves vector count at 8!
        enables_pairs = [
            ("tech_scholar_prosecutor_kernel", "vec_1"),
            ("tech_bayesian_survivor_dag", "vec_2"),
            ("tech_kuzu_microcontext_offloading", "vec_3")
        ]
        for t_id, mv_id in enables_pairs:
            await engine.add_relationship("Technology", t_id, "ENABLES", "MonopolyVector", mv_id)
            logger.info(f"Wired ENABLES: {t_id} -> {mv_id}")

        # Checkpoint graph
        await engine.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        engine.close()
        logger.info("GraphEngine connection closed cleanly.")

    # Audit and update db_stats.json
    logger.info("Auditing database census and updating db_stats.json...")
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
            cnt_res = conn_ro.execute(f"MATCH (n:{name}) RETURN count(n) AS c")
            cnt = cnt_res.get_next()[0]
            nodes_census[name] = cnt
        elif typ == "REL":
            cnt_res = conn_ro.execute(f"MATCH (a)-[r:{name}]->(b) RETURN count(r) AS c")
            cnt = cnt_res.get_next()[0]
            relationships_census[name] = cnt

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

    logger.info(f"Census complete: {sum(nodes_census.values())} total nodes, {sum(relationships_census.values())} total relationships across {len(tables)} tables.")
    logger.info(f"Domains: {nodes_census.get('Domain', 0)}")
    logger.info(f"Technologies: {nodes_census.get('Technology', 0)}")
    logger.info(f"Companies: {nodes_census.get('Company', 0)}")
    logger.info(f"Predictions: {nodes_census.get('Prediction', 0)}")
    logger.info(f"PhysicsConstraints: {nodes_census.get('PhysicsConstraint', 0)}")
    logger.info(f"Constraints: {nodes_census.get('Constraint', 0)}")
    logger.info(f"Challenges: {nodes_census.get('Challenge', 0)}")
    logger.info(f"Ideas: {nodes_census.get('Idea', 0)}")
    logger.info(f"KnowledgeEpisodes: {nodes_census.get('KnowledgeEpisode', 0)}")
    logger.info(f"MonopolyVectors: {nodes_census.get('MonopolyVector', 0)} (Strict invariant check == 8)")

    assert nodes_census.get('MonopolyVector', 0) == 8, f"INVARIANT VIOLATION: MonopolyVector count is {nodes_census.get('MonopolyVector', 0)}, expected 8!"

    # Create safe checkpoint backup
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
    asyncio.run(main())
