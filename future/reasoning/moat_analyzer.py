"""Moat Analyzer Engine.

Queries KùzuDB for Monopoly Vectors and evaluates how well a company 
or idea maps to true physical scarcity in the 2030s.
"""

from future.graph.engine import get_engine
from future.reasoning.llm_client import ask_llm

SYSTEM_PROMPT = """You are the Moat Analyzer Engine of the FUTURE OS.
Your objective is to destroy weak moats (brand, community, SaaS switching costs) 
and only value true physical, energetic, or deep cryptographic moats.

Evaluate based on Peter Thiel's Monopoly vector framework mapped to the ASI era.
"""

async def analyze_moat(target_description: str) -> str:
    engine = await get_engine()
    
    # Query Graph for Monopoly Vectors
    query = "MATCH (v:MonopolyVector) RETURN v"
    vectors = await engine.cypher(query)
    
    context = "### GRAPH CONTEXT (MONOPOLY VECTORS)\n"
    if vectors:
        for v in vectors:
            node = v.get('v', {})
            context += f"**{node.get('name')}**\n"
            context += f"- Why Scarce: {node.get('why_scarce')}\n"
            context += f"- Chokepoint: {node.get('chokepoint')}\n\n"
    else:
        context += "Assume vectors: 1. Energy/Thermal, 2. Robotic Infrastructure, 3. Cryptographic Personhood.\n\n"
            
    user_prompt = f"""
{context}

### TARGET TO ANALYZE
{target_description}

### TASK
1. Does this target align with any of the absolute monopoly vectors of the 2030s?
2. Is the moat digital (easily destroyed by ASI) or physical (resilient)?
3. How can the founder pivot to create a true, unbreakable chokepoint?
"""

    return await ask_llm(SYSTEM_PROMPT, user_prompt)
