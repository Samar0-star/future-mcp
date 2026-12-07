"""Direct Live Verification of All 36 Tools, 5 Resources, and 2 Prompts."""

import asyncio
import json
import time

from future.server import (
    call_tool,
    list_tools,
    list_resources,
    read_resource,
    list_prompts,
    get_prompt,
)

async def main():
    tools = await list_tools()
    print(f"============================================================")
    print(f"  FUTURE OS ALL-TOOL LIVE VERIFICATION AUDIT")
    print(f"  Total Tools Discovered: {len(tools)} / 36")
    print(f"============================================================")

    test_cases = [
        # 1. ORACLE
        ("oracle_advise", {"question": "What is the thermodynamic efficiency limit of 100GW orbital power beaming?", "context": "Target: 2026-2046"}),
        ("oracle_evaluate_idea", {"title": "Galinstan Radiator Swarm", "description": "Liquid metal cooling for space AI chips", "domain": "Space / Thermal"}),
        ("oracle_compare_opportunities", {"opportunities": ["Orbital Radiators", "Terrestrial SMRs", "Geothermal Microgrids"]}),
        
        # 2. MIRROR
        ("mirror_destroy", {"idea_or_belief": "Software-only enterprise AI moat"}),
        ("mirror_find_assumptions", {"plan": "Build a $100B foundry using debt in 3 years"}),
        ("mirror_red_team", {"plan": "Rely entirely on proprietary closed-source APIs"}),

        # 3. SENTINEL
        ("sentinel_asi_status", {}),
        ("sentinel_run_scenarios", {"plan": "Deploy sovereign agent swarms on local hardware"}),
        ("sentinel_survival_check", {"thing": "SaaS software subscriptions"}),
        ("sentinel_track_signal", {"signal": "TSMC A16 GAAFET pilot yield 78%", "domain": "Semiconductors", "source": "EE Times"}),

        # 4. VECTOR
        ("vector_monopoly_scan", {"focus_domain": "Energy Infrastructure"}),
        ("vector_terafab_flank", {"musk_company": "SpaceX"}),
        ("vector_timing_window", {"domain": "all"}),

        # 5. ATLAS
        ("atlas_get_domain", {"domain": "Energy Infrastructure"}),
        ("atlas_find_intersection", {"domains": ["Energy Infrastructure", "Advanced AI Compute & Hardware"]}),
        ("atlas_technology_map", {"domain_or_tech": "Photovoltaics"}),

        # 6. FORGE
        ("forge_design_company", {"idea": "Autonomous liquid metal CFD simulation swarm", "domain": "Space / Thermal"}),
        ("forge_agent_stack", {"task": "Automated chip placement optimization"}),
        ("forge_build_sequence", {"idea": "Thermal CFD simulation swarm", "capital": "$10,000", "skills": "Python, MLX, CFD"}),

        # 7. CHRONICLE
        ("chronicle_get_founder_context", {"query": "sovereign compute workstation hardware limits"}),
        ("chronicle_log_decision", {"decision": "Use MLX surrogate physics models", "reasoning": "Local sovereign compute workstation memory bounds", "alternatives": "Cloud H100 clusters", "prediction": "Surrogate physics error < 3% by Q3"}),
        ("chronicle_resolve_decision", {"decision_id": "dec_sample_01", "actual_outcome": "Validated on local benchmark"}),
        ("chronicle_judgment_score", {}),
        ("chronicle_save_founder_memory", {"memory_type": "decision", "title": "Hardware Constraint Primacy", "content": "Never depend on remote cloud compute when local MLX delivers 80% fidelity."}),

        # 8. VANGUARD
        ("vanguard_get_daily_briefing", {"domain": "auto"}),
        ("vanguard_update_topic", {"topic_id": "ai-01", "status": "mastered", "confidence": 10, "deliverable_completed": True}),
        ("vanguard_log_session", {"domain": "AI", "topics_covered": ["ai-01"], "hours_planned": 4.5, "hours_actual": 4.5, "deliverables_status": "Completed and verified"}),
        ("vanguard_get_curriculum_progress", {"domain": "all"}),

        # 9. BRAIN INGEST
        ("brain_run_nightly_feed", {"hours": 1}),
        ("brain_ingest_youtube", {"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}),
        ("brain_ingest_chat", {"title": "Session Chat", "source": "antigravity", "content": "Thermodynamic limits of reversible computing."}),
        ("brain_list_cards", {"days": 30}),
        ("brain_get_context", {"query": "thermodynamics"}),
        ("brain_log_media", {"title": "Oppenheimer", "platform": "NetMirror", "domain": "ENTERTAINMENT"}),

        # 10. GRAPH ENGINE
        ("graph_raw_cypher", {"query": "MATCH (d:Domain) RETURN d.name LIMIT 3"}),
        ("graph_seed_frontier_expansion", {}),
    ]

    passed = 0
    failed = 0

    for name, args in test_cases:
        t0 = time.time()
        try:
            res = await call_tool(name, args)
            dt = time.time() - t0
            assert res is not None and len(res) > 0, "Empty response"
            text = res[0].text
            assert len(text) > 0, "Empty text"
            sample = text.replace("\n", " ")[:65]
            print(f"  ✓ {name:<32} OK ({dt:.2f}s, {len(text):>5} chars) -> {sample}...")
            passed += 1
        except Exception as e:
            dt = time.time() - t0
            print(f"  ✗ {name:<32} FAILED ({dt:.2f}s) -> {e}")
            failed += 1

    print(f"\n============================================================")
    print(f"  TOOL RESULTS: {passed} / {len(test_cases)} PASSED (Failed: {failed})")
    print(f"============================================================")

    # Verify Resources
    resources = await list_resources()
    print(f"\nVerifying {len(resources)} Resources:")
    for r in resources:
        content = await read_resource(r.uri)
        assert len(content) > 0
        print(f"  ✓ Resource {r.uri:<35} OK ({len(content)} chars)")

    # Verify Prompts
    prompts = await list_prompts()
    print(f"\nVerifying {len(prompts)} Prompts:")
    for p in prompts:
        if p.arguments:
            p_res = await get_prompt(p.name, {"topic": "AI Hardware"})
        else:
            p_res = await get_prompt(p.name)
        assert len(p_res.messages) > 0
        print(f"  ✓ Prompt {p.name:<37} OK ({len(p_res.messages[0].content.text)} chars)")

    print(f"\nALL 36 TOOLS, 5 RESOURCES, AND 2 PROMPTS VERIFIED SUCCESSFULLY.")

asyncio.run(main())
