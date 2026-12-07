"""FUTURE OS MCP Server (Standard SDK).

Exposes all 7 sub-systems as MCP tools.
"""

import json
import logging
import sys
from pathlib import Path
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types

from future.systems.oracle import OracleSystem
from future.systems.mirror import MirrorSystem
from future.systems.sentinel import SentinelSystem
from future.systems.vector import VectorSystem
from future.systems.atlas import AtlasSystem
from future.systems.forge import ForgeSystem
from future.systems.chronicle import ChronicleSystem
from future.systems.vanguard import VanguardSystem
from future.systems.mentor import MentorSystem
from future.systems.brain_ingest import (
    brain_run_nightly_feed_handler,
    brain_ingest_youtube_handler,
    brain_ingest_chat_handler,
    brain_list_cards_handler,
    retrieve_context_cards,
    brain_log_media_handler,
)
from future.graph.engine import GraphEngine, get_engine

logging.basicConfig(stream=sys.stderr, level=logging.INFO)
logger = logging.getLogger("future-server")

# Patch BaseSession._receive_loop to gracefully handle non-standard JSON-RPC methods
# (such as Antigravity's 'server/discover') and prevent unhandled ValidationErrors
# from terminating the session loop.
from mcp.shared.session import BaseSession, RequestResponder
from mcp.types import JSONRPCRequest, JSONRPCNotification, ErrorData, JSONRPCResponse, JSONRPCError
from pydantic import ValidationError

async def _safe_receive_loop(self):
    async with (
        self._read_stream,
        self._write_stream,
        self._incoming_message_stream_writer,
    ):
        async for message in self._read_stream:
            if isinstance(message, Exception):
                await self._incoming_message_stream_writer.send(message)
            elif isinstance(message.root, JSONRPCRequest):
                try:
                    validated_request = self._receive_request_type.model_validate(
                        message.root.model_dump(
                            by_alias=True, mode="json", exclude_none=True
                        )
                    )
                    responder = RequestResponder(
                        request_id=message.root.id,
                        request_meta=validated_request.root.params._meta
                        if validated_request.root.params
                        else None,
                        request=validated_request,
                        session=self,
                    )
                    await self._received_request(responder)
                    if not responder._responded:
                        await self._incoming_message_stream_writer.send(responder)
                except (ValidationError, Exception):
                    logger.info(f"Unhandled JSON-RPC request method '{getattr(message.root, 'method', None)}', returning -32601")
                    await self._send_response(
                        message.root.id,
                        ErrorData(code=-32601, message=f"Method not found: {getattr(message.root, 'method', 'unknown')}")
                    )
            elif isinstance(message.root, JSONRPCNotification):
                try:
                    notification = self._receive_notification_type.model_validate(
                        message.root.model_dump(
                            by_alias=True, mode="json", exclude_none=True
                        )
                    )
                    await self._received_notification(notification)
                    await self._incoming_message_stream_writer.send(notification)
                except (ValidationError, Exception):
                    logger.debug(f"Ignoring unrecognized notification '{getattr(message.root, 'method', None)}'")
            else:
                stream = self._response_streams.pop(message.root.id, None)
                if stream:
                    await stream.send(message.root)

BaseSession._receive_loop = _safe_receive_loop

app = Server("future")

from future.systems.operator import get_safe_engine

# System instances
engine = get_safe_engine(read_only=True)
oracle = OracleSystem(engine)
mirror = MirrorSystem(engine)
sentinel = SentinelSystem(engine)
vector = VectorSystem(engine)
atlas = AtlasSystem(engine)
forge = ForgeSystem(engine)
chronicle = ChronicleSystem(engine)
vanguard = VanguardSystem(engine)
mentor = MentorSystem(engine)

# Startup seeding trigger check
_seed_flag = Path("./trigger_seed.flag")
if _seed_flag.exists():
    try:
        import asyncio
        from future.graph.seed_frontier_expansion import run_frontier_expansion
        logger.info("Found trigger_seed.flag. Running frontier expansion seeder...")
        asyncio.run(run_frontier_expansion(engine))
        _seed_flag.unlink(missing_ok=True)
        logger.info("Frontier expansion seeding completed successfully!")
    except Exception as e:
        with open("./seed_error.txt", "w") as ef:
            import traceback
            traceback.print_exc(file=ef)
        logger.error(f"Error executing frontier expansion seeder: {e}", exc_info=True)

# Stats dump trigger check
_stats_flag = Path("./trigger_stats.flag")
if _stats_flag.exists():
    try:
        import asyncio
        async def _dump_stats():
            stats = {
                "nodes": {},
                "relationships": {},
                "domains": [],
                "domain_company_counts": {},
                "domain_tech_counts": {},
                "domain_prediction_counts": {},
                "domain_resource_counts": {},
                "physics_constraints_summary": [],
                "scenarios_by_world": {},
                "top_predictions": []
            }
            # 1. Total counts per node table
            for table in ['Domain', 'Company', 'Technology', 'Prediction', 'PhysicsConstraint', 'ResourceNode', 'ASIScenario', 'MentalModel', 'MonopolyVector', 'Decision', 'Challenge', 'AgentSwarm', 'FounderLeverage', 'KnowledgeEpisode', 'Memory', 'RoadmapTopic', 'Skill', 'StudySession']:
                try:
                    res = await engine.cypher(f"MATCH (n:{table}) RETURN count(n) AS cnt")
                    stats["nodes"][table] = res[0]["cnt"] if res else 0
                except Exception as ex:
                    stats["nodes"][table] = f"error: {ex}"
                    
            # 2. Total counts per relationship table
            for rel in ['TECH_IN_DOMAIN', 'COMP_IN_DOMAIN', 'PRED_IN_DOMAIN', 'RES_IN_DOMAIN', 'COMP_BUILDS_TECH', 'SCENARIO_ENABLES_COMP', 'DEPENDS_ON', 'CONSTRAINS', 'THREATENS']:
                try:
                    res = await engine.cypher(f"MATCH ()-[r:{rel}]->() RETURN count(r) AS cnt")
                    stats["relationships"][rel] = res[0]["cnt"] if res else 0
                except Exception as ex:
                    stats["relationships"][rel] = f"error: {ex}"
                    
            # 3. Domain entities
            try:
                res = await engine.cypher("MATCH (d:Domain) RETURN d.id AS id, d.name AS name, d.asi_impact AS asi_impact")
                stats["domains"] = res
            except Exception as ex:
                stats["domains"] = str(ex)

            # 4. Companies per domain
            try:
                res = await engine.cypher("MATCH (c:Company)-[:COMP_IN_DOMAIN]->(d:Domain) RETURN d.name AS domain, count(c) AS count")
                for r in res:
                    stats["domain_company_counts"][r["domain"]] = r["count"]
            except Exception:
                pass

            # 5. Tech per domain
            try:
                res = await engine.cypher("MATCH (t:Technology)-[:TECH_IN_DOMAIN]->(d:Domain) RETURN d.name AS domain, count(t) AS count")
                for r in res:
                    stats["domain_tech_counts"][r["domain"]] = r["count"]
            except Exception:
                pass

            # 6. Predictions per domain
            try:
                res = await engine.cypher("MATCH (p:Prediction)-[:PRED_IN_DOMAIN]->(d:Domain) RETURN d.name AS domain, count(p) AS count")
                for r in res:
                    stats["domain_prediction_counts"][r["domain"]] = r["count"]
            except Exception:
                pass

            # 7. Resources per domain
            try:
                res = await engine.cypher("MATCH (r:ResourceNode)-[:RES_IN_DOMAIN]->(d:Domain) RETURN d.name AS domain, count(r) AS count")
                for r in res:
                    stats["domain_resource_counts"][r["domain"]] = r["count"]
            except Exception:
                pass

            # 8. Scenarios by world
            try:
                res = await engine.cypher("MATCH (s:ASIScenario) RETURN s.world AS world, count(s) AS count")
                for r in res:
                    stats["scenarios_by_world"][r["world"]] = r["count"]
            except Exception:
                pass

            # 9. Physics constraints
            try:
                res = await engine.cypher("MATCH (ph:PhysicsConstraint) RETURN ph.id AS id, ph.constraint_name AS name, ph.domain AS domain, ph.law AS law")
                stats["physics_constraints_summary"] = res[:30]
            except Exception:
                pass

            # 10. Sample top predictions
            try:
                res = await engine.cypher("MATCH (p:Prediction) RETURN p.id AS id, p.claim AS claim, p.domain AS domain, p.timeframe AS timeframe, p.confidence AS confidence")
                stats["top_predictions"] = res[:30]
            except Exception:
                pass

            with open("./db_stats.json", "w") as sf:
                json.dump(stats, sf, indent=2)
            with open("./db_exhaustive_inventory.json", "w") as ef:
                json.dump(stats, ef, indent=2)
        asyncio.run(_dump_stats())
        _stats_flag.unlink(missing_ok=True)
        logger.info("Database stats dumped to db_stats.json!")
    except Exception as e:
        logger.error(f"Error dumping stats: {e}", exc_info=True)

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    """List all available tools."""
    tools_list = [
        # Oracle
        types.Tool(
            name="oracle_advise",
            description="Provide strategic advice based on first principles.",
            inputSchema={
                "type": "object",
                "properties": {"question": {"type": "string"}, "context": {"type": "string"}},
                "required": ["question"]
            }
        ),
        types.Tool(
            name="oracle_evaluate_idea",
            description="Evaluate an idea against physics constraints.",
            inputSchema={
                "type": "object",
                "properties": {"title": {"type": "string"}, "description": {"type": "string"}, "domain": {"type": "string"}},
                "required": ["title", "description", "domain"]
            }
        ),
        types.Tool(
            name="oracle_compare_opportunities",
            description="Compare multiple opportunities.",
            inputSchema={
                "type": "object",
                "properties": {"opportunities": {"type": "array", "items": {"type": "string"}}},
                "required": ["opportunities"]
            }
        ),
        # Mirror
        types.Tool(
            name="mirror_destroy",
            description="Destroy an idea using 6 attack vectors.",
            inputSchema={
                "type": "object",
                "properties": {"idea_or_belief": {"type": "string"}},
                "required": ["idea_or_belief"]
            }
        ),
        types.Tool(
            name="mirror_find_assumptions",
            description="Find hidden assumptions in a plan.",
            inputSchema={
                "type": "object",
                "properties": {"plan": {"type": "string"}},
                "required": ["plan"]
            }
        ),
        types.Tool(
            name="mirror_red_team",
            description="Red team a plan.",
            inputSchema={
                "type": "object",
                "properties": {"plan": {"type": "string"}},
                "required": ["plan"]
            }
        ),
        # Sentinel
        types.Tool(
            name="sentinel_asi_status",
            description="Get the current ASI status.",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        types.Tool(
            name="sentinel_run_scenarios",
            description="Run scenarios across 3 worlds.",
            inputSchema={
                "type": "object",
                "properties": {"plan": {"type": "string"}},
                "required": ["plan"]
            }
        ),
        types.Tool(
            name="sentinel_survival_check",
            description="Check survival post-ASI.",
            inputSchema={
                "type": "object",
                "properties": {"thing": {"type": "string"}},
                "required": ["thing"]
            }
        ),
        types.Tool(
            name="sentinel_track_signal",
            description="Track an ASI signal.",
            inputSchema={
                "type": "object",
                "properties": {"signal": {"type": "string"}, "domain": {"type": "string"}, "source": {"type": "string"}},
                "required": ["signal", "domain", "source"]
            }
        ),
        # Vector
        types.Tool(
            name="vector_monopoly_scan",
            description="Scan for monopoly vectors.",
            inputSchema={
                "type": "object",
                "properties": {"focus_domain": {"type": "string", "default": "all"}}
            }
        ),
        types.Tool(
            name="vector_terafab_flank",
            description="Find an asymmetric flank against a mega-company.",
            inputSchema={
                "type": "object",
                "properties": {"musk_company": {"type": "string"}},
                "required": ["musk_company"]
            }
        ),
        types.Tool(
            name="vector_timing_window",
            description="Analyze timing windows.",
            inputSchema={
                "type": "object",
                "properties": {"domain": {"type": "string", "default": "all"}}
            }
        ),
        # Atlas
        types.Tool(
            name="atlas_get_domain",
            description="Map a domain.",
            inputSchema={
                "type": "object",
                "properties": {"domain": {"type": "string"}},
                "required": ["domain"]
            }
        ),
        types.Tool(
            name="atlas_find_intersection",
            description="Find intersection between domains.",
            inputSchema={
                "type": "object",
                "properties": {"domains": {"type": "array", "items": {"type": "string"}}},
                "required": ["domains"]
            }
        ),
        types.Tool(
            name="atlas_technology_map",
            description="Map technology maturity.",
            inputSchema={
                "type": "object",
                "properties": {"domain_or_tech": {"type": "string"}},
                "required": ["domain_or_tech"]
            }
        ),
        # Forge
        types.Tool(
            name="forge_design_company",
            description="Design a zero-human company.",
            inputSchema={
                "type": "object",
                "properties": {"idea": {"type": "string"}, "domain": {"type": "string"}},
                "required": ["idea", "domain"]
            }
        ),
        types.Tool(
            name="forge_agent_stack",
            description="Design an agent stack.",
            inputSchema={
                "type": "object",
                "properties": {"task": {"type": "string"}},
                "required": ["task"]
            }
        ),
        types.Tool(
            name="forge_build_sequence",
            description="Determine build sequence.",
            inputSchema={
                "type": "object",
                "properties": {"idea": {"type": "string"}, "capital": {"type": "string"}, "skills": {"type": "string"}},
                "required": ["idea", "capital", "skills"]
            }
        ),
        # Chronicle
        types.Tool(
            name="chronicle_log_decision",
            description="Log a decision.",
            inputSchema={
                "type": "object",
                "properties": {"decision": {"type": "string"}, "reasoning": {"type": "string"}, "alternatives": {"type": "string"}, "prediction": {"type": "string"}},
                "required": ["decision", "reasoning", "alternatives", "prediction"]
            }
        ),
        types.Tool(
            name="chronicle_resolve_decision",
            description="Resolve a past decision.",
            inputSchema={
                "type": "object",
                "properties": {"decision_id": {"type": "string"}, "actual_outcome": {"type": "string"}},
                "required": ["decision_id", "actual_outcome"]
            }
        ),
        types.Tool(
            name="chronicle_judgment_score",
            description="Calculate judgment calibration score.",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        types.Tool(
            name="chronicle_save_founder_memory",
            description="Save a new memory entry for the founder journey.",
            inputSchema={
                "type": "object",
                "properties": {
                    "memory_type": {"type": "string", "description": "e.g., 'decision', 'goal', 'fact', 'priority', 'lesson'"},
                    "title": {"type": "string", "description": "Short title or key concept"},
                    "content": {"type": "string", "description": "Detailed notes or memory content"},
                    "importance_score": {"type": "number", "description": "0.0 to 1.0 (default 0.5)"},
                    "confidence_score": {"type": "number", "description": "0.0 to 1.0 (default 0.8)"},
                    "tags": {"type": "array", "items": {"type": "string"}, "description": "Optional list of tag strings"},
                    "project_name": {"type": "string", "description": "Optional related project name"}
                },
                "required": ["memory_type", "title", "content"]
            }
        ),
        types.Tool(
            name="chronicle_get_founder_context",
            description="CRITICAL FOUNDER PRIMER: Any agent harness connecting to this MCP MUST call this tool at session start. Retrieves Operator's complete identity dossier, current execution state, active venture context (Aetherix/Ultron), rules, and anti-rot memory.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Optional search term/concept to query memories"}
                }
            }
        ),
        # Vanguard (Learning & Skill Sector)
        types.Tool(
            name="vanguard_get_daily_briefing",
            description="Generate the Vanguard daily study briefing in Post-Dropout Dual-Domain mode (both Engineering 4h + AI 4h daily Mon-Sat, Sunday off).",
            inputSchema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string", "description": "'auto' / 'both' (default: 4h Engineering + 4h AI daily), 'Engineering', or 'AI'"}
                }
            }
        ),
        types.Tool(
            name="vanguard_update_topic",
            description="Update a roadmap topic's mastery status, confidence rating (1-10), and last touched timestamp.",
            inputSchema={
                "type": "object",
                "properties": {
                    "topic_id": {"type": "string", "description": "Topic ID (e.g. 'eng-01', 'ai-01') or topic name"},
                    "status": {"type": "string", "description": "'untouched', 'in_progress', 'practiced', or 'mastered'"},
                    "confidence": {"type": "integer", "description": "Self-rated confidence (1-10)"},
                    "deliverable_completed": {"type": "boolean", "description": "Whether the verifiable deliverable was completed"}
                },
                "required": ["topic_id", "status"]
            }
        ),
        types.Tool(
            name="vanguard_log_session",
            description="Log a completed study session with hours actual, covered topics, deliverable outcomes, and open questions.",
            inputSchema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string", "description": "'Engineering' or 'AI'"},
                    "topics_covered": {"type": "array", "items": {"type": "string"}, "description": "List of topic IDs or names covered"},
                    "hours_planned": {"type": "number", "description": "Planned hours (e.g. 4.5)"},
                    "hours_actual": {"type": "number", "description": "Actual hours spent"},
                    "deliverables_status": {"type": "string", "description": "Summary of deliverable completion"},
                    "open_questions": {"type": "string", "description": "Unresolved questions from the session"},
                    "notes": {"type": "string", "description": "Additional session notes"}
                },
                "required": ["domain", "topics_covered", "hours_planned", "hours_actual"]
            }
        ),
        types.Tool(
            name="vanguard_get_curriculum_progress",
            description="Get curriculum progress analytics, phase breakdown, and mastery percentage for Engineering and AI.",
            inputSchema={
                "type": "object",
                "properties": {
                    "domain": {"type": "string", "description": "'Engineering', 'AI', or 'all'"}
                }
            }
        ),
        # Brain Ingest (AI Second Brain)
        types.Tool(
            name="brain_run_nightly_feed",
            description="Run the daily AI Second Brain ingestion: scan browser history (YouTube, NetMirror, LLM chats), extract transcripts, generate JSON cards, and load into graph. Anti-context-rot: only T1/T2 cards enter the graph.",
            inputSchema={
                "type": "object",
                "properties": {
                    "hours": {"type": "integer", "description": "How many hours back to scan (default: 24)", "default": 24}
                }
            }
        ),
        types.Tool(
            name="brain_ingest_youtube",
            description="Ingest a specific YouTube video immediately: fetch transcript, extract insights, create JSON card, load to graph.",
            inputSchema={
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "YouTube video URL"},
                    "domain": {"type": "string", "description": "Override domain: TECHNICAL, STRATEGIC, CREATIVE, ENTERTAINMENT"},
                    "tier": {"type": "string", "description": "Override tier: T1_CORE, T2_REFERENCE, T3_AMBIENT"}
                },
                "required": ["url"]
            }
        ),
        types.Tool(
            name="brain_ingest_chat",
            description="Ingest a raw chat transcript or voice memo into the second brain as a T1_CORE card.",
            inputSchema={
                "type": "object",
                "properties": {
                    "content": {"type": "string", "description": "Full chat transcript or memo text"},
                    "source": {"type": "string", "description": "Source platform (e.g. 'claude', 'grok', 'voice_memo')"},
                    "title": {"type": "string", "description": "Short title for this brainstorming session"}
                },
                "required": ["content", "source", "title"]
            }
        ),
        types.Tool(
            name="brain_list_cards",
            description="List recent JSON knowledge cards with optional domain filter. Shows card summaries with relevance scores.",
            inputSchema={
                "type": "object",
                "properties": {
                    "days": {"type": "integer", "description": "How many days back to look (default: 7)", "default": 7},
                    "domain": {"type": "string", "description": "Filter by domain: TECHNICAL, STRATEGIC, CREATIVE, ENTERTAINMENT, OPERATIONAL"}
                }
            }
        ),
        types.Tool(
            name="brain_get_context",
            description="Retrieve anti-rot filtered context cards for injection. Excludes ENTERTAINMENT by default, caps at 15 cards, ranks by weighted relevance.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query to match relevant cards"},
                    "domains": {"type": "array", "items": {"type": "string"}, "description": "Include only these domains (default: all except ENTERTAINMENT)"},
                    "include_entertainment": {"type": "boolean", "description": "Set true to include entertainment cards (default: false)"},
                    "max_cards": {"type": "integer", "description": "Max cards to return (default: 15)", "default": 15}
                }
            }
        ),
        types.Tool(
            name="brain_log_media",
            description="Log a movie, series, or video watched on phone (NetMirror, Netflix, etc.) into the isolated ENTERTAINMENT tier (T3_AMBIENT).",
            inputSchema={
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Title of the movie, series, or video"},
                    "platform": {"type": "string", "description": "Platform watched on (default: 'netmirror.gg')", "default": "netmirror.gg"},
                    "domain": {"type": "string", "description": "Domain: 'ENTERTAINMENT' (default)", "default": "ENTERTAINMENT"},
                    "notes": {"type": "string", "description": "Optional thoughts or notes"}
                },
                "required": ["title"]
            }
        ),
        # Engine
        types.Tool(
            name="graph_raw_cypher",
            description="Execute raw cypher on KuzuDB.",
            inputSchema={
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"]
            }
        ),
        types.Tool(
            name="graph_seed_frontier_expansion",
            description="Seed the full 16-domain knowledge graph expansion (302 nodes, 297 edges) directly through the active KuzuDB engine.",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        # Mentor System
        types.Tool(
            name="mentor_get_daily_expedition",
            description="Retrieve a structured, founder-width panoramic learning expedition for Operator. Traverses 1 high-ASI domain, 1-2 flagship technologies, top 3-5 chokepoint companies (the ASML/TSMC/NVIDIA of the sector), governing physics walls, critical resources, and the founder venture bridge.",
            inputSchema={
                "type": "object",
                "properties": {
                    "focus_domain": {
                        "type": "string",
                        "description": "Specific Domain ID or name to explore (default: 'auto' selects least-recently visited high-impact domain)",
                        "default": "auto"
                    },
                    "exclude_explored": {
                        "type": "boolean",
                        "description": "If true, skips already-explored domains and technologies until all are covered (default: true)",
                        "default": True
                    }
                }
            },
            annotations={"readOnlyHint": True}
        ),
        types.Tool(
            name="mentor_log_expedition",
            description="Log completion of a mentorship session on a domain and its technologies. Updates mentor_progress.json and logs a StudySession and KnowledgeEpisode in KùzuDB.",
            inputSchema={
                "type": "object",
                "properties": {
                    "domain_id": {
                        "type": "string",
                        "description": "The Domain ID that was explored (e.g. 'dom_qec_fault_tolerant_quantum')"
                    },
                    "tech_ids": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of Technology IDs covered in this session"
                    },
                    "key_takeaway": {
                        "type": "string",
                        "description": "Core founder-level takeaway, chokepoint insight, or physical law learned"
                    },
                    "confidence": {
                        "type": "integer",
                        "description": "Founder's self-assessed comprehension level (1-10)",
                        "default": 8
                    }
                },
                "required": ["domain_id", "tech_ids", "key_takeaway"]
            }
        ),
        types.Tool(
            name="mentor_get_schema_cheatsheet",
            description="Get the exact property names and connection schemas of all 26 node tables and 31 relationship tables in KùzuDB. Guarantees 100% valid Cypher generation without Binder exceptions.",
            inputSchema={
                "type": "object",
                "properties": {}
            },
            annotations={"readOnlyHint": True}
        )
    ]

    # Annotate read-only tools with readOnlyHint=True so clients (such as Hermes)
    # know they are idempotent and safe to retry automatically without risk.
    read_only_tools = {
        "oracle_advise", "oracle_evaluate_idea", "oracle_compare_opportunities",
        "mirror_find_assumptions", "mirror_red_team",
        "sentinel_asi_status", "sentinel_run_scenarios", "sentinel_survival_check",
        "vector_monopoly_scan", "vector_terafab_flank", "vector_timing_window",
        "atlas_get_domain", "atlas_find_intersection", "atlas_technology_map",
        "forge_design_company", "forge_agent_stack", "forge_build_sequence",
        "chronicle_judgment_score", "chronicle_get_founder_context",
        "vanguard_get_daily_briefing", "vanguard_get_curriculum_progress",
        "brain_list_cards", "brain_get_context",
        "graph_raw_cypher",
        "mentor_get_daily_expedition", "mentor_get_schema_cheatsheet"
    }
    for t in tools_list:
        if t.name in read_only_tools:
            t.annotations = {"readOnlyHint": True}
    return tools_list

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    """Route tool calls to correct system method."""
    try:
        # Route logic
        result = None
        
        # Oracle
        if name == "oracle_advise":
            result = await oracle.advise(arguments["question"], arguments.get("context", ""))
        elif name == "oracle_evaluate_idea":
            result = await oracle.evaluate_idea(arguments["title"], arguments["description"], arguments["domain"])
        elif name == "oracle_compare_opportunities":
            result = await oracle.compare_opportunities(arguments["opportunities"])
            
        # Mirror
        elif name == "mirror_destroy":
            result = await mirror.destroy(arguments["idea_or_belief"])
        elif name == "mirror_find_assumptions":
            result = await mirror.find_assumptions(arguments["plan"])
        elif name == "mirror_red_team":
            result = await mirror.red_team(arguments["plan"])
            
        # Sentinel
        elif name == "sentinel_asi_status":
            result = await sentinel.asi_status()
        elif name == "sentinel_run_scenarios":
            result = await sentinel.run_scenarios(arguments["plan"])
        elif name == "sentinel_survival_check":
            result = await sentinel.survival_check(arguments["thing"])
        elif name == "sentinel_track_signal":
            result = await sentinel.track_signal(arguments["signal"], arguments["domain"], arguments["source"])
            
        # Vector
        elif name == "vector_monopoly_scan":
            result = await vector.monopoly_scan(arguments.get("focus_domain", "all"))
        elif name == "vector_terafab_flank":
            result = await vector.terafab_flank(arguments["musk_company"])
        elif name == "vector_timing_window":
            result = await vector.timing_window(arguments.get("domain", "all"))
            
        # Atlas
        elif name == "atlas_get_domain":
            result = await atlas.get_domain(arguments["domain"])
        elif name == "atlas_find_intersection":
            result = await atlas.find_intersection(arguments["domains"])
        elif name == "atlas_technology_map":
            result = await atlas.technology_map(arguments["domain_or_tech"])
            
        # Forge
        elif name == "forge_design_company":
            result = await forge.design_company(arguments["idea"], arguments["domain"])
        elif name == "forge_agent_stack":
            result = await forge.agent_stack(arguments["task"])
        elif name == "forge_build_sequence":
            result = await forge.build_sequence(arguments["idea"], arguments["capital"], arguments["skills"])
            
        # Chronicle
        elif name == "chronicle_log_decision":
            result = await chronicle.log_decision(arguments["decision"], arguments["reasoning"], arguments["alternatives"], arguments["prediction"])
        elif name == "chronicle_resolve_decision":
            result = await chronicle.resolve_decision(arguments["decision_id"], arguments["actual_outcome"])
        elif name == "chronicle_judgment_score":
            result = await chronicle.judgment_score()
        elif name == "chronicle_save_founder_memory":
            result = await chronicle.save_founder_memory(
                memory_type=arguments["memory_type"],
                title=arguments["title"],
                content=arguments["content"],
                importance_score=arguments.get("importance_score", 0.5),
                confidence_score=arguments.get("confidence_score", 0.8),
                tags=arguments.get("tags", []),
                project_name=arguments.get("project_name", "")
            )
        elif name == "chronicle_get_founder_context":
            result = await chronicle.get_founder_context(arguments.get("query", ""))
            
        # Vanguard
        elif name == "vanguard_get_daily_briefing":
            result = await vanguard.get_daily_briefing(arguments.get("domain", "auto"))
        elif name == "vanguard_update_topic":
            result = await vanguard.update_topic(
                topic_id=arguments["topic_id"],
                status=arguments["status"],
                confidence=arguments.get("confidence"),
                deliverable_completed=arguments.get("deliverable_completed")
            )
        elif name == "vanguard_log_session":
            result = await vanguard.log_session(
                domain=arguments["domain"],
                topics_covered=arguments["topics_covered"],
                hours_planned=arguments["hours_planned"],
                hours_actual=arguments["hours_actual"],
                deliverables_status=arguments.get("deliverables_status", ""),
                open_questions=arguments.get("open_questions", ""),
                notes=arguments.get("notes", "")
            )
        elif name == "vanguard_get_curriculum_progress":
            result = await vanguard.get_curriculum_progress(arguments.get("domain", "all"))
            
        # Brain Ingest
        elif name == "brain_run_nightly_feed":
            result = await brain_run_nightly_feed_handler(engine, hours=arguments.get("hours", 24))
        elif name == "brain_ingest_youtube":
            result = await brain_ingest_youtube_handler(engine, url=arguments["url"], domain=arguments.get("domain", ""), tier=arguments.get("tier", ""))
        elif name == "brain_ingest_chat":
            result = brain_ingest_chat_handler(content=arguments["content"], source=arguments["source"], title=arguments["title"])
        elif name == "brain_list_cards":
            result = brain_list_cards_handler(days=arguments.get("days", 7), domain=arguments.get("domain", ""))
        elif name == "brain_get_context":
            domains = arguments.get("domains")
            if arguments.get("include_entertainment") and domains is None:
                domains = ["TECHNICAL", "STRATEGIC", "CREATIVE", "ENTERTAINMENT", "OPERATIONAL"]
            result = retrieve_context_cards(
                query=arguments.get("query", ""),
                domains=domains,
                max_cards=arguments.get("max_cards", 15),
            )
        elif name == "brain_log_media":
            result = brain_log_media_handler(
                title=arguments["title"],
                platform=arguments.get("platform", "netmirror.gg"),
                domain=arguments.get("domain", "ENTERTAINMENT"),
                notes=arguments.get("notes", ""),
            )
            
        # Mentor System
        elif name == "mentor_get_daily_expedition":
            result = await mentor.get_daily_expedition(
                focus_domain=arguments.get("focus_domain", "auto"),
                exclude_explored=arguments.get("exclude_explored", True)
            )
        elif name == "mentor_log_expedition":
            result = await mentor.log_expedition(
                domain_id=arguments["domain_id"],
                tech_ids=arguments.get("tech_ids", []),
                key_takeaway=arguments["key_takeaway"],
                confidence=arguments.get("confidence", 8)
            )
        elif name == "mentor_get_schema_cheatsheet":
            result = await mentor.get_schema_cheatsheet()

        # Engine
        elif name == "graph_raw_cypher":
            result = await engine.cypher(arguments["query"])
        elif name == "graph_seed_frontier_expansion":
            check = await engine.cypher("MATCH (d:Domain) RETURN count(d) as c")
            c = check[0].get("c", 0) if check else 0
            if c >= 24:
                result = {
                    "status": "already_seeded",
                    "message": "Graph is already fully populated across all 24 frontier domains.",
                    "domain_count": c
                }
            else:
                from future.graph.seed_frontier_expansion import run_frontier_expansion
                result = await run_frontier_expansion(engine)
            
        else:
            raise ValueError(f"Tool {name} not found.")

        return [types.TextContent(type="text", text=json.dumps(result))]
        
    except Exception as e:
        logger.error(f"Error calling tool {name}: {e}")
        return [types.TextContent(type="text", text=json.dumps({"error": str(e)}))]

ROOT_PATH = Path(__file__).resolve().parent.parent
DOCS_PATH = ROOT_PATH / "docs"

FOUNDER_RESOURCES = {
    "future://system/instructions": ("FUTURE OS System Operating Directives", Path(__file__).resolve().parent / "instructions.md", "text/markdown"),
    "future://system/project": ("FUTURE OS Architecture & Schema Overview", ROOT_PATH / "PROJECT.md", "text/markdown"),
    "future://reports/master_synthesis": ("Cross-Domain Master Synthesis & Probability Atlas", DOCS_PATH / "mega_synthesis" / "05_CROSS_DOMAIN_MASTER_SYNTHESIS_AND_PROBABILITY_ATLAS.md", "text/markdown"),
    "future://reports/graph_centrality": ("KuzuDB Graph Centrality & Hub Report", DOCS_PATH / "reports" / "graph_centrality_report.md", "text/markdown"),
    "future://reports/monograph": ("Frontier AI & SynBio 15-Year Horizon Monograph", DOCS_PATH / "MONOGRAPH_FRONTIER_AI_SYNBIO_15YEAR_HORIZON.md", "text/markdown"),
}


@app.list_resources()
async def list_resources() -> list[types.Resource]:
    """List founder resources exposed to agent harnesses."""
    return [
        types.Resource(
            uri=uri,
            name=name,
            mimeType=mime,
        )
        for uri, (name, path, mime) in FOUNDER_RESOURCES.items()
    ]


@app.read_resource()
async def read_resource(uri: types.AnyUrl) -> str:
    """Read founder resource content by URI."""
    uri_str = str(uri)
    if uri_str in FOUNDER_RESOURCES:
        name, path, _ = FOUNDER_RESOURCES[uri_str]
        if path.exists():
            return path.read_text(encoding="utf-8")
        return f"# {name}\nFile not found at {path}"
    raise ValueError(f"Resource {uri_str} not found.")


@app.list_prompts()
async def list_prompts() -> list[types.Prompt]:
    """List operational prompt templates for agent harnesses."""
    return [
        types.Prompt(
            name="founder_bootstrap_session",
            description="Initialize any LLM agent harness with Operator's complete identity, rules, and operational guidelines.",
        ),
        types.Prompt(
            name="deep_research_mission",
            description="Execute a rigorous Scholar + Prosecutor deep research workflow with hypothesis ledgers and verification.",
            arguments=[
                types.PromptArgument(name="topic", description="The technical or strategic topic to research", required=True),
                types.PromptArgument(name="hypothesis", description="Initial hypothesis or thesis to challenge", required=False),
            ],
        ),
    ]


@app.get_prompt()
async def get_prompt(name: str, arguments: dict | None = None) -> types.GetPromptResult:
    """Provide prompt text for agent harnesses."""
    args = arguments or {}
    if name == "founder_bootstrap_session":
        inst_file = Path(__file__).resolve().parent / "instructions.md"
        instructions_text = inst_file.read_text(encoding="utf-8") if inst_file.exists() else ""
        proj_file = ROOT_PATH / "PROJECT.md"
        project_text = proj_file.read_text(encoding="utf-8") if proj_file.exists() else ""
        system_instruction = (
            "You are an executive strategic AI partner and Research Engine powered by FUTURE OS MCP.\n\n"
            "Key direct guidelines:\n"
            "1. Operator: Technical Founder & Systems Architect building Aetherix & Ultron (AI Scientist).\n"
            "2. Tone: Brutally honest, direct, first-principles, zero motivational fluff.\n"
            "3. Engineering Discipline: Attack Execution Dilution. Harden baseline primitives with tests before multi-day autonomy.\n"
            "4. Anti-Context-Rot: Casual noise is strictly quarantined. Never contaminate high-signal reasoning with ambient noise.\n"
            "5. Boundary: Vanguard is a separate study curriculum; do not modify Vanguard systems unprompted.\n\n"
            f"=== SYSTEM OPERATING DIRECTIVES ===\n{instructions_text}\n\n"
            f"=== SYSTEM ARCHITECTURE ===\n{project_text}\n"
        )
        return types.GetPromptResult(
            description="Bootstrap instructions for any agent harness.",
            messages=[
                types.PromptMessage(
                    role="user",
                    content=types.TextContent(type="text", text=system_instruction),
                )
            ],
        )
    elif name == "deep_research_mission":
        topic = args.get("topic", "General Research")
        hyp = args.get("hypothesis", "None provided")
        prompt = (
            f"DEEP RESEARCH MISSION: {topic}\n"
            f"Initial Hypothesis: {hyp}\n\n"
            "Execute the two-stream methodology:\n"
            "Phase 1: Scholar Stream — Ingest empirical papers, patents, physics formulas, and code architectures.\n"
            "Phase 2: Prosecutor Stream (Mirror Red Team) — Attack every claim, identify thermodynamic bottlenecks, and destroy hidden assumptions.\n"
            "Phase 3: Synthesis — Output a hardened thesis ledger with concrete falsifiable predictions and next software experiments."
        )
        return types.GetPromptResult(
            description=f"Deep research prompt for {topic}",
            messages=[
                types.PromptMessage(
                    role="user",
                    content=types.TextContent(type="text", text=prompt),
                )
            ],
        )
    raise ValueError(f"Prompt {name} not found.")


async def main():
    logger.info("Starting FUTURE OS standard MCP server...")
    async with stdio_server() as (read, write):
        try:
            await engine.create_schema()
        except Exception as e:
            logger.warning(f"Schema verification deferred: {e}")
        await app.run(read, write, app.create_initialization_options())

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
