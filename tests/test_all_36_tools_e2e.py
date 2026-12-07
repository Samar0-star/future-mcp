"""Exhaustive End-to-End Test Suite for All 36 FUTURE OS MCP Tools.

Validates:
1. All 36 exposed MCP tools callable with valid payloads and return types.TextContent.
2. All 5 MCP resources return non-empty content.
3. All 2 MCP prompts return structured system instructions.
"""

import asyncio
from unittest.mock import patch
import pytest

from future.server import (
    call_tool,
    list_tools,
    list_resources,
    read_resource,
    list_prompts,
    get_prompt,
)


import os
import shutil
import tempfile
from future.graph.engine import GraphEngine

@pytest.fixture
def isolate_database():
    """Isolate asi_graph_db during tool execution so writes do not mutate or lock production DB."""
    tmpdir = tempfile.mkdtemp(prefix="future_os_e2e_db_")
    db_copy = os.path.join(tmpdir, "asi_test.db")
    src = "./asi_graph_db"
    if os.path.exists(src):
        shutil.copy2(src, db_copy)
    if os.path.exists(src + ".wal"):
        shutil.copy2(src + ".wal", db_copy + ".wal")
    
    test_engine = GraphEngine(db_path=db_copy, read_only=False)
    with patch("future.server.engine", test_engine), \
         patch("future.server.oracle.engine", test_engine), \
         patch("future.server.mirror.engine", test_engine), \
         patch("future.server.sentinel.engine", test_engine), \
         patch("future.server.vector.engine", test_engine), \
         patch("future.server.atlas.engine", test_engine), \
         patch("future.server.forge.engine", test_engine), \
         patch("future.server.chronicle.engine", test_engine), \
         patch("future.server.vanguard.engine", test_engine), \
         patch("future.server.mentor.engine", test_engine):
        yield test_engine
    
    try:
        test_engine.close()
        import gc
        gc.collect()
    except Exception:
        pass
    shutil.rmtree(tmpdir, ignore_errors=True)


@pytest.fixture
def mock_llm():
    async def _mock(*args, **kwargs):
        return "Mocked high-signal LLM strategic response."
    return _mock


def test_tool_count_is_39():
    """Verify that exactly 39 tools are declared in list_tools()."""
    async def _run():
        tools = await list_tools()
        assert len(tools) == 39, f"Expected 39 tools, got {len(tools)}"
        names = {t.name for t in tools}
        expected_prefixes = {"oracle_", "mirror_", "sentinel_", "vector_", "atlas_", "forge_", "chronicle_", "vanguard_", "brain_", "graph_", "mentor_"}
        for name in names:
            assert any(name.startswith(p) for p in expected_prefixes), f"Unknown tool prefix: {name}"
    asyncio.run(_run())


def test_resources_and_prompts():
    """Verify that all 5 resources and 2 prompts are accessible and return content."""
    async def _run():
        res_list = await list_resources()
        assert len(res_list) == 5, f"Expected 5 resources, got {len(res_list)}"
        for r in res_list:
            content = await read_resource(r.uri)
            assert len(content) > 10, f"Empty content for resource {r.uri}"

        p_list = await list_prompts()
        assert len(p_list) == 2, f"Expected 2 prompts, got {len(p_list)}"
        for p in p_list:
            if p.arguments:
                p_res = await get_prompt(p.name, {"topic": "AI Hardware"})
            else:
                p_res = await get_prompt(p.name)
            assert len(p_res.messages) > 0
            assert len(p_res.messages[0].content.text) > 50

    asyncio.run(_run())


def test_all_36_tools_execution(isolate_database, mock_llm):
    """Execute each of the 36 tools to verify end-to-end execution without exceptions."""
    cases = [
        # Oracle (3)
        ("oracle_advise", {"question": "How to bottleneck compute?"}),
        ("oracle_evaluate_idea", {"title": "Space Solar", "description": "Orbital solar array", "domain": "Energy Infrastructure"}),
        ("oracle_compare_opportunities", {"opportunities": ["Orbital Radiators", "Terrestrial Nuclear SMRs"]}),
        # Mirror (3)
        ("mirror_destroy", {"idea_or_belief": "Software-only AI moats"}),
        ("mirror_find_assumptions", {"plan": "Build a $100B gigafab using debt"}),
        ("mirror_red_team", {"plan": "Rely entirely on public cloud APIs"}),
        # Sentinel (4)
        ("sentinel_asi_status", {}),
        ("sentinel_run_scenarios", {"plan": "Build sovereign AI agents"}),
        ("sentinel_survival_check", {"thing": "SaaS software subscriptions"}),
        ("sentinel_track_signal", {"signal": "TSMC 1.4nm pilot", "domain": "Semiconductors", "source": "EE Times"}),
        # Vector (3)
        ("vector_monopoly_scan", {"focus_domain": "Energy Infrastructure"}),
        ("vector_terafab_flank", {"musk_company": "SpaceX"}),
        ("vector_timing_window", {"domain": "all"}),
        # Atlas (3)
        ("atlas_get_domain", {"domain": "Energy Infrastructure"}),
        ("atlas_find_intersection", {"domains": ["Energy Infrastructure", "Advanced AI Compute & Hardware"]}),
        ("atlas_technology_map", {"domain_or_tech": "Photovoltaics"}),
        # Forge (3)
        ("forge_design_company", {"idea": "Galinstan orbital radiator loops", "domain": "Space / Thermal"}),
        ("forge_agent_stack", {"task": "Automated chip placement optimization"}),
        ("forge_build_sequence", {"idea": "Thermal CFD simulation swarm", "capital": "$50k", "skills": "Python, MLX, CFD"}),
        # Chronicle (5)
        ("chronicle_log_decision", {"decision": "Focus on thermal bottlenecks", "reasoning": "First principles physics", "alternatives": "SaaS apps", "prediction": "Thermal becomes #1 cost by 2028"}),
        ("chronicle_resolve_decision", {"decision_id": "dec_mock_001", "actual_outcome": "Validated"}),
        ("chronicle_judgment_score", {}),
        ("chronicle_save_founder_memory", {"memory_type": "decision", "title": "Thermal Priority", "content": "Focus exclusively on physical atoms."}),
        ("chronicle_get_founder_context", {"query": "sovereign compute"}),
        # Vanguard (4)
        ("vanguard_get_daily_briefing", {"domain": "auto"}),
        ("vanguard_update_topic", {"topic_id": "ai-01", "status": "mastered", "confidence": 10}),
        ("vanguard_log_session", {"domain": "AI", "topics_covered": ["ai-01"], "hours_planned": 4.5, "hours_actual": 4.5, "deliverables_status": "Completed deliverable"}),
        ("vanguard_get_curriculum_progress", {"domain": "all"}),
        # Brain Ingest (6)
        ("brain_run_nightly_feed", {"hours": 1}),
        ("brain_ingest_youtube", {"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}),
        ("brain_ingest_chat", {"title": "Session Chat", "source": "antigravity", "content": "Discussing thermodynamic limits."}),
        ("brain_list_cards", {"days": 30}),
        ("brain_get_context", {"query": "thermodynamics"}),
        ("brain_log_media", {"title": "Interstellar", "platform": "NetMirror", "domain": "ENTERTAINMENT"}),
        # Mentor (3)
        ("mentor_get_daily_expedition", {"focus_domain": "auto"}),
        ("mentor_log_expedition", {"domain_id": "dom_ai", "tech_ids": ["tech_1"], "key_takeaway": "Test takeaway", "confidence": 8}),
        ("mentor_get_schema_cheatsheet", {}),
        # Engine (2)
        ("graph_raw_cypher", {"query": "MATCH (d:Domain) RETURN d.name LIMIT 2"}),
        ("graph_seed_frontier_expansion", {}),
    ]

    assert len(cases) == 39, f"Expected test cases for 39 tools, got {len(cases)}"

    async def _mock_daily_feed(*args, **kwargs):
        return {"status": "complete", "total_cards_created": 2, "youtube_insights": 0}

    async def _run_all():
        with patch("future.systems.oracle.ask_llm", mock_llm), \
             patch("future.systems.mirror.ask_llm", mock_llm), \
             patch("future.systems.sentinel.ask_llm", mock_llm), \
             patch("future.systems.vector.ask_llm", mock_llm), \
             patch("future.systems.atlas.ask_llm", mock_llm), \
             patch("future.systems.forge.ask_llm", mock_llm), \
             patch("future.systems.chronicle.ask_llm", mock_llm), \
             patch("future.reasoning.llm_client.ask_llm", mock_llm), \
             patch("future.systems.brain_ingest.run_daily_feed", _mock_daily_feed), \
             patch("future.systems.frontier_radar.run_frontier_radar_ingest", return_value={"status": "complete", "papers_evaluated": 1, "papers_ingested": 1}), \
             patch("future.systems.brain_ingest.fetch_youtube_transcript", return_value="Mocked transcript for video"):
            for tool_name, args in cases:
                res = await call_tool(tool_name, args)
                assert res is not None, f"Tool {tool_name} returned None"
                assert len(res) > 0, f"Tool {tool_name} returned empty content list"
                assert hasattr(res[0], "text"), f"Tool {tool_name} content missing text field"
                assert len(res[0].text) > 0, f"Tool {tool_name} returned empty text"

    asyncio.run(_run_all())
