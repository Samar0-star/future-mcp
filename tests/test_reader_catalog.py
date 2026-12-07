"""
tests/test_reader_catalog.py
============================
Comprehensive unit tests for the FUTURE OS Reader catalog indexing engine.
Ensures 100% of reports, digests, and core docs are indexed and valid without crash.
"""

import os
import json
import math
import re
from pathlib import Path
import pytest

from scripts.build_reader_catalog import (
    CATEGORIES,
    HIGH_SIGNAL_KEYWORDS,
    sanitize_markdown_text,
    extract_sections,
    extract_summary,
    extract_tags,
    detect_related_reports,
    classify_category,
    parse_document,
    build_search_index,
    build_corpus_statistics,
    run_catalog_build,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = REPO_ROOT / "portal" / "public" / "data"


@pytest.fixture(scope="session", autouse=True)
def run_build():
    """Ensure catalog build runs and produces output files before running tests."""
    total_docs, catalog_size = run_catalog_build(str(REPO_ROOT), str(OUTPUT_DIR))
    assert total_docs >= 140
    assert catalog_size > 1_000_000


def test_generated_files_exist():
    """Verify all four catalog and index artifacts are created on disk."""
    expected_files = [
        OUTPUT_DIR / "reports_catalog.json",
        OUTPUT_DIR / "reports_metadata.json",
        OUTPUT_DIR / "search_index.json",
        OUTPUT_DIR / "stats.json",
    ]
    for file_path in expected_files:
        assert file_path.exists(), f"Missing expected artifact: {file_path}"
        assert file_path.stat().st_size > 0, f"File is empty: {file_path}"


def test_total_document_count_and_composition():
    """Verify sanitized corpus composition (mega synthesis, reports, digests, monographs)."""
    with open(OUTPUT_DIR / "reports_catalog.json", "r", encoding="utf-8") as f:
        catalog = json.load(f)

    assert len(catalog) >= 140

    mega_docs = [d for d in catalog if d["relativePath"].startswith("docs/mega_synthesis/")]
    report_docs = [d for d in catalog if d["relativePath"].startswith("docs/reports/")]
    digest_docs = [d for d in catalog if d["relativePath"].startswith("docs/nightly_digests/")]
    core_docs = [
        d for d in catalog
        if d["relativePath"].startswith("docs/")
        and not d["relativePath"].startswith("docs/reports/")
        and not d["relativePath"].startswith("docs/nightly_digests/")
        and not d["relativePath"].startswith("docs/mega_synthesis/")
    ]

    assert len(mega_docs) == 5, f"Expected 5 mega synthesis docs, got {len(mega_docs)}"
    assert len(report_docs) >= 115, f"Expected >= 115 reports, got {len(report_docs)}"
    assert len(digest_docs) >= 17, f"Expected >= 17 nightly digests, got {len(digest_docs)}"
    assert len(core_docs) >= 3, f"Expected >= 3 monographs, got {len(core_docs)}"

    for md in mega_docs:
        assert md["category"] == "Mega Knowledge Synthesis"
        assert md["type"] == "mega"
        assert len(md["sections"]) > 0


def test_numbered_reports_continuity():
    """Verify reports REPORT_1 through REPORT_113 exist without gaps."""
    with open(OUTPUT_DIR / "reports_catalog.json", "r", encoding="utf-8") as f:
        catalog = json.load(f)

    numbered = [d for d in catalog if d["reportNumber"] is not None]
    assert len(numbered) >= 113

    report_numbers = sorted([d["reportNumber"] for d in numbered])
    for n in range(1, 114):
        assert n in report_numbers, f"Missing REPORT_{n}"

    for doc in numbered:
        assert doc["id"] == f"REPORT_{doc['reportNumber']}"


def test_schema_validity_for_every_document():
    """Verify all required fields exist, have valid types, and adhere to constraints."""
    with open(OUTPUT_DIR / "reports_catalog.json", "r", encoding="utf-8") as f:
        catalog = json.load(f)

    for doc in catalog:
        # id
        assert isinstance(doc["id"], str) and len(doc["id"]) > 0
        # reportNumber
        if doc["reportNumber"] is not None:
            assert isinstance(doc["reportNumber"], int)
            assert 1 <= doc["reportNumber"] <= 125
        # title
        assert isinstance(doc["title"], str) and len(doc["title"]) > 0
        assert not doc["title"].startswith("#")
        # subtitle
        assert doc["subtitle"] is None or (isinstance(doc["subtitle"], str) and len(doc["subtitle"]) > 0)
        # documentId
        assert isinstance(doc["documentId"], str) and len(doc["documentId"]) > 0
        # classification
        assert isinstance(doc["classification"], str) and len(doc["classification"]) > 0
        # date
        assert isinstance(doc["date"], str) and len(doc["date"]) > 0
        # author
        assert isinstance(doc["author"], str) and len(doc["author"]) > 0
        # platform
        assert isinstance(doc["platform"], str) and len(doc["platform"]) > 0
        # category
        assert doc["category"] in CATEGORIES, f"Invalid category: {doc['category']} in {doc['id']}"
        # tags
        assert isinstance(doc["tags"], list) and len(doc["tags"]) >= 1
        for tag in doc["tags"]:
            assert isinstance(tag, str) and len(tag) > 0
        # wordCount
        assert isinstance(doc["wordCount"], int) and doc["wordCount"] > 0
        # readingTimeMinutes
        assert isinstance(doc["readingTimeMinutes"], int)
        expected_reading_time = max(1, math.ceil(doc["wordCount"] / 200))
        assert doc["readingTimeMinutes"] == expected_reading_time
        # summary
        assert isinstance(doc["summary"], str) and len(doc["summary"]) >= 15
        # sections
        assert isinstance(doc["sections"], list)
        for s in doc["sections"]:
            assert "id" in s and isinstance(s["id"], str) and len(s["id"]) > 0
            assert "title" in s and isinstance(s["title"], str) and len(s["title"]) > 0
            assert "level" in s and s["level"] in (2, 3, 4)
        # relatedReportIds
        assert isinstance(doc["relatedReportIds"], list)
        assert doc["id"] not in doc["relatedReportIds"], f"Self-reference detected in {doc['id']}"
        for ref in doc["relatedReportIds"]:
            assert isinstance(ref, str) and (ref.startswith("REPORT_") or ref in [
                "REPORT_DA_VINCI_PREDICTIONS_2026",
                "REPORT_AI_FUTURE_2027_2032_VERIFIED",
                "FOUNDER_SUMMARY_Deep_Tech_Reality",
                "APEX_FOUNDER_MASTERPLAN",
            ])
            num_m = re.match(r"REPORT_(\d+)", ref)
            if num_m:
                assert 1 <= int(num_m.group(1)) <= 113
        # relativePath
        assert isinstance(doc["relativePath"], str)
        full_path = REPO_ROOT / doc["relativePath"]
        assert full_path.exists(), f"Target markdown file missing: {full_path}"
        # content
        assert isinstance(doc["content"], str) and len(doc["content"]) > 0


def test_sanitize_markdown_text():
    """Verify markdown sanitization strips formatting without damaging numbers or underscores."""
    raw = "### High-Density `gSGFET` Nanomesh **Breakthrough** in 2026_10_30 [link](http://test.com)"
    clean = sanitize_markdown_text(raw)
    assert clean == "High-Density gSGFET Nanomesh Breakthrough in 2026_10_30 link"

    # Test italic preservation inside snake_case
    snake = "variable_with_underscores and _italic word_"
    clean_snake = sanitize_markdown_text(snake)
    assert "variable_with_underscores" in clean_snake
    assert "italic word" in clean_snake
    assert "_italic word_" not in clean_snake

    # Test edge cases
    assert sanitize_markdown_text("") == ""
    assert sanitize_markdown_text(None) == ""


def test_extract_sections():
    """Verify heading hierarchy and slug generation in extract_sections."""
    markdown_sample = """
# Main Document Title
## Executive Summary
Some text here.
### Subsection 1.1: Core Thesis
Details on thesis.
### Subsection 1.1: Core Thesis
Duplicate section title testing.
#### Deep Level 4 Detail
Even deeper level.
## Final Horizon
Conclusion.
"""
    sections = extract_sections(markdown_sample)
    assert len(sections) == 5
    assert sections[0] == {"id": "executive-summary", "title": "Executive Summary", "level": 2}
    assert sections[1] == {"id": "subsection-1-1-core-thesis", "title": "Subsection 1.1: Core Thesis", "level": 3}
    # Duplicate heading should have deduplicated slug
    assert sections[2] == {"id": "subsection-1-1-core-thesis-2", "title": "Subsection 1.1: Core Thesis", "level": 3}
    assert sections[3] == {"id": "deep-level-4-detail", "title": "Deep Level 4 Detail", "level": 4}
    assert sections[4] == {"id": "final-horizon", "title": "Final Horizon", "level": 2}


def test_extract_summary_scenarios():
    """Verify extract_summary extracts from Executive Summary or falls back gracefully."""
    # Scenario 1: With explicit Executive Summary
    doc_with_exec = """
# Test Report
**Classification:** Deep Tech
---
## Executive Summary
This is the first sentence of the executive summary. This is the second sentence explaining thermodynamics. This is the third sentence outlining breakthroughs.
## Next Section
"""
    summary = extract_summary(doc_with_exec)
    assert "first sentence of the executive summary" in summary

    # Scenario 2: Without Executive Summary, uses first body paragraph
    doc_without_exec = """
# Another Test
**Author:** Apex
**Date:** 2026
This lead paragraph describes the entire quantum computing architecture and its implications for sovereign security and cryptanalysis.
## Section 1
More info.
"""
    summary2 = extract_summary(doc_without_exec)
    assert "This lead paragraph describes" in summary2


def test_detect_related_reports():
    """Verify cross-reference detection, numerical sorting, and self-reference exclusion."""
    text = """
    See REPORT_16 for energy constraints, Report 98 for liquid metal,
    and REPORT 105 for Ultron specification.
    Do not match Market Report 2025 or Report 9999.
    """
    refs = detect_related_reports(text, current_id="REPORT_16")
    assert "REPORT_16" not in refs  # Exclude current report
    assert "REPORT_98" in refs
    assert "REPORT_105" in refs
    assert "REPORT_2025" not in refs  # Year filtered out
    assert "REPORT_9999" not in refs  # Out of range filtered out
    assert refs == ["REPORT_98", "REPORT_105"]  # Sorted numerically


def test_classify_category_rules():
    """Verify category classification logic across various domains."""
    assert classify_category("docs/nightly_digests/FRONTIER_RADAR_2026_10_30.md", "FRONTIER_RADAR_2026_10_30.md", "Radar", "") == "Nightly Frontier Radar"
    assert classify_category("docs/APEX_FOUNDER_MASTERPLAN.md", "APEX_FOUNDER_MASTERPLAN.md", "Masterplan", "") == "Core System Strategy"
    assert classify_category("docs/reports/REPORT_108_Supercritical_EGS.md", "REPORT_108_Supercritical_EGS.md", "Supercritical EGS", "") == "Terrestrial Energy & Power"
    assert classify_category("docs/reports/REPORT_106_Quantum_Error_Correction.md", "REPORT_106_Quantum_Error_Correction.md", "Quantum Error Correction", "") == "Quantum & Post-Quantum Crypto"
    assert classify_category("docs/reports/REPORT_101_Glial_Barricade_Collapse_gSGFET_BCI.md", "REPORT_101_Glial_Barricade_Collapse_gSGFET_BCI.md", "BCI", "") == "BCI & Longevity"
    assert classify_category("docs/reports/REPORT_100_Dyson_Swarm_Precursors.md", "REPORT_100_Dyson_Swarm_Precursors.md", "Dyson Swarms", "") == "Space & Orbital Megastructures"
    assert classify_category("docs/reports/REPORT_20_Humanoid_Robotics.md", "REPORT_20_Humanoid_Robotics.md", "Humanoid Robotics", "") == "Robotics & Kinetic Systems"
    assert classify_category("docs/reports/REPORT_110_Synthetic_Minimal_Cells.md", "REPORT_110_Synthetic_Minimal_Cells.md", "Synthetic Cells", "") == "Synthetic Biology & Food"
    assert classify_category("docs/reports/REPORT_104_Universal_High_Income.md", "REPORT_104_Universal_High_Income.md", "Universal High Income", "") == "Post-AGI Economics & Governance"


def test_category_classification_coverage():
    """Verify that all 11 canonical categories are represented in the dataset."""
    with open(OUTPUT_DIR / "stats.json", "r", encoding="utf-8") as f:
        stats = json.load(f)

    distribution = stats["categoriesDistribution"]
    for cat in CATEGORIES:
        assert cat in distribution, f"Category missing from distribution: {cat}"
        assert distribution[cat] > 0, f"Category has zero documents: {cat}"


def test_search_index_queries():
    """Verify that the search index correctly matches queries across reports."""
    with open(OUTPUT_DIR / "search_index.json", "r", encoding="utf-8") as f:
        search_data = json.load(f)

    assert search_data["totalDocuments"] >= 140
    records = search_data["records"]
    assert len(records) == search_data["totalDocuments"]

    # Query 1: Ultron
    ultron_matches = [r for r in records if "ultron" in r["searchableText"]]
    assert len(ultron_matches) >= 3
    ultron_ids = [r["id"] for r in ultron_matches]
    assert "REPORT_105" in ultron_ids

    # Query 2: Small Modular Reactors (SMR)
    smr_matches = [r for r in records if "smr" in r["searchableText"]]
    assert len(smr_matches) >= 3

    # Query 3: Galinstan
    galinstan_matches = [r for r in records if "galinstan" in r["searchableText"]]
    assert len(galinstan_matches) >= 2


def test_metadata_catalog_is_lightweight():
    """Verify reports_metadata.json contains all documents but omits raw content."""
    with open(OUTPUT_DIR / "reports_metadata.json", "r", encoding="utf-8") as f:
        meta_list = json.load(f)

    assert len(meta_list) >= 140
    for item in meta_list:
        assert "content" not in item
        assert "title" in item
        assert "id" in item
        assert "summary" in item


def test_corpus_statistics_metrics():
    """Verify aggregated metrics in build_corpus_statistics."""
    with open(OUTPUT_DIR / "stats.json", "r", encoding="utf-8") as f:
        stats = json.load(f)

    assert stats["totalDocuments"] >= 140
    assert stats["reportsCount"] >= 115
    assert stats["nightlyDigestsCount"] >= 17
    assert stats["megaCount"] == 5
    assert stats["coreDocsCount"] >= 3
    assert stats["totalWords"] > 600_000
    assert stats["totalSections"] > 4_000
    assert stats["totalCrossReferences"] > 50


def test_security_path_traversal_prevention():
    """Verify build script raises error when path traversal outside root is attempted."""
    with pytest.raises((PermissionError, ValueError)):
        run_catalog_build(str(REPO_ROOT), "/tmp/outside_workspace_test")


def test_security_no_secret_leaks_in_catalog():
    """Verify no environment variable secrets or API keys are leaked into catalog JSON."""
    with open(OUTPUT_DIR / "reports_catalog.json", "r", encoding="utf-8") as f:
        catalog_str = f.read()

    sensitive_patterns = [
        r"sk-[a-zA-Z0-9]{20,}",
        r"ghp_[a-zA-Z0-9]{20,}",
        r"AIzaSy[a-zA-Z0-9_-]{33}",
        r"AWS_SECRET_ACCESS_KEY",
        r"ANTHROPIC_API_KEY\s*=\s*['\"][^'\"]+['\"]",
    ]
    for pattern in sensitive_patterns:
        match = re.search(pattern, catalog_str)
        assert match is None, f"Security vulnerability: potential secret leaked: {match.group(0)}"
