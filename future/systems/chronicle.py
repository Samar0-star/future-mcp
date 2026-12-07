"""ChronicleSystem.

Decision logger, personal calibration tracker, and founder journey memory system.
"""

import os
from pathlib import Path
import uuid
import json
from datetime import datetime
from future.graph.engine import GraphEngine
from future.reasoning.llm_client import ask_llm

_model = None

def get_embedding(text: str) -> list[float]:
    """Deprecated local embedding generation due to Windows subprocess deadlock issues."""
    return []

def l2_distance(v1, v2):
    return sum((x - y) ** 2 for x, y in zip(v1, v2)) ** 0.5

class ChronicleSystem:
    def __init__(self, engine=None):
        if engine is not None:
            self.engine = engine
        else:
            try:
                self.engine = GraphEngine()
            except Exception:
                self.engine = None

    async def log_decision(self, decision: str, reasoning: str, alternatives: str, prediction: str) -> dict:
        """Log a decision."""
        did = f"dec_{uuid.uuid4().hex[:8]}"
        await self.engine.add_node("Decision", {
            "id": did,
            "description": decision,
            "date": datetime.now().isoformat(),
            "reasoning": reasoning,
            "mental_models_used": "[]",
            "alternatives_considered": alternatives,
            "predicted_outcome": prediction,
            "actual_outcome": "",
            "lesson": ""
        })
        return {"system": "chronicle", "action": "log_decision", "decision_id": did, "status": "logged"}

    async def resolve_decision(self, decision_id: str, actual_outcome: str) -> dict:
        """Resolve a past decision."""
        q = """
        MATCH (d:Decision {id: $id})
        SET d.actual_outcome = $outcome
        RETURN d
        """
        await self.engine.cypher(q, {"id": decision_id, "outcome": actual_outcome})
        return {"system": "chronicle", "action": "resolve_decision", "status": "resolved"}

    async def judgment_score(self) -> dict:
        """Calculate judgment calibration score."""
        sys_prompt = "You are CHRONICLE. Based on graph data of predicted vs actual outcomes, analyze the user's judgment calibration."
        res = await self.engine.search("Decision", limit=20)
        user_prompt = f"Graph data: {res}"
        ans = await ask_llm(sys_prompt, user_prompt)
        return {"system": "chronicle", "action": "judgment_score", "result": ans}

    async def save_founder_memory(self, memory_type: str, title: str, content: str, importance_score: float = 0.5, confidence_score: float = 0.8, tags: list = None, project_name: str = None) -> dict:
        """Save a founder journey memory entry."""
        mid = f"mem_{uuid.uuid4().hex[:8]}"
        
        # Generate embedding
        text_to_embed = f"{title}\n{content}"
        embedding_list = get_embedding(text_to_embed)
        embedding_str = json.dumps(embedding_list)
        
        tags_str = json.dumps(tags or [])
        
        await self.engine.add_node("Memory", {
            "id": mid,
            "memory_type": memory_type,
            "title": title,
            "content": content,
            "summary": "",
            "source": "MCP",
            "source_type": "manual",
            "importance_score": float(importance_score),
            "confidence_score": float(confidence_score),
            "project_name": project_name or "",
            "tags": tags_str,
            "archived": False,
            "created_at": datetime.now().isoformat(),
            "embedding": embedding_str
        })
        return {"system": "chronicle", "action": "save_founder_memory", "memory_id": mid, "status": "saved"}

    async def get_founder_context(self, query: str = "") -> dict:
        """Retrieve curated high-signal founder docs and relevant dynamic memories."""
        # Curated core founder documents - explicitly exclude massive historical logs or archives
        allowed_docs = {
            "IDENTITY.md", "CURRENT_STATE.md", "GOALS.md", "APEX_FOUNDER_MASTERPLAN.md",
            "PRIORITIES.md", "DECISIONS.md", "LESSONS.md", "BUSINESS.md",
            "NETWORK.md", "OPPORTUNITIES.md", "TASKS.md"
        }
        docs_dir = str(Path(__file__).resolve().parent.parent.parent / "docs")
        docs_content = []
        if os.path.exists(docs_dir):
            for filename in sorted(os.listdir(docs_dir)):
                if filename in allowed_docs:
                    filepath = os.path.join(docs_dir, filename)
                    try:
                        file_size = os.path.getsize(filepath)
                        if file_size > 30000:  # Skip files larger than 30KB
                            continue
                        with open(filepath, "r", encoding="utf-8") as f:
                            content = f.read()
                            docs_content.append(f"--- {filename} ---\n{content}")
                    except Exception as e:
                        docs_content.append(f"--- {filename} ---\nError reading: {e}")
        static_context = "\n\n".join(docs_content) if docs_content else "No local docs found."
        
        # Retrieve dynamic memories
        dynamic_context = []
        if query and self.engine:
            try:
                # Retrieve active memories with memory_type and importance_score
                q = (
                    "MATCH (m:Memory) WHERE m.archived = false "
                    "RETURN m.id AS id, m.title AS title, m.content AS content, "
                    "m.tags AS tags, m.memory_type AS memory_type, m.importance_score AS importance_score"
                )
                mem_nodes = await self.engine.cypher(q)
                
                if mem_nodes:
                    memories = mem_nodes
                    
                    # Score based on keyword overlap
                    scored_memories = []
                    query_words = query.lower().split()
                    for m in memories:
                        title_lower = str(m.get("title", "")).lower()
                        content_lower = str(m.get("content", "")).lower()
                        memory_type_lower = str(m.get("memory_type", "")).lower()
                        tags_str = str(m.get("tags", "[]"))
                        try:
                            tags_list = [t.lower() for t in json.loads(tags_str)]
                        except Exception:
                            tags_list = []
                            
                        score = 0
                        for w in query_words:
                            if w in title_lower:
                                score += 10
                            if w in content_lower:
                                score += 3
                            if w in memory_type_lower:
                                score += 2
                            if w in tags_list:
                                score += 5
                                
                        if score > 0:
                            scored_memories.append((-score, m))
                    
                    scored_memories.sort(key=lambda x: x[0])
                    top_memories = [m for score, m in scored_memories[:5]]
                    
                    if not top_memories:
                        # Fallback to top 5 by importance
                        memories.sort(key=lambda x: float(x.get("importance_score", 0.5) or 0.5), reverse=True)
                        top_memories = memories[:5]
                else:
                    top_memories = []
            except Exception:
                top_memories = []
                
            for m in top_memories:
                m_type = str(m.get('memory_type') or 'MEMORY').upper()
                m_title = m.get('title', '')
                m_content = m.get('content', '')
                m_imp = m.get('importance_score', 0.5)
                dynamic_context.append(f"[{m_type}] {m_title}: {m_content} (Importance: {m_imp})")
                
        return {
            "static_docs": static_context,
            "retrieved_memories": dynamic_context
        }

