"""Adversarial Empirical Stress-Testing Suite by Challenger 1.

Stress-tests:
1. ORACLE 3-world ASI scoring (boundary values, extreme strings, mathematical invariants, sensitivity).
2. MIRROR 6-vector destruction sequence, severity bounds, survival conditions, idempotency, persistence.
3. FORGE company design and AgentSwarm structure (4-tier hierarchy, 3 friction gates, unit economics, 90-day sequence).
"""

import json
import math
import os
import shutil
import tempfile
from typing import Any, Dict, List
import pytest
import kuzu

from future.graph.entities import AgentSwarm, Challenge, Idea
from future.graph.engine import GraphEngine
from future.systems.oracle import OracleSystem
from future.systems.mirror import MirrorSystem
from future.systems.forge import ForgeSystem


@pytest.fixture(scope="module")
def isolated_engine():
    """Create an isolated GraphEngine backed by a fresh copy of asi_graph_db to avoid fcntl lock contention."""
    db_orig = "./asi_graph_db"
    wal_orig = "./asi_graph_db.wal"
    tmpdir = tempfile.mkdtemp(prefix="future_challenger_engine_")
    db_copy = os.path.join(tmpdir, "asi_copy.db")
    shutil.copy2(db_orig, db_copy)
    if os.path.exists(wal_orig):
        shutil.copy2(wal_orig, db_copy + ".wal")
    
    engine = GraphEngine(db_path=db_copy)
    yield engine
    del engine
    shutil.rmtree(tmpdir, ignore_errors=True)


# =============================================================================
# 1. ORACLE 3-WORLD SCORING ADVERSARIAL STRESS TESTS
# =============================================================================

class TestOracle3WorldScoringStress:
    """Rigorous empirical stress-testing of compute_3world_asi_score."""

    def test_mathematical_weights_and_convexity(self):
        """Verify weights sum to 1.0 and composite score is strictly within convex hull [min, max]."""
        test_tuples = [
            (0.0, 0.0, 0.0),
            (1.0, 1.0, 1.0),
            (0.1, 0.5, 0.9),
            (0.88, 0.94, 0.74),
            (0.72, 0.76, 0.68),
            (0.9999, 0.0001, 0.5),
        ]
        for s_soft, s_hard, s_slow in test_tuples:
            res = OracleSystem.compute_3world_asi_score(
                title="test",
                description="test",
                soft_override=s_soft,
                hard_override=s_hard,
                slowdown_override=s_slow,
            )
            composite = res["composite_score"]
            expected = round(0.35 * s_soft + 0.45 * s_hard + 0.20 * s_slow, 4)
            assert composite == expected, f"Expected {expected}, got {composite}"
            assert 0.0 <= composite <= 1.0
            # Convex hull invariant
            min_val = min(s_soft, s_hard, s_slow)
            max_val = max(s_soft, s_hard, s_slow)
            assert min_val - 1e-4 <= composite <= max_val + 1e-4

    def test_sensitivity_partial_derivatives(self):
        """Verify empirical sensitivity matches theoretical partial derivatives:
        d(Composite)/d(soft) = 0.35
        d(Composite)/d(hard) = 0.45
        d(Composite)/d(slow) = 0.20
        """
        base = (0.5, 0.5, 0.5)
        base_score = OracleSystem.compute_3world_asi_score("t", "d", soft_override=base[0], hard_override=base[1], slowdown_override=base[2])["composite_score"]
        delta = 0.2

        # Soft sensitivity
        res_soft = OracleSystem.compute_3world_asi_score("t", "d", soft_override=base[0] + delta, hard_override=base[1], slowdown_override=base[2])["composite_score"]
        diff_soft = round(res_soft - base_score, 4)
        assert abs(diff_soft - round(0.35 * delta, 4)) < 1e-4, f"Soft diff {diff_soft} != {0.35 * delta}"

        # Hard sensitivity
        res_hard = OracleSystem.compute_3world_asi_score("t", "d", soft_override=base[0], hard_override=base[1] + delta, slowdown_override=base[2])["composite_score"]
        diff_hard = round(res_hard - base_score, 4)
        assert abs(diff_hard - round(0.45 * delta, 4)) < 1e-4, f"Hard diff {diff_hard} != {0.45 * delta}"

        # Slowdown sensitivity
        res_slow = OracleSystem.compute_3world_asi_score("t", "d", soft_override=base[0], hard_override=base[1], slowdown_override=base[2] + delta)["composite_score"]
        diff_slow = round(res_slow - base_score, 4)
        assert abs(diff_slow - round(0.20 * delta, 4)) < 1e-4, f"Slow diff {diff_slow} != {0.20 * delta}"

    def test_monotonicity(self):
        """Monotonicity invariant: Increasing any score must non-strictly increase composite score."""
        s1 = OracleSystem.compute_3world_asi_score("t", "d", soft_override=0.4, hard_override=0.5, slowdown_override=0.6)["composite_score"]
        s2 = OracleSystem.compute_3world_asi_score("t", "d", soft_override=0.5, hard_override=0.5, slowdown_override=0.6)["composite_score"]
        s3 = OracleSystem.compute_3world_asi_score("t", "d", soft_override=0.5, hard_override=0.6, slowdown_override=0.6)["composite_score"]
        s4 = OracleSystem.compute_3world_asi_score("t", "d", soft_override=0.5, hard_override=0.6, slowdown_override=0.7)["composite_score"]
        assert s1 < s2 < s3 < s4

    def test_extreme_and_adversarial_strings(self):
        """Stress-test with empty, massive (100k chars), unicode, and SQL/Cypher injection payloads."""
        adversarial_inputs = [
            ("", "", "", ""),
            ("   \n\t  ", "   ", "   ", "   "),
            ("A" * 50000, "B" * 50000, "C" * 1000, "D" * 1000),
            ("MATCH (n) DETACH DELETE n;", "DROP TABLE Idea;", "'; --", "<script>alert(1)</script>"),
            ("🚀🌟⚡️🔥", "日本語テスト", "العربية", "हिंदी परीक्षण"),
            ("null", "None", "undefined", "NaN"),
        ]
        for title, desc, dom, fp in adversarial_inputs:
            res = OracleSystem.compute_3world_asi_score(
                title=title,
                description=desc,
                domain=dom,
                first_principles_basis=fp,
            )
            assert 0.0 <= res["soft_asi"] <= 1.0
            assert 0.0 <= res["hard_asi"] <= 1.0
            assert 0.0 <= res["slowdown"] <= 1.0
            assert 0.0 <= res["composite_score"] <= 1.0

    def test_boundary_and_invalid_overrides_rejection(self):
        """Assert that compute_3world_asi_score rejects out-of-bound values strictly."""
        invalid_values = [
            (-0.01, 0.5, 0.5),
            (0.5, -1.0, 0.5),
            (0.5, 0.5, -0.001),
            (1.001, 0.5, 0.5),
            (0.5, 1.1, 0.5),
            (0.5, 0.5, 2.0),
            (float("inf"), 0.5, 0.5),
            (0.5, float("-inf"), 0.5),
            (float("nan"), 0.5, 0.5),
        ]
        for s_soft, s_hard, s_slow in invalid_values:
            with pytest.raises(ValueError):
                OracleSystem.compute_3world_asi_score(
                    "t", "d",
                    soft_override=s_soft,
                    hard_override=s_hard,
                    slowdown_override=s_slow,
                )

    def test_heuristic_keyword_differentiation(self):
        """Verify that heuristic domain keyword matching triggers authentic score divergence."""
        software_res = OracleSystem.compute_3world_asi_score(
            title="Sovereign Agent Simulation Swarm",
            description="Algorithmic CFD and software workflow",
            domain="Software & Agents",
        )
        physical_res = OracleSystem.compute_3world_asi_score(
            title="SMR Nuclear Baseload Microreactor",
            description="High-temperature liquid metal cooling and neutron economy",
            domain="Nuclear Energy",
            first_principles_basis="Stefan-Boltzmann thermodynamic heat dissipation",
        )
        # Software idea should score high on soft_asi (0.88)
        assert software_res["soft_asi"] == 0.88
        # Physical nuclear idea should score high on hard_asi (0.94) and lower on soft_asi (0.72)
        assert physical_res["hard_asi"] == 0.94
        assert physical_res["soft_asi"] == 0.72


# =============================================================================
# 2. MIRROR 6-VECTOR ATTACK STRESS TESTS
# =============================================================================

class TestMirror6VectorAttackStress:
    """Rigorous empirical stress-testing of MirrorSystem 6-vector red-teaming."""

    @pytest.mark.anyio
    async def test_all_6_vectors_present_in_theses_attacks(self, isolated_engine):
        """Assert all 6 vectors (physics, capital, timeline, competition, energy, founder-fit) are executed."""
        mirror = MirrorSystem(engine=isolated_engine)
        challenges = await mirror.execute_core_theses_red_team()
        assert len(challenges) == 18, f"Expected 18 challenges, got {len(challenges)}"

        expected_vectors = {"physics", "capital", "timeline", "competition", "energy", "founder-fit"}
        theses = {
            "4 Hard Currencies Thesis (Baseload Power, Silicon, Prime Land, Heavy Rare Earths)",
            "Terafab Scale Claims (10x TSMC Gigafab, 100k wpm)",
            "2036 Post-Money Abundance Horizon (Nordhaus Singularity)",
        }

        for thesis in theses:
            thesis_challenges = [c for c in challenges if c["target"] == thesis]
            assert len(thesis_challenges) == 6, f"Thesis {thesis} missing vectors: got {len(thesis_challenges)}"
            present_vectors = {c["challenge_type"] for c in thesis_challenges}
            assert present_vectors == expected_vectors, f"Thesis {thesis} vectors mismatch: {present_vectors}"

    @pytest.mark.anyio
    async def test_challenge_severity_bounds_and_content_quality(self, isolated_engine):
        """Verify severity scores lie strictly in [1, 10] and survival conditions are concrete."""
        mirror = MirrorSystem(engine=isolated_engine)
        challenges = await mirror.execute_core_theses_red_team()
        for c in challenges:
            sev = c["severity"]
            assert isinstance(sev, int)
            assert 1 <= sev <= 10, f"Challenge {c['id']} severity out of bounds: {sev}"
            assert len(c["destruction_argument"]) >= 50, f"Destruction argument too short in {c['id']}"
            assert len(c["survival_condition"]) >= 30, f"Survival condition too short in {c['id']}"
            assert len(c["steel_man"]) >= 30, f"Steel man too short in {c['id']}"

    @pytest.mark.anyio
    async def test_vector_6_founder_fit_explicit_baseline_critique(self, isolated_engine):
        """Verify that Vector 6 specifically attacks the sovereign operator, local compute, Global / Remote baseline."""
        mirror = MirrorSystem(engine=isolated_engine)
        challenges = await mirror.execute_core_theses_red_team()
        v6_challenges = [c for c in challenges if c["challenge_type"] == "founder-fit"]
        assert len(v6_challenges) == 3

        for c in v6_challenges:
            text = (c["destruction_argument"] + " " + c["survival_condition"]).lower()
            # Must ground critique in operator constraints
            assert any(term in text for term in ["sovereign", "operator", "Global / Remote", "cash flow", "$1m+", "founder"])

    @pytest.mark.anyio
    async def test_persist_challenge_validation_rejection(self, isolated_engine):
        """Test that persist_challenge rejects invalid severity and empty survival condition."""
        mirror = MirrorSystem(engine=isolated_engine)
        
        # Test severity < 1
        with pytest.raises(ValueError, match="severity"):
            await mirror.persist_challenge({
                "id": "chal_invalid_sev_0",
                "target": "Test",
                "challenge_type": "physics",
                "steel_man": "Valid steel man",
                "destruction_argument": "Valid destruction argument",
                "severity": 0,
                "survival_condition": "Valid survival condition",
            })

        # Test severity > 10
        with pytest.raises(ValueError, match="severity"):
            await mirror.persist_challenge({
                "id": "chal_invalid_sev_11",
                "target": "Test",
                "challenge_type": "physics",
                "steel_man": "Valid steel man",
                "destruction_argument": "Valid destruction argument",
                "severity": 11,
                "survival_condition": "Valid survival condition",
            })

        # Test empty survival condition
        with pytest.raises(ValueError, match="survival_condition"):
            await mirror.persist_challenge({
                "id": "chal_invalid_survival_empty",
                "target": "Test",
                "challenge_type": "physics",
                "steel_man": "Valid steel man",
                "destruction_argument": "Valid destruction argument",
                "severity": 5,
                "survival_condition": "   ",
            })

    @pytest.mark.anyio
    async def test_persist_challenge_idempotency(self, isolated_engine):
        """Verify calling persist_challenge with same ID multiple times succeeds without duplicate error."""
        mirror = MirrorSystem(engine=isolated_engine)
        chal = {
            "id": "chal_test_idempotency",
            "target": "Test Target",
            "challenge_type": "physics",
            "steel_man": "Steel man text for idempotency check",
            "destruction_argument": "Destruction argument text for idempotency check",
            "severity": 7,
            "survival_condition": "Survival condition text for idempotency check",
        }
        res1 = await mirror.persist_challenge(chal)
        res2 = await mirror.persist_challenge(chal)
        assert res1 == chal["id"]
        assert res2 == chal["id"]


# =============================================================================
# 3. FORGE COMPANY DESIGN & AGENTSWARM STRESS TESTS
# =============================================================================

class TestForgeCompanyDesignStress:
    """Rigorous empirical stress-testing of ForgeSystem company design and AgentSwarm structure."""

    @pytest.mark.anyio
    async def test_forge_design_company_structure(self, isolated_engine):
        """Validate 4-tier hierarchy, 3 friction gates, unit economics, and 90-day sequence."""
        forge = ForgeSystem(engine=isolated_engine)
        design = await forge.forge_design_company(vector_id="vec_orbital_thermal")

        # 1. Workforce Hierarchy (4 tiers)
        hierarchy = design["workforce_hierarchy"]
        assert len(hierarchy) == 4
        assert hierarchy["tier_1"]["title"] == "Executive Orchestrator"
        assert hierarchy["tier_1"]["agent"] == "Ultron-Core"
        assert hierarchy["tier_2"]["title"] == "Research & Verification Swarm"
        assert "Scholar-Prosecutor" in hierarchy["tier_2"]["agent"]
        assert hierarchy["tier_3"]["title"] == "Execution & Synthesis Swarm"
        assert "CodeEngineer" in hierarchy["tier_3"]["agent"]
        assert hierarchy["tier_4"]["title"] == "Distribution & Intelligence Swarm"
        assert "MarketScout" in hierarchy["tier_4"]["agent"]

        # 2. Human Checkpoints (3 friction gates)
        checkpoints = design["human_checkpoints"]
        assert len(checkpoints) == 3
        assert any("$100" in cp for cp in checkpoints)
        assert any("safety" in cp.lower() or "boundary" in cp.lower() for cp in checkpoints)
        assert any("da vinci" in cp.lower() or "notebook" in cp.lower() for cp in checkpoints)

        # 3. Unit Cost Economics ($1.50 - $4.50 bounds)
        economics = design["economics"]
        unit_cost = economics["cost_per_run_usd"]
        assert 1.50 <= unit_cost <= 4.50, f"Unit cost {unit_cost} not in [$1.50, $4.50]"
        assert economics["monthly_cost_usd"] < 500.0, f"Monthly cost {economics['monthly_cost_usd']} exceeds $500/mo"
        assert economics["displaced_human_payroll_annual_usd"] >= 240000.0
        assert economics["roi_multiplier"] >= 40.0

        # 4. 90-Day Build Sequence
        seq = design["build_sequence_90_day"]
        assert "phase_1" in seq and "phase_2" in seq and "phase_3" in seq
        assert seq["phase_1"]["days"] == "1-30"
        assert "TRL 1-2" in seq["phase_1"]["goal"]
        assert seq["phase_2"]["days"] == "31-60"
        assert "TRL 3-4" in seq["phase_2"]["goal"]
        assert seq["phase_3"]["days"] == "61-90"
        assert "TRL 5-6" in seq["phase_3"]["goal"]

    @pytest.mark.anyio
    async def test_agentswarm_entity_schema_and_json_serialization(self, isolated_engine):
        """Validate AgentSwarm record conforms to Pydantic entity schema and contains valid JSON."""
        forge = ForgeSystem(engine=isolated_engine)
        design = await forge.forge_design_company(vector_id="vec_smr_power", swarm_id="swarm_smr_power_test")
        swarm_record = design["swarm"]

        # Pydantic entity validation
        swarm_entity = AgentSwarm(
            id=swarm_record["id"],
            name=swarm_record["name"],
            purpose=swarm_record["purpose"],
            agents=swarm_record["agents"],
            framework=swarm_record["framework"],
            human_checkpoints=swarm_record["human_checkpoints"],
            output_format=swarm_record["output_format"],
            cost_per_run_usd=swarm_record["cost_per_run"],
            replaces_what_human_role=swarm_record["replaces_role"],
        )
        assert swarm_entity.id == "swarm_smr_power_test"
        assert 1.50 <= swarm_entity.cost_per_run_usd <= 4.50

        # JSON deserialization verification
        agents_list = json.loads(swarm_record["agents"])
        assert isinstance(agents_list, list)
        assert len(agents_list) == 4
        checkpoints_list = json.loads(swarm_record["human_checkpoints"])
        assert isinstance(checkpoints_list, list)
        assert len(checkpoints_list) == 3

    @pytest.mark.anyio
    async def test_forge_design_company_database_persistence_and_idempotency(self, isolated_engine):
        """Verify forge_design_company persists node to KùzuDB and is idempotent across repeated calls."""
        forge = ForgeSystem(engine=isolated_engine)
        target_id = "swarm_orbital_thermal_ops"

        # Execute twice
        d1 = await forge.forge_design_company(vector_id="vec_orbital_thermal", swarm_id=target_id)
        d2 = await forge.forge_design_company(vector_id="vec_orbital_thermal", swarm_id=target_id)

        # Query database directly
        res = await isolated_engine.cypher("MATCH (s:AgentSwarm {id: $id}) RETURN s.id AS id, s.name AS name", {"id": target_id})
        assert len(res) == 1
        assert res[0]["id"] == target_id
