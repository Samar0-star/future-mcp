# E2E Test Infra: FUTURE OS Operator Layer

## Test Philosophy
- Requirement-driven, opaque-box testing derived directly from `ORIGINAL_REQUEST.md` and `PROJECT.md`.
- Progressive testability: All test cases must isolate dependencies, validate strict interface contracts, and execute without causing lock contention or side effects.
- Systematic 4-tier methodology:
  * **Tier 1: Feature Coverage** (>=5 test cases per feature covering happy-paths and canonical behavior across R1-R5).
  * **Tier 2: Boundary & Corner Cases** (covering edge cases, empty tables, invalid scores, missing columns, zero/negative values, and out-of-range dates).
  * **Tier 3: Cross-Feature Combinations** (multi-hop pipeline flows across FounderLeverage, ORACLE, MIRROR, FORGE, Prediction evaluation, and KnowledgeEpisode graph linking).
  * **Tier 4: Real-World Acceptance Scenarios** (realistic operator workflows executing intake -> idea formulation -> red-teaming -> company swarm design -> graph analytics -> decision logging).
  * **Acceptance Criteria Verification** (verifying all 15 entity tables in KùzuDB have strictly > 0 rows, 94 predictions have valid future resolution dates, graph centrality rankings exist for Company and ResourceNode entities, and db_stats.json reflects 0 empty tables).

## Feature Inventory
| # | Feature | Source | Tier 1 | Tier 2 | Tier 3 |
|---|---------|--------|:------:|:------:|:------:|
| 1 | R1: FounderLeverage Intake & Baseline Integration | ORIGINAL_REQUEST §R1 | 5 | 2 | ✓ |
| 2 | R2: Concrete Idea Formulation Across Monopoly Vectors | ORIGINAL_REQUEST §R2 | 5 | 2 | ✓ |
| 3 | R3: Adversarial Red-Teaming of Core Theses (MIRROR) | ORIGINAL_REQUEST §R3 | 5 | 2 | ✓ |
| 4 | R4: Autonomous Company Architecture & Build Sequence (FORGE) | ORIGINAL_REQUEST §R4 | 5 | 2 | ✓ |
| 5 | R5: Closed-Loop Decisions, Episodes, Predictions & Graph Centrality | ORIGINAL_REQUEST §R5 | 5 | 2 | ✓ |

## Test Architecture
- **Test Runner**: Pytest 9.1.1 under Python 3.13.15 (`./.venv313/bin/pytest`).
- **Test File**: `./tests/test_operator_layer.py`.
- **Concurrency & Lock Isolation**:
  * KùzuDB enforces exclusive single-process file locks via `fcntl` on `asi_graph_db`.
  * Background MCP server daemons hold active file descriptors.
  * To guarantee non-blocking, deterministic, and read-safe test execution, the test infrastructure uses a snapshot pattern (`copy_db_snapshot`) that creates a temporary isolated replica of `asi_graph_db` and `asi_graph_db.wal`, enabling 100% full-fidelity Cypher queries with sub-second initialization.
- **Pass/Fail Semantics**: `pytest` exit code 0, 100% assertions passing.

## Real-World Application Scenarios (Tier 4)
| # | Scenario | Features Exercised | Complexity |
|---|----------|--------------------|------------|
| 1 | **End-to-End Autonomous Venture Formulation**: Intake -> 8 Vectors -> MIRROR Red-Team -> FORGE Swarm -> Centrality -> Decision Log | R1, R2, R3, R4, R5 | High |
| 2 | **Adversarial Thesis Destruction & Surviving Vector Pivot**: Attack 4 Hard Currencies -> Eliminate Nuclear/Cleanroom -> Pivot to Orbital Thermal Swarm | R1, R3, R4, R5 | High |
| 3 | **Closed-Loop Intelligence & Self-Updating Run**: Ingest Report -> Extract Contradictions -> Re-evaluate Prediction Deadlines -> Record Decision | R1, R2, R5 | High |

## Coverage Thresholds
- Tier 1: ≥25 test cases (5 features × 5 tests)
- Tier 2: ≥6 boundary and corner case tests
- Tier 3: ≥4 cross-feature interaction pipelines
- Tier 4: ≥3 realistic operator workflows
- Acceptance Criteria: ≥4 live database assertions
- Total Target: ≥42 comprehensive tests in `test_operator_layer.py` (total repository suite ≥88 tests passing).
