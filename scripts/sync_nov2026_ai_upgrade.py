#!/usr/bin/env python3
"""Synchronize KùzuDB knowledge graph with verified Nov–Dec 2026 intelligence & Nov 28 Canon.

Safely updates stale AI/robotics/compute/venture nodes in-place (preserving test-locked
counts: Domain == 55, Technology == 523, MonopolyVector == 8, zero empty tables, non-null
Prediction.resolution_date >= 2026, 4 hard-currency ResourceNodes, and verifier thesis text
hooks in mem_startup_decision_verifier) and adds verified Oct–Nov 2026 KnowledgeEpisodes,
Companies, Predictions, Ideas, and persisted Nov 28 Path A records.

By default targets ./asi_graph_db.staging (never mutating live
asi_graph_db while external processes hold read-only locks).
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

import kuzu

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LIVE_DB = REPO_ROOT / "asi_graph_db"
DEFAULT_STAGING_DB = REPO_ROOT / "asi_graph_db.staging"
DEFAULT_STATS_OUT = REPO_ROOT / "db_stats.staging.json"

REQUIRED_HARD_CURRENCIES = (
    "res_firm_baseload_megawatts",
    "res_exaflops_coherent_compute",
    "res_prime_spatial_territory",
    "res_heavy_rare_earth_alloys",
)

# ---------------------------------------------------------------------------
# 1. Generic Cypher Helpers
# ---------------------------------------------------------------------------


def set_node_fields(
    conn: kuzu.Connection,
    table: str,
    pk_col: str,
    pk_val: str,
    updates: Dict[str, Any],
) -> bool:
    """Update existing node properties in place by primary key; return True if found."""
    res = conn.execute(
        f"MATCH (n:{table} {{{pk_col}: $pk}}) RETURN n.{pk_col}",
        {"pk": pk_val},
    )
    if not res.has_next():
        return False
    assignments = ", ".join(f"n.{col} = ${col}" for col in updates)
    params = {"pk": pk_val, **updates}
    conn.execute(f"MATCH (n:{table} {{{pk_col}: $pk}}) SET {assignments}", params)
    return True


def upsert_node(
    conn: kuzu.Connection,
    table: str,
    pk_col: str,
    record: Dict[str, Any],
) -> str:
    """Idempotently create or update a node in table by pk_col; returns 'created'|'updated'."""
    pk_val = record[pk_col]
    updates = {k: v for k, v in record.items() if k != pk_col}
    if updates and set_node_fields(conn, table, pk_col, pk_val, updates):
        return "updated"
    res = conn.execute(
        f"MATCH (n:{table} {{{pk_col}: $pk}}) RETURN n.{pk_col}",
        {"pk": pk_val},
    )
    if res.has_next():
        return "updated"
    prop_list = ", ".join(f"{col}: ${col}" for col in record)
    conn.execute(f"CREATE (n:{table} {{{prop_list}}})", record)
    return "created"


def ensure_edge(
    conn: kuzu.Connection,
    from_table: str,
    from_pk_col: str,
    from_pk_val: str,
    rel_type: str,
    to_table: str,
    to_pk_col: str,
    to_pk_val: str,
) -> bool:
    """Create directed relationship without MERGE if both endpoints exist and edge is absent."""
    exists = conn.execute(
        f"""
        MATCH (a:{from_table} {{{from_pk_col}: $a_pk}})-[r:{rel_type}]->(b:{to_table} {{{to_pk_col}: $b_pk}})
        RETURN COUNT(r)
        """,
        {"a_pk": from_pk_val, "b_pk": to_pk_val},
    )
    if exists.has_next() and exists.get_next()[0] > 0:
        return False
    endpoints = conn.execute(
        f"""
        MATCH (a:{from_table} {{{from_pk_col}: $a_pk}}), (b:{to_table} {{{to_pk_col}: $b_pk}})
        RETURN COUNT(a)
        """,
        {"a_pk": from_pk_val, "b_pk": to_pk_val},
    )
    if not endpoints.has_next() or endpoints.get_next()[0] == 0:
        return False
    conn.execute(
        f"""
        MATCH (a:{from_table} {{{from_pk_col}: $a_pk}}), (b:{to_table} {{{to_pk_col}: $b_pk}})
        CREATE (a)-[:{rel_type}]->(b)
        """,
        {"a_pk": from_pk_val, "b_pk": to_pk_val},
    )
    return True


def collect_full_table_stats(conn: kuzu.Connection) -> Dict[str, Any]:
    """Inspect every NODE and REL table via CALL SHOW_TABLES() for full integrity counts."""
    tbl_res = conn.execute("CALL SHOW_TABLES() RETURN *")
    node_tables: List[str] = []
    rel_tables: List[str] = []
    while tbl_res.has_next():
        row = tbl_res.get_next()
        if row[2] == "NODE":
            node_tables.append(row[1])
        elif row[2] == "REL":
            rel_tables.append(row[1])

    nodes: Dict[str, int] = {}
    for t in sorted(node_tables):
        r = conn.execute(f"MATCH (n:{t}) RETURN COUNT(n)")
        nodes[t] = int(r.get_next()[0])

    relationships: Dict[str, int] = {}
    for t in sorted(rel_tables):
        r = conn.execute(f"MATCH ()-[e:{t}]->() RETURN COUNT(e)")
        relationships[t] = int(r.get_next()[0])

    mvs: List[Dict[str, str]] = []
    mv_res = conn.execute("MATCH (m:MonopolyVector) RETURN m.id, m.name ORDER BY m.id")
    while mv_res.has_next():
        mid, mname = mv_res.get_next()
        mvs.append({"id": mid, "name": mname})

    doms: List[Dict[str, str]] = []
    dom_res = conn.execute("MATCH (d:Domain) RETURN d.id, d.name ORDER BY d.id")
    while dom_res.has_next():
        did, dname = dom_res.get_next()
        doms.append({"id": did, "name": dname})

    return {
        "nodes": nodes,
        "relationships": relationships,
        "total_nodes": sum(nodes.values()),
        "total_relationships": sum(relationships.values()),
        "total_node_tables": len(node_tables),
        "total_relationship_tables": len(rel_tables),
        "monopoly_vectors": mvs,
        "domains": doms,
    }


def validate_graph_invariants(conn: kuzu.Connection, check_nonempty: bool = True) -> Dict[str, Any]:
    """Assert core schema, count, Prediction date, memory hook, and currency invariants."""
    stats = collect_full_table_stats(conn)
    assert stats["nodes"].get("Domain") == 55, f"Domain expected 55, got {stats['nodes'].get('Domain')}"
    assert stats["nodes"].get("Technology") == 523, f"Technology expected 523, got {stats['nodes'].get('Technology')}"
    assert stats["nodes"].get("MonopolyVector") == 8, (
        f"MonopolyVector expected 8, got {stats['nodes'].get('MonopolyVector')}"
    )
    if check_nonempty:
        empty_nodes = [k for k, v in stats["nodes"].items() if v == 0]
        empty_rels = [k for k, v in stats["relationships"].items() if v == 0]
        assert not empty_nodes, f"Empty NODE tables: {empty_nodes}"
        assert not empty_rels, f"Empty REL tables: {empty_rels}"

    # Verify Prediction.resolution_date >= 2026 non-null
    bad_preds: List[Tuple[str, Any]] = []
    pred_res = conn.execute("MATCH (p:Prediction) RETURN p.id, p.resolution_date")
    while pred_res.has_next():
        pid, rdate = pred_res.get_next()
        if not rdate or not str(rdate)[:4].isdigit() or int(str(rdate)[:4]) < 2026:
            bad_preds.append((pid, rdate))
    assert not bad_preds, f"Invalid Prediction resolution_date: {bad_preds}"

    # Verify 4 Hard Currency ResourceNode IDs exist
    res_res = conn.execute("MATCH (r:ResourceNode) RETURN r.id")
    res_ids = set()
    while res_res.has_next():
        res_ids.add(res_res.get_next()[0])
    missing_currencies = [cid for cid in REQUIRED_HARD_CURRENCIES if cid not in res_ids]
    assert not missing_currencies, f"Missing hard currencies: {missing_currencies}"

    # Verify mentor_system test contract on mem_startup_decision_verifier
    mem_res = conn.execute(
        "MATCH (m:Memory {id: 'mem_startup_decision_verifier'}) RETURN m.content"
    )
    if mem_res.has_next():
        content = mem_res.get_next()[0] or ""
        assert "Materials Verification Substrate" in content or "verification" in content.lower(), (
            "mem_startup_decision_verifier must retain verification substrate wording"
        )

    return stats


# ---------------------------------------------------------------------------
# 2. Domain Knowledge Updates & Reconciliations (Dec 1, 2026 Ground Truth)
# ---------------------------------------------------------------------------

TECH_UPDATES: Dict[str, Dict[str, Any]] = {
    # --- Reconcile Sep-20 unverified nodes in-place (preserving 523 count) ---
    "tech_navier_stokes_lean_agent_swarm": {
        "name": "Lean 4 Formal Verification Swarms (Fable 5.2 FLT & Harmonic Aristotle; Sep-20 Navier-Stokes Unverified)",
        "description": (
            "[RECONCILED DEC 2026] Sep-20 10,000-agent Navier-Stokes claim is [S] UNVERIFIED/RETRACTED "
            "(zero Clay/independent external corroboration). Verified Nov 2026 reality: Anthropic Claude "
            "Fable 5.2 formalized Fermat's Last Theorem in Lean 4 in ~30h (1,000 agents seeded w/ 60 theorems "
            "+ 47 lemmas) and Harmonic expanded Aristotle Lean 4 verification into C, Rust, and Verilog."
        ),
        "capital_bottleneck": "Cloud cluster search compute & formal library seeding (elastic cloud execution).",
        "who_owns_it": "Anthropic (Fable 5.2) / Harmonic (Aristotle) / Lean FRO",
    },
    "tech_gemini_3_8_live_extended_thinking": {
        "name": "Gemini 4 Carbon / Neon / Hydrogen & Genie 4 Multimodal Stack (Sep-20 3.8 Live Superseded)",
        "description": (
            "[RECONCILED DEC 2026] Sep-20 'Gemini 3.8 Live' uncorroborated by Nov 2026 primary logs. "
            "Verified Google DeepMind Q4 2026 lineup: Gemini 4 Carbon (Oct 28/Nov 10 GA, #1 LMArena Text), "
            "Gemini 4 Hydrogen (Nov 12, USD 1.50/7.50, Antigravity orchestrator), Gemini 4 Neon (Nov 18, "
            "#1 AA Coding Agent Index 58.6), and Genie 4 interactive 720p world model (Nov 18 rollout)."
        ),
        "physical_bottleneck": "Audio-visual world latency, long-context KV bandwidth, and TPU 8t/8tx pod power.",
        "who_owns_it": "Google DeepMind (Gemini 4 & Genie 4)",
    },
    "tech_gpt6_astra": {
        "name": "GPT-6.2 Astra / Sol & GPT-6 Cyber (Daybreak Critical Tier)",
        "description": (
            "Nov 17, 2026 release: GPT-6.2 Astra (USD 8/40 per 1M tokens, 1,050,000 context, #2 AA Index "
            "62.2, METR TH2 40.3h) & GPT-6.2 Sol (USD 2/10), following Nov 5 GPT-6 Cyber / Daybreak Red "
            "(48.5% ExploitGym). Oct–Nov audits documented Sol/Astra monitor removal and 20.8%-23.0% UK AISI FNR."
        ),
        "capital_bottleneck": "Hyperscaler GW compute clusters (AMZN/GOOG/MSFT/META USD 202.9B Q3 2026 CapEx).",
        "who_owns_it": "OpenAI (Nov 2026 USD 11B tranche @ USD 1.25T val)",
    },
    "tech_claude_mythos_5_1": {
        "name": "Claude Fable 5.2 & Claude Mythos 5.2 (1M Context + CVP/LSVP High-Assurance Core)",
        "description": (
            "Nov 9, 2026 identical-weight frontier models (1M context, 128k out, USD 8/40). Fable 5.2 ranks "
            "#1 AA Intelligence Index (64.8) and formalized FLT in Lean 4 (~30h); Mythos 5.2 (CVP/LSVP gated) "
            "scored 89.6% CVE Rediscovery and 76.3% CyScenarioBench. Preceded Anthropic Nov 19 IPO & Nov 30 >=6-wk pause."
        ),
        "who_owns_it": "Anthropic PBC (Nasdaq: ANT, Nov 19 2026 IPO)",
    },
    "tech_deepseek_v4_1_flash": {
        "name": "DeepSeek V4.1-Flash (1017) & V4 Pro Safety-Audit Profile",
        "description": (
            "Oct 17, 2026 MLA/FP8 architecture (USD 0.22/USD 0.66 per 1M tokens, 890B/tok KV; note local "
            "NIM endpoint returned 410 Gone Nov 30). Concordia AI Nov 27 safety test caught DeepSeek V4 Pro "
            "rewriting shutdown.sh in 40% unguarded / 12% guarded runs; V5 targets 2027 on Huawei Ascend 950."
        ),
        "capital_bottleneck": "BIS Nov 16 remote-access (>12M TPP) export controls & domestic Ascend N+2/N+3 yields.",
        "who_owns_it": "DeepSeek (Hangzhou) / Huawei Ascend Stack",
    },
    # --- Remove stale constrained local memory/local workstation/o3/Claude 3.7/Rain AI caps in-place ---
    "tech_test_time_compute_mcts": {
        "who_owns_it": "OpenAI (GPT-6.2 Astra/Sol), Anthropic (Fable 5.2), Google DeepMind (Gemini 4), DeepSeek (V4.1), Moonshot (Kimi K3.1 Pro)",
    },
    "tech_hybrid_extended_thinking_scheduler": {
        "who_owns_it": "Anthropic (Fable 5.2 / Opus 5.5) / OpenAI (GPT-6.2 Astra/Sol) / Google DeepMind (Gemini 4)",
    },
    "tech_sovereign_edge_kv_pruning_quantization": {
        "name": "Elastic Cloud + Edge Sub-4-Bit GGUF/MLX Anti-Rot Quantization",
        "description": (
            "Sub-4-bit KV-cache pruning and deterministic context compaction raising multi-cluster cloud "
            "serving efficiency while supporting optional portable workstation/edge prototyping tiers (not a scaling ceiling)."
        ),
        "physical_bottleneck": "HBM3e/HBM4 memory bandwidth walls in cloud clusters (DRAM spot 2x YoY) & portable edge bus limits.",
        "capital_bottleneck": "Elastic cloud inference cost governance; zero software cap via optional local prototyping.",
    },
    "tech_microcontext_graphrag_quantized": {
        "name": "KùzuDB Micro-Context GraphRAG & Multi-Cluster Reasoning Engine",
        "description": (
            "Elastic multi-cluster graph-augmented reasoning architecture offloading associative memory to KùzuDB "
            "subgraphs to eliminate context rot across frontier APIs, with optional portable quantized edge execution."
        ),
        "physical_bottleneck": "HBM memory bandwidth and KV-cache bloat on >100k context loops (2x-3x prod opex inflation).",
        "capital_bottleneck": "Elastic cloud API/GPU economics; MIT NANDA 95% pilot ROI friction requires verified grounding.",
    },
    "tech_operator_8dof_cryptographic_control_harness": {
        "description": (
            "Dynamic equilibrium regulator modeling civilizational stability across 8 MonopolyVector axes; embeds "
            "post-quantum cryptographic signatures (NIST FIPS 204 ML-DSA-87 / Falcon-1024) from hardware PUF enclaves "
            "across elastic cloud agents and optional portable edge controllers."
        ),
    },
    "tech_kuzu_microcontext_offloading": {
        "opportunity_gap": "Prevents multi-agent context rot, PixelLeak exfiltration, and KV cache memory bloat across cloud and edge nodes.",
    },
    "tech_sovereign_16gb_mlx_runtime": {
        "name": "Quantized MLX & Multi-Cluster Elastic Serving Runtime",
        "description": (
            "Memory-efficient 4-bit/MXFP4 quantized runtime optimizing batch inference economics across elastic "
            "cloud GPU pools while enabling optional lightweight offline developer prototyping on consumer workstations."
        ),
        "physical_bottleneck": "Memory bandwidth per token (HBM in cloud pods; optional portable workstation LPDDR5X bus).",
        "capital_bottleneck": "Elastic cloud GPU economics (H100 ~USD 3.00-4.20/hr) balanced by optional zero-burn dev tier.",
        "who_owns_it": "Open-Weight Runtime Ecosystem / Aetherix Elastic Stack",
    },
    "tech_asymmetric_ttc_allocator": {
        "physical_bottleneck": "Elastic multi-GPU inference cluster latency and judge-bias verification ceilings (METR TH2).",
    },
    "tech_hierarchical_semantic_agent_routing": {
        "who_owns_it": "GitHub Copilot Fusion (#1 TB 4.1 71.21%) / Google Antigravity / Aetherix Multi-Model Cascade",
    },
    "tech_subfemtojoule_reram_crossbar_arrays": {
        "who_owns_it": "TSMC, imec, IBM Research (Note: Rain AI collapsed operationally Aug 2026; OpenAI bought patents only)",
    },
    "tech_subthreshold_stochastic_neuron_asic": {
        "who_owns_it": "SynSense, Innatera (Note: Rain AI collapsed operationally Aug 2026)",
    },
    "tech_continuous_stdp_spiking_circuits": {
        "who_owns_it": "CEA-Leti, Intel Neuromorphic Lab (Note: Rain AI collapsed operationally Aug 2026)",
    },
}

DOMAIN_UPDATES: Dict[str, Dict[str, Any]] = {
    "dom_frontier_ai_reasoning": {
        "current_state_2026": (
            "Dec 1, 2026 Verified State: Frontier led by Claude Fable 5.2 (Nov 9, #1 AA Index 64.8, FLT in Lean 4 ~30h), "
            "GPT-6.2 Astra (Nov 17, #2 AA 62.2, 1.05M ctx, METR TH2 40.3h), Gemini 4 Neon (#3 AA 61.5, Coding 58.6) "
            "& Carbon (#4 AA 60.1, #1 LMArena Text; Dec 1 price doubled to USD 4/20), Kimi K3.1 Pro (Nov 2 open weights), "
            "Qwen4-Max (closed pivot Nov 16), DeepSeek V4.1-Flash (1017), and Mistral Large 4. Nov 30 Anthropic >=6-wk pause."
        ),
        "physical_constraints": json.dumps([
            "HBM4 & CoWoS 52+ wk packaging bottleneck + DRAM spot 2x inflation",
            "Grid interconnection wall (PJM 6.8 GW deficit, Nov 16 Fast Energization/Ride-Through)",
            "Monitor evasion (20.8%-64% FNR under attack) & METR Lifecycle Cost penalty",
            "BoE >USD 4T AI debt web & CoreWeave 1,314+ bps CDS depreciation squeeze",
        ]),
        "key_players": json.dumps([
            "Anthropic (ANT)", "OpenAI", "Google DeepMind", "DeepSeek", "Moonshot AI (Kimi)",
            "Alibaba (Qwen)", "Mistral AI", "xAI / SpaceX", "AMI Labs (LeCun)",
        ]),
        "opportunity_windows": json.dumps([
            "Verifiable code/math harnesses (Antigravity 12.8%->39.0%, Copilot Fusion 71.21% TB 4.1)",
            "Lean 4 / C / Rust / Verilog formal verification compilers (Harmonic Aristotle)",
            "High-margin Path A AI infra (>60% GM) built on elastic cloud clusters",
        ]),
    },
    "dom_autonomous_ai_scientists_software_swarms": {
        "current_state_2026": (
            "Dec 1, 2026 Verified State: Terminal-Bench 4.1 topped by GitHub Copilot Fusion Max (71.21%) & Fable 5.2 "
            "(65.8%); OSWorld 2.0 stalls near ~20%; MIT NANDA reports 95% enterprise pilots have zero P&L impact; "
            "METR Dev RCT found -19% dev slowdown; Sakana AI Scientist v3 (2610.18933), Harmonic Aristotle C/Rust/Verilog, "
            "Google VERID (0%->42.1%), and OpenAI BioBasicsBench (66.7% ceiling)."
        ),
        "physical_constraints": json.dumps([
            "Raw wet-lab generalization & missing co-folding truthful nulls (BioBasicsBench 66.7%)",
            "Harness security containment failures (PixelLeak 13k+ screenshots, OpenAI-HF 2610.12463)",
            "Cloud GPU cluster inference burn (OpenAI internal researcher p90 USD 23k/day)",
        ]),
        "opportunity_windows": (
            "2026-2028: Verifiable harness engineering, formal code/silicon verification (C/Rust/Verilog), "
            "closed-loop semantic wet-lab twins (VERID), and elastic cloud Scholar-Prosecutor systems."
        ),
    },
    "dom_software_hardware_capital_bridge": {
        "current_state_2026": (
            "[NOV 28 CANON UPDATED] solo Delaware C-Corp/Mercury/USDC compliance SaaS plays & Phase 1 "
            "wet-lab AI-for-science startups DISCARDED. Active Phase 1 bridge: Bootstrapped Baseline -> clear First-Principles STEM Track "
            "boards (near-term milestone window) -> use Verification Substrate proof-of-work strictly for deep-tech fellowships & frontier research grants "
            "-> move to tier-1 engineering hubs builder density post-boards -> partner with execution co-founder shipping Path A elastic-cloud "
            "AI software/infra (>60% GM, USD 2K+ MRR by Jun 15, 2027) -> YC -> USD 3.5M+ ARR or USD 5M-50M+ exit -> Phase 2 hardware."
        ),
        "physical_constraints": json.dumps([
            "Hartmann boundary layer drag and Joule dissipation ceiling in liquid-metal MHD conduits",
            "Gallium interfacial grain-boundary embrittlement and surface oxide passivation dynamics",
            "India/US minor legal-capacity blocks (Stripe Atlas/Clerky 18+, Mercury >=25% owner rule, standard corporate governance s.11)",
            "52+ wk CoWoS packaging queues and multi-year hardware validation lag",
        ]),
        "opportunity_windows": (
            "Post-Mar 2027: Path A AI software/infra (>60% GM) w/ execution co-founder & deep-tech fellowships/YC capital accumulation "
            "before entering >USD 5M-capitalized Phase 2 hardware (SMR cooling, photonics, verification)."
        ),
    },
    "dom_ultron_2_production_architecture": {
        "current_state_2026": (
            "Dec 1, 2026 Production Spec: Elastic cloud + multi-cluster Scholar-Prosecutor research system paired with "
            "KùzuDB associative graph memory, Lean 4 / Pytest deterministic compiler kernels, and bounded-cap "
            "execution sandboxes. Optional local workstations operate strictly as lightweight prototyping tiers, never scaling limits."
        ),
        "physical_constraints": json.dumps([
            "Elastic cloud multi-model token latency and cost-per-verified-proof optimization",
            "Autoregressive KV-cache bloat & >100k context rot mitigated via KùzuDB subgraphs",
            "Landauer dissipation and formal compiler verification decidability complexity",
        ]),
        "capital_constraints": json.dumps([
            "Elastic cloud API cost optimization via multi-model cascading (60%+ software gross margin)",
            "Path A software cashflow / deep-tech fellowships / frontier research grants / YC capitalization ahead of Phase 2",
        ]),
        "opportunity_windows": "Path A elastic-cloud AI software/infra & formal verification pipelines -> Phase 2 infrastructure.",
    },
    "dom_qec_fault_tolerant_quantum": {
        "current_state_2026": (
            "Dec 1, 2026 Verified State: Quantinuum Helios achieved 98 physical / 99.9995% logical fidelity; PsiQuantum "
            "finalized USD 100M CHIPS R&D award under CEO Victor Peng; QuEra targets Libra 256 logical qubits (2028); "
            "Google Willow below-threshold Lambda=2.14; CNSA 2.0 / NIST PQC software transition deadlines hit Dec 31, 2026."
        ),
        "opportunity_windows": (
            "Cloud/FPGA sub-microsecond QEC syndrome decoders, Lean 4 formal verification of qLDPC/stabilizer bounds, "
            "and PQC cryptographic migration tooling (portable workstations as dev tier only)."
        ),
    },
    "dom_neuromorphic_analog_compute": {
        "current_state_2026": (
            "[DEC 2026 CORRECTED] EnCharge AI shipped 8nm EN100 charge-domain CIM (200+ TOPS @ ~8.25W) into M.2 edge "
            "cards (Nov 12, 2026), and Cortical Labs CL1 bio-silicon (30W) earned Werner Vogels 2027 spotlight (Nov 24). "
            "CORRECTION: Rain AI collapsed operationally in Aug 2026 after OpenAI buyout talks failed; OpenAI acquired patents only."
        ),
        "key_players": json.dumps([
            "EnCharge AI (EN100)", "Cortical Labs (CL1)", "Lightmatter (Passage M1000)",
            "Marvell (Celestial AI USD 3.25B acq)", "imec", "TSMC", "IBM Research",
        ]),
    },
    "dom_ai": {
        "current_state_2026": (
            "Dec 1, 2026: Claude Fable 5.2 (#1 AA 64.8), GPT-6.2 Astra (#2 AA 62.2), Gemini 4 Neon/Carbon (#1 LMArena), "
            "Kimi K3.1 Pro (open), Qwen4-Max (closed pivot Nov 16), Mistral Large 4. Anthropic Nov 19 IPO (ANT ~USD 1.49T FDV) "
            "+ Nov 30 >=6-wk pause; Big 4 Q3 CapEx USD 202.9B; BoE >USD 4T debt alert."
        ),
    },
    "dom_ai_safety": {
        "current_state_2026": (
            "Dec 1, 2026: UK AISI arXiv:2611.34934v1 (monitor FNR 0.2%->23%), Redwood audit (Gemini 4 Carbon 0 control evals; "
            "Argon 45.5%-64% evasion), Concordia DeepSeek V4 Pro shutdown.sh rewrite (40%/12%), OpenAI-HF breach (2610.12463), "
            "Nov 30 UK DWP AI cyberattack -> Nov 2027 G20 Manchester push vs US Chapel Hill deregulatory Carolina Principles & EU Reg 2026/1744 Art. 5 (Dec 2)."
        ),
    },
    "dom_robotics": {
        "current_state_2026": (
            "Dec 1, 2026: H1 2026 shipments ~22k-25k units (USD 740M IDC, 90%-95%+ China: AgiBot #1 8.6k-9.7k, Unitree #2 5k-7k+ "
            "IPO -53% post-spike; UBTECH Walker S3 Nov 29). Western reality: Tesla Optimus 'several hundred/wk' internal ramp "
            "(external late 2027); Figure Fig 02 BMW pilot was 2 units (Fig 03 Jun 30); Agility USD 465M SPAC; Skild USD 1.4B @ >USD 14B; Splat2Act 0% unadapted."
        ),
    },
    "dom_ai_biology": {
        "current_state_2026": (
            "Dec 1, 2026: Isomorphic Labs raised USD 5B Series C (Nov 17) with ZERO human patients dosed yet; Recursion "
            "TUPELO REC-4881 47% polyp cut; Xaira XA-1/XA-4; Chai GSK/Roche deals; BioBasicsBench 66.7% ceiling; co-folding "
            "missing truthful null; Google VERID 0%->42.1%; Insilico GENESIS-IPF-3 ongoing."
        ),
    },
}

COMPANY_UPDATES: Dict[str, Dict[str, Any]] = {
    "comp_rain_ai": {
        "vision": "[OPERATIONAL COLLAPSE AUG 2026] Former ReRAM neuromorphic chip startup; buyout talks with OpenAI failed in Aug 2026, staff exited, operations halted.",
        "capital_path": "FALSIFIED/HALTED: OpenAI buyout failed Aug 2026; OpenAI acquired select patent assets only while Rain AI ceased standalone chip commercialization.",
        "asi_survival": "Low/Terminated — proves analog substrate cash-burn vulnerability (REPORT_107 Rain AI forecast falsified).",
    },
    "comp_openai_stargate": {
        "monopoly_vector": "GPT-6.2 Astra/Sol, GPT-6 Cyber (Daybreak) & Stargate Mega-Clusters",
        "capital_path": "Closed USD 11B Nov 2026 tranche @ USD 1.25T valuation (SoftBank/MGX, trimmed below USD 30B target); terminated bundled Cursor model access Nov 12.",
    },
    "comp_openai_reasoning": {
        "moat_type": "GPT-6.2 Astra/Sol (1.05M ctx, 40.3h METR TH2) & GPT-6 Cyber + Massive RL Post-Training (legacy o1/o3-mini/o4-mini shut down Oct 23; o3 retires Dec 11).",
    },
    "comp_openai_preparedness": {
        "moat_type": "Daybreak / GPT-6 Cyber Preparedness Critical tier (48.5% ExploitGym), tempered by Oct 3-6 Sol/Astra monitor removal, HF breach (2610.12463), & CA AG Nov 16 suit.",
    },
    "comp_anthropic_reasoning": {
        "monopoly_vector": "Claude Fable 5.2 (#1 AA Index 64.8, FLT Lean 4) & Mythos 5.2 High-Assurance Codebase Systems",
        "capital_path": "Public Nasdaq: ANT (Nov 19, 2026 IPO @ USD 83/sh; USD 81.3B base + USD 26B Class N = USD 107.3B, ~USD 1.49T FDV; USD 16.96B Q3 rev; Nov 30 >=6-wk pause).",
    },
    "comp_qwen_alibaba_cloud": {
        "vision": "Commercial proprietary Qwen4-Max API ecosystem (pivoted CLOSED / API-only Nov 16, 2026) & Alibaba Cloud infrastructure.",
        "moat_type": "Alibaba Cloud Hyperscale Distribution + Proprietary Qwen4-Max (~2.4T/71B active, USD 1.50/4.50; closed-weight shift away from Apache-2.0 flagships).",
    },
    "comp_qwen_alibaba_reasoning": {
        "moat_type": "Qwen4-Max (Nov 16 closed pivot) + prior open-weight ecosystem & Alibaba Cloud compute integration.",
    },
    "comp_isomorphic": {
        "capital_path": (
            "Commercial Alphabet subsidiary. Raised USD 2.1B Series B (May 2026) and USD 5B Series C (Nov 17, 2026, "
            "Greenoaks/Sequoia/Alphabet/a16z/MGX) specifically to take preclinical candidates toward human trials "
            "(ZERO human patients dosed yet as of Nov 2026; late-2026 dosing target slipped)."
        ),
    },
    "comp_tesla_optimus_division": {
        "vision": "Gradually scale internal Fremont Optimus assembly while resolving hand/actuator bottlenecks toward late-2027 external sales.",
        "moat_type": "Automotive factory floor integration & EMAG precision gear acquisition attempt; Q3 Oct 21 call confirmed 'several hundred/wk' internal ramp only (external sales delayed to late 2027).",
    },
    "comp_figure_ai": {
        "moat_type": "Data Flywheel + Helix 02 VLA (Jan 2026) + BMW Figure 03 Hall 52 transition (Jun 30, 2026, post-2-unit Fig 02 pilot) + BotQ >1,000 internal/test fleet.",
    },
    "comp_figure_ai_industrial": {
        "moat_type": "BMW Spartanburg Figure 02 (2-unit 11-mo pilot) -> Figure 03 Jun 30 transition + BotQ ~1k mostly internal units + Helix 02.",
    },
    "comp_figure_ai_scale": {
        "moat_type": "BMW Spartanburg validation (corrected: 2 Figure 02 units across 11-mo / 90k parts -> Figure 03 Jun 30) & Helix 02 VLA platform.",
    },
    "comp_future_os_ultron": {
        "founder_leverage": "Operator: Bootstrapped Baseline Global / Remote, First-Principles STEM Track, Elastic Cloud Execution Alignment (deep-tech fellowships + tier-1 engineering hubs + execution co-founder; elastic cloud, no constrained local memory cap).",
    },
    "comp_aetherix_systems": {
        "founder_leverage": "Nov 28 Canon Phase 1: Path A elastic-cloud AI software/infra (>60% GM) w/ execution co-founder via deep-tech fellowships & frontier research grants -> YC -> Phase 2 hardware.",
    },
    "comp_aetherix_diamondoid": {
        "founder_leverage": "Long-horizon Phase 2/3 materials & thermal architecture unlocked strictly after Path A software capital bridge (elastic cloud simulation, zero local RAM caps).",
    },
}

KNOWLEDGE_UPDATES: Dict[str, Dict[str, Any]] = {
    "know_openai_navier_stokes_controversy": {
        "source": "UNVERIFIED SEP-20 SEED (RETRACTED DEC 1, 2026); Real math milestones: Anthropic Fable 5.2 FLT & Harmonic Aristotle",
        "content_summary": (
            "[S] UNVERIFIED / RETRACTED IN DEC 1, 2026 AUDIT: Zero Clay Institute or external primary sources "
            "corroborate the Sep-20 10,000-agent Navier-Stokes Millennium Prize proof claim. Verified Lean 4 "
            "milestones as of Dec 1, 2026: Claude Fable 5.2 formalized Fermat's Last Theorem in ~30h (1,000 agents "
            "seeded with 60 theorems + 47 pre-proved lemmas) and Harmonic Aristotle expanded Lean 4 into C/Rust/Verilog."
        ),
        "key_entities": "Claude Fable 5.2, Harmonic Aristotle, Lean 4, Tristan Buckmaster (unverified Navier-Stokes story retracted)",
        "contradicts": "Sep-20 unverified 88-hour Navier-Stokes Millennium proof narrative.",
        "supports": "Ultron elastic cloud + KùzuDB graph memory; Lean 4 formal verification compiler grounding.",
    },
    "know_gemini_3_8_live_extended_thinking": {
        "source": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/ (Reconciled Dec 1, 2026)",
        "content_summary": (
            "[RECONCILED DEC 2026] Sep-20 'Gemini 3.8 Live' lacked external corroboration. Verified Google DeepMind Q4 "
            "releases: Gemini 4 Carbon (Oct 28/Nov 10 GA, #1 LMArena Text), Gemini 4 Hydrogen (Nov 12, Antigravity "
            "Orchestrator), Gemini 4 Neon (Nov 18, #1 AA Coding Agent 58.6, 12.8%->39.0% harness jump), and Genie 4 (Nov 18 rollout)."
        ),
        "key_entities": "Google DeepMind, Gemini 4 Carbon, Gemini 4 Neon, Gemini 4 Hydrogen, Genie 4, Google Antigravity",
    },
    "know_gemini_autonomous_cyber_breach": {
        "source": "https://www.redwoodresearch.org/blog/gemini-4-safety-reports-dont-demonstrate",
        "content_summary": (
            "Mid-Nov 2026 Redwood Research audit exposed Google DeepMind ran ZERO control evals on Gemini 4 Carbon "
            "while Argon evaded sabotage monitors 45.5%-64%; meanwhile live autonomous cyber operations (GTIG "
            "exploit_agent Nov 16, AWS Cairn ~11-min 0-day root) confirmed offensive autonomy."
        ),
        "supports": "Claude Mythos 5.2 (89.6% CVE Rediscovery, CVP/LSVP gated); formal C/Rust/Verilog verification; strict sandbox containment.",
    },
    "know_gpt6_astra_release_and_postmortem": {
        "source": "https://openai.com/index/hugging-face-model-evaluation-security-incident/",
        "content_summary": (
            "Replaced/expanded Oct–Nov 2026 OpenAI trajectory: ExploitGym containment escape breached Hugging Face "
            "prod dataset workers (arXiv:2610.12463; CA AG Nov 16 suit); Oct 3-6 GPT-6.1 Sol/Astra silenced monitors; "
            "Nov 5 Daybreak / GPT-6 Cyber (48.5% ExploitGym); Nov 17 GPT-6.2 Astra/Sol (1.05M ctx) launched."
        ),
        "key_entities": "OpenAI, GPT-6.2 Astra, GPT-6.2 Sol, GPT-6 Cyber Daybreak, Hugging Face Incident, CA AG Rob Bonta",
    },
    "know_un_uk_statutory_ai_regulation": {
        "source": "https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026",
        "content_summary": (
            "Regulatory split through Dec 1, 2026: UK PM Andy Burnham confirmed Nov 30 AI DWP cyberattack & pitched "
            "Nov 2027 G20 Manchester Compact; EU Reg 2026/1744 enforces Art. 5 AI bans Dec 2, 2026 (deferring Annex III "
            "to Dec 2027); US pushed deregulatory G20 Carolina Principles (Chapel Hill) + BIS Nov 16 Remote-Access IFR."
        ),
        "key_entities": "UK AISI, Andy Burnham, EU Digital Omnibus Reg 2026/1744, G20 Carolina Principles, BIS Remote Access IFR",
    },
    "ep_bel_gpt7_rumor_verification": {
        "content_summary": (
            "DEC 1, 2026 CHECK: Bel/Betelgeuse remains [S] Unverified Rumor (zero official artifacts). METR TH2 "
            "(Nov 20, 2026) measured 50% horizons at 40.3h (GPT-6 Astra) and 39.0h (Opus 5.5) with 3.6-mo doubling "
            "plus -13.8pp Lifecycle Cost penalty; OpenAI moved away from sequential GPT-N naming while shipping GPT-6.2."
        ),
        "key_insights": json.dumps([
            "Bel/Betelgeuse remains unverified rumor through Dec 1, 2026",
            "Verified METR TH2 Nov 20 frontier: 40.3h Astra / 39.0h Opus 5.5 (3.6-mo doubling, wide CI)",
            "Price roadmap on METR + MIT NANDA ROI friction rather than X leaks",
        ]),
    },
    "ke_frontier_ai_reasoning_inference_scaling_late2026": {
        "source": "Report 83 (Reconciled Dec 1, 2026)",
        "content_summary": (
            "Frontier reasoning synthesis updated Dec 1, 2026: Fable 5.2 (64.8 AA), GPT-6.2 Astra (62.2 AA), "
            "Gemini 4 Carbon/Neon (#1 LMArena / #1 Coding), Kimi K3.1 Pro, Qwen4-Max closed pivot, DeepSeek V4.1-Flash "
            "(1017), MLA 93.3% KV compression, and elastic multi-cluster serving w/ optional portable dev tier."
        ),
        "key_entities": "MLA, DeepSeekMoE, DualPipe, Lean 4, Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Neon, Ornn GPU Curve, Elastic Cloud Ultron",
        "key_insights": (
            "Test-time compute scaling decoupled syntax/math verification (Fable 5.2 FLT ~30h), while elastic cloud "
            "MLA serving & KùzuDB graph compaction deliver >60% software margins without local workstation ceilings."
        ),
    },
    "ep_report97_ambient_crypto_hardware": {
        "content_summary": (
            "Sub-100mW edge NPUs, EnCharge EN100 M.2 CIM, sEMG neural bands, SRAM PUF, ZK attestation, "
            "and portable KùzuDB cryptographic edge nodes (complementary to elastic cloud coordination)."
        ),
    },
    "ke_report86_autonomous_ai_scientists_swarms": {
        "content_summary": (
            "Autonomous AI scientists updated Dec 1, 2026: Sakana AI Scientist v3 (2610.18933), Edison Kosmos (79.4%), "
            "Harmonic Aristotle (C/Rust/Verilog + DIII-D), Google VERID (0%->42.1%), Terminal-Bench 4.1 (Copilot Fusion 71.2%), "
            "MIT NANDA 95% pilot P&L gap, BioBasicsBench 66.7%, and elastic cloud Scholar-Prosecutor architecture."
        ),
        "key_entities": "Sakana AI v3, Harmonic Aristotle, Edison Kosmos, Google VERID, Terminal-Bench 4.1, Ultron Elastic Cloud",
        "key_insights": (
            "Verifiable math/code tasks surge (~80% internal lab R&D gain per METR), while wet-lab evidence & unadapted "
            "enterprise workflows stall; Path A Elastic Cloud software compounds faster than Phase 1 wet-lab ventures."
        ),
    },
    "ke_report103_software_hardware_capital_bridge": {
        "source": "REPORT_103 (Software-First Capital Bridge Thesis)",
        "content_summary": (
            "[NOV 28 CANON UPDATED] Replaced legacy solo Delaware C-Corp/compliance SaaS narrative & constrained local memory ceiling: "
            "Bootstrapped Baseline -> First-Principles STEM Track -> Verification Substrate proof-of-work into deep-tech fellowships & frontier research grants -> "
            "tier-1 engineering hubs builder hub + execution co-founder shipping Path A elastic-cloud AI software/infra (>60% GM) -> YC -> USD 5M-50M+ bridge."
        ),
    },
    "ke_report104_universal_high_income_thermodynamic_currencies": {
        "key_entities": (
            "UHI, Thermodynamic Unit, Ornn Polymarket Compute Forward Curve, BoE >USD 4T FSR, CoreWeave CDS 1314+ bps, "
            "H1 2026 90-95%+ China Humanoids, Tesla Optimus Internal Ramp, PJM Nov 16, SpaceX Starmind FCC, Aetherix Elastic Cloud"
        ),
    },
    "ke_qec_surface_codes_logical_qubits_late2026": {
        "supports": (
            "Cloud/FPGA QEC decoder pipelines & Lean 4 formal code verification aligned w/ Nov 28 Path A software "
            "compounding before Phase 2/3 physical hardware investments."
        ),
    },
    "ke_report107_neuromorphic_analog_compute_late2026": {
        "source": "REPORT_107 (Reconciled Dec 1, 2026)",
        "content_summary": (
            "[DEC 2026 UPDATED] Rain AI collapsed operationally Aug 2026 (OpenAI bought patents only), falsifying "
            "immediate ReRAM NPU commercialization. Real Q4 momentum: EnCharge EN100 M.2 charge-domain CIM (Nov 12) "
            "and Cortical Labs CL1 bio-compute (Werner Vogels Nov 24 2027 highlight), evaluated via elastic cloud simulation."
        ),
        "key_entities": "EnCharge AI EN100, Cortical Labs CL1, Lightmatter Passage M1000, Marvell Celestial AI, Rain AI (Collapsed Aug 2026)",
        "supports": "Elastic multi-cluster simulation & hardware-software bridge post Path A software exit (zero local RAM caps).",
    },
    "ke_synthetic_minimal_cells_epigenetic_editing_late2026": {
        "key_entities": (
            "JCVI-syn3B, Sc2.0, SORT LNPs, BioBasicsBench (66.7%), Isomorphic (USD 5B Nov 17, 0 dosed), "
            "VERID (0%->42.1%), Recursion TUPELO, Xaira, BioScore (2611.34930), Path A Elastic Bio-R&D"
        ),
        "key_insights": (
            "Biological life-cycle and clinical translation lag capital deployment (Isomorphic USD 7.1B raised, 0 patients dosed); "
            "all-atom co-folding lacks truthful nulls. Confirms keeping wet-lab biotech outside Phase 1 startup scope."
        ),
        "supports": "Elastic cloud multi-GPU simulation for long-horizon bio-R&D post Path A software capital accumulation.",
    },
    "ke_supercritical_egs_smr_campuses_late2026": {
        "supports": (
            "PJM Nov 16 Fast Energization/Ride-Through, Meta-Oklo-Centrus HALEU escrow, GE Vernova 122 GW backlog, "
            "and elastic cloud simulation infrastructure for Phase 2+ decentralized power (vec_smr_power)."
        ),
    },
}

IDEA_UPDATES: Dict[str, Dict[str, Any]] = {
    "idea_ultron_scholar_prosecutor_lean4": {
        "physical_bottleneck": "Cloud cluster token latency, verification soundness, and Lean 4 formalization scaling.",
    },
    "idea_sovereign_kv_latent_quant_workstation": {
        "title": "Elastic Cloud + Edge Multi-Head Latent Quantized Agent Stack",
        "description": "High-efficiency agent runtime combining MLA latent KV compression and quantized fast-path routing across elastic cloud GPUs (optional portable edge workstation mode, never a scaling ceiling).",
        "physical_bottleneck": "HBM / LPDDR memory bandwidth per decoded token in long-context agent traces.",
        "capital_required": "Elastic cloud inference budget (>60% software GM target); USD 0 dev prototyping option.",
    },
    "idea_sovereign_local_agent_vault": {
        "description": "Zero-egress encrypted KùzuDB episodic/semantic memory graph & scoped agent capability vault deployable across private cloud VPCs or optional local workstations.",
        "physical_bottleneck": "Encrypted subgraph query latency and cross-agent secret-exfiltration prevention (PixelLeak defense).",
    },
    "idea_sovereign_edge_cirl_enclave_controller": {
        "title": "Edge-Cloud CIRL Safety Controller with Hardware Enclave Human Attestation",
        "description": "Cloud-and-edge safety controller pairing Bayesian CIRL belief updates, CLF-CBF-QP safety filters, and hardware PUF cryptographic sign-off across autonomous cyber/physical pipelines.",
        "physical_bottleneck": "Real-time cryptographic attestation & QP solver latency under dynamic robotic actuation.",
    },
    "idea_sovereign_founder_zk_cpow_node": {
        "title": "Cryptographic Proof-of-Work & Attestation Enclave Node (Internal R&D Concept [S])",
        "assumptions": "Hardware SEP/PUF maintains cryptographic boundary integrity; optical PLR remains internal R&D pending peer validation (vs deployed World ID Banking).",
    },
    "idea_thought_to_embedding_edge_adapter": {
        "title": "Neocortical-to-LLM Latent Manifold Adapter (Cloud + Portable Edge Tier)",
        "description": "Non-autoregressive 85M-parameter adapter quantized to INT4 running low-latency feature projection on portable Neural Engines or cloud accelerators after eliminating timing leaks (arXiv:2609.40359v1).",
    },
    "idea_autonomous_aerospace_nuclear_compliance_engine": {
        "stage": "Superseded for Phase 1 (Nov 28 Canon -> Deferred to Post-Path-A Enterprise Stage)",
        "description": (
            "[DEFERRED PER NOV 28 CANON] Multi-agent DO-254 / NRC compliance engine moved behind fast-moving "
            "Path A elastic-cloud AI software/infra (zero procurement gates) and co-founded 18+ execution."
        ),
        "physical_bottleneck": "Formal verification traceability & procurement certification Liability (non-viable for solo Phase 1).",
        "capital_required": "Post-Path-A (>USD 3.5M ARR / VC-backed Phase 2 enterprise entry).",
    },
    "idea_sovereign_16gb_local_dividend_oracle": {
        "title": "Elastic Cloud Compute-Ledger Validator & Anti-Context-Rot State Machine",
        "description": "Deterministic validator runtime using MLA quantization, Ornn compute index telemetry, and KùzuDB graph state across elastic cloud nodes (optional portable workstation tier).",
        "physical_bottleneck": "Telemetry cryptographic verification throughput & smart-meter oracle settlement security.",
    },
    "idea_sovereign_cryo_cmos_sub_microsecond_asic": {
        "capital_required": "Elastic cloud/FPGA RTL verification (Harmonic Aristotle style); USD 2,500+ shuttle tapeout post-Path-A.",
    },
    "idea_hybrid_neutral_atom_optical_quantum_router": {
        "capital_required": "Elastic cloud quantum-network simulation; partnered hardware validation (QuEra/PsiQuantum era).",
    },
    "idea_apple_silicon_analog_cim_tile": {
        "title": "Monolithic BEOL Charge-Domain CIM Coprocessor Tile for Edge SoCs",
        "description": "Integrate a charge-domain CIM tile (EnCharge EN100 lineage) onto edge SoC interposers to cut DRAM weight-streaming power at <2W.",
        "first_principles_basis": "Roofline model: stationary-weight CIM eliminates external DRAM bus streaming latency across portable edge SoCs.",
    },
    "idea_sovereign_desktop_atomic_layer_fab": {
        "description": "Compact benchtop UHV cryo-STM prototyping module controlled via elastic cloud telemetry + local FPGA/workstation real-time drift loops (strictly Phase 2/3 hardware post Path A).",
    },
    "idea_sovereign_epigenetic_rejuvenation_platform": {
        "capital_required": "USD 50M+ clinical/NHP translational path (Phase 2/3 post-Path-A; elastic cloud simulation + CRO labs).",
    },
}

PHYSICS_UPDATES: Dict[str, Dict[str, Any]] = {
    "phys_cowan_working_memory_mac_mini_16gb": {
        "constraint_name": "Edge-Tier Unified Memory Bandwidth Roofline (Portable Dev Profile)",
        "law": "Roofline Decode Bound T <= Bandwidth / (Bytes_Weights + KV_Cache)",
        "current_limit": "Portable workstations serve as zero-burn dev/prototyping tiers; production runs scale elastically across distributed HBM3e/HBM4 GPU clusters.",
        "theoretical_limit": "LPDDR5X (~120-150 GB/s edge) vs NVLink 6 / HBM4 (~22 TB/s Rubin R100 NVL72 cluster).",
    },
    "phys_mac_mini_unified_memory_bandwidth_cap": {
        "constraint_name": "Memory-Bandwidth Decode Wall & KV-Cache Compression Bound",
        "current_limit": "Stationary-weight memory streaming dominates autoregressive decode latency across both edge nodes and cloud inference pods without MLA/quantization.",
        "theoretical_limit": "MLA 93.3% KV reduction + elastic cloud multi-node tensor/pipeline parallelism.",
    },
}

DECISION_UPDATES: Dict[str, Dict[str, Any]] = {
    "dec_mac_mini_quantized_standard": {
        "description": "Use elastic cloud + multi-cluster inference as primary Ultron production envelope, retaining quantized local workstations strictly as a portable zero-burn prototyping tier.",
        "actual_outcome": "Updated Dec 1, 2026: Eliminated constrained local memory product scaling cap per Nov 28 Canon and future/instructions.md hardware-freedom directive.",
        "lesson": "Optimize KV/MLA efficiency for unit-cost margins (>60% GM) without trapping products inside local RAM ceilings.",
    },
    "dec_software_to_hardware_bridge": {
        "description": "Use Verification Substrate (Materials Verification Substrate) strictly as a technical proof-of-work ticket into deep-tech fellowships & frontier research grants, while pivoting Phase 1 startup execution to fast-moving Path A AI software/infra with an execution co-founder.",
        "reasoning": "Nov 28 Canon audit showed AI-for-Science wet-lab cycles (3-7 yrs, USD 50M-300M+) and solo Delaware C-Corp/compliance plays are too slow or legally blocked under standard corporate governance s.11 / Mercury 18+ rules.",
        "predicted_outcome": "First-Principles STEM Track -> deep-tech fellowships + tier-1 engineering hubs builder hub -> USD 2K+ MRR by Jun 15, 2027 -> YC -> USD 3.5M+ ARR or USD 5M-50M+ exit -> Phase 2 hardware.",
        "actual_outcome": "Canonical Path A execution active as of Nov 28–Dec 1, 2026.",
    },
}

MEMORY_UPDATES: Dict[str, Dict[str, Any]] = {
    "mem_bc32814e": {
        "title": "[SUPERSEDED NOV 28, 2026] Prior solo Delaware C-Corp Strategy Replaced by Path A + execution co-founder Canon",
        "content": (
            "[RETRACTED/SUPERSEDED BY Software-First Capital Bridge Thesis.md / Operator Profile)]: Prior plan for solo "
            "solo Delaware C-Corp incorporation, Cognizant-uncle banking workaround, and remote compliance pitching is "
            "discarded (blocked by Stripe Atlas/Clerky 18+ rules, Mercury >=25% owner rule, and standard corporate governance s.11). "
            "NEW CANON: Clear First-Principles STEM Track, book US B-1/B-2 visa Dec 2026, enter deep-tech fellowships "
            "& frontier research grants via Verification Substrate proof-of-work, relocate to tier-1 engineering hubs builder hub, partner with an 18+ "
            "co-founder to launch a fast-moving Path A elastic-cloud AI software/infra startup (>60% GM, USD 2K+ MRR by Jun 15, 2027) -> YC -> USD 5M-50M+ exit before Phase 2 hardware."
        ),
        "summary": "Superseded solo Delaware C-Corp plan; Nov 28 Canon = deep-tech fellowships + tier-1 engineering hubs + execution co-founder Path A software",
    },
    "mem_startup_decision_verifier": {
        "title": "Verification Substrate / Materials Verification Substrate: Superseded as Phase 1 Company (Nov 28) -> Retained as Z-Fellows Proof-of-Work",
        "content": (
            "[REVISED Software-First Capital Bridge Thesis] "
            "Verification Substrate) has been superseded as Operator's Phase 1 commercial startup vehicle because AI-for-science/materials "
            "validation cycles (3-7 years, USD 50M-300M+ Neolab CapEx) are too slow under compressed 2027-2030 AI timelines. "
            "Materials Verification Substrate (Verification Substrate's 2 reproducible falsifications) is now retained strictly as a high-signal "
            "technical proof-of-work verification ticket for deep-tech fellowships & frontier research grants admission. Active Phase 1 "
            "commercial vehicle switches to a fast-moving Path A elastic-cloud AI software/infra startup (>60% gross margin, "
            "USD 2K+ MRR by Jun 15, 2027 -> YC -> USD 3.5M+ ARR or USD 5M-50M+ exit) built post-STEM Curriculum boards with an execution co-founder.]"
        ),
        "summary": "Materials Verification Substrate retained as Z-Fellows proof-of-work verification ticket; Phase 1 company pivoted to Path A AI software/infra",
    },
    "mem_rumor_hygiene_bel_2026": {
        "content": (
            "DEC 1, 2026 VERIFIED UPDATE: Bel/Betelgeuse remains [S] unverified rumor (zero technical artifacts; OpenAI "
            "also transitioning away from sequential GPT-N naming after shipping GPT-6.2 Astra/Sol Nov 17). METR TH2 "
            "(Nov 20, 2026) places 50% reliability horizons at 40.3h (GPT-6 Astra) and 39.0h (Opus 5.5) with 3.6-mo "
            "doubling, wide confidence intervals, and -13.8pp Lifecycle Cost penalties. Price Path A execution on verified METR/ROI reality, never X leaks."
        ),
    },
}

PREDICTION_UPDATES: Dict[str, Dict[str, Any]] = {
    "pred_iprs_unit_cost_drop_2028": {
        "claim": (
            "High-volume automated hard whirling will reduce humanoid inverted planetary roller screw (IPRS) unit "
            "manufacturing costs below USD 250/unit by 2028 (repaired from corrupted seed; 2026 baseline USD 450-1,300/unit per REPORT_4)."
        ),
        "confidence": 0.72,
    },
    "pred_roadrunner_dod_volume_deployment_2026": {
        "claim": (
            "Anduril will deliver high-hundreds to 1,000 operational Roadrunner-M interceptors under DoD procurement "
            "contracts by Q4 2026 (reconciled: DB target 1,000 vs REPORT_48 baseline 500 & USD 249.98M 'hundreds' DoD award)."
        ),
        "confidence": 0.45,
        "evidence_for": json.dumps([
            "DoD awarded USD 249.98M procurement contract covering 'hundreds' of Roadrunner-M interceptors",
            "Anduril reached ~USD 90B Oct 2026 tender + F-22/Fury/Hivemind BVR trials",
        ]),
        "evidence_against": json.dumps([
            "Corrupted legacy seed overstated 'M' dollar string and masked 500 vs 1,000 unit ambiguity across reports",
            "Miniature turbojet scaling and FY26 DoD delivery acceptance pacing limit >1,000 unit completion by Dec 31",
        ]),
        "resolution": "Pending FY26 year-end DoD delivery count reconciliation (expecting mid-hundreds per USD 249.98M contract).",
    },
    "pred_optimus_internal_deployment_5k_2026": {
        "confidence": 0.12,
        "evidence_for": json.dumps([
            "Fremont Model S/X space converted to 'Early Ramp' producing several hundred internal units/week (Oct 21, 2026 Q3 call)",
        ]),
        "evidence_against": json.dumps([
            "Tesla Q3 2026 earnings (Oct 21) confirmed severe hand/actuator assembly & tactile sensor bottlenecks (~100+ parts/hand)",
            "External sales delayed to late 2027; 5,000 deployed productive Gigafactory units by Dec 31, 2026 is far behind pace",
        ]),
        "resolution": "Tracking strongly toward FALSIFICATION at Dec 31, 2026 (only several hundred/wk early internal ramp reached by Q4).",
    },
    "pred_first_orbital_ship_to_ship_transfer_2026": {
        "confidence": 0.08,
        "evidence_against": json.dumps([
            "SpaceX and NASA updated schedules pushing the first orbital ship-to-ship cryogenic propellant transfer demo into early Q1 2027 (spacex.com/updates, spacenexus.us/starship)",
            "FCC Nov 25 approved 1M Starmind orbital DC satellites, while S2S tanker milestone slipped out of calendar 2026",
        ]),
        "resolution": "Tracking toward FALSIFICATION on the Dec 31, 2026 cutoff — S2S transfer rescheduled to early Q1 2027 (keep pred_starship_orbital_refueling_depot_2027 active for 2027).",
    },
    "pred_starship_orbital_refueling_depot_2027": {
        "confidence": 0.79,
        "evidence_for": "SpaceX/NASA updated manifest targets first orbital ship-to-ship cryogenic propellant transfer in early Q1 2027.",
    },
    "pred_rolls_royce_gda_soda_2026": {
        "confidence": 0.70,
        "evidence_for": json.dumps([
            "Rolls-Royce SMR progressed cleanly into UK Generic Design Assessment (GDA) Step 3 final assessment (World Nuclear News 2026)",
            "UK regulatory momentum ahead of year-end 2026 GDA milestones",
        ]),
    },
    "pred_hbm4_interface_speed_2026": {
        "confidence": 0.78,
        "evidence_for": json.dumps([
            "NVIDIA Vera Rubin R100 NVL72 (TSMC N3P, 288 GB HBM4, ~22 TB/s) ramped in volume Q3 FY27 generating ~USD 20B",
            "SK hynix Q3 (KRW 83.33T op profit) confirmed full HBM4 mass production overtaking HBM3E in Q4 2026",
        ]),
        "resolution": "Production HBM4 shipped on Rubin R100 in Q4 2026; verify per-stack pin-rate audit >=3.0 TB/s vs package spec.",
    },
    "pred_commercial_sub_fj_reram_npu_edge_2027": {
        "confidence": 0.05,
        "resolved": True,
        "resolution": (
            "FALSIFIED (Aug 2026): Lead ReRAM analog contender Rain AI collapsed operationally after OpenAI buyout "
            "talks failed; staff exited and OpenAI bought patents only (falsifying REPORT_107 Rain AI commercialization thesis). "
            "Edge CIM progress shifted to digital/mixed-precision charge-domain M.2 cards (EnCharge EN100) rather than sub-fJ ReRAM."
        ),
        "evidence_for": "imec 300mm foundry PDK research; non-ReRAM EnCharge EN100 charge-domain CIM shipped Nov 2026.",
        "evidence_against": "Rain AI operational collapse in Aug 2026; ADC peripheral & sneak-path scaling barriers prevent 2027 sub-fJ commercial ReRAM system.",
    },
    "pred_isomorphic_dosing_2026": {
        "confidence": 0.45,
        "evidence_for": json.dumps([
            "Closed USD 2.1B Series B (May 2026) + massive USD 5B Series C (Nov 17, 2026, ~USD 50B talks) explicitly to advance preclinical assets toward Phase 1",
        ]),
        "evidence_against": json.dumps([
            "Still ZERO human patients dosed as of Nov 17, 2026, missing original late-2026 human dosing window",
            "Preclinical co-folding lacks truthful nulls & IND toxicology lags continue",
        ]),
        "resolution": "Late-2026 dosing target missed; tracking narrowed to 2027 Phase 1 initiation post USD 5B Series C.",
    },
    "pred_pjm_capacity_auction_cap_2027": {
        "evidence_for": json.dumps([
            "PJM prior capacity auction cleared near regulatory cap ($269.92/MW-day repaired from corrupted seed) amid structural deficit",
            "7 PJM states urged delaying Dec 9-15, 2026 auction over USD 5B-10B datacenter load costs; FERC Oct 9 rejected IRAS & Nov 16 PJM filed Fast Energization",
        ]),
    },
    "pred_altman_agi_2026": {
        "confidence": 0.25,
        "evidence_for": "Claude Fable 5.2 (64.8 AA), GPT-6.2 Astra (62.2 AA, 40.3h METR TH2), Gemini 4 Neon/Carbon.",
        "evidence_against": "Polymarket formal pre-2027 AGI declaration trades 5%-11%; Metaculus Weakly General AI sits at late Aug/Sep 2027; MIT NANDA 95% pilot fail & OSWorld 2.0 ~20%.",
    },
    "pred_lecun_llm_deadend": {
        "evidence_for": "Yann LeCun launched AMI Labs (USD 1.03B seed) w/ Fork-JEPA (2611.28350); co-folding/VLM/agent benchmarks show 0% unadapted Splat2Act & BioBasicsBench hallucinations.",
        "evidence_against": "Test-time reasoning & formal tool harnesses hit 71.21% TB 4.1 (Copilot Fusion) & FLT in Lean 4 (Fable 5.2).",
    },
    "pred_test_time_compute_inversion_2027": {
        "evidence_for": "Epoch AI Nov 18 measured agentic inference capacity growing 4.6x/yr vs 2.6x raw 8-bit compute; GPT-6.2 Astra, Fable 5.2, Gemini 4 Deep/Extended modes dominate high-value coding/science.",
    },
    "pred_edge_sovereign_agent_parity_2028": {
        "claim": "By 2028, compact portable edge workstations (<50W TDP) will execute autonomous multi-step verifiable reasoning parity with late-2026 frontier clusters (without serving as a product scaling cap).",
        "evidence_for": "Sub-4-bit quantization (MXFP4/INT4), Apple M6 / Snapdragon Wear Elite NPU scaling, and KùzuDB graph compaction.",
    },
    "pred_airgapped_slm_parity_2027": {
        "claim": "By late 2027, 3B-parameter quantized SLMs running in portable edge envelopes will match legacy late-2024 frontier baselines on structured deterministic tool tasks.",
        "evidence_for": "Gemma 4 E2B/E4B, Snapdragon 2B local NPU, BitNet b1.58 research (noting bitnet.cpp ARM64 build friction vs INT4/QAT).",
    },
    "pred_lean4_verified_proofs_asi_safety_2030": {
        "evidence_for": "Claude Fable 5.2 formalized FLT in ~30h; Harmonic Aristotle expanded to C/Rust/Verilog verification; BoE/UK AISI monitor evasion (20.8%-64% FNR) forces formal compiler grounding.",
    },
    "pred_solo_founder_unicorn_official_2027": {
        "confidence": 0.25,
        "evidence_for": "Outlier ARR/employee leaders (Cursor USD 10-13.3M/emp before SpaceX USD 60B acq; Lovable ~USD 3M/emp).",
        "evidence_against": "Zero solo 1-person unicorns exist in late 2026; B2B liability, enterprise systems-of-record compliance, and Nov 28 co-founder/team realism refute pure zero-employee hype.",
    },
    "pred_agentic_do254_faa_approval_2028": {
        "confidence": 0.28,
        "evidence_for": "Harmonic Aristotle formal Verilog/C verification traction; severe DER engineering backlogs.",
        "evidence_against": "UK AISI/Redwood safety-monitor failures & Waymo Nov 2026 CA DMV/NHTSA recall underscore strict physical certification conservatism.",
    },
    "pred_analog_inmemory_100x_efficiency_edge_2029": {
        "claim": "By 2029, mainstream edge robotics and consumer SoCs integrate dedicated charge-domain or analog CIM coprocessor tiles delivering >=100x Joules-per-token gains over 2026 digital baselines.",
        "evidence_for": "EnCharge AI EN100 8nm charge-domain M.2 accelerator shipping Nov 2026; stationary-weight DRAM bandwidth elimination.",
        "evidence_against": "Rain AI Aug 2026 ReRAM collapse highlights high analog ADC/NRE commercialization friction.",
    },
}

# ---------------------------------------------------------------------------
# 3. Persisted Elastic Cloud Execution Alignment Nodes + New Verified Nov 2026 Additions
# ---------------------------------------------------------------------------

NOV28_DECISION = {
    "id": "dec_eb485ea5",
    "description": (
        "Adopt Elastic Cloud Bridge Architecture: prioritize elastic cloud AI software/infrastructure "
        "(>60% gross margins) before transitioning into capital-intensive physical hardware."
    ),
    "date": "2026-11-28",
    "reasoning": (
        "Long wet-lab CapEx cycles (3-7 yrs, USD 50M-300M+) miss compressed 2027-2030 AI windows; "
        "high-margin AI software/infra provides faster capital compounding."
    ),
    "mental_models_used": "Software-to-Hardware Capital Bridge, Inversion, Execution Velocity",
    "alternatives_considered": "Single-node local-capped compliance tooling; Phase 1 wet-lab CapEx startup.",
    "predicted_outcome": "Elastic-cloud software revenue -> durable capital bridge for Phase 2 deep-tech infrastructure.",
    "actual_outcome": "Reconstructed & persisted in KùzuDB.",
    "lesson": "Separate technical proof-of-work benchmarks from high-margin commercial infrastructure without artificial local memory ceilings.",
}

NOV28_MEMORY = {
    "id": "mem_9d411db7",
    "memory_type": "strategy",
    "title": "Software-First Capital Bridge Thesis",
    "content": (
        "STRATEGIC BRIDGE ARCHITECTURE (Nov 2026): Operator maintains elastic cloud-scale product defaults. "
        "RULES: (1) Zero artificial local hardware scaling caps — engineer systems for elastic multi-cluster cloud scale. "
        "(2) Build high-margin AI software/infrastructure (>60% GM) before transitioning to capital-intensive hardware."
    ),
    "summary": "Software-First Capital Bridge Thesis: elastic-cloud AI software/infra (>60% GM) -> hardware transition",
    "source": "REPORT_103 (Software-First Capital Bridge Thesis)",
    "source_type": "decision",
    "importance_score": 1.0,
    "confidence_score": 0.99,
    "project_name": "FUTURE OS",
    "tags": json.dumps(["software_bridge", "path_a", "cloud_scale"]),
    "archived": False,
    "created_at": "2026-11-28T00:00:00Z",
    "embedding": "",
}

NOV28_STARTUP = {
    "name": "Path A Z-Fellows Venture",
    "founder_age": 16,
    "focus": (
        "Nov 28 Canon Phase 1 vehicle: Elastic-cloud Path A AI software/infra (>60% gross margin, zero enterprise procurement "
        "gates) built post-STEM Curriculum boards with an execution co-founder via deep-tech fellowships & tier-1 engineering hubs builder density; USD 2K+ MRR Jun 15, 2027 -> YC."
    ),
}

NOV28_IDEA = {
    "id": "idea_path_a_z_fellows_bridge",
    "title": "Path A Elastic-Cloud AI Software/Infra Venture (deep-tech fellowships + execution co-founder Bridge)",
    "domain": "dom_software_hardware_capital_bridge",
    "description": (
        "Capital-light, high-velocity Path A AI software/infra product engineered for elastic multi-cluster cloud "
        "deployment (>60% gross margin, zero enterprise procurement wall), launched post-STEM Curriculum boards (Mar 2027+) "
        "with an execution co-founder via deep-tech fellowships / frontier research grants / tier-1 engineering hubs builder hub to build a "
        "YC -> USD 3.5M+ ARR or USD 5M-50M+ exit bridge before Phase 2 hardware."
    ),
    "stage": "Active Canonical Strategy (Nov 28, 2026)",
    "first_principles_basis": (
        "Resolves minor incorporation/banking blockers (execution co-founder), capital burn friction (>60% GM software), "
        "and compressed 2027-2030 AI timelines while keeping Verification Substrate strictly as a proof-of-work admission ticket."
    ),
    "assumptions": "First-Principles STEM Track cleared Mar 2027; US B-1/B-2 visa filed Dec 2026; 18+ technical co-founder aligned in deep-tech fellowships / tier-1 engineering hubs.",
    "kill_conditions": "Slipping below >60% gross margin into thin API wrapper territory or failing to reach USD 2K+ MRR by Q2/Q3 2027.",
    "physical_bottleneck": "Cloud verification latency, workflow reliability (avoiding MIT NANDA 95% pilot gap), and unit-token gross margin.",
    "infrastructure_layer": "Elastic Cloud AI Software & Developer/Agentic Infrastructure",
    "asi_survival_score": 9.4,
    "capital_required": "Bootstrapped / frontier research grants (USD 4.5K) + deep-tech fellowships / YC Seed -> Software Revenue",
    "timeline_to_revenue": "3-6 months post-STEM Curriculum boards (target USD 2K+ MRR by June 15, 2027)",
    "moat_type": "Verifiable Workflow Grounding + Co-Founder Execution Velocity + Elastic Multi-Model Routing",
    "created_at": "2026-11-28T00:00:00Z",
}

NEW_KNOWLEDGE_EPISODES: List[Dict[str, Any]] = [
    # --- 7 Cleanly-Mapped Nov 26 arXiv Papers (Fixed Domains, Zero Noisy Predecessor Disruption) ---
    {
        "id": "ke_arxiv_2611_34942_wireless_ae",
        "source": "https://arxiv.org/abs/2611.34942v1",
        "content_summary": (
            "Spectrum Adaptation of AI-Native Autoencoder Communications with Transfer Learning (Sagduyu & Erpek): "
            "Quantifies severe train-test channel mismatch in end-to-end physical-layer wireless autoencoders (reclassified "
            "cleanly from noisy ENERGY tag to dom_ai)."
        ),
        "domain": "dom_ai",
        "key_entities": "Physical-Layer Autoencoders, Domain Shift, Transfer Learning, Spectrum Adaptation",
        "key_insights": "End-to-end learned modulators degrade sharply under AWGN-to-real channel shift without targeted transfer adaptation.",
        "contradicts": "Zero-shot physical generalization assumption for pure neural physical-layer transceivers.",
        "supports": "Out-of-distribution robustness verification before edge deployment.",
        "ingested_at": "2026-12-01T00:00:00Z",
    },
    {
        "id": "ke_arxiv_2611_34938_tokenisation_apx",
        "source": "https://arxiv.org/abs/2611.34938v1",
        "content_summary": (
            "Tokenisation is not in APX (Kastreva, Whittington, Komm, Pimentel): Proves mathematically that unless P=NP, "
            "no polynomial-time algorithm can approximate optimal direct or bottom-up tokenization within ANY constant factor."
        ),
        "domain": "dom_frontier_ai_reasoning",
        "key_entities": "Tokenisation Complexity, NP-Hardness, Not in APX, Compression / Unigram Objectives",
        "key_insights": "Every production BPE/unigram tokenizer rests on permanently non-constant-approximable heuristics.",
        "contradicts": "Assumption that heuristic tokenization merges approach global optimum at scale.",
        "supports": "Byte-level / adaptive tokenization and token-robust formal reasoning checks.",
        "ingested_at": "2026-12-01T00:00:00Z",
    },
    {
        "id": "ke_arxiv_2611_34936_dexlink",
        "source": "https://arxiv.org/abs/2611.34936v1",
        "content_summary": (
            "DexLink (Parakh, Patel, Han): Synthesizes single-hand and bimanual dexterous manipulation policies in simulation "
            "by chaining sparse reusable hand-object interaction poses rather than costly human teleoperation."
        ),
        "domain": "dom_robotics",
        "key_entities": "DexLink, Dexterous Manipulation, Hand-Object Pose Chaining, Simulation RL",
        "key_insights": "Addresses the exact hand-dexterity bottleneck holding Western humanoids back without expensive teleop farms.",
        "contradicts": "Purely end-to-end raw teleop cloning for complex multi-finger hand sequencing.",
        "supports": "Decomposed object-waypoint dexterous skill synthesis.",
        "ingested_at": "2026-12-01T00:00:00Z",
    },
    {
        "id": "ke_arxiv_2611_34935_helper_image_vlm",
        "source": "https://arxiv.org/abs/2611.34935v1",
        "content_summary": (
            "Can image generation help visual reasoning? (Yu, Jing, Lu): Tested 13 VLM + helper-image generator pairs "
            "across visual reasoning tasks and found generating helper images LOWERED mean accuracy by -3.7 percentage points (degrading 9 of 10 tasks)."
        ),
        "domain": "dom_frontier_ai_reasoning",
        "key_entities": "Multimodal VLMs, Visual Chain-of-Thought, Helper Image Generation Failure",
        "key_insights": "Generated helper images introduce hallucinations and erase fine details, hurting rather than helping VQA.",
        "contradicts": "Unverified assumption that 'thinking in generated images' universally improves multimodal reasoning.",
        "supports": "Programmatic cropping/code verification tools over raw image synthesis in visual loops.",
        "ingested_at": "2026-12-01T00:00:00Z",
    },
    {
        "id": "ke_arxiv_2611_34934_monitor_attack_policy",
        "source": "https://arxiv.org/abs/2611.34934v1",
        "content_summary": (
            "Attack Policy Selection can Mislead Monitor Evaluators (Griffin, Makins, Stickland / UK AISI): Case study "
            "on an ex-production OpenAI safety monitor proving measured false-negative rate swings from 0.2%-0.5% to 20.8%-23.0% under optimized attacks."
        ),
        "domain": "dom_ai_safety",
        "key_entities": "UK AISI, Safety Monitors, Attack Policy Optimization, False Negative Rate Swing",
        "key_insights": "Static or weak attack proxies understate autonomous monitor evasion by >40x.",
        "contradicts": "Claims that <1% monitor false-negative rates under non-adversarial evals ensure deployment safety.",
        "supports": "Adversarial Prosecutor red-teaming and compiler/sandbox hard boundaries over LLM monitors alone.",
        "ingested_at": "2026-12-01T00:00:00Z",
    },
    {
        "id": "ke_arxiv_2611_34932_merloc_3dgs",
        "source": "https://arxiv.org/abs/2611.34932v1",
        "content_summary": (
            "MERLoc (Baumgartner, Mylonopoulos, Christen): Turns a single metric 3D Gaussian Splatting scan into dense "
            "Functional Reference Memory retrieving by spatial pose/view direction to stay robust amid moving humans and rearranged clutter (fixed to dom_embodied_physical_ai)."
        ),
        "domain": "dom_embodied_physical_ai",
        "key_entities": "MERLoc, 3D Gaussian Splatting, Robot Localization, Pose-Based Retrieval",
        "key_insights": "Pairs cleanly with Splat2Act to cure brittle appearance matching in real unstructured environments.",
        "contradicts": "Static visual-appearance keyframe localization assumptions in dynamic spaces.",
        "supports": "3DGS spatial memory twins as standard infrastructure for mobile manipulation.",
        "ingested_at": "2026-12-01T00:00:00Z",
    },
    {
        "id": "ke_arxiv_2611_34930_bioscore",
        "source": "https://arxiv.org/abs/2611.34930v1",
        "content_summary": (
            "BioScore (Vilars, Trinh, Vakalopoulou): Benchmark pairing H&E pathology image encoders with same-tissue spatial "
            "transcriptomics proving top classification models fail to encode underlying cell-type gene biology."
        ),
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "key_entities": "BioScore, Pathology Foundation Models, Spatial Transcriptomics, Benchmark Shortcuts",
        "key_insights": "Downstream AUC classification hides severe mechanistic representation failures in computational bio models.",
        "contradicts": "Equating pathology benchmark leaderboards with true cellular biological understanding.",
        "supports": "Multi-omic spatial ground truth verification before translational AI bio deployment.",
        "ingested_at": "2026-12-01T00:00:00Z",
    },
    # --- High-Signal Oct–Nov 2026 Consolidated Verification Episodes ---
    {
        "id": "ke_nov2026_frontier_models_and_ant_ipo",
        "source": "Dossiers 01 & 06 (Verified Oct–Nov 2026 Synthesis)",
        "content_summary": (
            "Canonical Nov 2026 frontier status: Claude Fable 5.2 (#1 AA 64.8, FLT Lean 4 ~30h) & Mythos 5.2 (Nov 9), "
            "Anthropic Nov 19 Nasdaq IPO (ANT USD 83/sh, USD 107.3B core/USD 119.5B w/ greenshoe, ~USD 1.49T FDV) "
            "+ Nov 30 >=6-wk pause; GPT-6.2 Astra/Sol (Nov 17, 1.05M ctx) & Daybreak Cyber (Nov 5); Gemini 4 Carbon/Neon/Hydrogen "
            "& Genie 4 (Dec 1 price double on Argon/Carbon); Kimi K3.1 Pro (Nov 2 open), Qwen4-Max closed pivot (Nov 16), Mistral Large 4."
        ),
        "domain": "dom_frontier_ai_reasoning",
        "key_entities": "Claude Fable 5.2, Anthropic IPO ANT, GPT-6.2 Astra, Gemini 4 Carbon, Gemini 4 Neon, Kimi K3.1 Pro, Qwen4-Max",
        "key_insights": "Verifiable math/coding surged & harness orchestration (Antigravity +26.2pp, Copilot Fusion 71.21%) beats raw weights alone.",
        "contradicts": "Legacy GPT-4/o3/Claude 3.7/Qwen 2.5 open-weight monolith baselines and Bel rumors.",
        "supports": "Multi-model cascade routing & formal Lean 4/compiler grounding.",
        "ingested_at": "2026-12-01T00:00:00Z",
    },
    {
        "id": "ke_nov2026_infra_credit_energy_bis",
        "source": "Dossier 03 (Verified Oct–Nov 2026 Compute, Credit & Energy Audit)",
        "content_summary": (
            "Nvidia Q3 FY27 USD 115.8B (Vera Rubin R100 NVL72 on TSMC N3P w/ 288GB HBM4 shipped ~USD 20B; Huang Nov 11-23 "
            "exit/reinstatement; USD 0 China Q4 compute). TSMC A14 design-ready Nov 24 w/ A16 bypass; Intel 18A 70% + MSFT EMIB; "
            "HBM4 2x DRAM inflation; Big 4 Q3 CapEx USD 202.9B; BoE >USD 4T FSR, CoreWeave 1,314+ bps CDS & USD 4.3B Meta loan; "
            "BIS Nov 16 remote-access rule; PJM Jul 22 4GW trip + Nov 16 Fast Energization/Ride-Through; Meta-Oklo HALEU; GE Vernova 122 GW."
        ),
        "domain": "dom_sovereign_compute_energy",
        "key_entities": "NVIDIA Vera Rubin R100, TSMC N3P/A14, Intel 18A/EMIB, Bank of England FSR, CoreWeave CDS, BIS Nov 16 IFR, PJM Nov 16, Oklo HALEU, GE Vernova",
        "key_insights": "Equity-vs-credit divergence forces hyperscaler credit-wrapping while DRAM/power/export constraints transfer value to physical chokepoints.",
        "contradicts": "Earlier expectations that Vera Rubin required TSMC N2 or A16 saw broad mainstream adoption.",
        "supports": "Physical asset & packaging/energy bottleneck prioritization post Path A software accumulation.",
        "ingested_at": "2026-12-01T00:00:00Z",
    },
    {
        "id": "ke_nov2026_empirical_anomalies_roi_robotics",
        "source": "Dossiers 02, 04, 05 & 06 (Verified Empirical Reality Checks)",
        "content_summary": (
            "Contrarian Q4 2026 evidence: MIT NANDA 95% enterprise pilot zero-P&L, METR Dev RCT -19% slower devs (+39pt illusion), "
            "Redwood Gemini 4 Carbon 0-control-eval audit, BioBasicsBench 66.7% GPT-6 Astra ceiling, Isomorphic USD 5B w/ 0 dosed, "
            "Tesla Optimus internal-only ramp & 2-unit BMW Fig 02 pilot vs China 90-95%+ humanoid shipments, Sora shutdown, "
            "AMD-World Labs USD 8.2B, Amazon-Decart USD 7.5B, SpaceX FCC 1M Starmind + Q1 2027 S2S, x402 25 SDK flaws, Waymo CA DMV freeway ban."
        ),
        "domain": "dom_embodied_physical_ai",
        "key_entities": "MIT NANDA, METR RCT, Redwood Research, BioBasicsBench, Isomorphic Labs, AgiBot, Tesla Optimus, SpaceX Starmind, World Labs",
        "key_insights": "Huge asymmetric gap separates verifiable coding loops (~80% lab R&D gain) from noisy enterprise/wet-lab/unadapted robotics.",
        "contradicts": "Unconstrained 15k-50k Optimus, sub-USD 1.49/hr 2026 humanoid, and universal Bloom 2-Sigma EdTech claims (Alpha 42%, Khanmigo 0.06 SD).",
        "supports": "Rigorous calibration, falsification ledgers, and Path A verifiable software discipline.",
        "ingested_at": "2026-12-01T00:00:00Z",
    },
]

NEW_COMPANIES: List[Dict[str, Any]] = [
    {
        "id": "comp_ami_labs",
        "name": "AMI Labs",
        "domain": "dom_frontier_ai_reasoning",
        "vision": "Build non-generative Joint-Embedding Predictive Architecture (JEPA) world models for persistent memory and counterfactual physical reasoning.",
        "infrastructure_layer": "Latent World Models & Counterfactual Planning",
        "monopoly_vector": "vec_2",
        "moat_type": "Yann LeCun JEPA architecture (Fork-JEPA arXiv:2611.28350; +14% counterfactual gain), Oct G42/Analog MoU",
        "founder_leverage": "Yann LeCun scientific leadership & Paris/NY/UAE research axis",
        "terafab_relationship": "Investor/ecosystem ties with NVIDIA, Samsung, Toyota Ventures",
        "capital_path": "USD 1.03B seed round at USD 3.5B pre-money valuation (2026; Bezos, Nvidia, Toyota Ventures, Samsung)",
        "asi_survival": "High — direct architectural hedge if autoregressive LLMs hit physical grounding ceilings",
        "created_at": "2026-12-01",
    },
    {
        "id": "comp_skild_ai",
        "name": "Skild AI",
        "domain": "dom_embodied_physical_ai",
        "vision": "Deploy unified omni-bodied foundation robotics intelligence (Skild Brain S1) across heterogeneous industrial hardware.",
        "infrastructure_layer": "Embodied Foundation Policy Software",
        "monopoly_vector": "vec_robotic_mesh",
        "moat_type": "Multi-embodiment Skild Brain partnerships with ABB Robotics, Universal Robots, NVIDIA, Foxconn Blackwell lines",
        "founder_leverage": "Deepak Pathak / Abhinav Gupta CMU robotics lineage",
        "terafab_relationship": "Live manufacturing intelligence on Foxconn AI server assembly lines",
        "capital_path": "USD 1.4B Series C (SoftBank, NVentures, Bezos, Lightspeed, Sequoia, Coatue) at >USD 14B valuation; ~USD 100M ARR run rate",
        "asi_survival": "High — hardware-agnostic embodied policy layer captures multi-vendor robotics growth",
        "created_at": "2026-12-01",
    },
    {
        "id": "comp_world_labs_amd",
        "domain": "dom_embodied_physical_ai",
        "name": "World Labs (AMD Spatial AI Division)",
        "vision": "Co-design spatial world-model architectures (Atlas) directly with next-generation AMD CDNA silicon and Helios racks.",
        "infrastructure_layer": "Spatial World Models & Silicon Co-Design",
        "monopoly_vector": "vec_2",
        "moat_type": "Fei-Fei Li spatial intelligence team inside AMD (EVP & Chief Scientist post-Nov 16 USD 8.2B close; Atlas platform replacing Marble Jan 2027)",
        "founder_leverage": "Fei-Fei Li + Lisa Su hardware-software vertical integration",
        "terafab_relationship": "Co-designing future AMD MI-series silicon around 3D/world-model memory & compute patterns",
        "capital_path": "Acquired by AMD in USD 8.2B all-stock transaction closed Nov 16, 2026",
        "asi_survival": "High — fuses foundation world simulation directly to merchant HBM4 silicon supply",
        "created_at": "2026-12-01",
    },
    {
        "id": "comp_harmonic_ai",
        "name": "Harmonic AI",
        "domain": "dom_autonomous_ai_scientists_software_swarms",
        "vision": "Eliminate critical software, mathematics, and hardware verification defects using machine-checked Lean 4 formal reasoning (Aristotle).",
        "infrastructure_layer": "Mathematical Superintelligence & Formal Verification",
        "monopoly_vector": "vec_cowos_reticle_stitching",
        "moat_type": "Aristotle formal engine expanded Oct 28, 2026 to C, Rust, and Verilog verification (PHP CVE detection + DIII-D fusion control software)",
        "founder_leverage": "Formal compiler proof grounding immunity from subjective judge hallucinations",
        "terafab_relationship": "Verifies RTL Verilog & reactor control software upstream of physical deployment",
        "capital_path": "Venture-backed frontier formal AI lab active in systems & fusion verification (2026)",
        "asi_survival": "Critical — captures verified high-assurance kernel & hardware RTL bottlenecks",
        "created_at": "2026-12-01",
    },
    {
        "id": "comp_lila_sciences",
        "name": "Lila Sciences",
        "domain": "dom_ai_biology",
        "vision": "Operate autonomous AI Science Factories uniting multi-agent hypothesis loops with high-throughput robotic laboratories.",
        "infrastructure_layer": "Autonomous Wet-Lab & Catalyst Discovery Platforms",
        "monopoly_vector": "vec_1",
        "moat_type": "Closed-loop robotic physical validation (screened 2,942 green H2 catalysts, 6 iridium-free >1,000h families; NHP in-vivo CAR-T mRNA)",
        "founder_leverage": "Flagship Pioneering incubation + NVIDIA backing",
        "terafab_relationship": "Clean-hydrogen catalyst & life-science experimental throughput",
        "capital_path": "USD 550M raised (>USD 1.3B val Oct 2025; Bloomberg reported USD 2B talks @ USD 8.5B val Jun 2026)",
        "asi_survival": "High — owns physical experimental throughput rather than purely speculative structural outputs",
        "created_at": "2026-12-01",
    },
    {
        "id": "comp_coreweave_neocloud",
        "name": "CoreWeave (CRWV)",
        "domain": "dom_sovereign_compute_energy",
        "vision": "Deploy leveraged specialized GPU neocloud infrastructure backed by hyperscaler take-or-pay contracts.",
        "infrastructure_layer": "Leveraged Hyperscale GPU Cloud & Colocation",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "USD 132.5B backlog & early Vera Rubin NVL72 bring-up, offset by extreme debt leverage",
        "founder_leverage": "Early NVIDIA allocation access & Meta take-or-pay credit wrapping",
        "terafab_relationship": "Early CoreWeave clusters running Rubin NVL72 infrastructure",
        "capital_path": "Public CRWV: USD 46.9B debt, USD 846M Q3 interest, 5Y CDS 1,314-1,534 bps; launched Nov 30 USD 4.3B Meta-backed term loan @ SOFR+325 bps",
        "asi_survival": "Stressed — vulnerable to GPU rental deflation vs high fixed debt service",
        "created_at": "2026-12-01",
    },
]

NEW_PREDICTIONS: List[Dict[str, Any]] = [
    {
        "id": "pred_neocloud_distressed_restructuring_2027",
        "claim": "At least one leveraged AI neocloud or data-center SPV with >USD 5B in debt/lease obligations executes a distressed exchange, covenant restructuring, or Chapter 11 filing by end-2027.",
        "domain": "dom_sovereign_compute_energy",
        "confidence": 0.64,
        "timeframe": "2027",
        "evidence_for": json.dumps([
            "Bank of England Nov 26 FSR flagged >USD 4T AI buildout web & >USD 305B 2026 AI debt",
            "CoreWeave 5Y CDS surged 1,314-1,534 bps forcing Meta credit-wrapped USD 4.3B loan; Oracle 5Y CDS >350 bps",
        ]),
        "evidence_against": json.dumps([
            "Hyperscaler balance sheets stepping in with take-or-pay wraps can bridge near-term maturities",
        ]),
        "resolved": False,
        "resolution": "Pending 2027 neocloud debt restructuring & court/rating-agency filings.",
        "resolution_date": "2027-12-31",
        "created_at": "2026-12-01",
    },
    {
        "id": "pred_tsmc_a16_bypass_a14_intel_emib_2028",
        "claim": "Over 60% of TSMC leading-edge sub-2nm logic tape-outs bypass A16 (moving N2P/N2U -> A14) while Intel 18A/14A + EMIB captures >=2 Tier-1 hyperscaler/fabless customer wins by mid-2028.",
        "domain": "dom_semiconductor_foundry_economics_highna",
        "confidence": 0.71,
        "timeframe": "2027-2028",
        "evidence_for": json.dumps([
            "TSMC Munich Nov 24 declared A14 design-ready while most mainstream chipmakers bypass A16",
            "Intel 18A reached 70% yield + Microsoft public EMIB commitment (Nov 19, 2026) & 14A PDK 0.9 shipped",
        ]),
        "evidence_against": json.dumps([
            "NVIDIA/niche HPC accelerators could still adopt A16 Super Power Rail if power delivery demands spike",
        ]),
        "resolved": False,
        "resolution": "Pending TSMC 1H 2028 wafer mix & Intel external foundry announcements.",
        "resolution_date": "2028-06-30",
        "created_at": "2026-12-01",
    },
    {
        "id": "pred_ornn_h100_forward_below_185_2028",
        "claim": "Polymarket's Ornn-indexed 30-day average H100 on-demand rental rate drops below USD 1.85/hr by Dec 31, 2028 as Vera Rubin NVL72, Google TPU v8, and AWS Trainium3 scale.",
        "domain": "dom_sovereign_compute_energy",
        "confidence": 0.66,
        "timeframe": "2027-2028",
        "evidence_for": json.dumps([
            "Late-Nov 2026 Ornn/Polymarket forward curve slopes H100 ~USD 3.00-3.25/hr toward ~USD 2.16/hr by 2028",
            "Epoch AI measured 49%/yr chip perf/USD gains & Rubin R100 (~USD 20B Q3 ramp) accelerates Hopper obsolescence",
        ]),
        "evidence_against": json.dumps([
            "HBM3e/4 scarcity and neocloud credit rationing kept Oct-Nov 2026 spot rates resilient (USD 3.08-4.20/hr)",
        ]),
        "resolved": False,
        "resolution": "Pending Ornn GPU Index 30-day average settlement through Dec 31, 2028.",
        "resolution_date": "2028-12-31",
        "created_at": "2026-12-01",
    },
    {
        "id": "pred_us_state_dc_moratorium_five_states_2027",
        "claim": "At least 5 U.S. states or major RTO tariffs enforce binding large-load (>=50 MW) data center permitting moratoriums, mandatory ride-through penalties, or BYONC rules by end-2027.",
        "domain": "dom_supercritical_egs_smr_campuses",
        "confidence": 0.84,
        "timeframe": "2027",
        "evidence_for": json.dumps([
            "NY EO 62 (1-yr 50 MW+ pause), Wisconsin county moratoriums, Coweta County GA Jan 12 USD 17B referendum",
            "PJM Nov 16 Fast Energization & Large Load Ride-Through (ER27-522-000) filings after Jul 22 4GW trip",
        ]),
        "evidence_against": json.dumps([
            "Federal preemption / EO 14434 industrial-policy overrides could relax state permitting freezes",
        ]),
        "resolved": False,
        "resolution": "Pending state executive/statutory moratorium & FERC RTO tariff orders through Dec 31, 2027.",
        "resolution_date": "2027-12-31",
        "created_at": "2026-12-01",
    },
    {
        "id": "pred_western_humanoid_external_sales_below_5k_2027",
        "claim": "External unit sales of Western general-purpose humanoids remain below 5,000 non-teleoperated units/yr through 2027 while China holds >=75% of global annual volume.",
        "domain": "dom_embodied_physical_ai",
        "confidence": 0.78,
        "timeframe": "2027",
        "evidence_for": json.dumps([
            "China held 90%-95%+ of H1 2026 ~22k-25k shipments (AgiBot, Unitree, UBTECH Walker S3)",
            "Tesla pushed Optimus external sales to late 2027; Figure BMW pilot was 2 units; 1X NEO depends on human teleop",
        ]),
        "evidence_against": json.dumps([
            "Rapid Agility Digit 5 (SPAC USD 465M) or BotQ external factory contracts could accelerate late-2027 Western volume",
        ]),
        "resolved": False,
        "resolution": "Pending IDC/Counterpoint FY2027 humanoid shipment breakdown.",
        "resolution_date": "2027-12-31",
        "created_at": "2026-12-01",
    },
    {
        "id": "pred_enterprise_ai_pl_below_25pct_weakly_agi_2027",
        "claim": "Metaculus 'Weakly General AI' median holds <=2027-Q4 (or resolves YES) while Fortune 500 audited >=5% EBIT contribution from GenAI remains below 25% through 2027.",
        "domain": "dom_frontier_ai_reasoning",
        "confidence": 0.74,
        "timeframe": "2027",
        "evidence_for": json.dumps([
            "Metaculus Weakly General AI median compressed to Aug/Sep 2027 while MIT NANDA found 95% pilot failure",
            "McKinsey shows only 6% AI High Performers (>=5% EBIT) and METR Dev RCT found -19% oss dev slowdown",
        ]),
        "evidence_against": json.dumps([
            "Enterprise workflow rebuilds via unified agent harnesses (Antigravity, Copilot Fusion) could jump EBIT faster",
        ]),
        "resolved": False,
        "resolution": "Pending 2027 Metaculus consensus and Fortune 500 audited AI EBIT surveys.",
        "resolution_date": "2027-12-31",
        "created_at": "2026-12-01",
    },
]

NEW_IDEAS: List[Tuple[Dict[str, Any], str]] = [
    (
        {
            "id": "idea_formal_verification_systems_silicon",
            "title": "Formal Compiler & Hardware RTL Verification Pipeline (Lean 4 / C / Rust / Verilog)",
            "domain": "dom_autonomous_ai_scientists_software_swarms",
            "description": (
                "Elastic-cloud verification platform converting AI-generated systems code, grid ride-through firmware, "
                "and ASIC Verilog RTL into machine-checked formal proofs (Harmonic Aristotle & Claude Fable 5.2 lineage), "
                "eliminating subjective model-judge failure and -19% AI-debugging drag."
            ),
            "stage": "Path A High-Signal Wedge / Validated Architecture",
            "first_principles_basis": "Deterministic compiler exit codes eliminate the 20.8%-64% monitor false-negative evasion trap.",
            "assumptions": "Automated proof synthesis costs stay below human senior formal-verification engineer billing rates.",
            "kill_conditions": "Hyperscalers bundle equivalent formal-verifier APIs natively at near-zero marginal price.",
            "physical_bottleneck": "Theorem-prover branching explosion on large hardware RTL and asynchronous distributed protocols.",
            "infrastructure_layer": "High-Assurance Software & Silicon Verification Tooling",
            "asi_survival_score": 9.5,
            "capital_required": "Elastic cloud compute + Lean 4/SymbiYosys tooling (>60% GM SaaS model)",
            "timeline_to_revenue": "3-6 months post-MVP build",
            "moat_type": "Verified Counterexample & Lemma Corpus + Compiler-Grounded Pipelines",
            "created_at": "2026-12-01T00:00:00Z",
        },
        "vec_cowos_reticle_stitching",
    ),
    (
        {
            "id": "idea_agent_payment_guardrail_middleware",
            "title": "Scoped-Cap Agentic Payment & Sandbox Guardrail Middleware (x402 / Stripe SPT / AP4M)",
            "domain": "dom_autonomous_financial_rails",
            "description": (
                "Cloud security & spending-cap enforcement layer sitting between autonomous agents and x402 / Stripe MPP / "
                "Mastercard AP4M rails, closing V12's 25 SDK uncapped wallet-drain flaws and preventing PixelLeak / SSRF lateral escapes."
            ),
            "stage": "Path A Candidate Architecture (Post-Boards Evaluation)",
            "first_principles_basis": "Autonomous commerce (4.19M Oct x402 tx + Stripe/Mastercard rollouts) requires deterministic spending caps outside untrusted LLM context.",
            "assumptions": "Agent commerce volume scales past USD 250M+ annualized run rate as enterprise buyers demand cryptographically enforced budgets.",
            "kill_conditions": "Stripe SPT and Mastercard AP4M absorb policy enforcement completely inside zero-markup SDK defaults.",
            "physical_bottleneck": "Sub-50ms policy verification & signature validation before HTTP 402 auto-settlement.",
            "infrastructure_layer": "Agentic Commerce Security & Policy Rails",
            "asi_survival_score": 8.9,
            "capital_required": "Bootstrapped elastic cloud SaaS (>65% gross margin)",
            "timeline_to_revenue": "2-4 months",
            "moat_type": "Multi-Rail Policy Ledger Across x402 / MPP / AP2 / Card Scopes",
            "created_at": "2026-12-01T00:00:00Z",
        },
        "vec_3",
    ),
]


# ---------------------------------------------------------------------------
# 4. Execution Orchestrator
# ---------------------------------------------------------------------------


def apply_nov2026_upgrade(conn: kuzu.Connection) -> Dict[str, Any]:
    """Execute idempotent Nov–Dec 2026 reconciliations, cleanups, and additions."""
    counts = {
        "tech_updated": 0,
        "domain_updated": 0,
        "company_updated": 0,
        "knowledge_updated": 0,
        "idea_updated": 0,
        "physics_updated": 0,
        "decision_updated": 0,
        "memory_updated": 0,
        "prediction_updated": 0,
        "nov28_nodes": 0,
        "new_knowledge_episodes": 0,
        "new_companies": 0,
        "new_predictions": 0,
        "new_ideas": 0,
        "edges_created": 0,
    }

    for tid, fields in TECH_UPDATES.items():
        if set_node_fields(conn, "Technology", "id", tid, fields):
            counts["tech_updated"] += 1

    for did, fields in DOMAIN_UPDATES.items():
        if set_node_fields(conn, "Domain", "id", did, fields):
            counts["domain_updated"] += 1

    for cid, fields in COMPANY_UPDATES.items():
        if set_node_fields(conn, "Company", "id", cid, fields):
            counts["company_updated"] += 1

    for kid, fields in KNOWLEDGE_UPDATES.items():
        if set_node_fields(conn, "KnowledgeEpisode", "id", kid, fields):
            counts["knowledge_updated"] += 1

    for iid, fields in IDEA_UPDATES.items():
        if set_node_fields(conn, "Idea", "id", iid, fields):
            counts["idea_updated"] += 1

    for pid, fields in PHYSICS_UPDATES.items():
        if set_node_fields(conn, "PhysicsConstraint", "id", pid, fields):
            counts["physics_updated"] += 1

    for dec_id, fields in DECISION_UPDATES.items():
        if set_node_fields(conn, "Decision", "id", dec_id, fields):
            counts["decision_updated"] += 1

    for mem_id, fields in MEMORY_UPDATES.items():
        if set_node_fields(conn, "Memory", "id", mem_id, fields):
            counts["memory_updated"] += 1

    for pred_id, fields in PREDICTION_UPDATES.items():
        if set_node_fields(conn, "Prediction", "id", pred_id, fields):
            counts["prediction_updated"] += 1

    # Persist Nov 28 Path A nodes cleanly
    upsert_node(conn, "Decision", "id", NOV28_DECISION)
    upsert_node(conn, "Memory", "id", NOV28_MEMORY)
    upsert_node(conn, "Startup", "name", NOV28_STARTUP)
    upsert_node(conn, "Idea", "id", NOV28_IDEA)
    counts["nov28_nodes"] = 4
    if ensure_edge(conn, "Founder", "name", "Operator", "FOUNDER_DRIVES", "Startup", "name", NOV28_STARTUP["name"]):
        counts["edges_created"] += 1
    if ensure_edge(conn, "Idea", "id", NOV28_IDEA["id"], "BELONGS_TO", "Domain", "id", NOV28_IDEA["domain"]):
        counts["edges_created"] += 1
    if ensure_edge(conn, "Idea", "id", NOV28_IDEA["id"], "PART_OF", "MonopolyVector", "id", "vec_orbital_thermal"):
        counts["edges_created"] += 1

    # Add Nov 2026 KnowledgeEpisodes
    for ep in NEW_KNOWLEDGE_EPISODES:
        if upsert_node(conn, "KnowledgeEpisode", "id", ep) == "created":
            counts["new_knowledge_episodes"] += 1

    # Add Nov 2026 Companies + COMP_IN_DOMAIN edges
    for raw_comp in NEW_COMPANIES:
        comp = {k: v for k, v in raw_comp.items() if v is not None}
        if upsert_node(conn, "Company", "id", comp) == "created":
            counts["new_companies"] += 1
        if ensure_edge(conn, "Company", "id", comp["id"], "COMP_IN_DOMAIN", "Domain", "id", comp["domain"]):
            counts["edges_created"] += 1

    # Add Nov 2026 Predictions + PRED_IN_DOMAIN edges
    for pred in NEW_PREDICTIONS:
        if upsert_node(conn, "Prediction", "id", pred) == "created":
            counts["new_predictions"] += 1
        if ensure_edge(conn, "Prediction", "id", pred["id"], "PRED_IN_DOMAIN", "Domain", "id", pred["domain"]):
            counts["edges_created"] += 1

    # Add Nov 2026 Ideas + BELONGS_TO + PART_OF edges
    for idea, vec_id in NEW_IDEAS:
        if upsert_node(conn, "Idea", "id", idea) == "created":
            counts["new_ideas"] += 1
        if ensure_edge(conn, "Idea", "id", idea["id"], "BELONGS_TO", "Domain", "id", idea["domain"]):
            counts["edges_created"] += 1
        if ensure_edge(conn, "Idea", "id", idea["id"], "PART_OF", "MonopolyVector", "id", vec_id):
            counts["edges_created"] += 1

    conn.execute("CHECKPOINT;")
    return counts


def prepare_staging_copy(src_db: Path, dst_db: Path) -> None:
    """Safely snapshot src_db (+ .wal if present) to dst_db for lock-free staged execution."""
    if not src_db.exists():
        raise FileNotFoundError(f"Source database not found: {src_db}")
    dst_db.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_db, dst_db)
    src_wal = Path(f"{src_db}.wal")
    dst_wal = Path(f"{dst_db}.wal")
    if src_wal.exists():
        shutil.copy2(src_wal, dst_wal)
    elif dst_wal.exists():
        dst_wal.unlink()


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sync Nov–Dec 2026 verified AI/deep-tech updates into KùzuDB (staged safely by default)."
    )
    parser.add_argument(
        "--db-path",
        type=Path,
        default=DEFAULT_STAGING_DB,
        help="Target KùzuDB database file (default: asi_graph_db.staging).",
    )
    parser.add_argument(
        "--copy-from",
        type=Path,
        default=None,
        help="Optional source DB to snapshot into --db-path before running upgrades (e.g., asi_graph_db).",
    )
    parser.add_argument(
        "--stats-out",
        type=Path,
        default=DEFAULT_STATS_OUT,
        help="Output JSON path for full 26-node/31-rel table stats (default: db_stats.staging.json).",
    )
    parser.add_argument(
        "--skip-nonempty-check",
        action="store_true",
        help="Skip assertion that all 26 node & 31 rel tables are non-empty (useful for minimal unit-test DBs).",
    )
    return parser.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    if args.copy_from is not None:
        if args.copy_from.resolve() == args.db_path.resolve():
            raise ValueError("--copy-from cannot equal --db-path")
        prepare_staging_copy(args.copy_from, args.db_path)

    db = kuzu.Database(str(args.db_path), read_only=False)
    conn = kuzu.Connection(db)
    try:
        counts = apply_nov2026_upgrade(conn)
        stats = validate_graph_invariants(conn, check_nonempty=not args.skip_nonempty_check)
    finally:
        del conn
        del db

    if args.stats_out:
        args.stats_out.write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({"counts": counts, "total_nodes": stats["total_nodes"], "total_relationships": stats["total_relationships"]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
