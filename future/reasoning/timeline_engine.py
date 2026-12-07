"""Timeline Engine.

Assesses technology readiness levels (TRL) and maps deployment timelines
based on capital and physical bottlenecks stored in KùzuDB.
"""

from future.graph.engine import get_engine
from future.reasoning.llm_client import ask_llm

SYSTEM_PROMPT = """You are the Timeline Engine of the FUTURE OS.
Your objective is to provide painfully realistic timelines for technology deployment.
Software scales infinitely; hardware does not. 

Use the provided Technology Readiness Level (TRL) definitions and 
capital bottleneck context to accurately predict when a capability hits the market.
"""

async def predict_timeline(tech_name: str, current_state: str) -> str:
    engine = await get_engine()
    
    # Query Graph for similar technologies and TRLs
    query = """
    MATCH (t:Technology)
    WHERE lower(t.domain) CONTAINS 'space' OR lower(t.domain) CONTAINS 'ai' OR lower(t.domain) CONTAINS 'energy'
    RETURN t LIMIT 5
    """
    techs = await engine.cypher(query)
    
    context = "### GRAPH CONTEXT (COMPARATIVE TRLs)\n"
    if techs:
        for t in techs:
            node = t.get('t', {})
            context += f"**{node.get('name')} (TRL {node.get('trl')})**\n"
            context += f"- Matures: {node.get('when_mature')}\n"
            context += f"- Bottleneck: {node.get('physical_bottleneck')}\n\n"
            
    user_prompt = f"""
{context}

### TARGET TECHNOLOGY
Name: {tech_name}
Current Claimed State: {current_state}

### TASK
1. Estimate the true current TRL (1-9) of this technology.
2. Based on physical and capital bottlenecks, what is the realistic timeline to full commercial deployment?
3. Provide a timeline bracket (e.g., 2028-2032) and the critical path item that dictates this.
"""

    return await ask_llm(SYSTEM_PROMPT, user_prompt)
