"""Unit tests for Part 2 Frontier Expansion Seeders (Waves 5 & 6) and Reports."""

from pathlib import Path
import pytest

from future.graph.seed_wave5 import (
    COMPANIES as W5_COMPANIES,
    TECHNOLOGIES as W5_TECHS,
    PREDICTIONS as W5_PREDS,
    PHYSICS_CONSTRAINTS as W5_PHYSICS,
    RESOURCE_NODES as W5_RESOURCES,
    ASI_SCENARIOS as W5_SCENARIOS,
)
from future.graph.seed_wave6 import (
    COMPANIES as W6_COMPANIES,
    TECHNOLOGIES as W6_TECHS,
    PREDICTIONS as W6_PREDS,
    PHYSICS_CONSTRAINTS as W6_PHYSICS,
    RESOURCE_NODES as W6_RESOURCES,
    ASI_SCENARIOS as W6_SCENARIOS,
)
from future.graph.seed_relationships_part2 import (
    COMPANY_TECH_LINKS_PART2,
    TECH_DEPENDENCY_LINKS_PART2,
    PHYSICS_TECH_LINKS_PART2,
    SCENARIO_COMPANY_LINKS_PART2,
    RESOURCE_DOMAIN_LINKS,
    DOMAIN_NAME_MAP_PART2,
)

REPORTS_DIR = Path(__file__).resolve().parent.parent / "docs" / "reports"


def test_wave5_entities_structure():
    """Verify Wave 5 entity counts and schema compliance."""
    assert len(W5_COMPANIES) == 28
    assert len(W5_TECHS) == 18
    assert len(W5_PREDS) >= 12
    assert len(W5_PHYSICS) == 8
    assert len(W5_RESOURCES) == 8
    assert len(W5_SCENARIOS) == 3

    for comp in W5_COMPANIES:
        assert comp["id"].startswith("comp_")
        assert len(comp["name"]) > 0
        assert len(comp["domain"]) > 0
        assert len(comp["capital_path"]) > 0
        assert "vision" in comp

    for tech in W5_TECHS:
        assert tech["id"].startswith("tech_")
        assert len(tech["name"]) > 0
        assert "who_owns_it" in tech
        assert len(tech["physical_bottleneck"]) > 0

    for pred in W5_PREDS:
        assert pred["id"].startswith("pred_")
        assert len(pred["claim"]) > 0
        assert 0.0 < pred["confidence"] <= 1.0
        assert len(pred["timeframe"]) > 0

    for phys in W5_PHYSICS:
        assert phys["id"].startswith("phys_")
        assert len(phys["constraint_name"]) > 0
        assert len(phys["law"]) > 0

    for res in W5_RESOURCES:
        assert res["id"].startswith("res_")
        assert len(res["name"]) > 0
        assert len(res["why_scarce"]) > 0

    for scen in W5_SCENARIOS:
        assert scen["id"].startswith("asi_")
        assert len(scen["world"]) > 0
        assert len(scen["impact_on_labor"]) > 0


def test_wave6_entities_structure():
    """Verify Wave 6 entity counts and schema compliance."""
    assert len(W6_COMPANIES) == 26
    assert len(W6_TECHS) == 20
    assert len(W6_PREDS) >= 12
    assert len(W6_PHYSICS) == 8
    assert len(W6_RESOURCES) == 8
    assert len(W6_SCENARIOS) == 4

    for comp in W6_COMPANIES:
        assert comp["id"].startswith("comp_")
        assert len(comp["name"]) > 0
        assert len(comp["domain"]) > 0
        assert len(comp["capital_path"]) > 0
        assert "vision" in comp

    for tech in W6_TECHS:
        assert tech["id"].startswith("tech_")
        assert len(tech["name"]) > 0
        assert "who_owns_it" in tech
        assert len(tech["physical_bottleneck"]) > 0

    for pred in W6_PREDS:
        assert pred["id"].startswith("pred_")
        assert len(pred["claim"]) > 0
        assert 0.0 < pred["confidence"] <= 1.0
        assert len(pred["timeframe"]) > 0

    for phys in W6_PHYSICS:
        assert phys["id"].startswith("phys_")
        assert len(phys["constraint_name"]) > 0
        assert len(phys["law"]) > 0

    for res in W6_RESOURCES:
        assert res["id"].startswith("res_")
        assert len(res["name"]) > 0
        assert len(res["why_scarce"]) > 0

    for scen in W6_SCENARIOS:
        assert scen["id"].startswith("asi_")
        assert len(scen["world"]) > 0
        assert len(scen["impact_on_labor"]) > 0


def test_part2_relationships_mapping():
    """Verify Part 2 relationship edges and cross-domain links."""
    assert len(COMPANY_TECH_LINKS_PART2) >= 40
    assert len(TECH_DEPENDENCY_LINKS_PART2) >= 12
    assert len(PHYSICS_TECH_LINKS_PART2) >= 18
    assert len(SCENARIO_COMPANY_LINKS_PART2) >= 15
    assert len(RESOURCE_DOMAIN_LINKS) == 16

    # Verify domains
    all_domains = set(DOMAIN_NAME_MAP_PART2.values())
    assert "dom_ai_biology" in all_domains
    assert "dom_smr_nuclear" in all_domains
    assert "dom_geothermal" in all_domains
    assert "dom_space_resources" in all_domains
    assert "dom_agentic_commerce" in all_domains
    assert "dom_ai_regulation" in all_domains
    assert "dom_materials_science" in all_domains
    assert "dom_cellular_agriculture" in all_domains
    assert "dom_synthetic_media" in all_domains


def test_part2_reports_integrity():
    """Verify that all 9 Part 2 reports exist and exceed minimum content size."""
    expected_reports = [
        "REPORT_27_AI_Drug_Discovery_Computational_Biology_2026.md",
        "REPORT_28_Next_Gen_Nuclear_SMRs_Restarts_2026.md",
        "REPORT_29_The_Geothermal_Renaissance_2026.md",
        "REPORT_30_Agentic_Commerce_AI_Financial_Rails_2026.md",
        "REPORT_31_Global_AI_Regulation_Patchwork_2026.md",
        "REPORT_32_Space_Resources_Asteroid_Mining_2026.md",
        "REPORT_33_Room_Temperature_Superconductors_Materials_Science_2026.md",
        "REPORT_34_Cellular_Agriculture_Future_of_Food_2026.md",
        "REPORT_35_Synthetic_Media_Deepfakes_Content_Provenance_2026.md",
        "REPORT_36_Queued_Frontiers_Emerging_Horizons_2026.md",
    ]

    for report_name in expected_reports:
        file_path = REPORTS_DIR / report_name
        assert file_path.exists(), f"Missing report: {report_name}"
        size = file_path.stat().st_size
        assert size > 5000, f"Report {report_name} is too small ({size} bytes)"
        content = file_path.read_text()
        assert "## Executive Summary" in content, f"Report {report_name} missing Executive Summary"
        assert "September 2026" in content, f"Report {report_name} missing September 2026 timestamp"
