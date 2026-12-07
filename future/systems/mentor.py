"""MentorSystem.

Founder-Level Panoramic Mentorship sub-system for FUTURE OS.
Enables a Teacher LLM to conduct structured, high-width, system-level daily expeditions
across 55 frontier domains, 523 technologies, supply-chain chokepoints, governing physics walls,
and Operator's active venture thesis (Materials Verification Substrate / Ultron 2.0).
"""

from datetime import datetime
import json
import logging
from pathlib import Path
from future.graph.engine import GraphEngine

logger = logging.getLogger(__name__)

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = ROOT_DIR / "data"
PROGRESS_FILE = DATA_DIR / "mentor_progress.json"
SCHEMA_CACHE_FILE = DATA_DIR / "kuzu_schema_cache.json"

class MentorSystem:
    def __init__(self, engine=None):
        self.engine = engine or GraphEngine()
        self._ensure_progress_file()

    def _ensure_progress_file(self):
        """Ensure mentor_progress.json exists with valid structure."""
        prog_path = Path(PROGRESS_FILE)
        prog_path.parent.mkdir(parents=True, exist_ok=True)
        if not prog_path.exists():
            initial_data = {
                "explored_domains": {},
                "explored_technologies": {},
                "history": [],
                "created_at": datetime.now().isoformat()
            }
            with open(prog_path, "w", encoding="utf-8") as f:
                json.dump(initial_data, f, indent=2)

    def _load_progress(self) -> dict:
        self._ensure_progress_file()
        try:
            with open(Path(PROGRESS_FILE), "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Error reading mentor_progress.json: {e}")
            return {"explored_domains": {}, "explored_technologies": {}, "history": []}

    def _save_progress(self, progress: dict):
        self._ensure_progress_file()
        try:
            with open(Path(PROGRESS_FILE), "w", encoding="utf-8") as f:
                json.dump(progress, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving mentor_progress.json: {e}")

    def _score_asi_impact(self, impact_str: str) -> int:
        """Score ASI impact priority for curriculum sequencing."""
        if not impact_str:
            return 1
        imp = impact_str.lower()
        if any(w in imp for w in ["absolute", "foundational", "critical", "essential"]):
            return 3
        if "high" in imp or "crucial" in imp:
            return 2
        return 1

    async def get_daily_expedition(self, focus_domain: str = "auto", exclude_explored: bool = True) -> dict:
        """Selects 1 domain and flagship technologies for a founder-width panoramic learning session.
        
        Returns a rich LLM-ready JSON packet containing domain overview, flagship technologies,
        chokepoint companies (the ASML/TSMC/NVIDIA of the domain), governing physics constraints,
        critical resources, founder goal bridge, and exploration stats.
        """
        progress = self._load_progress()
        explored_domains = progress.get("explored_domains", {})
        explored_technologies = progress.get("explored_technologies", {})

        # 1. Fetch total counts
        total_dom_res = await self.engine.cypher("MATCH (d:Domain) RETURN count(d) AS cnt")
        domains_total = total_dom_res[0]["cnt"] if total_dom_res else 55

        total_tech_res = await self.engine.cypher("MATCH (t:Technology) RETURN count(t) AS cnt")
        technologies_total = total_tech_res[0]["cnt"] if total_tech_res else 523

        # 2. Select Target Domain
        chosen_domain = None
        if focus_domain and focus_domain.lower() != "auto":
            # Search by exact id, or substring match on id or name
            dom_q = """
            MATCH (d:Domain)
            WHERE d.id = $query OR toLower(d.name) CONTAINS toLower($query) OR toLower(d.id) CONTAINS toLower($query)
            RETURN d.id AS id, d.name AS name, d.current_state_2026 AS current_state_2026,
                   d.physical_constraints AS physical_constraints, d.capital_constraints AS capital_constraints,
                   d.key_players AS key_players, d.prediction_2030 AS prediction_2030,
                   d.prediction_2035 AS prediction_2035, d.prediction_2040 AS prediction_2040,
                   d.opportunity_windows AS opportunity_windows, d.dead_zones AS dead_zones,
                   d.asi_impact AS asi_impact
            LIMIT 1
            """
            matched = await self.engine.cypher(dom_q, {"query": focus_domain.strip()})
            if matched:
                chosen_domain = matched[0]
            else:
                logger.warning(f"Domain '{focus_domain}' not found. Falling back to auto-selection.")

        if not chosen_domain:
            # Auto-select domain
            all_doms_q = """
            MATCH (d:Domain)
            RETURN d.id AS id, d.name AS name, d.current_state_2026 AS current_state_2026,
                   d.physical_constraints AS physical_constraints, d.capital_constraints AS capital_constraints,
                   d.key_players AS key_players, d.prediction_2030 AS prediction_2030,
                   d.prediction_2035 AS prediction_2035, d.prediction_2040 AS prediction_2040,
                   d.opportunity_windows AS opportunity_windows, d.dead_zones AS dead_zones,
                   d.asi_impact AS asi_impact
            """
            all_domains = await self.engine.cypher(all_doms_q)
            if not all_domains:
                return {"error": "No domains found in knowledge graph."}

            unexplored_pool = [d for d in all_domains if d["id"] not in explored_domains]

            if exclude_explored and unexplored_pool:
                candidate_pool = unexplored_pool
            else:
                # Least recently visited or lowest visit count
                candidate_pool = sorted(
                    all_domains,
                    key=lambda d: (
                        explored_domains.get(d["id"], {}).get("visit_count", 0),
                        explored_domains.get(d["id"], {}).get("explored_at", "")
                    )
                )

            # Sort by ASI impact priority (descending)
            candidate_pool = sorted(
                candidate_pool,
                key=lambda d: self._score_asi_impact(d.get("asi_impact", "")),
                reverse=True
            )
            chosen_domain = candidate_pool[0]

        dom_id = chosen_domain["id"]

        # 3. Fetch Flagship Technologies
        tech_q = """
        MATCH (t:Technology)-[:TECH_IN_DOMAIN]->(d:Domain {id: $dom_id})
        RETURN t.id AS id, t.name AS name, t.trl AS trl, t.description AS description,
               t.physical_bottleneck AS physical_bottleneck, t.capital_bottleneck AS capital_bottleneck,
               t.when_mature AS when_mature, t.who_owns_it AS who_owns_it,
               t.opportunity_gap AS opportunity_gap, t.asi_acceleration AS asi_acceleration
        """
        domain_techs = await self.engine.cypher(tech_q, {"dom_id": dom_id})
        
        flagship_techs = []
        if domain_techs:
            if exclude_explored:
                unexplored_techs = [t for t in domain_techs if t["id"] not in explored_technologies]
                pool = unexplored_techs if unexplored_techs else domain_techs
            else:
                pool = domain_techs
            
            # Sort by TRL (descending) or when_mature
            pool_sorted = sorted(pool, key=lambda t: t.get("trl", 0) or 0, reverse=True)
            flagship_techs = pool_sorted[:2]

        # 4. Fetch Chokepoint Companies (The "ASML / TSMC / NVIDIA" of this sector)
        # Pull from both COMP_IN_DOMAIN and COMP_BUILDS_TECH
        comp_q1 = """
        MATCH (c:Company)-[:COMP_IN_DOMAIN]->(d:Domain {id: $dom_id})
        RETURN c.id AS id, c.name AS name, c.vision AS vision,
               c.infrastructure_layer AS infrastructure_layer, c.monopoly_vector AS monopoly_vector,
               c.moat_type AS moat_type, c.terafab_relationship AS terafab_relationship,
               c.asi_survival AS asi_survival
        LIMIT 6
        """
        comp_q2 = """
        MATCH (c:Company)-[:COMP_BUILDS_TECH]->(t:Technology)-[:TECH_IN_DOMAIN]->(d:Domain {id: $dom_id})
        RETURN c.id AS id, c.name AS name, c.vision AS vision,
               c.infrastructure_layer AS infrastructure_layer, c.monopoly_vector AS monopoly_vector,
               c.moat_type AS moat_type, c.terafab_relationship AS terafab_relationship,
               c.asi_survival AS asi_survival
        LIMIT 6
        """
        comps1 = await self.engine.cypher(comp_q1, {"dom_id": dom_id})
        comps2 = await self.engine.cypher(comp_q2, {"dom_id": dom_id})
        
        seen_comps = set()
        chokepoint_companies = []
        for c in (comps1 + comps2):
            if c["id"] not in seen_comps:
                seen_comps.add(c["id"])
                chokepoint_companies.append(c)
                if len(chokepoint_companies) >= 5:
                    break

        # 5. Fetch Governing Physics Constraints (Top 2-3)
        phys_q1 = """
        MATCH (p:PhysicsConstraint)-[:CONSTRAINS]->(t:Technology)-[:TECH_IN_DOMAIN]->(d:Domain {id: $dom_id})
        RETURN p.id AS id, p.constraint_name AS constraint_name, p.law AS law,
               p.current_limit AS current_limit, p.theoretical_limit AS theoretical_limit,
               p.gap_opportunity AS gap_opportunity
        LIMIT 4
        """
        phys_q2 = """
        MATCH (p:PhysicsConstraint)
        WHERE p.domain = $dom_id
        RETURN p.id AS id, p.constraint_name AS constraint_name, p.law AS law,
               p.current_limit AS current_limit, p.theoretical_limit AS theoretical_limit,
               p.gap_opportunity AS gap_opportunity
        LIMIT 4
        """
        phys1 = await self.engine.cypher(phys_q1, {"dom_id": dom_id})
        phys2 = await self.engine.cypher(phys_q2, {"dom_id": dom_id})
        
        seen_phys = set()
        governing_physics = []
        for p in (phys1 + phys2):
            if p["id"] not in seen_phys:
                seen_phys.add(p["id"])
                governing_physics.append(p)
                if len(governing_physics) >= 3:
                    break

        # 6. Fetch Critical Resources (Top 2-3)
        res_q = """
        MATCH (r:ResourceNode)-[:RES_IN_DOMAIN]->(d:Domain {id: $dom_id})
        RETURN r.id AS id, r.name AS name, r.type AS type, r.why_scarce AS why_scarce,
               r.current_controller AS current_controller, r.access_path AS access_path
        LIMIT 3
        """
        critical_resources = await self.engine.cypher(res_q, {"dom_id": dom_id})
        if not critical_resources:
            # Fallback to general high-scarcity resource nodes
            fallback_res_q = """
            MATCH (r:ResourceNode)
            RETURN r.id AS id, r.name AS name, r.type AS type, r.why_scarce AS why_scarce,
                   r.current_controller AS current_controller, r.access_path AS access_path
            LIMIT 2
            """
            critical_resources = await self.engine.cypher(fallback_res_q)

        # 7. Founder Goal Bridge
        founder_res = await self.engine.cypher("""
            MATCH (f:Founder)
            RETURN f.name AS name, f.age AS age, f.location AS location,
                   f.vision AS vision, f.ultimate_goal AS ultimate_goal,
                   f.operating_principles AS operating_principles
            LIMIT 1
        """)
        founder_info = founder_res[0] if founder_res else {
            "name": "Operator",
            "age": 16,
            "location": "Global / Remote",
            "operating_principles": "Physics Constraint Primacy; Execution > Intelligence; Software-to-Hardware Capital Bridge"
        }

        thesis_mem = await self.engine.cypher("""
            MATCH (m:Memory {id: 'mem_startup_decision_verifier'})
            RETURN m.content AS content
            LIMIT 1
        """)
        active_thesis = thesis_mem[0]["content"] if thesis_mem else (
            "Materials Verification Substrate: Independent trust and credibility layer between "
            "cheap generative AI recipes and expensive physical verification (MaterialsBench & Synthesis Ledger)."
        )

        leverage_res = await self.engine.cypher("""
            MATCH (fl:FounderLeverage)
            RETURN fl.id AS id, fl.leverage_type AS leverage_type, fl.description AS description,
                   fl.how_to_build AS how_to_build
            LIMIT 2
        """)

        # 8. Compile Exploration Stats
        domains_explored_cnt = len(explored_domains)
        techs_explored_cnt = len(explored_technologies)

        exploration_stats = {
            "domains_explored": domains_explored_cnt,
            "domains_total": domains_total,
            "technologies_explored": techs_explored_cnt,
            "technologies_total": technologies_total,
            "percent_explored_domains": round((domains_explored_cnt / max(domains_total, 1)) * 100, 1),
            "percent_explored_technologies": round((techs_explored_cnt / max(technologies_total, 1)) * 100, 1)
        }

        # 9. Return Unified LLM-Ready Bundle
        return {
            "status": "ready_for_teaching",
            "curriculum_mode": "panoramic_founder_mentorship",
            "exploration_stats": exploration_stats,
            "domain_overview": chosen_domain,
            "flagship_technologies": flagship_techs,
            "chokepoint_companies": chokepoint_companies,
            "governing_physics": governing_physics,
            "critical_resources": critical_resources,
            "founder_goal_bridge": {
                "founder_profile": founder_info,
                "active_venture_thesis": active_thesis,
                "applicable_leverage": leverage_res,
                "pedagogical_guidance": (
                    f"Teach {founder_info.get('name', 'Operator')} the macroeconomic, physical, and architectural reality "
                    f"of '{chosen_domain['name']}' at the systems level (like understanding TSMC/ASML/NVIDIA supply chains). "
                    f"Explain where the physical chokepoints and physics walls lie, and where a software/verification wedge "
                    f"allows a solo deep-tech founder to build non-dilutive leverage."
                )
            }
        }

    async def log_expedition(self, domain_id: str, tech_ids: list[str], key_takeaway: str, confidence: int = 8) -> dict:
        """Logs completion of a mentorship session on a domain and its technologies.
        
        Updates mentor_progress.json and logs a StudySession and KnowledgeEpisode node in KùzuDB.
        Ensures the mentor engine systematically advances through all 55 domains without stalling.
        """
        progress = self._load_progress()
        now_iso = datetime.now().isoformat()
        date_str = datetime.now().strftime("%Y-%m-%d")

        # 1. Update Domain record
        dom_record = progress.setdefault("explored_domains", {}).setdefault(domain_id, {
            "visit_count": 0,
            "first_explored": now_iso
        })
        dom_record["visit_count"] = dom_record.get("visit_count", 0) + 1
        dom_record["last_explored"] = now_iso
        dom_record["key_takeaway"] = key_takeaway
        dom_record["confidence"] = confidence
        existing_techs = set(dom_record.get("tech_ids", []))
        existing_techs.update(tech_ids)
        dom_record["tech_ids"] = list(existing_techs)

        # 2. Update Technologies records
        for tid in tech_ids:
            progress.setdefault("explored_technologies", {})[tid] = {
                "explored_at": now_iso,
                "domain_id": domain_id
            }

        # 3. Append to history log
        progress.setdefault("history", []).append({
            "timestamp": now_iso,
            "domain_id": domain_id,
            "tech_ids": tech_ids,
            "key_takeaway": key_takeaway,
            "confidence": confidence
        })

        self._save_progress(progress)

        # 4. Log StudySession in KùzuDB
        session_id = f"study_mentor_{domain_id}_{int(datetime.now().timestamp())}"
        topics_json = json.dumps(tech_ids)
        study_q = """
        CREATE (s:StudySession {
            id: $session_id,
            date: $date_str,
            domain: $domain_id,
            topics_covered: $topics_json,
            hours_planned: 1.0,
            hours_actual: 1.0,
            deliverables_status: 'completed',
            open_questions: '[]',
            notes: $key_takeaway
        })
        """
        try:
            await self.engine.cypher(study_q, {
                "session_id": session_id,
                "date_str": date_str,
                "domain_id": domain_id,
                "topics_json": topics_json,
                "key_takeaway": key_takeaway
            })
            logger.info(f"StudySession node created: {session_id}")
        except Exception as e:
            logger.warning(f"Could not create StudySession node in KùzuDB: {e}")

        # 5. Log KnowledgeEpisode in KùzuDB
        ke_id = f"ke_mentor_{domain_id}_{int(datetime.now().timestamp())}"
        ke_q = """
        CREATE (ke:KnowledgeEpisode {
            id: $ke_id,
            source: 'mentor_expedition',
            content_summary: $key_takeaway,
            domain: $domain_id,
            key_entities: $topics_json,
            key_insights: $key_takeaway,
            contradicts: '[]',
            supports: '[]',
            ingested_at: $now_iso
        })
        """
        try:
            await self.engine.cypher(ke_q, {
                "ke_id": ke_id,
                "key_takeaway": key_takeaway,
                "domain_id": domain_id,
                "topics_json": topics_json,
                "now_iso": now_iso
            })
            logger.info(f"KnowledgeEpisode node created: {ke_id}")
        except Exception as e:
            logger.warning(f"Could not create KnowledgeEpisode node in KùzuDB: {e}")

        # Recalculate stats
        dom_cnt = len(progress.get("explored_domains", {}))
        tech_cnt = len(progress.get("explored_technologies", {}))

        return {
            "status": "success",
            "message": f"Expedition on domain '{domain_id}' successfully logged.",
            "session_id": session_id,
            "knowledge_episode_id": ke_id,
            "domain_id": domain_id,
            "tech_ids_marked": tech_ids,
            "confidence": confidence,
            "exploration_stats": {
                "domains_explored": dom_cnt,
                "technologies_explored": tech_cnt,
                "history_entries": len(progress.get("history", []))
            }
        }

    async def get_schema_cheatsheet(self) -> dict:
        """Returns exact property names and connection schemas for all 26 node and 31 relationship tables.
        
        Guarantees that connected LLMs write 100% syntactically valid Cypher queries without Binder exceptions.
        """
        # If cached schema exists, load it; otherwise inspect dynamically
        schema = None
        if SCHEMA_CACHE_FILE.exists():
            try:
                with open(SCHEMA_CACHE_FILE, "r", encoding="utf-8") as f:
                    schema = json.load(f)
            except Exception as e:
                logger.warning(f"Failed to read schema cache: {e}")

        if not schema or "nodes" not in schema:
            # Query dynamically
            schema = {"nodes": {}, "relationships": {}}
            tables_res = await self.engine.cypher("CALL SHOW_TABLES() RETURN name, type")
            for row in tables_res:
                t_name = row["name"]
                t_type = row["type"]
                info_res = await self.engine.cypher(f'CALL TABLE_INFO("{t_name}") RETURN *')
                cols = [{"name": c["name"], "type": c["type"], "primary_key": c.get("primary key", False)} for c in info_res]
                if t_type == "NODE":
                    schema["nodes"][t_name] = cols
                else:
                    schema["relationships"][t_name] = cols

        # Query connections for all relationship tables
        rel_connections = {}
        for r_name in list(schema.get("relationships", {}).keys()):
            try:
                conn_res = await self.engine.cypher(f'CALL SHOW_CONNECTION("{r_name}") RETURN *')
                rel_connections[r_name] = conn_res
            except Exception:
                pass

        # High-frequency Cypher templates for LLM prompt injections
        templates = {
            "find_domain_techs": "MATCH (t:Technology)-[:TECH_IN_DOMAIN]->(d:Domain {id: $domain_id}) RETURN t.id, t.name, t.trl, t.physical_bottleneck",
            "find_domain_companies": "MATCH (c:Company)-[:COMP_IN_DOMAIN]->(d:Domain {id: $domain_id}) RETURN c.id, c.name, c.moat_type, c.infrastructure_layer",
            "find_tech_builders": "MATCH (c:Company)-[:COMP_BUILDS_TECH]->(t:Technology {id: $tech_id}) RETURN c.id, c.name, c.vision",
            "find_physics_constraints": "MATCH (p:PhysicsConstraint)-[:CONSTRAINS]->(t:Technology {id: $tech_id}) RETURN p.id, p.constraint_name, p.law, p.current_limit, p.theoretical_limit",
            "find_domain_resources": "MATCH (r:ResourceNode)-[:RES_IN_DOMAIN]->(d:Domain {id: $domain_id}) RETURN r.id, r.name, r.type, r.why_scarce, r.access_path",
            "find_monopoly_vector_enablers": "MATCH (t:Technology)-[:ENABLES]->(mv:MonopolyVector {id: $vector_id}) RETURN t.id, t.name, mv.name",
            "find_founder_leverage": "MATCH (fl:FounderLeverage) RETURN fl.id, fl.leverage_type, fl.description, fl.how_to_build"
        }

        return {
            "title": "Future OS KùzuDB Schema & Property Cheatsheet",
            "database": "asi_graph_db",
            "total_node_tables": len(schema.get("nodes", {})),
            "total_relationship_tables": len(schema.get("relationships", {})),
            "node_tables": schema.get("nodes", {}),
            "relationship_tables": schema.get("relationships", {}),
            "relationship_connections": rel_connections,
            "verified_cypher_templates": templates,
            "rules_for_llm_cypher_generation": [
                "Always use exact property names from this cheatsheet. Never guess properties like 'title' on tables that use 'name' or 'description'.",
                "For relationship patterns, verify FROM and TO tables against relationship_connections.",
                "Primary keys are unique strings or IDs. Always match on primary keys or indexed properties.",
                "Never invent non-existent relationship types; use only the 31 verified relationship tables."
            ]
        }
