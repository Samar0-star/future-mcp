"""Empirical verification script for Challenger 2.

Tests:
1. KùzuDB 15 core table row counts.
2. NetworkX graph centrality metrics on raw graph and semantic projection.
3. 4 Hard Currencies thesis verification.
4. Inspection of docs/reports/graph_centrality_report.md.
5. All 94 Prediction nodes: non-null future ISO dates (>= 2026-09-06).
6. evaluate_predictions_job execution and date simulation.
7. Mental model semantic deduplication grouping (257 rows).
"""

from __future__ import annotations

import asyncio
import json
import os
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import kuzu
import networkx as nx

DB_PATH = Path("./asi_graph_db")
WAL_PATH = Path("./asi_graph_db.wal")
REPORT_PATH = Path("./docs/reports/graph_centrality_report.md")

HARD_CURRENCIES = [
    "res_firm_baseload_megawatts",
    "res_exaflops_coherent_compute",
    "res_prime_spatial_territory",
    "res_heavy_rare_earth_alloys",
]

CORE_15_TABLES = [
    "Domain", "Company", "Technology", "Prediction", "PhysicsConstraint",
    "ResourceNode", "ASIScenario", "MentalModel", "MonopolyVector",
    "FounderLeverage", "Idea", "Challenge", "AgentSwarm", "Decision", "KnowledgeEpisode"
]


def create_snapshot():
    tmpdir = tempfile.mkdtemp(prefix="challenger2_test_db_")
    db_copy = os.path.join(tmpdir, "asi_copy.db")
    shutil.copy2(str(DB_PATH), db_copy)
    if WAL_PATH.exists():
        shutil.copy2(str(WAL_PATH), db_copy + ".wal")
    db = kuzu.Database(db_copy, read_only=True)
    conn = kuzu.Connection(db)
    return db, conn, tmpdir


def run_checks():
    print("=" * 70)
    print("CHALLENGER 2: EMPIRICAL VERIFICATION HARNESS")
    print("=" * 70)

    db, conn, tmpdir = create_snapshot()
    try:
        # 1. TABLE COUNTS
        print("\n--- 1. KÙZUDB TABLE ROW COUNTS ---")
        table_counts = {}
        for tbl in CORE_15_TABLES:
            res = conn.execute(f"MATCH (n:{tbl}) RETURN count(n) AS c")
            c = res.get_next()[0]
            table_counts[tbl] = c
            print(f"  {tbl:<20}: {c}")
            assert c > 0, f"Table {tbl} is empty (c={c})!"
        print("All 15 tables strictly > 0 rows: PASS")

        # 2. PREDICTION NODES & FUTURE ISO DATES
        print("\n--- 2. PREDICTION NODES AUDIT ---")
        res = conn.execute("MATCH (p:Prediction) RETURN p.id, p.claim, p.timeframe, p.resolution_date")
        preds = []
        while res.has_next():
            row = res.get_next()
            preds.append({
                "id": row[0],
                "claim": row[1],
                "timeframe": row[2],
                "resolution_date": row[3]
            })

        print(f"Total Prediction nodes found: {len(preds)}")
        assert len(preds) == 94, f"Expected exactly 94 predictions, found {len(preds)}"

        min_allowed_date = "2026-09-06"
        invalid_dates = []
        past_dates = []
        for p in preds:
            rdate = p["resolution_date"]
            if not rdate or not isinstance(rdate, str) or len(rdate) < 10:
                invalid_dates.append((p["id"], rdate))
                continue
            # Validate ISO format YYYY-MM-DD
            try:
                dt = datetime.fromisoformat(rdate[:10])
                if rdate[:10] < min_allowed_date:
                    past_dates.append((p["id"], rdate))
            except Exception as ex:
                invalid_dates.append((p["id"], rdate, str(ex)))

        print(f"Predictions with invalid date format: {len(invalid_dates)}")
        print(f"Predictions with past dates (< {min_allowed_date}): {len(past_dates)}")
        if invalid_dates:
            print(f"  Sample invalid: {invalid_dates[:5]}")
        if past_dates:
            print(f"  Sample past: {past_dates[:5]}")

        assert len(invalid_dates) == 0, f"Found {len(invalid_dates)} invalid prediction dates!"
        assert len(past_dates) == 0, f"Found {len(past_dates)} past prediction dates!"
        print("All 94 Prediction nodes have valid future ISO dates (>= 2026-09-06): PASS")

        # Show date distribution
        year_dist = {}
        for p in preds:
            yr = p["resolution_date"][:4]
            year_dist[yr] = year_dist.get(yr, 0) + 1
        print(f"Prediction resolution date distribution by year: {dict(sorted(year_dist.items()))}")

        # 3. MENTAL MODEL DEDUPLICATION AUDIT
        print("\n--- 3. MENTAL MODEL DEDUPLICATION AUDIT ---")
        res = conn.execute("MATCH (m:MentalModel) RETURN m.id, m.name, m.origin_thinker")
        models = []
        while res.has_next():
            row = res.get_next()
            models.append({
                "id": row[0],
                "name": row[1],
                "origin_thinker": row[2]
            })

        print(f"Total MentalModel nodes: {len(models)}")
        assert len(models) == 257, f"Expected 257 MentalModel rows, found {len(models)}"

        clusters = {}
        for m in models:
            c_key = (str(m.get("name") or "").strip().lower(), str(m.get("origin_thinker") or "").strip().lower())
            clusters.setdefault(c_key, []).append(m["id"])

        print(f"Unique canonical concept clusters: {len(clusters)}")
        print(f"Duplicate redundancy ratio: {len(models) / len(clusters):.2f}x (total {len(models)} / {len(clusters)} unique)")
        print(f"Sample clusters:")
        for k, v in list(clusters.items())[:5]:
            print(f"  - '{k[0]}' by '{k[1]}': {len(v)} occurrences (IDs: {v[:3]}...)")

        assert len(clusters) == 16, f"Expected 16 unique concepts across 257 rows, found {len(clusters)}"
        assert sum(len(v) for v in clusters.values()) == 257, "Data loss detected in cluster mapping!"
        print("Mental model deduplication grouping preserves all 257 items without data loss: PASS")

        # 4. GRAPH TOPOLOGY & CENTRALITY VERIFICATION
        print("\n--- 4. GRAPH TOPOLOGY & CENTRALITY ---")
        G = nx.Graph()
        # Ingest nodes
        node_types = {}
        for tbl in CORE_15_TABLES:
            try:
                res = conn.execute(f"MATCH (n:{tbl}) RETURN n.id")
                while res.has_next():
                    nid = res.get_next()[0]
                    if nid:
                        G.add_node(nid, type=tbl)
                        node_types[nid] = tbl
            except Exception as e:
                print(f"  Warning loading {tbl}: {e}")

        # Ingest relationships
        rel_tables = [
            "COMP_IN_DOMAIN", "RES_IN_DOMAIN", "TECH_IN_DOMAIN",
            "PRED_IN_DOMAIN", "COMP_BUILDS_TECH", "SCENARIO_ENABLES_COMP",
            "DEPENDS_ON", "CONSTRAINS", "THREATENS", "PART_OF"
        ]
        edge_counts = {}
        for rel in rel_tables:
            try:
                res = conn.execute(f"MATCH (a)-[r:{rel}]->(b) RETURN a.id, b.id")
                cnt = 0
                while res.has_next():
                    r = res.get_next()
                    if r[0] and r[1]:
                        G.add_edge(r[0], r[1], rel=rel)
                        cnt += 1
                edge_counts[rel] = cnt
            except Exception as e:
                print(f"  Warning loading rel {rel}: {e}")

        print(f"NetworkX graph built: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")
        print(f"Edges per relationship: {edge_counts}")

        deg = nx.degree_centrality(G)
        betweenness = nx.betweenness_centrality(G, seed=42)

        # Top 10 Degree Centrality
        top_deg = sorted(deg.items(), key=lambda x: x[1], reverse=True)[:10]
        print("\nTop 10 Nodes by Degree Centrality:")
        for rank, (nid, d_val) in enumerate(top_deg, 1):
            print(f"  {rank:2d}. {nid:<35} ({node_types.get(nid, 'Unknown')}): {d_val:.5f} (deg={G.degree(nid)})")

        # Top 10 Betweenness Centrality
        top_bet = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:10]
        print("\nTop 10 Nodes by Betweenness Centrality:")
        for rank, (nid, b_val) in enumerate(top_bet, 1):
            print(f"  {rank:2d}. {nid:<35} ({node_types.get(nid, 'Unknown')}): {b_val:.6f}")

        # Hard Currencies in Raw Graph
        print("\n4 Hard Currencies in Raw Topology:")
        for hc in HARD_CURRENCIES:
            d_val = deg.get(hc, 0.0)
            b_val = betweenness.get(hc, 0.0)
            raw_d = G.degree(hc) if hc in G else 0
            neighbors = list(G.neighbors(hc)) if hc in G else []
            print(f"  {hc:<32}: deg={raw_d}, degree_cent={d_val:.6f}, bet_cent={b_val:.6f}, neighbors={neighbors}")
            # Verify they are leaves in raw topology
            assert raw_d == 1, f"Expected {hc} raw degree == 1, got {raw_d}"
            assert b_val == 0.0, f"Expected {hc} betweenness == 0.0, got {b_val}"

        print("Empirical confirmation: In raw graph topology, 4 Hard Currencies are peripheral leaves (degree=1, betweenness=0.0): PASS")

        # Semantic Projection: Company -> Domain -> ResourceNode
        # In the semantic domain structure, companies belong to domains (COMP_IN_DOMAIN),
        # and resource nodes belong to domains (RES_IN_DOMAIN).
        # When we project Company -> ResourceNode via shared Domain:
        print("\n--- 4B. SEMANTIC PROJECTION (Company -> Domain -> ResourceNode) ---")
        bipartite_G = nx.Graph()
        for hc in HARD_CURRENCIES:
            bipartite_G.add_node(hc, type="ResourceNode")

        # Find domains containing hard currencies
        hc_domains = {}
        for hc in HARD_CURRENCIES:
            res = conn.execute(f"MATCH (r:ResourceNode {{id: '{hc}'}})-[:RES_IN_DOMAIN]->(d:Domain) RETURN d.id")
            doms = [res.get_next()[0] for _ in range(1) if res.has_next()]
            hc_domains[hc] = doms[0] if doms else None

        print(f"Hard Currencies parent domains: {hc_domains}")

        # Companies connected to these domains
        comp_count_per_hc = {}
        for hc, dom in hc_domains.items():
            if dom:
                res = conn.execute(f"MATCH (c:Company)-[:COMP_IN_DOMAIN]->(d:Domain {{id: '{dom}'}}) RETURN count(c)")
                cnt = res.get_next()[0]
                comp_count_per_hc[hc] = cnt
                # Add projection edges
                res_comps = conn.execute(f"MATCH (c:Company)-[:COMP_IN_DOMAIN]->(d:Domain {{id: '{dom}'}}) RETURN c.id")
                while res_comps.has_next():
                    cid = res_comps.get_next()[0]
                    bipartite_G.add_edge(cid, hc)

        print(f"Direct dependent companies per Hard Currency via Domain bridge: {comp_count_per_hc}")
        print(f"Bipartite Projection Graph: {bipartite_G.number_of_nodes()} nodes, {bipartite_G.number_of_edges()} edges")
        proj_deg = nx.degree_centrality(bipartite_G)
        proj_bet = nx.betweenness_centrality(bipartite_G)
        print("Semantic Projection Centrality for 4 Hard Currencies:")
        for hc in HARD_CURRENCIES:
            print(f"  {hc:<32}: projected_deg={bipartite_G.degree(hc)}, proj_deg_cent={proj_deg.get(hc, 0.0):.5f}, proj_bet_cent={proj_bet.get(hc, 0.0):.5f}")

        # 5. VERIFY docs/reports/graph_centrality_report.md
        print("\n--- 5. REPORT INSPECTION ---")
        assert REPORT_PATH.exists(), f"Report does not exist at {REPORT_PATH}"
        report_text = REPORT_PATH.read_text(encoding="utf-8")
        print(f"Report length: {len(report_text)} bytes, {len(report_text.splitlines())} lines")
        for hc in HARD_CURRENCIES:
            assert hc in report_text, f"Report missing reference to {hc}"
        assert "4 Hard Currencies" in report_text
        assert "Top Entities by Degree Centrality" in report_text
        assert "Top Entities by Betweenness Centrality" in report_text
        assert "dom_energy" in report_text
        print("Report contents and structure: PASS")

    finally:
        del conn
        del db
        shutil.rmtree(tmpdir, ignore_errors=True)

    # 6. ASYNC TEST: evaluate_predictions_job & deduplicate_mental_models
    print("\n--- 6. ASYNC EVALUATE PREDICTIONS JOB ---")
    from future.systems.operator import evaluate_predictions_job, deduplicate_mental_models

    async def test_async_jobs():
        eval_res = await evaluate_predictions_job()
        print(f"evaluate_predictions_job result: {eval_res}")
        assert eval_res["status"] == "success"
        assert eval_res["total_predictions"] == 94
        assert eval_res["active_unresolved"] == 94
        assert eval_res["mature_for_review"] == 0  # No predictions mature yet because all >= 2026-09-06!
        print("Live evaluation job correctly found 94 active, 0 mature as of 2026-09-06: PASS")

        # Simulate evaluation at future date (e.g. 2029-01-01)
        # We can test this by checking how the logic reacts to dates
        from datetime import datetime, timezone
        db, conn, tmpdir = create_snapshot()
        try:
            res = conn.execute("MATCH (p:Prediction) RETURN p.id, p.resolution_date, p.resolved")
            simulated_active = 0
            simulated_mature_2028 = 0
            simulated_mature_2035 = 0
            while res.has_next():
                row = res.get_next()
                rdate = row[1] or "2028-12-31"
                resolved = row[2]
                if not resolved:
                    simulated_active += 1
                    if rdate <= "2028-12-31":
                        simulated_mature_2028 += 1
                    if rdate <= "2035-12-31":
                        simulated_mature_2035 += 1

            print(f"Simulated timeline checks:")
            print(f"  At 2026-09-06: active={simulated_active}, mature=0")
            print(f"  At 2028-12-31: active={simulated_active}, mature={simulated_mature_2028}")
            print(f"  At 2035-12-31: active={simulated_active}, mature={simulated_mature_2035}")
            assert simulated_mature_2028 > 0, "Expected predictions mature by 2028"
            assert simulated_mature_2035 >= simulated_mature_2028, "Cumulative mature predictions should grow"
            print("Simulated future timeline prediction evaluation: PASS")
        finally:
            del conn
            del db
            shutil.rmtree(tmpdir, ignore_errors=True)

        dedup_res = await deduplicate_mental_models(dry_run=True)
        print(f"deduplicate_mental_models result: {dedup_res}")
        assert dedup_res["total_models"] == 257
        assert dedup_res["unique_concepts"] == 16
        assert dedup_res["prunable_duplicates"] == 241
        print("Deduplication dry run matches exact cluster metrics: PASS")

    asyncio.run(test_async_jobs())

    print("\n" + "=" * 70)
    print("ALL EMPIRICAL CHECKS PASSED PERFECTLY!")
    print("=" * 70)


if __name__ == "__main__":
    run_checks()
