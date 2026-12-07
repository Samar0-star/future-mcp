"""Unit and Integration Tests for MentorSystem and MCP Tools.

Validates:
1. mentor_get_daily_expedition auto-selection and focus-domain selection.
2. Rich, non-empty multi-hop traversal packets (Domain, Flagship Techs, Chokepoint Companies, Governing Physics, Resources, Founder Goal Bridge).
3. mentor_log_expedition state tracking and progression across domains/technologies.
4. mentor_get_schema_cheatsheet returning exact properties for all 26 node tables and 31 rel tables.
5. End-to-end MCP tool call execution via call_tool().
"""

import asyncio
import json
import os
import shutil
import tempfile
from unittest.mock import patch
import pytest

from future.systems.mentor import MentorSystem
from future.graph.engine import GraphEngine
from future.server import call_tool, list_tools


@pytest.fixture
def isolate_mentor_progress():
    """Isolate mentor_progress.json so tests do not alter user learning state."""
    tmpdir = tempfile.mkdtemp(prefix="mentor_test_progress_")
    test_prog_file = os.path.join(tmpdir, "mentor_progress.json")
    
    with patch("future.systems.mentor.PROGRESS_FILE", test_prog_file), \
         patch("future.systems.mentor.DATA_DIR", tmpdir):
        yield test_prog_file
        
    shutil.rmtree(tmpdir, ignore_errors=True)


@pytest.fixture
def isolate_test_engine():
    """Provide a safe isolated test engine on a copy of asi_graph_db."""
    tmpdir = tempfile.mkdtemp(prefix="mentor_test_db_")
    db_copy = os.path.join(tmpdir, "asi_test.db")
    src = "./asi_graph_db"
    if os.path.exists(src):
        shutil.copy2(src, db_copy)
    if os.path.exists(src + ".wal"):
        shutil.copy2(src + ".wal", db_copy + ".wal")
    
    test_engine = GraphEngine(db_path=db_copy, read_only=False)
    yield test_engine
    
    try:
        test_engine.close()
        import gc
        gc.collect()
    except Exception:
        pass
    shutil.rmtree(tmpdir, ignore_errors=True)


def test_mentor_get_daily_expedition_auto(isolate_mentor_progress, isolate_test_engine):
    """Verify auto-expedition selects a high-impact domain and returns full multi-hop bundle."""
    async def _run():
        mentor = MentorSystem(engine=isolate_test_engine)
        bundle = await mentor.get_daily_expedition(focus_domain="auto", exclude_explored=True)
        
        assert bundle["status"] == "ready_for_teaching"
        assert bundle["curriculum_mode"] == "panoramic_founder_mentorship"
        
        # Domain Overview
        dom = bundle["domain_overview"]
        assert dom is not None
        assert "id" in dom and "name" in dom
        assert "current_state_2026" in dom
        assert "physical_constraints" in dom
        assert "asi_impact" in dom
        
        # Flagship Technologies
        techs = bundle["flagship_technologies"]
        assert isinstance(techs, list)
        assert len(techs) > 0, "Expected at least 1 flagship technology"
        assert len(techs) <= 2, "Flagship technologies capped at 2"
        for t in techs:
            assert "id" in t and "name" in t
            assert "trl" in t
            assert "physical_bottleneck" in t
            
        # Chokepoint Companies
        comps = bundle["chokepoint_companies"]
        assert isinstance(comps, list)
        assert len(comps) > 0, "Expected chokepoint companies"
        assert len(comps) <= 5
        for c in comps:
            assert "id" in c and "name" in c
            
        # Governing Physics
        phys = bundle["governing_physics"]
        assert isinstance(phys, list)
        assert len(phys) > 0, "Expected governing physics constraints"
        assert len(phys) <= 3
        for p in phys:
            assert "id" in p and "constraint_name" in p and "law" in p
            
        # Critical Resources
        res = bundle["critical_resources"]
        assert isinstance(res, list)
        assert len(res) > 0, "Expected critical resources"
        assert len(res) <= 3
        for r in res:
            assert "id" in r and "name" in r and "why_scarce" in r
            
        # Founder Goal Bridge
        bridge = bundle["founder_goal_bridge"]
        assert "founder_profile" in bridge
        assert bridge["founder_profile"]["name"] == "Operator"
        assert "active_venture_thesis" in bridge
        assert "Materials Verification Substrate" in bridge["active_venture_thesis"] or "verification" in bridge["active_venture_thesis"].lower()
        assert "pedagogical_guidance" in bridge
        
        # Exploration Stats
        stats = bundle["exploration_stats"]
        assert stats["domains_total"] == 55
        assert stats["technologies_total"] == 523
        assert stats["domains_explored"] == 0
        assert stats["technologies_explored"] == 0

    asyncio.run(_run())


def test_mentor_get_daily_expedition_specific_focus(isolate_mentor_progress, isolate_test_engine):
    """Verify focus_domain accurately targets a specified domain."""
    async def _run():
        mentor = MentorSystem(engine=isolate_test_engine)
        target_dom = "dom_hts_compact_fusion"
        bundle = await mentor.get_daily_expedition(focus_domain=target_dom)
        
        dom = bundle["domain_overview"]
        assert dom["id"] == target_dom
        assert "Fusion" in dom["name"] or "HTS" in dom["name"]
        
        # Verify tech in domain
        techs = bundle["flagship_technologies"]
        assert len(techs) > 0
        
        # Verify companies include fusion builders
        comp_names = [c["name"].lower() for c in bundle["chokepoint_companies"]]
        assert any("fusion" in cn or "helion" in cn or "commonwealth" in cn or "tokamak" in cn for cn in comp_names)

    asyncio.run(_run())


def test_mentor_log_expedition_and_tracking(isolate_mentor_progress, isolate_test_engine):
    """Verify logging marks domain/tech as explored and advances curriculum."""
    async def _run():
        mentor = MentorSystem(engine=isolate_test_engine)
        
        # Initial expedition
        exp1 = await mentor.get_daily_expedition(focus_domain="auto", exclude_explored=True)
        dom1_id = exp1["domain_overview"]["id"]
        tech1_ids = [t["id"] for t in exp1["flagship_technologies"]]
        
        # Log completion
        log_res = await mentor.log_expedition(
            domain_id=dom1_id,
            tech_ids=tech1_ids,
            key_takeaway="Mastered first-principles thermodynamic scaling and supply chain bottlenecks.",
            confidence=9
        )
        assert log_res["status"] == "success"
        assert log_res["exploration_stats"]["domains_explored"] == 1
        assert log_res["exploration_stats"]["technologies_explored"] == len(tech1_ids)
        
        # Next expedition with exclude_explored=True MUST pick a different domain
        exp2 = await mentor.get_daily_expedition(focus_domain="auto", exclude_explored=True)
        dom2_id = exp2["domain_overview"]["id"]
        assert dom2_id != dom1_id, f"Domain {dom1_id} was already explored and should have been excluded"
        
        # Check stats in exp2
        assert exp2["exploration_stats"]["domains_explored"] == 1

    asyncio.run(_run())


def test_mentor_get_schema_cheatsheet(isolate_test_engine):
    """Verify schema cheatsheet outputs all 26 node and 31 relationship tables with exact property names."""
    async def _run():
        mentor = MentorSystem(engine=isolate_test_engine)
        sheet = await mentor.get_schema_cheatsheet()
        
        assert sheet["total_node_tables"] == 26
        assert sheet["total_relationship_tables"] == 31
        
        nodes = sheet["node_tables"]
        rels = sheet["relationship_tables"]
        
        # Verify critical tables exist
        for expected_node in ["Domain", "Technology", "Company", "PhysicsConstraint", "Constraint", "ResourceNode", "Founder", "Memory", "Decision"]:
            assert expected_node in nodes, f"Missing node table {expected_node}"
            prop_names = [p["name"] for p in nodes[expected_node]]
            assert "id" in prop_names or "name" in prop_names or "description" in prop_names
            
        for expected_rel in ["TECH_IN_DOMAIN", "COMP_IN_DOMAIN", "COMP_BUILDS_TECH", "CONSTRAINS", "ENABLES", "RES_IN_DOMAIN"]:
            assert expected_rel in rels, f"Missing rel table {expected_rel}"
            
        # Verify connections
        conns = sheet["relationship_connections"]
        assert "TECH_IN_DOMAIN" in conns
        assert "COMP_IN_DOMAIN" in conns
        
        # Verify Cypher templates
        templates = sheet["verified_cypher_templates"]
        assert "find_domain_techs" in templates
        assert "find_domain_companies" in templates
        assert "find_physics_constraints" in templates

    asyncio.run(_run())


def test_mcp_mentor_tools_end_to_end(isolate_mentor_progress, isolate_test_engine):
    """Verify all 3 mentor MCP tools can be invoked via server call_tool()."""
    async def _run():
        with patch("future.server.mentor.engine", isolate_test_engine), \
             patch("future.server.engine", isolate_test_engine):
             
            # 1. mentor_get_daily_expedition
            res1 = await call_tool("mentor_get_daily_expedition", {"focus_domain": "auto"})
            assert len(res1) > 0
            data1 = json.loads(res1[0].text)
            assert data1["status"] == "ready_for_teaching"
            
            # 2. mentor_log_expedition
            res2 = await call_tool("mentor_log_expedition", {
                "domain_id": "dom_smr_nuclear",
                "tech_ids": ["tech_liquid_sodium_fast_smr"],
                "key_takeaway": "Liquid metal coolants eliminate pressurized steam explosion hazards.",
                "confidence": 9
            })
            assert len(res2) > 0
            data2 = json.loads(res2[0].text)
            assert data2["status"] == "success"
            
            # 3. mentor_get_schema_cheatsheet
            res3 = await call_tool("mentor_get_schema_cheatsheet", {})
            assert len(res3) > 0
            data3 = json.loads(res3[0].text)
            assert data3["total_node_tables"] == 26
            assert data3["total_relationship_tables"] == 31

    asyncio.run(_run())
