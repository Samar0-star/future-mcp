"""Unit tests for MCP server resources and prompts in FUTURE OS."""

import asyncio
from future.server import list_resources, read_resource, list_prompts, get_prompt


def test_list_resources():
    """Verify all system and report resources are listed with correct URIs."""
    resources = asyncio.run(list_resources())
    uris = [str(r.uri) for r in resources]
    assert "future://system/instructions" in uris
    assert "future://system/project" in uris
    assert "future://reports/master_synthesis" in uris
    assert "future://reports/graph_centrality" in uris
    assert "future://reports/monograph" in uris


def test_read_resource():
    """Verify reading system instructions resource returns valid markdown."""
    content = asyncio.run(read_resource("future://system/instructions"))
    assert "FUTURE OS" in content
    assert len(content) > 500


def test_list_prompts():
    """Verify operational prompt templates are exposed."""
    prompts = asyncio.run(list_prompts())
    names = [p.name for p in prompts]
    assert "founder_bootstrap_session" in names
    assert "deep_research_mission" in names


def test_get_prompt_bootstrap():
    """Verify bootstrap prompt contains key directives and architecture context."""
    res = asyncio.run(get_prompt("founder_bootstrap_session"))
    assert len(res.messages) == 1
    msg = res.messages[0].content.text
    assert "FUTURE OS MCP" in msg
    assert "Aetherix" in msg
    assert "Ultron" in msg
    assert "Execution Dilution" in msg
    assert "Anti-Context-Rot" in msg


def test_get_prompt_deep_research():
    """Verify deep research mission prompt generates Scholar + Prosecutor workflow."""
    res = asyncio.run(get_prompt(
        "deep_research_mission",
        arguments={"topic": "MHD Liquid Metal Pumps", "hypothesis": "Galinstan wets tungsten"},
    ))
    msg = res.messages[0].content.text
    assert "MHD Liquid Metal Pumps" in msg
    assert "Scholar Stream" in msg
    assert "Prosecutor Stream" in msg
