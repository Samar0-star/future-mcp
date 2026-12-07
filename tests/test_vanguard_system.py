"""Test Vanguard System and MCP integration."""

import asyncio
import json
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from future.systems.vanguard import VanguardSystem
from future.graph.engine import GraphEngine

async def run_tests():
    engine = GraphEngine()
    vanguard = VanguardSystem(engine)

    print("=== TEST 1: Curriculum Progress ===")
    progress = await vanguard.get_curriculum_progress("all")
    print(f"Total topics: {progress['total_topics']}")
    print(f"Mastered: {progress['mastered']}")
    print(f"In progress: {progress['in_progress']}")
    print(f"Untouched: {progress['untouched']}")
    print(f"Mastery %: {progress['mastery_percentage']}%")

    print("\n=== TEST 2: Daily Briefing (Engineering) ===")
    briefing_eng = await vanguard.get_daily_briefing("Engineering")
    print(f"Domain: {briefing_eng['domain']}")
    print(f"Target Hours: {briefing_eng.get('target_hours')}")
    print(f"Blocks: {len(briefing_eng.get('blocks', []))}")
    if briefing_eng.get("blocks"):
        b1 = briefing_eng["blocks"][0]
        print(f"Block 1: {b1.get('topic_name')} (Phase: {b1.get('phase')}, Focus: {b1.get('focus_level')})")

    print("\n=== TEST 3: Daily Briefing (AI) ===")
    briefing_ai = await vanguard.get_daily_briefing("AI")
    print(f"Domain: {briefing_ai['domain']}")
    if briefing_ai.get("blocks"):
        b1 = briefing_ai["blocks"][0]
        print(f"Block 1: {b1.get('topic_name')} (Phase: {b1.get('phase')}, Focus: {b1.get('focus_level')})")

    print("\n=== TEST 4: Cypher Prerequisite Traversal ===")
    query = """
    MATCH (p:RoadmapTopic)-[:PREREQUISITE_OF]->(t:RoadmapTopic)
    RETURN p.name, t.name
    LIMIT 5
    """
    res = await engine.cypher(query)
    for r in res:
        print(f"  {r['p.name']}  -->  {r['t.name']}")

    print("\n=== TEST 5: Skills Connected to Topics ===")
    s_query = """
    MATCH (t:RoadmapTopic)-[:ENABLES_SKILL]->(s:Skill)
    RETURN s.name, count(t) as topics_count
    """
    s_res = await engine.cypher(s_query)
    for r in s_res:
        print(f"  Skill '{r['s.name']}': {r['topics_count']} topics linked")

    print("\nALL TESTS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    asyncio.run(run_tests())
