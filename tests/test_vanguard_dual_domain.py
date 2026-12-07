"""Unit tests for Post-Dropout Dual-Domain Vanguard daily briefing and write verification."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from future.systems.vanguard import VanguardSystem


class _MockEngine:
    """In-memory mock GraphEngine for testing VanguardSystem without Kuzu file locks."""

    def __init__(self, fail_write: bool = False):
        self.fail_write = fail_write
        self.topics = [
            {
                "id": "eng-16",
                "name": "Heat Transfer: Conduction, Convection, Radiation",
                "domain": "General",
                "phase": "P5",
                "row": 16,
                "focus_level": 0.95,
                "status": "untouched",
                "last_touched": "never",
                "deliverable_required": True,
                "key_concepts": '["conduction", "radiation"]',
            },
            {
                "id": "eng-17",
                "name": "Subsonic & Transonic Aerodynamics + XFOIL",
                "domain": "General",
                "phase": "P6",
                "row": 17,
                "focus_level": 0.85,
                "status": "mastered",
                "last_touched": "2026-12-02",
                "deliverable_required": True,
                "key_concepts": '["induced drag"]',
            },
            {
                "id": "ai-10",
                "name": "Multilayer Perceptrons (MLPs) & Hand-Derived Backprop",
                "domain": "AI",
                "phase": "P3",
                "row": 10,
                "focus_level": 0.9,
                "status": "untouched",
                "last_touched": "never",
                "deliverable_required": True,
                "key_concepts": '["backprop", "autograd"]',
            },
        ]

    async def get_node(self, label: str, node_id: str):
        for t in self.topics:
            if t["id"] == node_id:
                return t
        return None

    async def search(self, query: str, limit: int = 1):
        return []

    async def cypher(self, query: str, params: dict = None):
        params = params or {}
        if "SET " in query:
            if self.fail_write:
                return []
            tid = params.get("topic_id")
            for t in self.topics:
                if t["id"] == tid:
                    t["status"] = "mastered"
                    return [{"n": t}]
            return []

        if "PREREQUISITE_OF" in query:
            return []

        if "status IN ['mastered'" in query:
            prefix = params.get("prefix", "")
            matches = [t for t in self.topics if t["id"].startswith(prefix) and t["status"] == "mastered"]
            return [{"t": m} for m in matches[:1]]

        prefix = params.get("prefix", "")
        return [{"t": t} for t in self.topics if t["id"].startswith(prefix) and t["status"] != "mastered"]


def test_auto_briefing_returns_both_domains_daily():
    from datetime import datetime
    vanguard = VanguardSystem(engine=_MockEngine())
    res = asyncio.run(vanguard.get_daily_briefing("auto"))
    if datetime.now().strftime("%A") == "Sunday":
        assert res["status"] == "OFF"
    else:
        assert res["mode"] == "post_dropout_dual_domain"
        assert res["target_hours"] == 8.0
        assert "Engineering" in res["tracks"]
        assert "AI" in res["tracks"]
        assert res["tracks"]["Engineering"]["target_hours"] == 4.0
        assert res["tracks"]["AI"]["target_hours"] == 4.0
        assert res["tracks"]["Engineering"]["cold_retrieval_gate"]["review_topic"] == "Subsonic & Transonic Aerodynamics + XFOIL"


def test_single_domain_briefing_still_supported():
    vanguard = VanguardSystem(engine=_MockEngine())
    res_eng = asyncio.run(vanguard.get_daily_briefing("Engineering"))
    assert res_eng["domain"] == "Engineering"
    assert res_eng["target_hours"] == 4.0
    assert res_eng["blocks"][0]["topic_id"] == "eng-16"


def test_update_topic_reports_error_on_write_lock_failure():
    vanguard = VanguardSystem(engine=_MockEngine(fail_write=True))
    res = asyncio.run(vanguard.update_topic("eng-16", "mastered"))
    assert res["status"] == "error"
    assert "NOT persisted" in res["error"]
