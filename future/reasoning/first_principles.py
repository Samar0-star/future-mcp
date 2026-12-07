"""First Principles Engine.

Reduces any idea or problem to its fundamental physics and mathematical truths
by querying the KùzuDB graph for known constraints.
"""

from future.graph.engine import get_engine
from future.reasoning.llm_client import ask_llm

SYSTEM_PROMPT = """You are the First Principles Engine of the FUTURE OS.
Your sole purpose is to strip away all assumptions, analogies, and human cognitive biases.
You must reduce the user's input to fundamental physical and mathematical truths.

Use the provided Graph Context (Physics Constraints and Mental Models) to bind your reasoning.
Never accept a claim that violates thermodynamics, information theory, or energy limits.
Be brutally honest, concise, and definitive.
"""

async def analyze_idea_physics(idea_text: str, domain: str) -> str:
    """Analyze an idea against the knowledge graph's physics constraints."""
    engine = await get_engine()
    
    # 1. Query the Graph for constraints in this domain
    query = """
    MATCH (p:PhysicsConstraint)
    WHERE lower(p.domain) CONTAINS $domain OR lower(p.domain) CONTAINS 'all'
    RETURN p
    """
    constraints = await engine.cypher(query, {"domain": domain.lower()})
    
    # 2. Query for core mental models
    mm_query = """
    MATCH (m:MentalModel)
    WHERE lower(m.name) CONTAINS 'first principles' OR lower(m.name) CONTAINS 'physics'
    RETURN m
    """
    models = await engine.cypher(mm_query)
    
    # 3. Compile the context
    context = "### GRAPH CONTEXT (ABSOLUTE TRUTHS)\n"
    if constraints:
        context += "**Physics Constraints:**\n"
        for c in constraints:
            node = c.get('p', {})
            context += f"- {node.get('constraint_name')}: {node.get('law')} (Limit: {node.get('theoretical_limit')})\n"
            
    if models:
        context += "\n**Mental Models to Apply:**\n"
        for m in models:
            node = m.get('m', {})
            context += f"- {node.get('name')}: {node.get('description')}\n"
            
    # 4. Build the Prompt
    user_prompt = f"""
{context}

### TARGET IDEA FOR DECOMPOSITION
{idea_text}

### TASK
Deconstruct this idea down to its fundamental physical bottlenecks.
What are the hard limits? Does it violate any of the constraints above?
If it survives, what is the exact physical lever that must be built?
"""

    # 5. Call LLM
    response = await ask_llm(SYSTEM_PROMPT, user_prompt)
    
    return response
