"""FUTURE OS Entity Types & Schema DDL.

This module defines all 15 core entity types as Pydantic models for validation,
and provides their corresponding KùzuDB Cypher DDL strings for table creation.
"""

from __future__ import annotations

import enum
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, field_validator

# ═══════════════════════════════════════════════════════════════
# ENUMS
# ═══════════════════════════════════════════════════════════════

class ASIWorld(str, enum.Enum):
    SOFT = "soft_asi"
    HARD = "hard_asi"
    SLOWDOWN = "slowdown"

class TRLLevel(int, enum.Enum):
    CONCEPT = 1
    PRINCIPLE = 2
    PROOF = 3
    VALIDATED = 4
    DEMO = 5
    PROTOTYPE = 6
    SYSTEM = 7
    COMPLETE = 8
    PROVEN = 9

class EntityType(str, enum.Enum):
    IDEA = "Idea"
    COMPANY = "Company"
    DOMAIN = "Domain"
    MENTAL_MODEL = "MentalModel"
    DECISION = "Decision"
    PREDICTION = "Prediction"
    CHALLENGE = "Challenge"
    TECHNOLOGY = "Technology"
    MONOPOLY_VECTOR = "MonopolyVector"
    AGENT_SWARM = "AgentSwarm"
    ASI_SCENARIO = "ASIScenario"
    RESOURCE_NODE = "ResourceNode"
    PHYSICS_CONSTRAINT = "PhysicsConstraint"
    FOUNDER_LEVERAGE = "FounderLeverage"
    KNOWLEDGE_EPISODE = "KnowledgeEpisode"

class RelType(str, enum.Enum):
    SUPPORTS = "SUPPORTS"
    CONTRADICTS = "CONTRADICTS"
    BELONGS_TO = "BELONGS_TO"
    DEPENDS_ON = "DEPENDS_ON"
    THREATENS = "THREATENS"
    ENABLES = "ENABLES"
    DERIVED_FROM = "DERIVED_FROM"
    CHALLENGES = "CHALLENGES"
    APPLIES_TO = "APPLIES_TO"

# ═══════════════════════════════════════════════════════════════
# PYDANTIC MODELS
# ═══════════════════════════════════════════════════════════════

class Idea(BaseModel):
    id: str = Field(..., description="Unique ID")
    title: str
    domain: str
    description: str
    stage: str
    first_principles_basis: str
    assumptions: str  # JSON list string for Kuzu
    kill_conditions: str  # JSON list string
    physical_bottleneck: str
    infrastructure_layer: str
    asi_survival_score: float
    asi_world_scores: str  # JSON dict string
    capital_required_usd: str
    timeline_to_revenue: str
    moat_type: str
    created_at: str

class Company(BaseModel):
    id: str
    name: str
    domain: str
    vision: str
    infrastructure_layer: str
    monopoly_vector: str
    moat_type: str
    founder_leverage: str
    terafab_relationship: str
    capital_path: str
    timeline: str  # JSON dict string
    asi_survival: str

class Domain(BaseModel):
    id: str
    name: str
    current_state_2026: str
    physical_constraints: str  # JSON list string
    capital_constraints: str  # JSON list string
    regulatory_constraints: str  # JSON list string
    key_players_2026: str  # JSON list string
    prediction_2030: str
    prediction_2035: str
    prediction_2040: str
    asi_impact: str
    opportunity_windows: str  # JSON list string
    dead_zones: str  # JSON list string

class MentalModel(BaseModel):
    id: str
    name: str
    origin_thinker: str
    description: str
    apply_when: str
    anti_pattern: str
    conflicts_with: str  # JSON list string
    asi_era_validity: str

class Decision(BaseModel):
    id: str
    description: str
    date: str
    reasoning: str
    mental_models_used: str  # JSON list string
    alternatives_considered: str  # JSON list string
    predicted_outcome: str
    actual_outcome: str
    lesson: str

class Prediction(BaseModel):
    id: str
    claim: str
    domain: str
    confidence: float
    timeframe: str
    evidence_for: str  # JSON list string
    evidence_against: str  # JSON list string
    asi_world: str
    created_at: str
    resolved: bool
    resolution: str

class Challenge(BaseModel):
    id: str
    target: str
    challenge_type: str
    steel_man: str
    destruction_argument: str
    severity: int
    survival_condition: str

class Technology(BaseModel):
    id: str
    name: str
    domain: str
    trl: int
    description: str
    physical_bottleneck: str
    capital_bottleneck: str
    when_mature: str
    who_owns_it_2026: str  # JSON list string
    opportunity_gap: str
    asi_acceleration: str

class MonopolyVector(BaseModel):
    id: str
    name: str
    description: str
    why_scarce: str
    market_size_2035: str
    who_to_beat: str  # JSON list string
    entry_strategy: str
    chokepoint: str
    build_sequence: str  # JSON list string

class AgentSwarm(BaseModel):
    id: str
    name: str
    purpose: str
    agents: str  # JSON list of dicts string
    framework: str
    human_checkpoints: str  # JSON list string
    output_format: str
    cost_per_run_usd: float
    replaces_what_human_role: str

class ASIScenario(BaseModel):
    id: str
    world: str
    trigger: str
    probability: float
    timeline: str
    impact_on_labor: str
    impact_on_capital: str
    impact_on_humanity: str
    winners: str  # JSON list string
    losers: str  # JSON list string
    recommended_position: str

class ResourceNode(BaseModel):
    id: str
    name: str
    type: str
    why_scarce: str
    current_controller: str
    access_path: str
    value_2040: str

class PhysicsConstraint(BaseModel):
    id: str
    constraint_name: str
    domain: str
    law: str
    current_limit: str
    theoretical_limit: str
    gap_opportunity: str

class FounderLeverage(BaseModel):
    id: str
    leverage_type: str
    description: str
    how_to_build: str
    timeline: str
    compounds_with: str  # JSON list string

class KnowledgeEpisode(BaseModel):
    id: str
    source: str
    content_summary: str
    domain: str
    key_entities_extracted: str  # JSON list string
    key_insights: str  # JSON list string
    contradicts: str  # JSON list string
    supports: str  # JSON list string
    ingested_at: str

# ═══════════════════════════════════════════════════════════════
# KÙZUDB CYPHER DDL STRINGS
# ═══════════════════════════════════════════════════════════════

NODE_TABLE_DDL = [
    "CREATE NODE TABLE Idea (id STRING, title STRING, domain STRING, description STRING, stage STRING, first_principles_basis STRING, assumptions STRING, kill_conditions STRING, physical_bottleneck STRING, infrastructure_layer STRING, asi_survival_score DOUBLE, asi_world_scores STRING, capital_required_usd STRING, timeline_to_revenue STRING, moat_type STRING, created_at STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE Company (id STRING, name STRING, domain STRING, vision STRING, infrastructure_layer STRING, monopoly_vector STRING, moat_type STRING, founder_leverage STRING, terafab_relationship STRING, capital_path STRING, timeline STRING, asi_survival STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE Domain (id STRING, name STRING, current_state_2026 STRING, physical_constraints STRING, capital_constraints STRING, regulatory_constraints STRING, key_players_2026 STRING, prediction_2030 STRING, prediction_2035 STRING, prediction_2040 STRING, asi_impact STRING, opportunity_windows STRING, dead_zones STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE MentalModel (id STRING, name STRING, origin_thinker STRING, description STRING, apply_when STRING, anti_pattern STRING, conflicts_with STRING, asi_era_validity STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE Decision (id STRING, description STRING, date STRING, reasoning STRING, mental_models_used STRING, alternatives_considered STRING, predicted_outcome STRING, actual_outcome STRING, lesson STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE Prediction (id STRING, claim STRING, domain STRING, confidence DOUBLE, timeframe STRING, evidence_for STRING, evidence_against STRING, asi_world STRING, created_at STRING, resolved BOOLEAN, resolution STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE Challenge (id STRING, target STRING, challenge_type STRING, steel_man STRING, destruction_argument STRING, severity INT64, survival_condition STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE Technology (id STRING, name STRING, domain STRING, trl INT64, description STRING, physical_bottleneck STRING, capital_bottleneck STRING, when_mature STRING, who_owns_it_2026 STRING, opportunity_gap STRING, asi_acceleration STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE MonopolyVector (id STRING, name STRING, description STRING, why_scarce STRING, market_size_2035 STRING, who_to_beat STRING, entry_strategy STRING, chokepoint STRING, build_sequence STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE AgentSwarm (id STRING, name STRING, purpose STRING, agents STRING, framework STRING, human_checkpoints STRING, output_format STRING, cost_per_run_usd DOUBLE, replaces_what_human_role STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE ASIScenario (id STRING, world STRING, trigger STRING, probability DOUBLE, timeline STRING, impact_on_labor STRING, impact_on_capital STRING, impact_on_humanity STRING, winners STRING, losers STRING, recommended_position STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE ResourceNode (id STRING, name STRING, type STRING, why_scarce STRING, current_controller STRING, access_path STRING, value_2040 STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE PhysicsConstraint (id STRING, constraint_name STRING, domain STRING, law STRING, current_limit STRING, theoretical_limit STRING, gap_opportunity STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE FounderLeverage (id STRING, leverage_type STRING, description STRING, how_to_build STRING, timeline STRING, compounds_with STRING, PRIMARY KEY (id))",
    "CREATE NODE TABLE KnowledgeEpisode (id STRING, source STRING, content_summary STRING, domain STRING, key_entities_extracted STRING, key_insights STRING, contradicts STRING, supports STRING, ingested_at STRING, PRIMARY KEY (id))"
]

REL_TABLE_DDL = [
    f"CREATE REL TABLE {r.value} (FROM Idea TO Idea, FROM Idea TO Domain, FROM Idea TO Technology, FROM Idea TO MonopolyVector, FROM Company TO Company, FROM Company TO Domain, FROM Company TO Technology, FROM Company TO MonopolyVector, FROM Domain TO Domain, FROM Technology TO Technology, FROM MentalModel TO Idea, FROM MentalModel TO Decision, FROM Prediction TO Idea, FROM Challenge TO Idea, FROM KnowledgeEpisode TO Idea, FROM KnowledgeEpisode TO Domain, FROM KnowledgeEpisode TO Technology, FROM AgentSwarm TO Company, FROM AgentSwarm TO Idea, FROM ResourceNode TO Domain, FROM ResourceNode TO Technology, FROM ResourceNode TO Company, FROM PhysicsConstraint TO Idea, FROM PhysicsConstraint TO Technology, FROM FounderLeverage TO Idea, FROM FounderLeverage TO Company, FROM ASIScenario TO Domain, FROM ASIScenario TO Company, FROM ASIScenario TO Idea, FROM ASIScenario TO MonopolyVector, FROM ASIScenario TO AgentSwarm, FROM ASIScenario TO Technology, FROM Idea TO PhysicsConstraint, FROM Company TO ResourceNode, FROM Prediction TO Domain, FROM Challenge TO Domain, FROM KnowledgeEpisode TO MonopolyVector, FROM Technology TO Domain, FROM MentalModel TO MentalModel, FROM Challenge TO MentalModel, FROM Prediction TO ASIScenario, FROM ASIScenario TO ResourceNode, FROM ASIScenario TO PhysicsConstraint, FROM AgentSwarm TO ASIScenario, FROM Company TO AgentSwarm, FROM KnowledgeEpisode TO Company, FROM Decision TO Idea, FROM Decision TO Company, FROM MonopolyVector TO Domain, FROM MonopolyVector TO Technology, rationale STRING)"
    for r in RelType
]
