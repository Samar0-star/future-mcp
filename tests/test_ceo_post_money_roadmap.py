"""Unit tests for Frontier AI CEO Matrix, Musk 2036 Post-Money Thesis & 20-Year Civilizational Roadmap.

Validates:
1. Wave 7 seed data structure, required fields, and entity integrity.
2. Deliverable reports (REPORT_37, REPORT_38, REPORT_39) existence and high-signal canon coverage.
3. KùzuDB schema alignment and entity completeness.
"""

import os
from pathlib import Path
import pytest

from future.graph.seed_wave7 import (
    COMPANIES,
    TECHNOLOGIES,
    PREDICTIONS,
    PHYSICS_CONSTRAINTS,
    RESOURCE_NODES,
    ASI_SCENARIOS,
    RELATIONSHIPS_WAVE7,
)

REPORTS_DIR = Path("./docs/reports")

# =============================================================================
# 1. WAVE 7 SEED INTEGRITY TESTS
# =============================================================================

def test_wave7_companies_integrity():
    """Verify Wave 7 companies have all required schema properties and non-empty values."""
    assert len(COMPANIES) >= 15
    company_ids = {c["id"] for c in COMPANIES}
    
    # Must include core frontier AI labs and key physical players
    assert "comp_openai_stargate" in company_ids
    assert "comp_anthropic_reasoning" in company_ids
    assert "comp_deepseek_mla" in company_ids
    assert "comp_moonshot_kimi" in company_ids
    assert "comp_meta_fair_jepa" in company_ids
    assert "comp_nvidia_physical_ai" in company_ids
    assert "comp_tesla_optimus_fab" in company_ids
    assert "comp_cfs_sparc" in company_ids
    assert "comp_helion_orion" in company_ids

    required_fields = [
        "id", "name", "domain", "vision", "infrastructure_layer",
        "monopoly_vector", "moat_type", "founder_leverage",
        "terafab_relationship", "capital_path", "asi_survival", "created_at"
    ]
    for c in COMPANIES:
        for f in required_fields:
            assert f in c, f"Company {c.get('id')} missing field: {f}"
            assert c[f] != "", f"Company {c.get('id')} has empty field: {f}"

def test_wave7_technologies_integrity():
    """Verify Wave 7 technologies conform to schema and include key paradigms."""
    assert len(TECHNOLOGIES) >= 15
    tech_ids = {t["id"] for t in TECHNOLOGIES}

    assert "tech_test_time_compute_mcts" in tech_ids
    assert "tech_multi_head_latent_attention" in tech_ids
    assert "tech_vjepa_world_models" in tech_ids
    assert "tech_physical_ai_world_foundations" in tech_ids
    assert "tech_pulsed_frc_fusion" in tech_ids
    assert "tech_hts_sparc_tokamak" in tech_ids
    assert "tech_epigenetic_partial_reprogramming" in tech_ids

    required_fields = [
        "id", "name", "domain", "trl", "description", "physical_bottleneck",
        "capital_bottleneck", "when_mature", "who_owns_it", "opportunity_gap", "asi_acceleration"
    ]
    for t in TECHNOLOGIES:
        for f in required_fields:
            assert f in t, f"Technology {t.get('id')} missing field: {f}"
            assert t[f] != "", f"Technology {t.get('id')} has empty field: {f}"
        assert 1 <= t["trl"] <= 9, f"TRL out of bounds for {t.get('id')}: {t['trl']}"

def test_wave7_predictions_integrity():
    """Verify Wave 7 empirical predictions include all tested CEO claims."""
    assert len(PREDICTIONS) >= 12
    pred_ids = {p["id"] for p in PREDICTIONS}

    assert "pred_altman_agi_2026" in pred_ids
    assert "pred_amodei_country_geniuses_2027" in pred_ids
    assert "pred_musk_post_money_2036" in pred_ids
    assert "pred_hassabis_jagged_agi_2028" in pred_ids
    assert "pred_legg_50pct_2028" in pred_ids
    assert "pred_lecun_llm_deadend" in pred_ids
    assert "pred_huang_10000x_inference" in pred_ids
    assert "pred_khosla_positional_scarcity" in pred_ids
    assert "pred_acemoglu_power_concentration" in pred_ids

    for p in PREDICTIONS:
        assert 0.0 <= p["confidence"] <= 1.0
        assert p["claim"] != ""
        assert p["timeframe"] != ""

def test_wave7_physics_constraints_integrity():
    """Verify PhysicsConstraint nodes map actual physical laws and thermodynamic boundaries."""
    assert len(PHYSICS_CONSTRAINTS) >= 8
    phys_ids = {p["id"] for p in PHYSICS_CONSTRAINTS}

    assert "phys_autoregressive_drift" in phys_ids
    assert "phys_landauer_dissipation_limit" in phys_ids
    assert "phys_heat_flux_silicon_die" in phys_ids
    assert "phys_lawson_triple_product_fusion" in phys_ids

    for p in PHYSICS_CONSTRAINTS:
        assert p["law"] != ""
        assert p["current_limit"] != ""
        assert p["theoretical_limit"] != ""

def test_wave7_resource_nodes_integrity():
    """Verify ResourceNode includes the 4 Hard Currencies of the post-labor world."""
    assert len(RESOURCE_NODES) >= 6
    res_ids = {r["id"] for r in RESOURCE_NODES}

    # 4 Hard Currencies
    assert "res_firm_baseload_megawatts" in res_ids
    assert "res_exaflops_coherent_compute" in res_ids
    assert "res_prime_spatial_territory" in res_ids
    assert "res_heavy_rare_earth_alloys" in res_ids

    for r in RESOURCE_NODES:
        assert r["type"] != ""
        assert r["why_scarce"] != ""
        assert r["value_2040"] != ""

def test_wave7_scenarios_and_relationships():
    """Verify ASI scenarios and cross-domain relationships are properly structured."""
    assert len(ASI_SCENARIOS) >= 4
    scen_ids = {s["id"] for s in ASI_SCENARIOS}
    assert "scen_post_labor_abundance_2036" in scen_ids
    assert "scen_oligarchic_positional_capture" in scen_ids
    assert "scen_sovereign_tri_stack_cold_war" in scen_ids
    assert "scen_biological_longevity_singularity" in scen_ids

    assert len(RELATIONSHIPS_WAVE7) >= 40
    for from_id, to_id, from_type, to_type in RELATIONSHIPS_WAVE7:
        assert from_id != "" and to_id != ""
        assert from_type in ["Company", "Technology", "Prediction", "ResourceNode", "ASIScenario", "PhysicsConstraint"]
        assert to_type in ["Domain", "Technology", "Company"]

# =============================================================================
# 2. DELIVERABLE REPORTS COVERAGE & HIGH-SIGNAL AUDIT
# =============================================================================

def test_report_37_civilizational_trajectory():
    """Verify REPORT_37 covers 2026-2046 across all three distinct phases."""
    path = REPORTS_DIR / "REPORT_37_Ten_to_Twenty_Year_Civilizational_Trajectory_2036_2046.md"
    assert path.exists(), "REPORT_37 file missing"
    content = path.read_text(encoding="utf-8")
    assert len(content) > 10000, "REPORT_37 content is too short"
    
    # Check key concepts and milestones
    assert "Phase 1: The Transition & Disruption Window (2026–2030)" in content or "PHASE 1" in content
    assert "Phase 2: The Acceleration & Post-Labor Inflection (2030–2035)" in content or "PHASE 2" in content
    assert "Phase 3: The Post-Biological & Abundance Horizon (2035–2046)" in content or "PHASE 3" in content
    assert "Test-Time Compute" in content
    assert "Behind-the-Meter" in content or "BTM" in content
    assert "Recursive Self-Improvement" in content or "RSI" in content
    assert "Epigenetic Rejuvenation" in content or "Longevity Escape Velocity" in content
    assert "Sovereign Tri-Stack" in content
    assert "Musk 2036" in content or "Post-Money" in content

def test_report_38_musk_abundance_thesis():
    """Verify REPORT_38 provides comprehensive deconstruction of Musk's 2036 thesis."""
    path = REPORTS_DIR / "REPORT_38_Deconstruction_Musk_2036_Post_Money_Abundance_Thesis.md"
    assert path.exists(), "REPORT_38 file missing"
    content = path.read_text(encoding="utf-8")
    assert len(content) > 12000, "REPORT_38 content is too short"

    # Check key quotes & sources
    assert "Milken Institute" in content
    assert "VivaTech" in content
    assert "Universal High Income" in content or "UHI" in content
    assert "information database for labor allocation" in content or "labor allocation" in content
    
    # Check economic & physical counter-arguments
    assert "Vinod Khosla" in content
    assert "positional goods" in content or "Fred Hirsch" in content
    assert "Daron Acemoglu" in content or "Simon Johnson" in content
    assert "William Nordhaus" in content or "Nordhaus" in content
    
    # Check the 4 Hard Currencies
    assert "GIGAWATTS" in content or "Gigawatts" in content
    assert "EXAFLOPS" in content or "Exaflops" in content
    assert "TERRITORY" in content or "Topological" in content
    assert "ELEMENTS" in content or "Dysprosium" in content

def test_report_39_frontier_ai_ceo_matrix():
    """Verify REPORT_39 covers all 9 key leaders with verified architectures and timelines."""
    path = REPORTS_DIR / "REPORT_39_Frontier_AI_CEO_Consensus_Matrix_AGI_Scaling.md"
    assert path.exists(), "REPORT_39 file missing"
    content = path.read_text(encoding="utf-8")
    assert len(content) > 12000, "REPORT_39 content is too short"

    # All 9 leaders must be analyzed
    leaders = [
        "Sam Altman",
        "Dario Amodei",
        "Demis Hassabis",
        "Shane Legg",
        "Yann LeCun",
        "Jensen Huang",
        "Mark Zuckerberg",
        "Liang Wenfeng",
        "Yang Zhilin",
    ]
    for leader in leaders:
        assert leader in content, f"Leader {leader} missing in REPORT_39"

    # Key technical terms
    assert "o1" in content or "o3" in content
    assert "Machines of Loving Grace" in content
    assert "jagged frontier" in content or "jagged intelligence" in content
    assert "V-JEPA" in content
    assert "10,000x" in content or "Physical AI" in content
    assert "Multi-Head Latent Attention" in content or "MLA" in content
    assert "Kimi Delta Attention" in content or "KDA" in content

