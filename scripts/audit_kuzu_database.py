"""Comprehensive audit of all tables, nodes, and relationships in KùzuDB."""

import asyncio
import json
import os
import sys

sys.path.append(".")

from future.graph.engine import GraphEngine

async def main():
    engine = GraphEngine()

    print("=== 1. Node Tables Audit ===")
    node_tables = [
        "RoadmapTopic", "Skill", "StudySession", "Technology", "MonopolyVector",
        "Monopoly", "Constraint", "PhysicsConstraint", "Idea", "Company",
        "Domain", "MentalModel", "Decision", "Prediction", "Challenge",
        "AgentSwarm", "ASIScenario", "ResourceNode", "FounderLeverage",
        "KnowledgeEpisode", "Memory", "Era", "Opportunity", "Startup", "Competitor"
    ]

    table_census = {}
    for table in node_tables:
        try:
            count_res = await engine.cypher(f"MATCH (n:{table}) RETURN count(n) as count")
            cnt = count_res[0]["count"] if count_res else 0
            
            sample_nodes = []
            if cnt > 0:
                sample_res = await engine.cypher(f"MATCH (n:{table}) RETURN n LIMIT 2")
                sample_nodes = [r["n"] for r in sample_res]
                
            table_census[table] = {
                "count": cnt,
                "status": "RICH" if cnt > 10 else ("SPARSE" if cnt > 0 else "EMPTY"),
                "sample": sample_nodes
            }
        except Exception as e:
            table_census[table] = {"count": 0, "status": "NOT_IN_SCHEMA / ERROR", "error": str(e)}

    print("=== 2. Relationship Tables Audit ===")
    rel_tables = [
        "PREREQUISITE_OF", "ENABLES_SKILL", "LOGGED_IN", "BRIDGES_TO_TECH",
        "APPLIES_CONSTRAINT", "SUPPORTS", "CONTRADICTS", "BELONGS_TO",
        "DEPENDS_ON", "THREATENS", "ENABLES", "CHALLENGES", "APPLIES_TO",
        "CONSTRAINS", "PART_OF"
    ]

    rel_census = {}
    for rel in rel_tables:
        try:
            count_res = await engine.cypher(f"MATCH (a)-[r:{rel}]->(b) RETURN count(r) as count")
            cnt = count_res[0]["count"] if count_res else 0
            
            sample_edges = []
            if cnt > 0:
                sample_res = await engine.cypher(f"MATCH (a)-[r:{rel}]->(b) RETURN a.name, a.id, b.name, b.id LIMIT 2")
                sample_edges = sample_res
                
            rel_census[rel] = {
                "count": cnt,
                "status": "DENSE" if cnt > 20 else ("SPARSE" if cnt > 0 else "EMPTY"),
                "sample": sample_edges
            }
        except Exception as e:
            rel_census[rel] = {"count": 0, "status": "NOT_IN_SCHEMA / ERROR", "error": str(e)}

    # Save full census to JSON
    census_data = {
        "node_tables": table_census,
        "relationship_tables": rel_census
    }

    out_file = "./scripts/kuzu_database_census.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(census_data, f, indent=2)

    print(f"Census report saved to {out_file}")

if __name__ == "__main__":
    asyncio.run(main())
