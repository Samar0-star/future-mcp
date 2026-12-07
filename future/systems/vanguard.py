"""VanguardSystem.

Learning operations & skill acquisition sub-system for FUTURE OS.
Manages the dual-track Engineering and AI curriculum, dependency verification,
daily briefing generation, and session progress tracking.
"""

from datetime import datetime
import json
import logging
import re
from future.graph.engine import GraphEngine

logger = logging.getLogger(__name__)


def _parse_phase_num(phase_str: str) -> int:
    if not phase_str:
        return 999
    match = re.search(r"(\d+)", str(phase_str))
    return int(match.group(1)) if match else 999


class VanguardSystem:
    def __init__(self, engine=None):
        self.engine = engine or GraphEngine()

    async def _build_domain_plan(self, domain: str, block_hours: float = 4.0) -> dict:
        """Build prerequisite-verified topic selection and block plan for one domain."""
        prefix = "eng-" if domain == "Engineering" else "ai-"
        query = """
        MATCH (t:RoadmapTopic)
        WHERE (t.domain = $domain OR t.id STARTS WITH $prefix) AND t.status <> 'mastered'
        RETURN t
        """
        results = await self.engine.cypher(query, {"domain": domain, "prefix": prefix})
        unmastered = [r["t"] for r in results]

        if not unmastered:
            return {
                "domain": domain,
                "status": "COMPLETED",
                "target_hours": block_hours,
                "message": f"All topics in the {domain} roadmap are mastered!",
                "blocks": [],
            }

        eligible_topics = []
        for topic in unmastered:
            tid = topic["id"]
            prereq_query = """
            MATCH (p:RoadmapTopic)-[:PREREQUISITE_OF]->(t:RoadmapTopic {id: $tid})
            RETURN p
            """
            prereqs = await self.engine.cypher(prereq_query, {"tid": tid})
            all_cleared = all(
                p["p"].get("status", "untouched") in ["mastered", "practiced"]
                for p in prereqs
            )
            if all_cleared:
                eligible_topics.append(topic)

        if not eligible_topics:
            eligible_topics = unmastered

        def sort_key(t):
            is_in_progress = 0 if t.get("status") == "in_progress" else 1
            phase_num = _parse_phase_num(t.get("phase", "P99"))
            row = int(t.get("row", 999))
            focus = float(t.get("focus_level", 0.5))
            return (is_in_progress, phase_num, row, -focus)

        eligible_topics.sort(key=sort_key)

        primary_topic = eligible_topics[0]
        primary_focus = float(primary_topic.get("focus_level", 0.5))
        primary_phase = primary_topic.get("phase", "P1")
        primary_phase_num = _parse_phase_num(primary_phase)

        primary_concepts = primary_topic.get("key_concepts", "[]")
        if isinstance(primary_concepts, str):
            try:
                primary_concepts = json.loads(primary_concepts)
            except Exception:
                pass

        secondary_topic = None
        if primary_focus < 0.7 and len(eligible_topics) > 1:
            cand = eligible_topics[1]
            if _parse_phase_num(cand.get("phase", "P99")) <= primary_phase_num + 1:
                secondary_topic = cand

        cold_recall_query = """
        MATCH (t:RoadmapTopic)
        WHERE (t.domain = $domain OR t.id STARTS WITH $prefix) AND t.status IN ['mastered', 'practiced', 'in_progress']
        RETURN t
        ORDER BY t.last_touched DESC, t.row DESC
        LIMIT 1
        """
        recent_res = await self.engine.cypher(cold_recall_query, {"domain": domain, "prefix": prefix})
        cold_recall_topic = recent_res[0]["t"] if recent_res else None

        b1_hours = round(block_hours * 0.45, 2)
        b2_hours = round(block_hours * 0.45, 2)
        b3_hours = round(block_hours - b1_hours - b2_hours, 2)

        blocks = [
            {
                "block": 1,
                "duration_hours": b1_hours,
                "topic_id": primary_topic.get("id"),
                "topic_name": primary_topic.get("name"),
                "phase": primary_phase,
                "focus_level": primary_focus,
                "deliverable_required": primary_topic.get("deliverable_required", True),
                "key_concepts": primary_concepts,
                "instructions": "Deep focused problem solving & visual physical intuition. Predict -> Build -> Break -> Autopsy -> Fix.",
            }
        ]

        if secondary_topic:
            sec_focus = float(secondary_topic.get("focus_level", 0.5))
            sec_concepts = secondary_topic.get("key_concepts", "[]")
            if isinstance(sec_concepts, str):
                try:
                    sec_concepts = json.loads(sec_concepts)
                except Exception:
                    pass
            blocks.append({
                "block": 2,
                "duration_hours": b2_hours,
                "topic_id": secondary_topic.get("id"),
                "topic_name": secondary_topic.get("name"),
                "phase": secondary_topic.get("phase"),
                "focus_level": sec_focus,
                "deliverable_required": secondary_topic.get("deliverable_required", True),
                "key_concepts": sec_concepts,
                "instructions": "Deep study or hands-on implementation for secondary module.",
            })
        else:
            blocks.append({
                "block": 2,
                "duration_hours": b2_hours,
                "topic_id": primary_topic.get("id"),
                "topic_name": f"{primary_topic.get('name')} (Deliverable & Autopsy)",
                "phase": primary_phase,
                "focus_level": primary_focus,
                "deliverable_required": primary_topic.get("deliverable_required", True),
                "key_concepts": primary_concepts,
                "instructions": "Build concrete verifiable deliverable (interactive Jupyter notebook or 3D visual failure lab). Push until it breaks, autopsy why.",
            })

        blocks.append({
            "block": 3,
            "duration_hours": b3_hours,
            "instructions": "Passive review: 3-5 high-yield Anki cards + 3-line Nightly Notebook Close.",
        })

        return {
            "domain": domain,
            "status": "ACTIVE",
            "target_hours": block_hours,
            "cold_retrieval_gate": {
                "duration_minutes": 5,
                "review_topic": cold_recall_topic.get("name") if cold_recall_topic else "First Principles & Active Recall",
                "instructions": "5-Minute Cold Recall: Explain key mechanism or derive invariant from memory in plain English.",
            },
            "blocks": blocks,
        }

    async def get_daily_briefing(self, domain: str = None) -> dict:
        """Generate daily study briefing in Post-Dropout Dual-Domain mode (both Engineering + AI daily Mon-Sat)."""
        today = datetime.now()
        day_name = today.strftime("%A")
        date_str = today.strftime("%Y-%m-%d")
        pedagogical_rules = {
            "zero_equation_first": True,
            "zero_shit_words": True,
            "analogy_framework": "Physical / GTA physics / Car / Spacecraft / Skateboard",
            "deliverable_standard": "Interactive Jupyter Notebook (.ipynb) with 3D failure visuals or Blender Python (no manual CAD GUI)",
            "aether_tie_in": "Relate concepts to orbital compute thermal management, spacecraft, or deep tech systems",
        }

        req = (domain or "auto").strip().lower()

        if req in ["auto", "both", "dual", ""]:
            if day_name == "Sunday":
                return {
                    "day": day_name,
                    "date": date_str,
                    "mode": "post_dropout_dual_domain",
                    "domain": "Rest",
                    "status": "OFF",
                    "message": "Sunday is a scheduled non-negotiable rest day for physical and cognitive recovery.",
                }

            eng_plan = await self._build_domain_plan("Engineering", block_hours=4.0)
            ai_plan = await self._build_domain_plan("AI", block_hours=4.0)

            exam_note = None
            if day_name == "Wednesday":
                exam_note = "Wednesday Night: Cumulative Engineering Mastery Exam (4h evening synthesis)."
            elif day_name == "Saturday":
                exam_note = "Saturday Night: Cumulative AI Mastery Exam (4h evening synthesis)."

            return {
                "day": day_name,
                "date": date_str,
                "mode": "post_dropout_dual_domain",
                "domain": "Both (Engineering + AI)",
                "target_hours": 8.0,
                "daily_routine": {
                    "07:00-11:00": "Engineering Block (4.0h)",
                    "11:00-12:00": "Lunch + DMN Walk (1.0h)",
                    "12:00-16:00": "AI Block (4.0h)",
                    "16:00-21:00": "Startup / Build Block (5.0h)",
                    "21:00-22:30": "Deep Thinking + Nightly Close (1.5h)",
                },
                "exam_note": exam_note,
                "pedagogical_rules": pedagogical_rules,
                "tracks": {
                    "Engineering": eng_plan,
                    "AI": ai_plan,
                },
            }

        target_domain = "Engineering" if "eng" in req else "AI"
        plan = await self._build_domain_plan(target_domain, block_hours=4.0)
        return {
            "day": day_name,
            "date": date_str,
            "mode": "post_dropout_single_track",
            "domain": target_domain,
            "target_hours": 4.0,
            "cold_retrieval_gate": plan.get("cold_retrieval_gate"),
            "pedagogical_rules": pedagogical_rules,
            "blocks": plan.get("blocks", []),
            "status": plan.get("status", "ACTIVE"),
        }

    async def update_topic(self, topic_id: str, status: str, confidence: int = None, deliverable_completed: bool = None) -> dict:
        """Update a topic's learning status and mastery state in KùzuDB."""
        today = datetime.now().strftime("%Y-%m-%d")

        existing = await self.engine.get_node("RoadmapTopic", topic_id)
        if not existing:
            res = await self.engine.search(f"RoadmapTopic {topic_id}", limit=1)
            if res:
                topic_id = res[0]["node"]["id"]
                existing = res[0]["node"]
            else:
                return {"error": f"Topic '{topic_id}' not found in graph."}

        updates = [f"n.status = '{status}'", f"n.last_touched = '{today}'"]
        if confidence is not None:
            updates.append(f"n.confidence = {int(confidence)}")

        set_clause = ", ".join(updates)
        query = f"""
        MATCH (n:RoadmapTopic {{id: $topic_id}})
        SET {set_clause}
        RETURN n
        """
        res = await self.engine.cypher(query, {"topic_id": topic_id})
        if not res:
            return {
                "status": "error",
                "error": f"Write to KùzuDB failed (likely read-only lock held by another future.server process). Topic '{topic_id}' was NOT persisted.",
                "topic_id": topic_id,
            }
        updated = res[0]["n"]

        return {
            "status": "success",
            "topic_id": topic_id,
            "name": updated.get("name", existing.get("name")),
            "new_status": updated.get("status", status),
            "confidence": updated.get("confidence", confidence),
            "last_touched": updated.get("last_touched", today),
        }

    async def log_session(self, domain: str, topics_covered: list, hours_planned: float, hours_actual: float, deliverables_status: str = "", open_questions: str = "", notes: str = "") -> dict:
        """Log a study session as a StudySession node and link it to the covered topics."""
        today = datetime.now().strftime("%Y-%m-%d")
        session_id = f"session_{today}_{domain.lower()}_{int(datetime.now().timestamp())}"

        session_node = {
            "id": session_id,
            "date": today,
            "domain": domain,
            "topics_covered": json.dumps(topics_covered),
            "hours_planned": float(hours_planned),
            "hours_actual": float(hours_actual),
            "deliverables_status": deliverables_status,
            "open_questions": open_questions,
            "notes": notes,
        }

        await self.engine.add_node("StudySession", session_node)

        linked_topics = []
        for item in topics_covered:
            topic_id = item
            existing = await self.engine.get_node("RoadmapTopic", topic_id)
            if not existing:
                res = await self.engine.search(f"RoadmapTopic {item}", limit=1)
                if res:
                    topic_id = res[0]["node"]["id"]

            if topic_id:
                try:
                    await self.engine.add_relationship("StudySession", session_id, "LOGGED_IN", "RoadmapTopic", topic_id)
                    await self.engine.cypher(
                        "MATCH (n:RoadmapTopic {id: $tid}) SET n.last_touched = $today",
                        {"tid": topic_id, "today": today},
                    )
                    linked_topics.append(topic_id)
                except Exception as e:
                    logger.warning(f"Could not link session to topic {topic_id}: {e}")

        return {
            "status": "success",
            "session_id": session_id,
            "date": today,
            "domain": domain,
            "hours_actual": hours_actual,
            "linked_topics": linked_topics,
        }

    async def get_curriculum_progress(self, domain: str = "all") -> dict:
        """Calculate curriculum completion, phase stats, and mastery percentages."""
        where_clause = ""
        params = {}
        if domain.lower() != "all":
            prefix = "eng-" if "eng" in domain.lower() else "ai-"
            where_clause = "WHERE (t.domain = $domain OR t.id STARTS WITH $prefix)"
            params["domain"] = "Engineering" if prefix == "eng-" else "AI"
            params["prefix"] = prefix

        query = f"""
        MATCH (t:RoadmapTopic)
        {where_clause}
        RETURN t
        """
        results = await self.engine.cypher(query, params)
        topics = [r["t"] for r in results]

        total = len(topics)
        if total == 0:
            return {"total_topics": 0, "message": "No topics found in graph."}

        mastered = sum(1 for t in topics if t.get("status") == "mastered")
        in_progress = sum(1 for t in topics if t.get("status") in ["in_progress", "practiced"])
        untouched = sum(1 for t in topics if t.get("status", "untouched") == "untouched")

        phases = {}
        for t in topics:
            p = t.get("phase", "Unknown")
            if p not in phases:
                phases[p] = {"total": 0, "mastered": 0, "in_progress": 0, "untouched": 0}
            phases[p]["total"] += 1
            st = t.get("status", "untouched")
            if st == "mastered":
                phases[p]["mastered"] += 1
            elif st in ["in_progress", "practiced"]:
                phases[p]["in_progress"] += 1
            else:
                phases[p]["untouched"] += 1

        return {
            "domain": domain,
            "total_topics": total,
            "mastered": mastered,
            "in_progress": in_progress,
            "untouched": untouched,
            "mastery_percentage": round((mastered / total) * 100, 1),
            "phase_breakdown": phases,
        }
