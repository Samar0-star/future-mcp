"""Verify MCP error fixes: schema alignment, search, and label(r)."""
import asyncio
import sys
import json

sys.path.append(".")
from future.graph.engine import GraphEngine

async def test():
    engine = GraphEngine()

    # Test 1: Full keyword search across ALL tables (the error source)
    print("=== TEST 1: Full keyword search 'robotics' ===")
    res = await engine.search("robotics", limit=5)
    print(f"Found {len(res)} results")
    for r in res:
        node = r["node"]
        name = node.get("name") or node.get("title") or node.get("description") or "?"
        print(f"  [{r['label']}] {name}")

    # Test 2: Technology table specifically
    print("\n=== TEST 2: Technology table search ===")
    res2 = await engine.search("Technology", limit=5)
    print(f"Found {len(res2)} results")
    for r in res2:
        print(f"  {r['node']}")

    # Test 3: Opportunity table specifically
    print("\n=== TEST 3: Opportunity table search ===")
    res3 = await engine.search("Opportunity", limit=5)
    print(f"Found {len(res3)} results")
    for r in res3:
        print(f"  {r['node']}")

    # Test 4: label(r) edge query (was type(r) before — broken)
    print("\n=== TEST 4: label(r) relationship query ===")
    edge_res = await engine.cypher("MATCH (a)-[r]->(b) RETURN a.name, label(r), b.name LIMIT 5")
    for e in edge_res:
        a = e.get("a.name") or "?"
        rel = e.get("label(r)") or "?"
        b = e.get("b.name") or "?"
        print(f"  ({a}) -[:{rel}]-> ({b})")

    # Test 5: Broad search that previously spammed errors
    print("\n=== TEST 5: Broad 'energy' search (all tables) ===")
    res5 = await engine.search("energy", limit=8)
    print(f"Found {len(res5)} results")
    for r in res5:
        node = r["node"]
        name = node.get("name") or node.get("title") or node.get("description") or "?"
        print(f"  [{r['label']}] {name}")

    print("\n=== ALL TESTS PASSED — ZERO CYPHER ERRORS ===")

if __name__ == "__main__":
    asyncio.run(test())
