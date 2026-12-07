# Project: FUTURE OS Operator Layer

## Architecture
FUTURE OS is a high-conviction cognitive and operational architecture designed for an operator navigating accelerating technological acceleration and post-2026 economic shifts.
- **Data Layer**: KùzuDB graph database (`asi_graph_db`) containing 1,070 canonical nodes across 26 node tables and 27 relationship tables.
- **Engine Layer**: `future/graph/engine.py` (GraphEngine), `future/systems/` (ORACLE, MIRROR, FORGE, VECTOR, SENTINEL), `future/reasoning/` (FirstPrinciples, MoatAnalyzer, ScenarioEngine, TimelineEngine).
- **Operator Layer**: Integrates FounderLeverage baseline into system reasoning, generating concrete monopoly vector ideas, executing adversarial thesis destruction, designing zero-human company agent swarms, logging decisions, ingesting knowledge episodes, resolving predictions, and running topological graph analytics.

## Feature Inventory
| # | Feature | Description | Milestone | Source |
|---|---------|-------------|-----------|--------|
| 1 | Core Engine & Schema Fixes | Define `get_engine()`, fix `export_all()` edge dropping, fix `pyproject.toml` pythonpath | M1 | survey |
| 2 | FounderLeverage Intake Protocol | Populate >= 4 real un-hallucinated baseline rows (Demographic, Compute, Learning, Agents) | M1 | R1 |
| 3 | Founder-Fit Scoring Integration | Wire ORACLE and MIRROR to consume FounderLeverage data | M1 | R1 |
| 4 | 3-World ASI Idea Scoring | Implement `soft_asi`, `hard_asi`, `slowdown` scoring in `oracle_evaluate_idea` | M2 | R2 |
| 5 | MonopolyVector Idea Formulation | Generate and score 2–3 concrete falsifiable Idea entities per each of 8 MonopolyVectors (>= 16 Ideas) | M2 | R2 |
| 6 | MIRROR Vector 6 Update | Change vector 6 from "Attention" to "founder-fit" in `future/systems/mirror.py` | M3 | R3 |
| 7 | MIRROR 6-Vector Attack Sequence | Execute attack sequence against 4 Hard Currencies, Terafab, and 2036 Abundance theses | M3 | R3 |
| 8 | Challenge Row Persistence | Persist >= 6 structured Challenge rows in KùzuDB with severity (1–10) and survival_condition | M3 | R3 |
| 9 | Zero-Human Company Design (FORGE) | Execute `forge_design_company` on top surviving vector (`vec_orbital_thermal`) | M4 | R4 |
| 10 | AgentSwarm Persistence | Persist AgentSwarm node with workforce hierarchy, human checkpoints, unit cost model, 90-day sequence | M4 | R4 |
| 11 | Closed-Loop Decision Logging | Wire decision logging stubs into oracle, vector, and forge output handlers (>= 8 Decisions) | M5 | R5 |
| 12 | KnowledgeEpisode Ingestion | Ingest canonical reports with automated contradiction and support detection (>= 20 Episodes) | M5 | R5 |
| 13 | Prediction Resolution Engine | Add `resolution_date` to Prediction table and assign concrete deadlines to all 94 nodes; evaluation runner | M5 | R5 |
| 14 | Graph Centrality & Community Analytics | Compute degree/betweenness centrality across full graph; mathematically test 4 Hard Currencies hub thesis | M5 | R5 |
| 15 | MentalModel Semantic Deduplication | Cluster and deduplicate 257 MentalModel rows into canonical models | M5 | R5 |
| 16 | Comprehensive Operator Layer Test Suite | Create `tests/test_operator_layer.py` validating all 15 tables and operator capabilities | M6 | Acceptance Criteria |
| 17 | Full Repository Test Verification | Validate 100% pass rate across entire test suite (50+ tests passing) | M6 | Acceptance Criteria |
| 18 | Database Statistics Dump | Dump verified statistics to `db_stats.json` reflecting 0 empty tables across the 15-entity schema | M6 | Acceptance Criteria |

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| M1 | Core System Fixes & Founder Leverage Intake | F1, F2, F3 | none | DONE |
| M2 | Concrete Idea Formulation Across Monopoly Vectors | F4, F5 | M1 | DONE |
| M3 | Adversarial Red-Teaming of Core Theses (MIRROR) | F6, F7, F8 | M1 | DONE |
| M4 | Autonomous Company Architecture & Build Sequence (FORGE) | F9, F10 | M3 | DONE |
| M5 | Closed-Loop Decisions, Knowledge Episodes & Graph Analytics | F11, F12, F13, F14, F15 | M1 | DONE |
| M6 | Final Milestone: Full E2E & Repo Test Verification, DB Stats | F16, F17, F18 | M2, M4, M5 | DONE |

## Interface Contracts

### FounderLeverage ↔ Downstream Tools (ORACLE / MIRROR)
- `FounderLeverage` node schema in KùzuDB:
  - `id`: STRING (PK, e.g. `lev_demographic_cognitive`, `lev_hardware_compute`, `lev_vanguard_velocity`, `lev_sovereign_agents`)
  - `dimension`: STRING (`demographic`, `hardware`, `learning`, `systems`)
  - `description`: STRING
  - `advantage_multiplier`: DOUBLE (2.5 to 5.0)
  - `bottleneck`: STRING
  - `mitigation_strategy`: STRING
- Consumption API:
  - `get_founder_context(engine: GraphEngine) -> dict[str, Any]`
  - In `oracle.py`: computes `founder_fit_score` (0.0 to 1.0) using operator constraints (Frontier founder, Sovereign compute workstation, Vanguard learning velocity).
  - In `mirror.py`: evaluates Vector 6 (`founder-fit`) against these explicit constraints.

### MonopolyVector ↔ Idea Formulation (ORACLE)
- `Idea` node schema in KùzuDB:
  - `id`: STRING (PK, e.g. `idea_orbital_radiator_swarm`)
  - `title`: STRING
  - `domain`: STRING
  - `description`: STRING
  - `stage`: STRING ("concept")
  - `first_principles_basis`: STRING
  - `assumptions`: STRING (JSON serialized list)
  - `kill_conditions`: STRING (JSON serialized list)
  - `physical_bottleneck`: STRING
  - `infrastructure_layer`: STRING
  - `asi_survival_score`: DOUBLE (composite average)
  - `capital_required`: STRING (e.g. "$50k - $250k")
  - `timeline_to_revenue`: STRING (e.g. "6-12 months")
  - `moat_type`: STRING
  - `created_at`: STRING
- Relationship: `(Idea)-[:PART_OF]->(MonopolyVector)`

### Red-Teaming ↔ Challenge Persistence (MIRROR)
- `Challenge` node schema in KùzuDB:
  - `id`: STRING (PK, e.g. `chal_4hard_power_interconnect`)
  - `target_thesis`: STRING
  - `vector`: STRING (`physics`, `capital`, `timeline`, `competition`, `energy`, `founder-fit`)
  - `attack_argument`: STRING
  - `severity`: INT64 (1 to 10)
  - `survival_condition`: STRING
  - `status`: STRING ("open", "mitigated", "terminal")
  - `created_at`: STRING

### FORGE ↔ AgentSwarm Persistence
- `AgentSwarm` node schema in KùzuDB:
  - `id`: STRING (PK, e.g. `swarm_orbital_thermal_ops`)
  - `name`: STRING
  - `purpose`: STRING
  - `agents`: STRING (JSON serialized hierarchy: Lead Architect, Physics Modeler, Sourcing Agent, Execution Monitor)
  - `framework`: STRING ("Antigravity Aetherix/Ultron")
  - `human_checkpoints`: STRING (JSON serialized checkpoints: Capital Allocation, Safety/Physical Verification, Legal Signing)
  - `output_format`: STRING
  - `cost_per_run`: DOUBLE (1.50 to 4.50)
  - `replaces_role`: STRING

### Decision Logging & Knowledge Episodes
- `Decision` node schema:
  - `id`: STRING (PK)
  - `context`: STRING
  - `choice`: STRING
  - `rationale`: STRING
  - `alternatives_considered`: STRING (JSON list)
  - `confidence`: DOUBLE
  - `timestamp`: STRING
- `KnowledgeEpisode` node schema:
  - `id`: STRING (PK)
  - `source`: STRING
  - `content_summary`: STRING
  - `domain`: STRING
  - `key_entities`: STRING (JSON list)
  - `key_insights`: STRING (JSON list)
  - `contradicts`: STRING (JSON list)
  - `supports`: STRING (JSON list)
  - `ingested_at`: STRING

## Code Layout
- `future/graph/entities.py`: Entity and relationship schema definitions.
- `future/graph/engine.py`: GraphEngine connection, query helpers, `get_engine()`, `export_all()`.
- `future/systems/oracle.py`: Idea evaluation, 3-world ASI scoring, founder-fit calculation.
- `future/systems/mirror.py`: 6-vector adversarial challenge sequence, persistence to `Challenge`.
- `future/systems/forge.py`: Zero-human company architecture, AgentSwarm creation and persistence.
- `future/systems/operator.py`: Operator layer helper functions (intake, decision logging, prediction resolution, semantic deduplication).
- `future/analytics/graph_centrality.py`: Degree/betweenness centrality and community detection computation and report generation.
- `tests/test_operator_layer.py`: Comprehensive test suite verifying all 15 tables and operator capabilities.
