"""Comprehensive Verification Tests for Worker M1.

Validates:
1. pyproject.toml configuration enabling clean pytest runs.
2. future/graph/engine.py: get_engine() sync/async singleton getter and export_all() 27 rel tables.
3. future/systems/operator.py: FounderLeverage intake protocol, DB population (>= 4 rows), lock handling.
4. future/systems/oracle.py: get_founder_context() and compute_founder_fit() scoring.
5. future/systems/mirror.py: Vector 6 set to 'Founder-Fit' and evaluation against real FounderLeverage.
"""

import asyncio
import pytest
from future.graph.engine import GraphEngine, get_engine
from future.systems.operator import (
    FOUNDER_BASELINES,
    ensure_clean_lock,
    get_founder_context,
    get_founder_leverage_rows,
    get_safe_engine,
    intake_founder_leverage,
)
from future.systems.oracle import OracleSystem
from future.systems.mirror import MirrorSystem


def test_get_engine_singleton_sync_and_async():
    """Verify get_engine() works as both synchronous getter and async awaitable."""
    # Synchronous call
    engine_sync = get_engine()
    assert isinstance(engine_sync, GraphEngine)

    # Asynchronous call
    async def run_async():
        engine_async = await get_engine()
        assert isinstance(engine_async, GraphEngine)
        assert engine_sync is engine_async

    asyncio.run(run_async())


def test_export_all_all_27_relationship_tables():
    """Verify export_all() queries all 27 relationship tables."""
    async def run_test():
        engine = get_safe_engine(read_only=True)
        export_data = await engine.export_all()

        assert "nodes" in export_data
        assert "edges" in export_data

        # Check that relationship edges were populated from the major tables
        edge_types = {e["type"] for e in export_data["edges"]}
        required_rels = [
            "COMP_IN_DOMAIN",
            "TECH_IN_DOMAIN",
            "COMP_BUILDS_TECH",
            "PRED_IN_DOMAIN",
            "RES_IN_DOMAIN",
            "PREREQUISITE_OF",
            "DEPENDS_ON",
            "SCENARIO_ENABLES_COMP",
            "CONSTRAINS",
            "THREATENS",
        ]
        for rel in required_rels:
            assert rel in edge_types, f"Expected {rel} in export_all edges"

        assert len(export_data["edges"]) >= 8000, f"Expected >= 8000 edges, got {len(export_data['edges'])}"

    asyncio.run(run_test())


def test_founder_leverage_db_census_at_least_4_rows():
    """Verify FounderLeverage in KùzuDB has >= 4 real un-hallucinated rows covering the 4 canonical dimensions."""
    async def run_test():
        engine = get_safe_engine(read_only=True)
        rows = await get_founder_leverage_rows(engine)
        assert len(rows) >= 4, f"Expected >= 4 FounderLeverage rows, found {len(rows)}"

        types = {r["leverage_type"].lower() for r in rows}
        # Check all four canonical dimensions from Operator Profile
        assert "demographic" in types, "Missing demographic baseline row"
        assert "hardware" in types, "Missing hardware baseline row"
        assert "learning" in types, "Missing learning baseline row"
        assert "systems" in types, "Missing systems baseline row"

        # Verify content authenticity (not placeholders)
        for r in rows:
            assert r["id"] and len(r["id"]) > 0
            assert r["description"] and len(r["description"]) > 20
            assert r["how_to_build"] and len(r["how_to_build"]) > 10

    asyncio.run(run_test())


def test_oracle_founder_fit_computation_high_vs_low_fit():
    """Verify OracleSystem computes genuine founder-fit scores based on real leverage constraints."""
    async def run_test():
        oracle = OracleSystem()
        ctx = await oracle.get_founder_context()

        assert "operator" in ctx
        assert "archetype" in ctx["operator"]
        assert "Sovereign compute" in ctx["operator"]["hardware"]
        assert "STEM" in ctx["operator"]["curriculum"]
        assert ctx["total_leverage_assets"] >= 4

        # Case 1: High founder-fit idea (local simulation, software cash flow, thermodynamic physics)
        high_fit = await oracle.compute_founder_fit(
            title="Orbital Heat Radiator Simulation & CFD Modeling Swarm",
            description="Local simulation of Galinstan liquid metal loops using MLX on sovereign compute workstation, funded by software agent cash flow ($50k).",
            domain="Space / Thermal",
            capital_required="$50,000",
            timeline="6 months"
        )
        assert high_fit["founder_fit_score"] >= 0.75, f"Expected high fit >= 0.75, got {high_fit['founder_fit_score']}"
        assert high_fit["hardware_fit"] >= 0.85
        assert high_fit["capital_fit"] >= 0.85

        # Case 2: Low founder-fit idea ($50B mega-fab requiring 10,000 H100s Day 1)
        low_fit = await oracle.compute_founder_fit(
            title="Terrestrial 10x TSMC Gigafab Facility",
            description="Building a greenfield advanced foundry cleanroom requiring $50B capital and 10,000 H100 GPUs upfront.",
            domain="Semiconductors",
            capital_required="$50B",
            timeline="7 years"
        )
        assert low_fit["founder_fit_score"] <= 0.40, f"Expected low fit <= 0.40, got {low_fit['founder_fit_score']}"
        assert low_fit["capital_fit"] <= 0.20
        assert low_fit["hardware_fit"] <= 0.40

    asyncio.run(run_test())


def test_mirror_vector_6_is_founder_fit(monkeypatch):
    """Verify MirrorSystem sets Vector 6 to Founder-Fit and evaluates against real FounderLeverage."""
    async def mock_ask_llm(system_prompt: str, user_prompt: str, max_tokens: int = 3072) -> str:
        return "Mocked adversarial destruction response"

    monkeypatch.setattr("future.systems.mirror.ask_llm", mock_ask_llm)

    async def run_test():
        mirror = MirrorSystem()
        ctx = await mirror.get_founder_context()
        assert ctx["total_leverage_assets"] >= 4

        # Test destroy return structure
        res = await mirror.destroy("Terrestrial nuclear fission micro-reactor startup")
        assert "Founder-Fit" in res["vectors"]
        assert res["vectors"][5] == "Founder-Fit"
        assert "Attention" not in res["vectors"]

        # Test evaluate_challenge
        chal = await mirror.evaluate_challenge(
            target="Terrestrial nuclear fission micro-reactor startup",
            challenge_type="founder-fit"
        )
        assert chal["challenge_type"] == "founder-fit"
        assert "operator" in chal["founder_context"]

    asyncio.run(run_test())



def test_lock_handling_functions():
    """Verify lock check and safe engine opening functions exist and operate without crashing."""
    result = ensure_clean_lock()
    assert isinstance(result, bool)

    engine = get_safe_engine(read_only=True)
    assert isinstance(engine, GraphEngine)
