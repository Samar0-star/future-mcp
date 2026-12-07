"""Scenario Engine.

Evaluates an idea, strategy, or company against the 3 potential ASI worlds
by querying ASIScenario nodes and projecting survival paths.
"""

from future.graph.engine import get_engine
from future.reasoning.llm_client import ask_llm

SYSTEM_PROMPT = """You are the ASI Scenario Engine of the FUTURE OS.
Your objective is to stress-test any strategy or idea against the 3 highly probable ASI timelines (Soft, Hard, Slowdown).
Assume human digital cognitive labor goes to zero by 2030.
Assume energy and hardware become the ultimate scarcities.

You must be brutally pessimistic about software moats and wildly optimistic about physical infrastructure moats.
"""

async def run_scenario_analysis(target_description: str, target_type: str = "Idea") -> str:
    """Run a scenario simulation on a target."""
    engine = await get_engine()
    
    # 1. Query the Graph for Scenarios
    query = "MATCH (s:ASIScenario) RETURN s"
    scenarios = await engine.cypher(query)
    
    context = "### GRAPH CONTEXT (ASI SCENARIOS)\n"
    if scenarios:
        for s in scenarios:
            node = s.get('s', {})
            context += f"**{node.get('world', 'Unknown')}**\n"
            context += f"- Trigger: {node.get('trigger')}\n"
            context += f"- Labor Impact: {node.get('impact_on_labor')}\n"
            context += f"- Recommended Position: {node.get('recommended_position')}\n\n"
    else:
        context += "No scenarios explicitly mapped in DB yet. Assume standard: 1. Soft (2040), 2. Hard (2032), 3. Slowdown (Energy Cap).\n\n"
            
    # 2. Build the Prompt
    user_prompt = f"""
{context}

### TARGET ({target_type})
{target_description}

### TASK
Simulate this {target_type} surviving in all 3 ASI worlds.
1. SOFT ASI (Slow takeoff)
2. HARD ASI (Fast takeoff, recursive self-improvement)
3. SLOWDOWN (Compute/Energy walls halt progress)

Does it survive? How does the value capture shift? What is the fatal vulnerability in the Hard ASI scenario?
"""

    return await ask_llm(SYSTEM_PROMPT, user_prompt)
