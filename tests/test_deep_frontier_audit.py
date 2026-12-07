"""Unit tests for Wave 8 Frontier Expansion, Reports 40-43, and Full Knowledge Graph Audit.

Validates:
1. Wave 8 seed data integrity, schema compliance, and specific entity completeness.
2. Reports 40, 41, 42, and 43 empirical accuracy and high-signal content preservation.
3. KùzuDB database stats inventory and graph completeness.
"""

import json
from pathlib import Path
import pytest

from future.graph.seed_wave8 import (
    COMPANIES,
    TECHNOLOGIES,
    PREDICTIONS,
    PHYSICS_CONSTRAINTS,
    RESOURCE_NODES,
    ASI_SCENARIOS,
    RELATIONSHIPS_WAVE8,
)

REPORTS_DIR = Path("./docs/reports")
STATS_PATH = Path("./db_stats.json")

# =============================================================================
# 1. WAVE 8 SEED INTEGRITY TESTS
# =============================================================================

def test_wave8_companies_integrity():
    """Verify Wave 8 companies have all required schema properties and non-empty values."""
    assert len(COMPANIES) == 10
    company_ids = {c["id"] for c in COMPANIES}

    expected_ids = [
        "comp_pjm_interconnection",
        "comp_ercot_texas",
        "comp_talen_susquehanna",
        "comp_dominion_loudoun",
        "comp_asml_high_na",
        "comp_tsmc_cowos",
        "comp_intel_foundry_18a",
        "comp_vllm_sglang_consortium",
        "comp_qwen_alibaba_cloud",
        "comp_scale_ai_defense",
    ]
    for cid in expected_ids:
        assert cid in company_ids, f"Missing Wave 8 company: {cid}"

    required_fields = [
        "id", "name", "domain", "vision", "infrastructure_layer",
        "monopoly_vector", "moat_type", "founder_leverage",
        "terafab_relationship", "capital_path", "asi_survival", "created_at"
    ]
    for c in COMPANIES:
        for f in required_fields:
            assert f in c, f"Company {c.get('id')} missing field: {f}"
            assert c[f] != "", f"Company {c.get('id')} has empty field: {f}"


def test_wave8_technologies_integrity():
    """Verify Wave 8 technologies conform to schema and include key paradigms."""
    assert len(TECHNOLOGIES) == 10
    tech_ids = {t["id"] for t in TECHNOLOGIES}

    expected_techs = [
        "tech_gaa_nanosheet_2nm",
        "tech_powervia_backside_power",
        "tech_high_na_euv_litho",
        "tech_cowos_l_packaging",
        "tech_hbm4_16high_logic_base",
        "tech_radix_attention_kv_reuse",
        "tech_paged_attention_continuous_batch",
        "tech_fp8_speculative_decoding",
        "tech_btm_nuclear_co_location",
        "tech_pjm_reliability_backstop",
    ]
    for tid in expected_techs:
        assert tid in tech_ids, f"Missing Wave 8 technology: {tid}"

    required_fields = [
        "id", "name", "domain", "trl", "description", "physical_bottleneck",
        "capital_bottleneck", "when_mature", "who_owns_it", "opportunity_gap", "asi_acceleration"
    ]
    for t in TECHNOLOGIES:
        for f in required_fields:
            assert f in t, f"Technology {t.get('id')} missing field: {f}"
            assert t[f] != "", f"Technology {t.get('id')} has empty field: {f}"
        assert 1 <= t["trl"] <= 9, f"TRL out of bounds for {t.get('id')}: {t['trl']}"
        # Ensure vision is NOT in technology (violates DB schema)
        assert "vision" not in t, f"Technology {t.get('id')} contains invalid vision field"


def test_wave8_predictions_integrity():
    """Verify Wave 8 empirical predictions include all tested frontier claims."""
    assert len(PREDICTIONS) == 6
    pred_ids = {p["id"] for p in PREDICTIONS}

    expected_preds = [
        "pred_pjm_capacity_price_329",
        "pred_tsmc_n2_100k_wpm",
        "pred_api_pricing_sub_dollar",
        "pred_ercot_phantom_queue_purge",
        "pred_self_host_crossover_15m",
        "pred_intel_18a_commercial_parity",
    ]
    for pid in expected_preds:
        assert pid in pred_ids, f"Missing Wave 8 prediction: {pid}"

    required_fields = [
        "id", "claim", "domain", "confidence", "timeframe",
        "evidence_for", "evidence_against", "resolved", "resolution", "created_at"
    ]
    for p in PREDICTIONS:
        for f in required_fields:
            assert f in p, f"Prediction {p.get('id')} missing field: {f}"
        assert 0.0 <= p["confidence"] <= 1.0, f"Confidence score invalid for {p.get('id')}"


def test_wave8_physics_constraints_integrity():
    """Verify Wave 8 physics constraints articulate hard boundary conditions."""
    assert len(PHYSICS_CONSTRAINTS) == 5
    phys_ids = {pc["id"] for pc in PHYSICS_CONSTRAINTS}

    expected_constraints = [
        "phys_high_na_depth_of_focus",
        "phys_cowos_cte_mismatch",
        "phys_500kv_conductor_thermal_sag",
        "phys_evaporative_water_chiller_loss",
        "phys_radix_tree_gpu_vram_limit",
    ]
    for cid in expected_constraints:
        assert cid in phys_ids, f"Missing physics constraint: {cid}"

    required_fields = ["id", "constraint_name", "domain", "law", "current_limit", "theoretical_limit", "gap_opportunity"]
    for pc in PHYSICS_CONSTRAINTS:
        for f in required_fields:
            assert f in pc, f"Physics constraint {pc.get('id')} missing field: {f}"
            assert pc[f] != "", f"Physics constraint {pc.get('id')} has empty field: {f}"


def test_wave8_resource_nodes_integrity():
    """Verify Wave 8 resource nodes represent physical chokepoints."""
    assert len(RESOURCE_NODES) == 5
    res_ids = {r["id"] for r in RESOURCE_NODES}

    expected_resources = [
        "res_500kv_substation_bays",
        "res_cowos_packaging_slots",
        "res_055na_anamorphic_masks",
        "res_pjm_capacity_rights",
        "res_hbm4_sk_hynix_wafers",
    ]
    for rid in expected_resources:
        assert rid in res_ids, f"Missing resource node: {rid}"

    required_fields = ["id", "name", "type", "why_scarce", "current_controller", "access_path", "value_2040"]
    for r in RESOURCE_NODES:
        for f in required_fields:
            assert f in r, f"Resource {r.get('id')} missing field: {f}"


def test_wave8_asi_scenarios_integrity():
    """Verify Wave 8 civilizational scenarios have rigorous probabilities and profiles."""
    assert len(ASI_SCENARIOS) == 3
    scen_ids = {s["id"] for s in ASI_SCENARIOS}

    expected_scenarios = [
        "scen_closed_lab_margin_collapse",
        "scen_nuclear_colocation_regulatory_block",
        "scen_2nm_foundry_monopoly_lock",
    ]
    for sid in expected_scenarios:
        assert sid in scen_ids, f"Missing scenario: {sid}"

    required_fields = [
        "id", "world", "trigger", "probability", "timeline",
        "impact_on_labor", "impact_on_capital", "impact_on_humanity",
        "winners", "losers", "recommended_position"
    ]
    for s in ASI_SCENARIOS:
        for f in required_fields:
            assert f in s, f"Scenario {s.get('id')} missing field: {f}"
        assert 0.0 <= s["probability"] <= 1.0, f"Probability out of range for {s.get('id')}"


def test_wave8_relationships_integrity():
    """Verify Wave 8 relationships structure."""
    assert len(RELATIONSHIPS_WAVE8) >= 40
    valid_entity_types = {"Company", "Technology", "Domain", "Prediction", "ResourceNode", "PhysicsConstraint", "ASIScenario"}
    for rel in RELATIONSHIPS_WAVE8:
        assert len(rel) == 4, f"Malformed relationship tuple: {rel}"
        from_id, to_id, from_type, to_type = rel
        assert from_id != "" and to_id != ""
        assert from_type in valid_entity_types
        assert to_type in valid_entity_types


# =============================================================================
# 2. REPORTS 40-43 EMPIRICAL ACCURACY & CANON TESTS
# =============================================================================

def test_reports_40_to_43_existence():
    """Ensure all gap reports exist, have substantive content, and correct headers."""
    expected_reports = [
        ("REPORT_40_Frontier_AI_Capital_Private_Term_Sheets_CapEx.md", 6000),
        ("REPORT_41_Advanced_Semiconductor_Foundry_Economics_Yields_Packaging.md", 6000),
        ("REPORT_42_The_Hyperscaler_Grid_War_Micro_Zoning_Water_Rights_PJM_ERCOT.md", 6000),
        ("REPORT_43_The_Open_Weight_Frontier_Distillation_Inference_Economics.md", 5000),
    ]
    for filename, min_bytes in expected_reports:
        file_path = REPORTS_DIR / filename
        assert file_path.exists(), f"Report missing: {filename}"
        assert file_path.stat().st_size >= min_bytes, f"Report {filename} too small ({file_path.stat().st_size} bytes)"


def test_report_40_high_signal_canon():
    """Verify Report 40 contains empirical valuations, tender mechanics, and CapEx ledgers."""
    content = (REPORTS_DIR / "REPORT_40_Frontier_AI_Capital_Private_Term_Sheets_CapEx.md").read_text(encoding="utf-8")
    assert "OpenAI" in content
    assert "Anthropic" in content
    assert "xAI" in content
    assert "$852B" in content or "852" in content
    assert "$1.1T" in content or "1.1T" in content
    assert "CapEx" in content
    assert "Tender Offer" in content or "tender" in content


def test_report_41_high_signal_canon():
    """Verify Report 41 contains TSMC N2, GAA yields, High-NA EUV, and packaging metrics."""
    content = (REPORTS_DIR / "REPORT_41_Advanced_Semiconductor_Foundry_Economics_Yields_Packaging.md").read_text(encoding="utf-8")
    assert "TSMC" in content
    assert "N2" in content
    assert "Gate-All-Around" in content or "GAA" in content
    assert "PowerVia" in content
    assert "High-NA EUV" in content or "EXE:5000" in content
    assert "CoWoS" in content
    assert "$30,000" in content or "30,000" in content


def test_report_42_high_signal_canon():
    """Verify Report 42 contains PJM clearing price, Susquehanna FERC order, and grid queues."""
    content = (REPORTS_DIR / "REPORT_42_The_Hyperscaler_Grid_War_Micro_Zoning_Water_Rights_PJM_ERCOT.md").read_text(encoding="utf-8")
    assert "PJM" in content
    assert "$329.17" in content or "329.17" in content
    assert "Susquehanna" in content
    assert "FERC" in content
    assert "ERCOT" in content
    assert "Loudoun" in content


def test_report_43_high_signal_canon():
    """Verify Report 43 contains vLLM, SGLang, KV cache prefix reuse, and TCO crossover."""
    content = (REPORTS_DIR / "REPORT_43_The_Open_Weight_Frontier_Distillation_Inference_Economics.md").read_text(encoding="utf-8")
    assert "vLLM" in content
    assert "PagedAttention" in content
    assert "SGLang" in content
    assert "RadixAttention" in content
    assert "TCO" in content
    assert "tokens/day" in content or "tokens" in content


# =============================================================================
# 3. KÙZUDB INVENTORY & GRAPH COMPILATION TESTS
# =============================================================================

def test_database_inventory_and_stats():
    """Verify db_stats.json exists and captures the full Wave 1-8 expansion."""
    assert STATS_PATH.exists(), "db_stats.json does not exist"
    stats = json.loads(STATS_PATH.read_text(encoding="utf-8"))

    nodes = stats.get("nodes", {})
    assert nodes.get("Domain", 0) >= 24, f"Expected >= 24 domains, got {nodes.get('Domain')}"
    assert nodes.get("Company", 0) >= 150, f"Expected >= 150 companies, got {nodes.get('Company')}"
    assert nodes.get("Technology", 0) >= 160, f"Expected >= 160 technologies, got {nodes.get('Technology')}"
    assert nodes.get("Prediction", 0) >= 90, f"Expected >= 90 predictions, got {nodes.get('Prediction')}"
    assert nodes.get("PhysicsConstraint", 0) >= 70, f"Expected >= 70 physics constraints, got {nodes.get('PhysicsConstraint')}"
    assert nodes.get("ResourceNode", 0) >= 60, f"Expected >= 60 resource nodes, got {nodes.get('ResourceNode')}"
    assert nodes.get("ASIScenario", 0) >= 28, f"Expected >= 28 scenarios, got {nodes.get('ASIScenario')}"

    # Overall node total check
    total_nodes = sum(v for v in nodes.values() if isinstance(v, int))
    assert total_nodes >= 1050, f"Expected >= 1050 total nodes in KùzuDB, got {total_nodes}"

    # Relationship check
    relationships = stats.get("relationships", {})
    total_rels = sum(v for v in relationships.values() if isinstance(v, int))
    assert total_rels >= 8500, f"Expected >= 8500 relationships, got {total_rels}"
