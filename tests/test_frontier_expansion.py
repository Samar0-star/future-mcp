"""Unit tests for Frontier Expansion Seeders (Waves 1-4)."""

import pytest
from future.graph.seed_wave1 import COMPANIES as W1_COMPANIES, TECHNOLOGIES as W1_TECHS, PREDICTIONS as W1_PREDS
from future.graph.seed_wave2 import COMPANIES as W2_COMPANIES, TECHNOLOGIES as W2_TECHS, PREDICTIONS as W2_PREDS
from future.graph.seed_wave3 import COMPANIES as W3_COMPANIES, TECHNOLOGIES as W3_TECHS, PREDICTIONS as W3_PREDS
from future.graph.seed_wave4 import COMPANIES as W4_COMPANIES, TECHNOLOGIES as W4_TECHS, PREDICTIONS as W4_PREDS
from future.graph.seed_relationships import (
    COMPANY_TECH_LINKS,
    TECH_DEPENDENCY_LINKS,
    PHYSICS_TECH_LINKS,
    SCENARIO_COMPANY_LINKS,
    DOMAIN_NAME_MAP
)

def test_wave1_entities_structure():
    """Verify Wave 1 entity counts and required fields."""
    assert len(W1_COMPANIES) >= 15
    assert len(W1_TECHS) >= 15
    assert len(W1_PREDS) >= 12
    for comp in W1_COMPANIES:
        assert "id" in comp and comp["id"].startswith("comp_")
        assert "name" in comp and len(comp["name"]) > 0
        assert "capital_path" in comp and len(comp["capital_path"]) > 0

def test_wave2_entities_structure():
    """Verify Wave 2 entity counts and required fields."""
    assert len(W2_COMPANIES) >= 18
    assert len(W2_TECHS) >= 15
    assert len(W2_PREDS) >= 10
    for comp in W2_COMPANIES:
        assert "id" in comp and comp["id"].startswith("comp_")
        assert "name" in comp and len(comp["name"]) > 0
        assert "capital_path" in comp and len(comp["capital_path"]) > 0

def test_wave3_entities_structure():
    """Verify Wave 3 entity counts and required fields."""
    assert len(W3_COMPANIES) >= 15
    assert len(W3_TECHS) >= 14
    assert len(W3_PREDS) >= 12
    for comp in W3_COMPANIES:
        assert "id" in comp and comp["id"].startswith("comp_")
        assert "name" in comp and len(comp["name"]) > 0
        assert "capital_path" in comp and len(comp["capital_path"]) > 0

def test_wave4_entities_structure():
    """Verify Wave 4 entity counts and required fields."""
    assert len(W4_COMPANIES) >= 20
    assert len(W4_TECHS) >= 16
    assert len(W4_PREDS) >= 10
    for comp in W4_COMPANIES:
        assert "id" in comp and comp["id"].startswith("comp_")
        assert "name" in comp and len(comp["name"]) > 0
        assert "capital_path" in comp and len(comp["capital_path"]) > 0

def test_cross_domain_relationships_mapping():
    """Verify relationship link arrays contain non-zero valid edges."""
    assert len(COMPANY_TECH_LINKS) >= 30
    assert len(TECH_DEPENDENCY_LINKS) >= 10
    assert len(PHYSICS_TECH_LINKS) >= 10
    assert len(SCENARIO_COMPANY_LINKS) >= 5
    assert len(DOMAIN_NAME_MAP) >= 15
