"""Unit tests for BrainIngest subsystem in FUTURE OS.

Tests anti-context-rot architecture, isolation domains, importance tiers,
card creation, relevance decay, and selective retrieval.
"""

import json
import os
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
import pytest

from future.systems.brain_ingest import (
    IsolationDomain,
    ImportanceTier,
    TIER_CONFIG,
    create_card,
    compute_current_relevance,
    _is_noise,
    _classify_url,
    _classify_youtube_content,
    _parse_vtt_subtitles,
    extract_youtube_insights,
    save_card_to_disk,
    load_cards_for_date,
    retrieve_context_cards,
    ingest_raw_chat,
    enrich_media_card_content,
    update_founder_second_brain_context,
    CARDS_DIR,
)


def test_vtt_subtitle_parsing():
    """Verify parsing and cleaning of WebVTT subtitle formats into continuous text."""
    vtt_sample = (
        "WEBVTT\n"
        "Kind: captions\n"
        "Language: en\n\n"
        "00:00:00.000 --> 00:00:02.500 align:start position:0%\n"
        "Standard<00:00:01.000><c> autonomous</c><00:00:01.500><c> AI</c> agents\n\n"
        "00:00:02.500 --> 00:00:05.000 align:start position:0%\n"
        "Standard autonomous AI agents\n"
        "operate as<00:00:03.500><c> closed-loop</c> systems.\n"
    )
    cleaned = _parse_vtt_subtitles(vtt_sample)
    assert "Standard autonomous AI agents" in cleaned
    assert "operate as closed-loop systems" in cleaned
    assert "-->" not in cleaned
    assert "<c>" not in cleaned
    assert "WEBVTT" not in cleaned


def test_noise_filtering():
    """Verify noise patterns are dropped immediately."""
    assert _is_noise("https://www.google.com/search?q=weather") is True
    assert _is_noise("https://www.instagram.com/direct/t/12345") is True
    assert _is_noise("https://accounts.google.com/signin") is True
    assert _is_noise("chrome://settings") is True
    # LLM chat URLs in browser history are dropped as noise to prevent shallow empty cards
    assert _is_noise("https://chatgpt.com/c/6a8b24d3-30cc-83e8-9c88-904395eb1b47") is True
    assert _is_noise("https://claude.ai/chat/abc-123") is True
    assert _is_noise("https://grok.com/chat/xyz") is True


def test_url_classification_domains_and_tiers():
    """Verify proper classification into isolation domains and tiers."""
    # Technical YouTube
    c1 = _classify_url("https://www.youtube.com/watch?v=dQw4w9WgXcQ", "Building Autonomous AI Agents with Transformer Architectures")
    assert c1 is not None
    assert c1["source_type"] == "youtube"
    assert c1["isolation_domain"] == IsolationDomain.TECHNICAL
    assert c1["importance_tier"] == ImportanceTier.T2_REFERENCE

    # Entertainment YouTube
    c2 = _classify_url("https://www.youtube.com/watch?v=dQw4w9WgXcQ", "Minecraft Gameplay Challenge Ep 45")
    assert c2 is not None
    assert c2["source_type"] == "youtube"
    assert c2["isolation_domain"] == IsolationDomain.ENTERTAINMENT
    assert c2["importance_tier"] == ImportanceTier.T3_AMBIENT

    # NetMirror movie / series (both netmirror.gg and net77.cc mirrors)
    c3 = _classify_url("https://netmirror.gg/7/en-in", "Watch Interstellar 2014 Online Free")
    assert c3 is not None
    assert c3["source_type"] == "netmirror"
    assert c3["isolation_domain"] == IsolationDomain.ENTERTAINMENT
    assert c3["importance_tier"] == ImportanceTier.T3_AMBIENT

    c3_mirror = _classify_url("https://net77.cc/home", "Home - NetMirror")
    assert c3_mirror is not None
    assert c3_mirror["source_type"] == "netmirror"
    assert c3_mirror["isolation_domain"] == IsolationDomain.ENTERTAINMENT

    # LLM web chat URLs should be dropped (None) from browser history extraction
    assert _classify_url("https://claude.ai/chat/abc-123", "Deep Tech Strategy Session") is None
    assert _classify_url("https://chatgpt.com/c/123-456", "Agent Architecture Discussion") is None

    # Technical Web Research (arXiv)
    c6 = _classify_url("https://arxiv.org/abs/2401.12345", "Graph Retrieval Augmented Generation for Multi-Hop Reasoning")
    assert c6 is not None
    assert c6["source_type"] == "web_research"
    assert c6["isolation_domain"] == IsolationDomain.TECHNICAL
    assert c6["importance_tier"] == ImportanceTier.T2_REFERENCE


def test_card_creation_and_relevance():
    """Verify structured JSON card creation and anti-rot decay computation."""
    card = create_card(
        source_type="youtube",
        source_url="https://www.youtube.com/watch?v=test1234567",
        title="Orbital Heat Exchanger Physics",
        domain=IsolationDomain.TECHNICAL,
        tier=ImportanceTier.T1_CORE,
        content_summary="Analysis of Galinstan MHD heat rejection loops.",
        key_insights=["Radiative cooling follows T^4 Stefan-Boltzmann limit."],
        key_entities=["Galinstan", "MHD", "Stefan-Boltzmann"],
    )

    assert card["card_id"].startswith("card_")
    assert card["isolation_domain"] == IsolationDomain.TECHNICAL
    assert card["importance_tier"] == ImportanceTier.T1_CORE
    assert card["base_weight"] == 1.0
    assert card["weekly_decay"] == 0.01

    # Brand new card relevance should be close to base_weight (1.0)
    rel = compute_current_relevance(card)
    assert 0.95 <= rel <= 1.0

    # Simulate old card (20 weeks old with higher decay)
    old_card = dict(card)
    old_card["base_weight"] = 0.3
    old_card["weekly_decay"] = 0.10
    old_date = (datetime.now(timezone.utc) - timedelta(weeks=20)).isoformat()
    old_card["created_at"] = old_date
    decayed_rel = compute_current_relevance(old_card)
    assert decayed_rel < 0.10


def test_youtube_insights_extraction_local():
    """Verify local extraction of insights without external LLM call."""
    sample_transcript = (
        "In this video we discuss the fundamental bottleneck in modern deep learning. "
        "The key problem today is that context rot destroys agent accuracy when you feed too much noise. "
        "What matters most is building a second brain with graph-native memory layers like Cognee. "
        "You need to maintain separation between high value strategic signals and casual entertainment. "
        "Sundar Pichai and Sam Altman both noted that reasoning over clean knowledge graphs beats flat retrieval."
    )
    insights = extract_youtube_insights("How to Build Agent Memory", sample_transcript)
    assert len(insights["key_insights"]) > 0
    assert any("context rot" in ins.lower() or "second brain" in ins.lower() for ins in insights["key_insights"])
    assert "Sundar Pichai" in insights["key_entities"] or "Sam Altman" in insights["key_entities"]


def test_selective_retrieval_anti_rot():
    """Verify that ENTERTAINMENT cards are strictly excluded by default."""
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    
    # Create a technical card
    tech_card = create_card(
        source_type="youtube",
        source_url="https://www.youtube.com/watch?v=tech1111111",
        title="Terrestrial Energy Wall and Micro-Reactors",
        domain=IsolationDomain.TECHNICAL,
        tier=ImportanceTier.T1_CORE,
        content_summary="Nuclear micro-reactors for 1GW compute datacenters.",
        key_insights=["Small Modular Reactors will bypass grid interconnection queues."],
        tags=["energy", "nuclear"],
    )
    save_card_to_disk(tech_card)

    # Create an entertainment card (NetMirror movie)
    ent_card = create_card(
        source_type="netmirror",
        source_url="https://netmirror.gg/movie/alien-romulus",
        title="Alien Romulus 2024",
        domain=IsolationDomain.ENTERTAINMENT,
        tier=ImportanceTier.T3_AMBIENT,
        content_summary="Watched Alien Romulus on NetMirror.",
        tags=["entertainment", "sci-fi"],
    )
    save_card_to_disk(ent_card)

    # Default retrieval (should NEVER include Alien Romulus)
    retrieved = retrieve_context_cards(query="energy micro-reactors", days=1)
    retrieved_titles = [c["title"] for c in retrieved]

    assert any("Terrestrial Energy Wall" in t for t in retrieved_titles)
    assert not any("Alien Romulus" in t for t in retrieved_titles)

    # Explicit retrieval allowing entertainment
    retrieved_with_ent = retrieve_context_cards(
        query="Alien",
        domains=[IsolationDomain.ENTERTAINMENT],
        min_tier=ImportanceTier.T3_AMBIENT,
        days=1
    )
    ent_titles = [c["title"] for c in retrieved_with_ent]
    assert any("Alien Romulus" in t for t in ent_titles)


def test_raw_chat_ingest():
    """Verify manual chat transcript ingestion into T1_CORE creative memory."""
    chat_sample = """
    User: Let's analyze the thermal rejection of orbital data centers.
    Assistant: The key insight is that in space, conduction and convection do not exist.
    We need to use radiative heat rejection where power dissipated scales with T^4.
    A crucial decision is whether to use droplet radiators or heat pipes.
    Action: Benchmark liquid tin vs Galinstan for the heat pump loop.
    """
    card = ingest_raw_chat(chat_sample, source="claude", title="Space Thermal Rejection Brainstorm")
    assert card["importance_tier"] == ImportanceTier.T1_CORE
    assert card["isolation_domain"] == IsolationDomain.CREATIVE
    assert len(card["key_insights"]) > 0
    assert any("decision" in ins.lower() or "need to" in ins.lower() or "key insight" in ins.lower() for ins in card["key_insights"])


def test_brain_log_media_and_mobile_drop():
    """Verify logging media from mobile and extracting items from mobile drop."""
    from future.systems.brain_ingest import brain_log_media_handler, extract_mobile_drop_items, MOBILE_DROP_DIR
    
    # Test direct mobile log tool
    res = brain_log_media_handler(title="Severance S02", platform="netmirror.gg", domain="ENTERTAINMENT", notes="Great thriller series")
    assert res["status"] == "logged"
    assert res["domain"] == IsolationDomain.ENTERTAINMENT
    assert res["tier"] == ImportanceTier.T3_AMBIENT

    # Test mobile drop folder parsing
    MOBILE_DROP_DIR.mkdir(parents=True, exist_ok=True)
    test_drop_file = MOBILE_DROP_DIR / "sample_phone_drop.txt"
    with open(test_drop_file, "w", encoding="utf-8") as f:
        f.write("https://netmirror.gg/movie/interstellar\nhttps://www.youtube.com/watch?v=dQw4w9WgXcQ\n")

    items = extract_mobile_drop_items()
    assert len(items) == 2
    assert any(it["source_type"] == "netmirror" for it in items)
    assert any(it["source_type"] == "youtube" for it in items)


def test_enrich_media_card_content():
    """Verify enrichment of media card content with metadata and optional dossier/transcript linking."""
    visit = {
        "url": "https://netmirror.gg/movie/interstellar",
        "title": "Interstellar",
        "source_type": "netmirror",
        "media_metadata": {
            "platform": "netmirror.gg",
            "current_seconds": 3600,
            "total_seconds": 10140,
        },
    }
    enriched = enrich_media_card_content("Interstellar", visit)
    assert "Interstellar" in enriched["content_summary"]
    assert "60/169m" in enriched["content_summary"]
    assert "Interstellar" in enriched["key_entities"]
    assert "entertainment" in enriched["tags"]


def test_update_founder_second_brain_context(tmp_path):
    """Verify synthesis of anti-rot second brain context document for the LLM."""
    tech_card = create_card(
        source_type="youtube",
        source_url="https://www.youtube.com/watch?v=tech_sample",
        title="Agentic Memory Networks",
        domain=IsolationDomain.TECHNICAL,
        tier=ImportanceTier.T2_REFERENCE,
        content_summary="Graph memory beats flat retrieval.",
        key_insights=["Continuous context proximity builds gut intuition."],
        mental_models=["Proximity Layer: AI in silos lacks continuous history"],
    )
    ent_card = create_card(
        source_type="netmirror",
        source_url="https://netmirror.gg/movie/alien",
        title="Alien Romulus",
        domain=IsolationDomain.ENTERTAINMENT,
        tier=ImportanceTier.T3_AMBIENT,
        content_summary="Watched Alien Romulus.",
    )

    out_file = update_founder_second_brain_context([tech_card, ent_card], docs_path=tmp_path)
    assert out_file.exists()

    content = out_file.read_text(encoding="utf-8")
    # Technical card and mental model should be present
    assert "Agentic Memory Networks" in content
    assert "Proximity Layer" in content
    assert "80/20 Rule" in content
    # Entertainment card must be strictly excluded (anti-context-rot)
    assert "Alien Romulus" not in content



