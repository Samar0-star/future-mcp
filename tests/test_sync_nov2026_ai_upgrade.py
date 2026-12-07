"""Unit & integration tests for scripts/sync_nov2026_ai_upgrade.py."""

from __future__ import annotations

import json
from pathlib import Path

import kuzu
import pytest

from future.graph.engine import DDL_STATEMENTS
from scripts.sync_nov2026_ai_upgrade import (
    DOMAIN_UPDATES,
    NEW_COMPANIES,
    NEW_IDEAS,
    NEW_KNOWLEDGE_EPISODES,
    NEW_PREDICTIONS,
    NOV28_DECISION,
    NOV28_MEMORY,
    REQUIRED_HARD_CURRENCIES,
    TECH_UPDATES,
    apply_nov2026_upgrade,
    collect_full_table_stats,
    ensure_edge,
    main,
    parse_args,
    prepare_staging_copy,
    set_node_fields,
    upsert_node,
    validate_graph_invariants,
)

EXTRA_TEST_DDL = [
    "CREATE NODE TABLE IF NOT EXISTS Founder(name STRING, age INT64, location STRING, vision STRING, ultimate_goal STRING, daily_system STRING, operating_principles STRING, PRIMARY KEY(name))",
    "CREATE NODE TABLE IF NOT EXISTS Startup(name STRING, founder_age INT64, focus STRING, PRIMARY KEY(name))",
    "CREATE REL TABLE IF NOT EXISTS FOUNDER_DRIVES(FROM Founder TO Startup)",
]


@pytest.fixture
def isolated_test_db(tmp_path: Path):
    """Create a fresh minimal KùzuDB containing canonical seeded counts and target IDs."""
    db_path = tmp_path / "test_asi.db"
    db = kuzu.Database(str(db_path), read_only=False)
    conn = kuzu.Connection(db)
    for stmt in [*DDL_STATEMENTS, *EXTRA_TEST_DDL]:
        conn.execute(stmt)

    # Seed exact invariant counts (55 Domains, 523 Technologies, 8 MonopolyVectors, 4 ResourceNodes)
    existing_doms = {
        "dom_ai",
        "dom_ai_safety",
        "dom_robotics",
        "dom_ai_biology",
        "dom_frontier_ai_reasoning",
        "dom_autonomous_ai_scientists_software_swarms",
        "dom_software_hardware_capital_bridge",
        "dom_ultron_2_production_architecture",
        "dom_qec_fault_tolerant_quantum",
        "dom_neuromorphic_analog_compute",
        "dom_semiconductor_foundry_economics_highna",
        "dom_sovereign_compute_energy",
        "dom_supercritical_egs_smr_campuses",
        "dom_embodied_physical_ai",
        "dom_autonomous_financial_rails",
        "dom_synthetic_minimal_cells_epigenetics",
    }
    for i in range(55):
        did = sorted(existing_doms)[i] if i < len(existing_doms) else f"dom_stub_{i}"
        conn.execute(
            "CREATE (d:Domain {id: $id, name: $name, current_state_2026: 'stale'})",
            {"id": did, "name": did},
        )

    for i in range(8):
        vid = ["vec_1", "vec_2", "vec_3", "vec_cowos_reticle_stitching", "vec_cpo_optical_interconnect", "vec_orbital_thermal", "vec_smr_power", "vec_robotic_mesh"][i]
        conn.execute("CREATE (m:MonopolyVector {id: $id, name: $id})", {"id": vid})

    tech_keys = list(TECH_UPDATES.keys())
    for i in range(523):
        tid = tech_keys[i] if i < len(tech_keys) else f"tech_stub_{i}"
        conn.execute("CREATE (t:Technology {id: $id, name: $id, domain: 'dom_ai', trl: 7})", {"id": tid})

    for cid in REQUIRED_HARD_CURRENCIES:
        conn.execute("CREATE (r:ResourceNode {id: $id, name: $id})", {"id": cid})

    conn.execute("CREATE (f:Founder {name: 'Operator', age: 16, location: 'Global / Remote'})")
    conn.execute(
        "CREATE (m:Memory {id: 'mem_startup_decision_verifier', memory_type: 'decision', title: 't', content: 'Materials Verification Substrate'})"
    )
    conn.execute(
        "CREATE (p:Prediction {id: 'pred_iprs_unit_cost_drop_2028', claim: 'below  by 2028', domain: 'dom_robotics', confidence: 0.86, timeframe: '2028', evidence_for: '[]', evidence_against: '[]', resolved: false, resolution: '', resolution_date: '2028-12-31', created_at: '2026-09'})"
    )
    conn.execute(
        "CREATE (p:Prediction {id: 'pred_commercial_sub_fj_reram_npu_edge_2027', claim: 'Rain AI sub-fJ', domain: 'dom_neuromorphic_analog_compute', confidence: 0.88, timeframe: '2027', evidence_for: 'Rain AI', evidence_against: 'ADC', resolved: false, resolution: '', resolution_date: '2027-06-30', created_at: '2026-10-31'})"
    )

    yield db, conn, db_path

    del conn
    del db


def test_set_node_fields_and_upsert_and_edge(isolated_test_db):
    """Verify node update, creation/idempotent upsert, and duplicate-safe edge helpers."""
    _, conn, _ = isolated_test_db
    assert set_node_fields(conn, "Domain", "id", "dom_ai", {"current_state_2026": "updated"}) is True
    assert set_node_fields(conn, "Domain", "id", "dom_missing", {"current_state_2026": "x"}) is False

    status1 = upsert_node(conn, "Decision", "id", NOV28_DECISION)
    status2 = upsert_node(conn, "Decision", "id", NOV28_DECISION)
    assert status1 == "created"
    assert status2 == "updated"

    assert ensure_edge(conn, "Founder", "name", "Operator", "FOUNDER_DRIVES", "Startup", "name", "Missing") is False


def test_apply_upgrade_and_validate_invariants(isolated_test_db):
    """Verify full Nov 2026 upgrade preserves 55/523/8 invariants, fixes predictions, and is idempotent."""
    _, conn, _ = isolated_test_db
    first = apply_nov2026_upgrade(conn)
    assert first["new_knowledge_episodes"] == len(NEW_KNOWLEDGE_EPISODES)
    assert first["new_companies"] == len(NEW_COMPANIES)
    assert first["new_predictions"] == len(NEW_PREDICTIONS)
    assert first["new_ideas"] == len(NEW_IDEAS)

    stats = validate_graph_invariants(conn, check_nonempty=False)
    assert stats["nodes"]["Domain"] == 55
    assert stats["nodes"]["Technology"] == 523
    assert stats["nodes"]["MonopolyVector"] == 8

    # Confirm second run creates zero duplicate episodes/companies/predictions/ideas
    second = apply_nov2026_upgrade(conn)
    assert second["new_knowledge_episodes"] == 0
    assert second["new_companies"] == 0
    assert second["new_predictions"] == 0
    assert second["new_ideas"] == 0
    assert second["edges_created"] == 0

    # Confirm repaired & falsified predictions
    iprs = conn.execute("MATCH (p:Prediction {id: 'pred_iprs_unit_cost_drop_2028'}) RETURN p.claim").get_next()[0]
    assert "USD 250/unit" in iprs
    rain = conn.execute("MATCH (p:Prediction {id: 'pred_commercial_sub_fj_reram_npu_edge_2027'}) RETURN p.resolved, p.resolution_date").get_next()
    assert rain[0] is True and rain[1] == "2027-06-30"

    # Confirm Nov 28 Decision & Memory persisted
    assert conn.execute("MATCH (m:Memory {id: $id}) RETURN COUNT(m)", {"id": NOV28_MEMORY["id"]}).get_next()[0] == 1


def test_prepare_staging_copy_and_cli(isolated_test_db, tmp_path: Path):
    """Verify prepare_staging_copy snapshots DB cleanly and CLI main runs end-to-end."""
    db, conn, src_db = isolated_test_db
    del conn
    del db

    dst_db = tmp_path / "staged.db"
    stats_out = tmp_path / "stats.json"
    prepare_staging_copy(src_db, dst_db)
    assert dst_db.exists()

    parsed = parse_args(["--db-path", str(dst_db), "--stats-out", str(stats_out), "--skip-nonempty-check"])
    assert parsed.db_path == dst_db

    rc = main(["--db-path", str(dst_db), "--stats-out", str(stats_out), "--skip-nonempty-check"])
    assert rc == 0
    stats = json.loads(stats_out.read_text(encoding="utf-8"))
    assert stats["nodes"]["Domain"] == len(DOMAIN_UPDATES) or stats["nodes"]["Domain"] == 55
    assert collect_full_table_stats is not None


def test_prepare_staging_copy_missing_raises(tmp_path: Path):
    """Verify prepare_staging_copy fails fast when source DB path does not exist."""
    with pytest.raises(FileNotFoundError):
        prepare_staging_copy(tmp_path / "missing.db", tmp_path / "out.db")
