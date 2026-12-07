"""KùzuDB Engine.

Strict implementation of the Phase 3 schema and methods.
"""

import json
import logging
import os
from pathlib import Path

import kuzu

from future.config import settings

logger = logging.getLogger(__name__)

DDL_STATEMENTS = [
    """CREATE NODE TABLE IF NOT EXISTS Idea(
        id STRING, title STRING, domain STRING, description STRING,
        stage STRING, first_principles_basis STRING,
        assumptions STRING, kill_conditions STRING,
        physical_bottleneck STRING, infrastructure_layer STRING,
        asi_survival_score DOUBLE, capital_required STRING,
        timeline_to_revenue STRING, moat_type STRING,
        created_at STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS Company(
        id STRING, name STRING, domain STRING, vision STRING,
        infrastructure_layer STRING, monopoly_vector STRING,
        moat_type STRING, founder_leverage STRING,
        terafab_relationship STRING, capital_path STRING,
        asi_survival STRING, created_at STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS Domain(
        id STRING, name STRING, current_state_2026 STRING,
        physical_constraints STRING, capital_constraints STRING,
        key_players STRING, prediction_2030 STRING,
        prediction_2035 STRING, prediction_2040 STRING,
        asi_impact STRING, opportunity_windows STRING,
        dead_zones STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS MentalModel(
        id STRING, name STRING, origin_thinker STRING,
        description STRING, apply_when STRING,
        anti_pattern STRING, asi_era_validity STRING,
        PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS Decision(
        id STRING, description STRING, date STRING,
        reasoning STRING, mental_models_used STRING,
        alternatives_considered STRING, predicted_outcome STRING,
        actual_outcome STRING, lesson STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS Prediction(
        id STRING, claim STRING, domain STRING,
        confidence DOUBLE, timeframe STRING,
        evidence_for STRING, evidence_against STRING,
        resolved BOOLEAN, resolution STRING,
        resolution_date STRING, created_at STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS Challenge(
        id STRING, target STRING, challenge_type STRING,
        steel_man STRING, destruction_argument STRING,
        severity INT64, survival_condition STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS Technology(
        id STRING, name STRING, domain STRING, trl INT64,
        description STRING, physical_bottleneck STRING,
        capital_bottleneck STRING, when_mature STRING,
        who_owns_it STRING, opportunity_gap STRING,
        asi_acceleration STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS MonopolyVector(
        id STRING, name STRING, description STRING,
        why_scarce STRING, market_size_2035 STRING,
        who_to_beat STRING, entry_strategy STRING,
        chokepoint STRING, build_sequence STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS AgentSwarm(
        id STRING, name STRING, purpose STRING,
        agents STRING, framework STRING,
        human_checkpoints STRING, output_format STRING,
        cost_per_run DOUBLE, replaces_role STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS ASIScenario(
        id STRING, world STRING, trigger STRING,
        probability DOUBLE, timeline STRING,
        impact_on_labor STRING, impact_on_capital STRING,
        impact_on_humanity STRING, winners STRING,
        losers STRING, recommended_position STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS ResourceNode(
        id STRING, name STRING, type STRING,
        why_scarce STRING, current_controller STRING,
        access_path STRING, value_2040 STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS PhysicsConstraint(
        id STRING, constraint_name STRING, domain STRING,
        law STRING, current_limit STRING,
        theoretical_limit STRING, gap_opportunity STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS FounderLeverage(
        id STRING, leverage_type STRING, description STRING,
        how_to_build STRING, timeline STRING,
        compounds_with STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS KnowledgeEpisode(
        id STRING, source STRING, content_summary STRING,
        domain STRING, key_entities STRING,
        key_insights STRING, contradicts STRING,
        supports STRING, ingested_at STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS Memory(
        id STRING, memory_type STRING, title STRING, content STRING,
        summary STRING, source STRING, source_type STRING,
        importance_score DOUBLE, confidence_score DOUBLE,
        project_name STRING, tags STRING, archived BOOLEAN,
        created_at STRING, embedding STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS RoadmapTopic(
        id STRING, name STRING, domain STRING, phase STRING,
        row INT64, focus_level DOUBLE, hands_on BOOLEAN,
        status STRING, last_touched STRING, confidence INT64,
        deliverable_required BOOLEAN, time_estimate STRING,
        key_concepts STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS Skill(
        id STRING, name STRING, category STRING, level STRING,
        description STRING, PRIMARY KEY(id)
    )""",
    """CREATE NODE TABLE IF NOT EXISTS StudySession(
        id STRING, date STRING, domain STRING,
        topics_covered STRING, hours_planned DOUBLE,
        hours_actual DOUBLE, deliverables_status STRING,
        open_questions STRING, notes STRING, PRIMARY KEY(id)
    )""",
    "CREATE REL TABLE IF NOT EXISTS SUPPORTS(FROM Idea TO MentalModel)",
    "CREATE REL TABLE IF NOT EXISTS CONTRADICTS(FROM Prediction TO Prediction)",
    "CREATE REL TABLE IF NOT EXISTS BELONGS_TO(FROM Idea TO Domain)",
    "CREATE REL TABLE IF NOT EXISTS DEPENDS_ON(FROM Technology TO Technology)",
    "CREATE REL TABLE IF NOT EXISTS THREATENS(FROM ASIScenario TO Company)",
    "CREATE REL TABLE IF NOT EXISTS ENABLES(FROM Technology TO MonopolyVector)",
    "CREATE REL TABLE IF NOT EXISTS CHALLENGES(FROM Challenge TO Idea)",
    "CREATE REL TABLE IF NOT EXISTS APPLIES_TO(FROM MentalModel TO Domain)",
    "CREATE REL TABLE IF NOT EXISTS CONSTRAINS(FROM PhysicsConstraint TO Technology)",
    "CREATE REL TABLE IF NOT EXISTS PART_OF(FROM Idea TO MonopolyVector)",
    "CREATE REL TABLE IF NOT EXISTS PREREQUISITE_OF(FROM RoadmapTopic TO RoadmapTopic)",
    "CREATE REL TABLE IF NOT EXISTS ENABLES_SKILL(FROM RoadmapTopic TO Skill)",
    "CREATE REL TABLE IF NOT EXISTS LOGGED_IN(FROM StudySession TO RoadmapTopic)",
    "CREATE REL TABLE IF NOT EXISTS BRIDGES_TO_TECH(FROM RoadmapTopic TO Technology)",
    "CREATE REL TABLE IF NOT EXISTS APPLIES_CONSTRAINT(FROM PhysicsConstraint TO RoadmapTopic)",
    "CREATE REL TABLE IF NOT EXISTS TECH_IN_DOMAIN(FROM Technology TO Domain)",
    "CREATE REL TABLE IF NOT EXISTS COMP_IN_DOMAIN(FROM Company TO Domain)",
    "CREATE REL TABLE IF NOT EXISTS PRED_IN_DOMAIN(FROM Prediction TO Domain)",
    "CREATE REL TABLE IF NOT EXISTS RES_IN_DOMAIN(FROM ResourceNode TO Domain)",
    "CREATE REL TABLE IF NOT EXISTS COMP_BUILDS_TECH(FROM Company TO Technology)",
    "CREATE REL TABLE IF NOT EXISTS SCENARIO_ENABLES_COMP(FROM ASIScenario TO Company)",
]

class GraphEngine:
    def __init__(self, db_path: str = None, read_only: bool = False, fallback_on_lock: bool = True):
        self.db_path = db_path or settings.KUZU_DB_PATH
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        # Auto-extract compressed graph bundle on first run if uncompressed DB is absent
        gz_path = f"{self.db_path}.gz"
        if not os.path.exists(self.db_path) and os.path.exists(gz_path):
            import gzip
            import shutil
            tmp_extract = f"{self.db_path}.extracting.{os.getpid()}"
            try:
                with gzip.open(gz_path, "rb") as f_in, open(tmp_extract, "wb") as f_out:
                    shutil.copyfileobj(f_in, f_out)
                if not os.path.exists(self.db_path):
                    os.replace(tmp_extract, self.db_path)
                else:
                    os.remove(tmp_extract)
            except Exception:
                if os.path.exists(tmp_extract):
                    os.remove(tmp_extract)
                raise
        self.read_only = read_only
        self.fallback_on_lock = fallback_on_lock
        self.is_connected = False
        self.db = None
        self.conn = None
        import time
        max_retries = 3
        for attempt in range(max_retries):
            try:
                self.db = kuzu.Database(self.db_path, read_only=read_only)
                self.conn = kuzu.Connection(self.db)
                self.is_connected = True
                break
            except Exception as e:
                is_lock_err = "lock" in str(e).lower() or "operation not permitted" in str(e).lower()
                if is_lock_err and not read_only:
                    try:
                        self.db = kuzu.Database(self.db_path, read_only=True)
                        self.conn = kuzu.Connection(self.db)
                        self.is_connected = True
                        self.read_only = True
                        logger.info(f"Database lock on {self.db_path}: connected in read-only fallback mode.")
                        break
                    except Exception:
                        pass
                if is_lock_err and attempt < max_retries - 1:
                    logger.warning(f"Database lock contention on {self.db_path}, retrying in 0.15s (attempt {attempt + 1}/{max_retries})...")
                    time.sleep(0.15)
                elif is_lock_err:
                    # Bounded snapshot fallback: create isolated copy to service read queries without blocking
                    try:
                        import tempfile, shutil
                        tmpdir = tempfile.mkdtemp(prefix="future_os_snap_")
                        snap_db = os.path.join(tmpdir, "asi_snap.db")
                        shutil.copy2(self.db_path, snap_db)
                        wal_src = self.db_path + ".wal"
                        if os.path.exists(wal_src):
                            shutil.copy2(wal_src, snap_db + ".wal")
                        self.db = kuzu.Database(snap_db, read_only=True)
                        self.conn = kuzu.Connection(self.db)
                        self.is_connected = True
                        self.read_only = True
                        self._snapshot_tmpdir = tmpdir
                        logger.info(f"Database lock on {self.db_path}: created isolated read-only snapshot at {snap_db}")
                        break
                    except Exception as snap_err:
                        if fallback_on_lock:
                            logger.warning(f"Database lock contention on {self.db_path}: continuing in fallback mode ({snap_err})")
                            break
                        else:
                            raise e
                else:
                    raise e

    def close(self):
        """Cleanly close connection and database handles to release OS file locks and unmap memory."""
        try:
            if hasattr(self, "conn") and self.conn:
                if hasattr(self.conn, "is_closed") and not self.conn.is_closed():
                    self.conn.close()
                self.conn = None
            if hasattr(self, "db") and self.db:
                if hasattr(self.db, "is_closed") and not self.db.is_closed():
                    self.db.close()
                self.db = None
        except Exception:
            pass

    def __del__(self):
        try:
            self.close()
            if hasattr(self, "_snapshot_tmpdir") and self._snapshot_tmpdir:
                import shutil
                shutil.rmtree(self._snapshot_tmpdir, ignore_errors=True)
        except Exception:
            pass

    def __await__(self):
        async def _identity():
            return self
        return _identity().__await__()

    async def create_schema(self):
        """CREATE NODE TABLE and REL TABLE for all entities."""
        if self.read_only or not self.conn:
            return
        for ddl in DDL_STATEMENTS:
            try:
                res = self.conn.execute(ddl)
                del res
            except RuntimeError as e:
                # Kuzu doesn't perfectly support IF NOT EXISTS in all old versions
                if "already exists" not in str(e).lower():
                    logger.warning(f"Error executing schema: {e}")

    async def cypher(self, query_string: str, params: dict = None) -> list[dict]:
        """Raw Cypher execution with transient write handling for read-only mode."""
        if not self.conn:
            return []
        if params is None:
            params = {}

        # Handle write queries in read-only mode via transient write connection
        write_keywords = ("CREATE", "INSERT", "SET", "DELETE", "MERGE", "DROP", "ALTER", "CHECKPOINT")
        is_write = any(kw in query_string.upper() for kw in write_keywords)
        if is_write and self.read_only:
            try:
                if hasattr(self, "conn") and self.conn:
                    try:
                        if hasattr(self.conn, "close"):
                            self.conn.close()
                    except Exception:
                        pass
                if hasattr(self, "db") and self.db:
                    try:
                        if hasattr(self.db, "close"):
                            self.db.close()
                    except Exception:
                        pass
            except Exception:
                pass
            self.conn = None
            self.db = None
            import gc
            import time
            gc.collect()

            w_db = None
            w_conn = None
            w_res = None
            matches = []
            max_write_retries = 5
            for attempt in range(max_write_retries):
                try:
                    w_db = kuzu.Database(self.db_path, read_only=False)
                    w_conn = kuzu.Connection(w_db)
                    break
                except Exception as lock_err:
                    if attempt < max_write_retries - 1 and ("lock" in str(lock_err).lower() or "operation not permitted" in str(lock_err).lower()):
                        time.sleep(0.15)
                    else:
                        logger.warning(f"Could not acquire write lock on {self.db_path}: {lock_err}")
                        break

            if w_conn and w_db:
                try:
                    w_res = w_conn.execute(query_string, params)
                    if w_res.has_next():
                        columns = w_res.get_column_names()
                        while w_res.has_next():
                            row = w_res.get_next()
                            matches.append(dict(zip(columns, row)))
                except Exception as we:
                    logger.error(f"Transient write execution error: {we} | Query: {query_string}")
                finally:
                    # CRITICAL: delete QueryResult BEFORE closing connection/database to avoid C++ FactorizedTable segfault
                    if w_res is not None:
                        del w_res
                        w_res = None
                    try:
                        chk_res = w_conn.execute("CHECKPOINT;")
                        del chk_res
                    except Exception:
                        pass
                    try:
                        w_conn.close()
                    except Exception:
                        pass
                    try:
                        w_db.close()
                    except Exception:
                        pass
                    del w_conn
                    del w_db
                    gc.collect()

            # Safely restore read-only connection
            try:
                self.db = kuzu.Database(self.db_path, read_only=True)
                self.conn = kuzu.Connection(self.db)
                self.read_only = True
                self.is_connected = True
            except Exception as re_err:
                logger.error(f"Failed to restore read-only connection: {re_err}")
            return matches

        try:
            results = self.conn.execute(query_string, params)
            matches = []
            try:
                if results.has_next():
                    columns = results.get_column_names()
                    while results.has_next():
                        row = results.get_next()
                        matches.append(dict(zip(columns, row)))
            finally:
                del results
            return matches
        except Exception as e:
            logger.error(f"Cypher Error: {e} | Query: {query_string}")
            return []

    async def add_node(self, label: str, properties: dict) -> str:
        """INSERT INTO node table."""
        if not self.conn:
            return properties.get("id") or properties.get("name") or "mock_id"
        if "id" not in properties and "name" not in properties:
            raise ValueError("id or name required")
        
        # Serialize dicts/lists to JSON strings
        clean_props = {}
        for k, v in properties.items():
            if isinstance(v, (dict, list)):
                clean_props[k] = json.dumps(v)
            else:
                clean_props[k] = v

        if label == "Prediction":
            tf = clean_props.get("timeframe", "")
            if not tf:
                clean_props["timeframe"] = "2026-2030"
                tf = "2026-2030"
            if not clean_props.get("resolution_date"):
                end_yr = tf.split("-")[-1].strip() if tf else ""
                if end_yr.isdigit() and len(end_yr) == 4 and int(end_yr) >= 2026:
                    clean_props["resolution_date"] = f"{end_yr}-12-31"
                else:
                    clean_props["resolution_date"] = "2028-12-31"

        keys = list(clean_props.keys())
        set_str = ", ".join([f"{k}: ${k}" for k in keys])
        query = f"CREATE (n:{label} {{{set_str}}})"
        
        await self.cypher(query, clean_props)
        return properties.get("id") or properties.get("name")

    async def add_relationship(self, from_label: str, from_id: str, rel_type: str, to_label: str, to_id: str, properties: dict = None):
        """CREATE relationship safely without duplicates or schema errors."""
        if not self.conn:
            return
        if properties is None:
            properties = {}
            
        clean_props = {}
        for k, v in properties.items():
            if isinstance(v, (dict, list)):
                clean_props[k] = json.dumps(v)
            else:
                clean_props[k] = v
                
        set_str = ", ".join([f"{k}: ${k}" for k in properties.keys()])
        props_part = f"{{{set_str}}}" if set_str else ""
        
        # Match clauses respecting table schemas
        where_a = "(a.name = $from_id OR a.id = $from_id)" if from_label == "Technology" else (
            "(a.name = $from_id)" if from_label in ["Startup", "Constraint", "Monopoly", "Era", "Competitor"] else (
                "(a.description = $from_id)" if from_label == "Opportunity" else "(a.id = $from_id)"
            )
        )
        where_b = "(b.name = $to_id OR b.id = $to_id)" if to_label == "Technology" else (
            "(b.name = $to_id)" if to_label in ["Startup", "Constraint", "Monopoly", "Era", "Competitor"] else (
                "(b.description = $to_id)" if to_label == "Opportunity" else "(b.id = $to_id)"
            )
        )
        
        # Deduplication check
        check_q = f"MATCH (a:{from_label})-[r:{rel_type}]->(b:{to_label}) WHERE {where_a} AND {where_b} RETURN count(r) as cnt"
        existing = await self.cypher(check_q, {"from_id": from_id, "to_id": to_id})
        if existing and existing[0].get("cnt", 0) > 0:
            return

        query = f"""
        MATCH (a:{from_label}), (b:{to_label})
        WHERE {where_a} AND {where_b}
        CREATE (a)-[r:{rel_type} {props_part}]->(b)
        """
        
        params = {"from_id": from_id, "to_id": to_id, **clean_props}
        await self.cypher(query, params)

    async def search(self, query: str, limit: int = 10) -> list[dict]:
        """Full scan with string matching. Supports 'Label Keyword' format."""
        # Maps table names to their ACTUAL searchable string columns in the database.
        # Old-schema tables (Era, Constraint, Technology id=2, Monopoly, Startup,
        # Competitor, Opportunity) have minimal columns — must match reality.
        table_cols = {
            "Idea": ["id", "title", "domain"],
            "Company": ["id", "name", "domain", "vision"],
            "Domain": ["id", "name"],
            "MentalModel": ["id", "name", "description"],
            "Prediction": ["id", "claim"],
            "Challenge": ["id", "target", "steel_man"],
            "MonopolyVector": ["id", "name", "description"],
            "AgentSwarm": ["id", "name", "purpose"],
            "ASIScenario": ["id", "world", "trigger"],
            "ResourceNode": ["id", "name"],
            "PhysicsConstraint": ["id", "constraint_name", "domain"],
            "FounderLeverage": ["id", "leverage_type", "description"],
            "KnowledgeEpisode": ["id", "source", "content_summary"],
            "Memory": ["id", "title", "content"],
            "RoadmapTopic": ["id", "name", "domain", "phase", "key_concepts"],
            "Skill": ["id", "name", "category", "description"],
            "StudySession": ["id", "domain", "topics_covered", "deliverables_status"],
            # Old asi_graph_db tables — only columns that actually exist
            "Era": ["name"],
            "Constraint": ["name", "domain"],
            "Technology": ["name"],          # Old schema: only 'name' column
            "Monopoly": ["name"],            # Old schema: only 'name' column
            "Opportunity": ["description"],  # Old schema: PK is 'description', no 'name'
            "Startup": ["name", "focus"],
            "Competitor": ["name", "flaw"],
        }
        
        parts = query.split(" ", 1)
        target_tables = list(table_cols.keys())
        kw = query.lower()

        # Handle "Label Keyword" or just "Label"
        if parts[0] in table_cols:
            target_tables = [parts[0]]
            kw = parts[1].lower() if len(parts) > 1 else ""

        all_results = []
        for table in target_tables:
            cols = table_cols[table]
            try:
                proj = ", ".join([f"n.{c} AS {c}" for c in cols])
                if kw == "all" or not kw:
                    cypher_query = f"MATCH (n:{table}) RETURN {proj} LIMIT $limit"
                    params = {"limit": limit}
                else:
                    where_clauses = " OR ".join([f"lower(n.{c}) CONTAINS $kw" for c in cols])
                    cypher_query = f"MATCH (n:{table}) WHERE {where_clauses} RETURN {proj} LIMIT $limit"
                    params = {"kw": kw, "limit": limit}
                    
                res = await self.cypher(cypher_query, params)
                if res:
                    all_results.extend([{"label": table, "node": r} for r in res])
            except Exception:
                # Skip tables that fail (e.g. schema mismatch) without crashing
                pass
                
        return all_results[:limit]

    async def get_node(self, label: str, node_id: str) -> dict:
        """MATCH single node by primary key or id."""
        safe_cols = {
            "Idea": ["id", "title", "domain", "description", "first_principles_basis", "assumptions", "kill_conditions", "physical_bottleneck", "asi_survival_score", "moat_type", "created_at"],
            "Company": ["id", "name", "domain", "vision", "infrastructure_layer", "monopoly_vector", "moat_type", "founder_leverage", "terafab_relationship", "capital_path", "asi_survival", "created_at"],
            "Domain": ["id", "name"],
            "MentalModel": ["id", "name", "domain", "description", "first_principles_derivation", "compression_ratio", "source_framework", "operational_heuristic", "invalidation_condition"],
            "Decision": ["id", "description", "reasoning", "decision_type", "confidence", "review_date", "actual_outcome"],
            "Prediction": ["id", "claim", "domain", "resolution_date", "brier_score", "status"],
            "Challenge": ["id", "target", "challenge_type", "steel_man", "destruction_argument", "severity", "survival_condition"],
            "MonopolyVector": ["id", "name", "domain", "description", "economic_law", "unattackable_moat", "capital_trap_for_competitors", "musk_counter_strategy"],
            "AgentSwarm": ["id", "name", "purpose", "framework", "cost_per_run", "replaces_role"],
            "ASIScenario": ["id", "world", "trigger", "probability", "timeline", "impact_on_labor", "impact_on_capital", "impact_on_humanity", "winners", "losers", "recommended_position"],
            "ResourceNode": ["id", "name", "type", "why_scarce", "current_controller", "access_path", "value_2040"],
            "PhysicsConstraint": ["id", "constraint_name", "domain", "governing_equation", "hard_limit_value", "engineering_headroom", "scaling_law", "attack_vector"],
            "FounderLeverage": ["id", "leverage_type", "description", "how_to_build", "timeline", "compounds_with"],
            "KnowledgeEpisode": ["id", "source", "content_summary", "domain", "key_entities", "key_insights", "ingested_at"],
            "Memory": ["id", "title", "content", "memory_type", "importance_score", "confidence_score", "project_name", "tags", "created_at"],
            "RoadmapTopic": ["id", "name", "domain", "phase", "row", "focus_level", "hands_on", "status", "last_touched", "confidence", "deliverable_required", "time_estimate", "key_concepts"],
            "Skill": ["id", "name", "category", "level", "description"],
            "StudySession": ["id", "date", "domain", "topics_covered", "hours_planned", "hours_actual", "deliverables_status", "open_questions", "notes"],
            "Era": ["name", "span"],
            "Constraint": ["name", "domain"],
            "Technology": ["name", "domain", "trl", "description", "physical_bottleneck", "capital_bottleneck", "when_mature", "who_owns_it", "opportunity_gap", "asi_acceleration"],
            "Monopoly": ["name"],
            "Opportunity": ["description"],
            "Startup": ["name", "founder_age", "focus"],
            "Competitor": ["name", "architecture", "flaw"],
        }
        cols = safe_cols.get(label)
        proj = ", ".join([f"n.{c} AS {c}" for c in cols]) if cols else "n"
        if label == "Technology":
            q = f"MATCH (n:{label}) WHERE n.id = $id OR n.name = $id RETURN {proj}"
        elif label in ["Startup", "Constraint", "Monopoly", "Era", "Competitor"]:
            q = f"MATCH (n:{label} {{name: $id}}) RETURN {proj}"
        elif label == "Opportunity":
            q = f"MATCH (n:{label} {{description: $id}}) RETURN {proj}"
        else:
            q = f"MATCH (n:{label} {{id: $id}}) RETURN {proj}"
        res = await self.cypher(q, {"id": node_id})
        if not res:
            return {}
        return res[0].get('n', res[0])

    async def get_subgraph(self, label: str, node_id: str, depth: int = 2) -> list[dict]:
        """MATCH path traversal."""
        q = f"MATCH (a:{label} {{id: $id}})-[r*1..{depth}]-(b) RETURN b, r LIMIT 50"
        return await self.cypher(q, {"id": node_id})

    async def export_all(self) -> dict:
        """Return all nodes and edges as dict."""
        safe_cols = {
            "Idea": ["id", "title", "domain", "first_principles_basis", "assumptions", "kill_conditions", "physical_bottleneck", "asi_survival_score"],
            "Company": ["id", "name", "domain", "vision", "infrastructure_layer", "monopoly_vector", "moat_type", "founder_leverage", "terafab_relationship", "capital_path", "asi_survival"],
            "Domain": ["id", "name", "current_state_2026", "physical_constraints", "capital_constraints", "key_players", "prediction_2030", "prediction_2035", "prediction_2040", "asi_impact", "opportunity_windows", "dead_zones"],
            "MentalModel": ["id", "name", "origin_thinker", "description", "apply_when", "anti_pattern", "asi_era_validity"],
            "Decision": ["id", "reasoning"],
            "Prediction": ["id", "claim", "confidence", "timeframe", "evidence_for", "resolved", "resolution", "resolution_date"],
            "Challenge": ["id", "target", "challenge_type", "steel_man", "destruction_argument", "severity", "survival_condition"],
            "Technology": ["id", "name", "domain", "trl", "description", "physical_bottleneck", "capital_bottleneck", "when_mature", "who_owns_it", "opportunity_gap", "asi_acceleration"],
            "MonopolyVector": ["id", "name", "description", "why_scarce", "market_size_2035", "who_to_beat", "entry_strategy", "chokepoint", "build_sequence"],
            "AgentSwarm": ["id", "name", "purpose", "agents", "framework", "output_format", "cost_per_run", "replaces_role"],
            "ASIScenario": ["id", "world", "trigger", "probability", "timeline", "impact_on_labor", "impact_on_capital", "impact_on_humanity", "winners", "losers", "recommended_position"],
            "ResourceNode": ["id", "name", "type", "why_scarce", "current_controller", "access_path", "value_2040"],
            "PhysicsConstraint": ["id", "constraint_name", "domain", "law", "current_limit", "theoretical_limit", "gap_opportunity"],
            "FounderLeverage": ["id", "leverage_type", "description", "how_to_build", "timeline", "compounds_with"],
            "KnowledgeEpisode": ["id", "source", "content_summary", "domain", "key_entities", "key_insights", "contradicts", "supports", "ingested_at"],
            "Memory": ["id", "title", "content", "summary", "source", "source_type", "importance_score", "confidence_score", "project_name", "tags", "archived"],
            "RoadmapTopic": ["id", "name", "domain", "phase", "row", "focus_level", "hands_on", "status", "last_touched", "confidence", "deliverable_required", "time_estimate", "key_concepts"],
            "Skill": ["id", "name", "category", "level", "description"],
            "StudySession": ["id", "date", "domain", "topics_covered", "hours_planned", "hours_actual", "deliverables_status", "open_questions", "notes"],
        }
        export_data = {"nodes": {}, "edges": []}
        tables = [
            "Idea", "Company", "Domain", "MentalModel", "Decision", 
            "Prediction", "Challenge", "Technology", "MonopolyVector", 
            "AgentSwarm", "ASIScenario", "ResourceNode", 
            "PhysicsConstraint", "FounderLeverage", "KnowledgeEpisode",
            "Memory", "RoadmapTopic", "Skill", "StudySession"
        ]
        for t in tables:
            cols = safe_cols.get(t)
            proj = ", ".join([f"n.{c} AS {c}" for c in cols]) if cols else "n"
            q = f"MATCH (n:{t}) RETURN {proj}"
            nodes = await self.cypher(q)
            export_data["nodes"][t] = [n.get('n', n) for n in nodes]
            
        rels = [
            "COMP_IN_DOMAIN", "TECH_IN_DOMAIN", "COMP_BUILDS_TECH", "PRED_IN_DOMAIN", "RES_IN_DOMAIN",
            "PREREQUISITE_OF", "DEPENDS_ON", "SCENARIO_ENABLES_COMP", "CONSTRAINS", "THREATENS",
            "ENABLES_SKILL", "ENABLES", "LOGGED_IN", "SOLVES", "DOMINATES", "BYPASSES",
            "SUPPORTS", "ENHANCES", "APPLIES_CONSTRAINT", "APPLIES_TO", "BELONGS_TO",
            "BRIDGES_TO_TECH", "CHALLENGES", "CONTRADICTS", "MARKET_GAP", "PART_OF", "REQUIRES",
            "FOUNDER_DRIVES", "STARTUP_TARGETS", "DISRUPTS", "SUPPORTS_MONOPOLY"
        ]
        for r in rels:
            try:
                q = f"MATCH (a)-[rel:{r}]->(b) RETURN a.id AS a_id, a.name AS a_name, b.id AS b_id, b.name AS b_name"
                res = await self.cypher(q)
                for item in res:
                    from_id = item.get('a_id') or item.get('a_name') or ''
                    to_id = item.get('b_id') or item.get('b_name') or ''
                    export_data["edges"].append({"from": from_id, "to": to_id, "type": r})
            except Exception:
                try:
                    q = f"MATCH (a)-[rel:{r}]->(b) RETURN a.id, b.id"
                    res = await self.cypher(q)
                    for item in res:
                        export_data["edges"].append({"from": item.get('a.id'), "to": item.get('b.id'), "type": r})
                except Exception:
                    pass
                
        return export_data

    async def get_stats(self) -> dict:
        """Count per node type."""
        stats = {}
        tables = [
            "Idea", "Company", "Domain", "MentalModel", "Decision", 
            "Prediction", "Challenge", "Technology", "MonopolyVector", 
            "AgentSwarm", "ASIScenario", "ResourceNode", 
            "PhysicsConstraint", "FounderLeverage", "KnowledgeEpisode",
            "Memory", "RoadmapTopic", "Skill", "StudySession"
        ]
        for t in tables:
            try:
                q = f"MATCH (n:{t}) RETURN count(n) as c"
                res = await self.cypher(q)
                if res:
                    stats[t] = res[0]['c']
            except Exception:
                pass
        return stats


_engine_instance: GraphEngine | None = None


def get_engine(db_path: str = None, read_only: bool = False, fallback_on_lock: bool = True) -> GraphEngine:
    """Singleton getter for GraphEngine instance.
    
    Supports both synchronous call `engine = get_engine()` and
    asynchronous call `engine = await get_engine()`.
    """
    global _engine_instance
    if _engine_instance is None:
        _engine_instance = GraphEngine(db_path=db_path, read_only=read_only, fallback_on_lock=fallback_on_lock)
    return _engine_instance

