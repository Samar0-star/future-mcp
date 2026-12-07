#!/usr/bin/env python3
"""Ingest Report 96: Cellular Agriculture, Precision Food Systems & Biomanufacturing (Late 2026) Intelligence into KùzuDB.

Nodes & Structures Ingested:
1. Domain: Cellular Agriculture, Precision Food Systems & Biomanufacturing (dom_precision_food_biomanufacturing)
2. Technologies (6):
   - Sub-$1.00/L Food-Grade Chemically Defined Serum-Free Culture Media
   - Engineered Hyper-Stable Fibroblast Growth Factor (FGF2-G3 / FGF2-STAB)
   - 250,000-Liter Low-Shear Mammalian Stirred-Tank Bioreactor (Elephant Ear Hydrofoils)
   - High-Density Hollow-Fiber Perfusion Bioreactor Array (>1.2x10^8 cells/mL)
   - Stereo-Specific sn-2 Structured Triglyceride Synthesis (Yarrowia lipolytica)
   - Chemolithoautotrophic Hydrogen-Oxidizing Gas Fermentation (Cupriavidus necator SCP)
3. Companies (5):
   - Solar Foods Ltd.
   - Ark Biotech Inc.
   - Zero Acre Farms
   - Nourish Ingredients
   - Arkeon GmbH
4. Predictions (3):
   - Serum-Free Media Deflation Below $0.50/L by 2028
   - Gas Fermentation Single-Cell Protein Exceeding 1,000,000 MT/year by 2033
   - Blended Hybrid Cultivated Meat Taste Parity in Retail by Late 2027
5. PhysicsConstraints (3) & Constraints (3):
   - Kolmogorov Turbulent Microscale Membrane Lysis Limit
   - Henry's Law Hydrogen Aqueous Mass Transfer Barrier
   - Knallgas Detonation Limit and Limiting Oxygen Concentration
6. Ideas (2):
   - Co-located Closed-Loop Gas Fermentation Protein Hub
   - Hybrid Cultivated Fat Emulsion on Extruded Legume Matrix
7. Challenges (2):
   - Continuous Perfusion Bioreactor Micro-Contamination Ruin
   - Hydrogen-Oxygen Gas Fermentation Detonation Risk
8. Knowledge Episodes (4):
   - Serum-Free Media Deflation Economics ($0.85/L)
   - 250,000L Bioreactor Hydrodynamics & Kolmogorov Dissipation
   - Precision Lipids & FEMA GRAS Specialty Fats
   - Solar Foods Factory 01 & Factory 02 Commercial Scale
9. Full graph relationship wiring:
   - TECH_IN_DOMAIN, COMP_IN_DOMAIN, PRED_IN_DOMAIN
   - COMP_BUILDS_TECH, CONSTRAINS, DEPENDS_ON, BELONGS_TO, CHALLENGES
"""

import asyncio
import json
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path

# Setup paths
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from future.systems.operator import get_safe_engine

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report-96")

NEW_DOMAIN = {
    "id": "dom_precision_food_biomanufacturing",
    "name": "Cellular Agriculture, Precision Food Systems & Biomanufacturing",
    "current_state_2026": "Serum-free media cost deflated to $0.85-$0.98/L; 250kL stirred-tank bioreactors engineered with Elephant Ear impellers (eta > 35um); precision lipids scaled by Zero Acre and Nourish Ingredients; Solar Foods Factory 01 operating at 200 t/y gas fermentation capacity.",
    "physical_constraints": "Kolmogorov turbulent eddy shear (eta <= d_cell), oxygen and hydrogen gas-liquid mass transfer (kLa), bubble-burst cavity collapse lysis, and H2/O2 Knallgas flammability limits (4.0-75.2% v/v).",
    "capital_constraints": "High stainless-steel 316L bioreactor fabrication CapEx ($10-$18/L installed capacity), upstream PEM electrolyzer capital expenditure, and downstream cell wall disruption/drying equipment.",
    "key_players": "Solar Foods, Air Protein, Zero Acre Farms, Nourish Ingredients, Ark Biotech, Multus Biotechnology, Melt&Marble, Arkeon, Qkine, BioBetter.",
    "prediction_2030": "Serum-free media reaches $0.50/L; gas fermentation SCP reaches $2.20/kg competing directly with soy protein isolate; hybrid cultivated fat/plant protein blends achieve commercial retail parity across 15+ countries.",
    "prediction_2035": "Autocrine mammalian cell lines eliminating exogenous growth factors achieve pure cultured whole-cut parity; precision fermented oils replace 15% of global palm oil and tropical fat imports.",
    "prediction_2040": "Chemolithoautotrophic gas fermentation and synthetic biology decouple >35% of global human caloric and protein intake from arable land, forming the biological backbone of planetary food security and off-world CELSS.",
    "asi_impact": "High — AI-accelerated metabolic pathway optimization, generative de novo enzyme design, and autonomous real-time CFD bioprocess control compress biomanufacturing scale-up cycles by 10x.",
    "opportunity_windows": "Thermostable growth factor engineering, low-shear Elephant Ear impeller retrofits, sn-2 structured triglyceride synthesis, and continuous pressurized U-loop Knallgas bioreactors.",
    "dead_zones": "100% pure cultivated whole-cut steaks without plant scaffolding at <$5/lb, high-CapEx pharma-grade batch bioreactors for food, and uncontrolled open-pond gas fermentation."
}

NEW_TECHNOLOGIES = [
    {
        "id": "tech_serum_free_media_sub_dollar",
        "name": "Sub-$1.00/L Food-Grade Chemically Defined Serum-Free Culture Media",
        "domain": "dom_precision_food_biomanufacturing",
        "trl": 8,
        "description": "Chemically defined mammalian cell culture media utilizing precision-fermented rBSA (<$10/kg), thermostable engineered FGF2-G3 (<$100/g), and food-grade basal salts/amino acids, achieving $0.85-$0.98/L at multi-ton scale with continuous TFF recycling.",
        "physical_bottleneck": "Macromolecular transport and amino acid uptake kinetics without uncharacterized serum albumin carrier micelle degradation.",
        "capital_bottleneck": "Industrial Pichia pastoris fermentation capacity dedicated to food-grade recombinant protein manufacturing.",
        "when_mature": "2026",
        "who_owns_it": "Multus Biotechnology / Wacker Chemie / Tufts Kaplan Lab / Open Source",
        "opportunity_gap": "Enables commercial hybrid cultivated meat products to break the $10/kg barrier at commercial production volumes.",
        "asi_acceleration": "High — automated generative AI de novo peptide formulation and transcription factor network modeling."
    },
    {
        "id": "tech_hyperstable_fgf2_g3",
        "name": "Engineered Hyper-Stable Fibroblast Growth Factor (FGF2-G3 / FGF2-STAB)",
        "domain": "dom_precision_food_biomanufacturing",
        "trl": 8,
        "description": "Computational redesign of bFGF with 9 amino acid mutations and 3 novel disulfide bonds, increasing Tm from 52.4°C to 68.1°C and extending half-life at 37°C from 7.6 hours to >72 hours, reducing replenishment frequency and required concentration to 4-5 ng/mL.",
        "physical_bottleneck": "Receptor binding affinity saturation and non-specific adsorption to bioreactor stainless-steel surfaces.",
        "capital_bottleneck": "IP licensing of computationally engineered growth factors and food-contact regulatory approvals.",
        "when_mature": "2025",
        "who_owns_it": "Qkine / BioBetter / EnobraQ / Loschmidt Laboratories",
        "opportunity_gap": "Reduces exogenous growth factor consumption by 85-90% in continuous perfusion bioreactors.",
        "asi_acceleration": "Very High — directly synthesized and optimized via Rosetta and generative diffusion models."
    },
    {
        "id": "tech_large_scale_250k_str_bioreactor",
        "name": "250,000-Liter Low-Shear Mammalian Stirred-Tank Bioreactor (Elephant Ear Hydrofoils)",
        "domain": "dom_precision_food_biomanufacturing",
        "trl": 7,
        "description": "World-scale 250,000-liter cell culture vessel engineered with large-diameter Elephant Ear hydrofoil impellers (D/T=0.48), tip speed clamped at <1.6 m/s, ensuring minimum Kolmogorov eddy microscale eta > 35 um (exceeding 15-20 um cell diameter) to eliminate hydrodynamic shear lysis.",
        "physical_bottleneck": "Hydrostatic pressure gradients at 9.5m liquid depth driving toxic dissolved CO2 accumulation (pCO2 > 140 mmHg) and oxygen dissolution balancing.",
        "capital_bottleneck": "High CapEx for food-grade 316L electropolished stainless-steel pressure vessel fabrication ($12M-$18M per 250kL unit).",
        "when_mature": "2026",
        "who_owns_it": "Ark Biotech / Cultivated B / Esco Aster / ABEC",
        "opportunity_gap": "Compresses capital depreciation per kilogram of cultivated meat from >$30/kg to <$3.50/kg.",
        "asi_acceleration": "High — dynamic multi-phase CFD optimization and digital twin autonomous agitation/sparging control."
    },
    {
        "id": "tech_high_density_hollow_fiber_perfusion",
        "name": "High-Density Hollow-Fiber Perfusion Bioreactor Array (>1.2x10^8 cells/mL)",
        "domain": "dom_precision_food_biomanufacturing",
        "trl": 7,
        "description": "Microporous PES/PVDF hollow-fiber membrane perfusion system decoupling media flow shear from mammalian cells in the extracapillary space (ECS), achieving near-zero shear (tau < 0.05 Pa) and tissue-like cell packing densities exceeding 1.2x10^8 cells/mL.",
        "physical_bottleneck": "Axial oxygen concentration depletion along fibers (L > 0.6m) causing distal ECS hypoxia; membrane biofouling.",
        "capital_bottleneck": "Hollow-fiber cartridge potting and membrane replacement operating expenditure.",
        "when_mature": "2026",
        "who_owns_it": "FiberCell Systems / Repligen / Cellexus / Terumo BCT",
        "opportunity_gap": "Reduces facility physical footprint by 80% compared to equivalent-output stirred-tank facilities.",
        "asi_acceleration": "Medium — automated fluid dynamic topology optimization of lumen-to-ECS micro-channels."
    },
    {
        "id": "tech_precision_lipid_sn2_triglycerides",
        "name": "Stereo-Specific sn-2 Structured Triglyceride Synthesis (Yarrowia lipolytica)",
        "domain": "dom_precision_food_biomanufacturing",
        "trl": 8,
        "description": "Metabolically engineered oleaginous yeast utilizing push-pull-block genomics (ACC1/FAS overexpression, delta-pox1-6 knockout) with heterologous LPAAT to synthesize human-identical fats (1,3-dioleoyl-2-palmitoylglycerol, OPO) with >70% palmitic acid at the sn-2 position.",
        "physical_bottleneck": "Intracellular lipid droplet volume packing limit (~70-80% DCW) and substrate oxygen uptake rate during lipid accumulation phase.",
        "capital_bottleneck": "High-speed continuous industrial disk-stack centrifugation and hexane/supercritical CO2 lipid extraction plants.",
        "when_mature": "2026",
        "who_owns_it": "Zero Acre Farms / Nourish Ingredients / Melt&Marble / c16 Biosciences",
        "opportunity_gap": "Direct replacement for unsustainably harvested tropical palm oil and bovine milk fat in infant formula and human nutrition.",
        "asi_acceleration": "High — AlphaFold-driven substrate-binding pocket engineering of acyltransferases."
    },
    {
        "id": "tech_chemolithoautotrophic_gas_fermentation",
        "name": "Chemolithoautotrophic Hydrogen-Oxidizing Gas Fermentation (Cupriavidus necator SCP)",
        "domain": "dom_precision_food_biomanufacturing",
        "trl": 9,
        "description": "Continuous autotrophic gas fermentation coupling PEM water electrolysis (H2), point-source/atmospheric CO2, and O2 over Cupriavidus necator, producing complete protein (65-75% DCW, PDCAAS 1.0) at 28-35% electricity-to-biomass conversion efficiency.",
        "physical_bottleneck": "Extremely low aqueous solubility of molecular hydrogen (1.6 mg/L at 25°C, 1 atm) and gas-liquid mass transfer rate (kLa).",
        "capital_bottleneck": "Electrolyzer CapEx ($600-$900/kW) and high-pressure pressurized U-loop bioreactor fabrication.",
        "when_mature": "2024",
        "who_owns_it": "Solar Foods / Air Protein / Arkeon / Deep Branch",
        "opportunity_gap": "Complete decoupling of macronutrient protein production from arable agriculture, seasonal weather, and fossil fertilizers.",
        "asi_acceleration": "Critical — direct integration into closed-loop planetary biospheres and autonomous off-world food synthesizers."
    }
]

NEW_COMPANIES = [
    {
        "id": "comp_solar_foods",
        "name": "Solar Foods Ltd.",
        "domain": "Cellular Agriculture, Precision Food Systems & Biomanufacturing",
        "vision": "Decouple global food production from agriculture through Solein chemolithoautotrophic protein synthesis.",
        "infrastructure_layer": "Physical biological bioprocess & gas fermentation infrastructure.",
        "monopoly_vector": "First-mover IP and commercial licensing for continuous autotrophic hydrogen-oxidizing single-cell protein manufacturing.",
        "moat_type": "Commercial factory operational data, regulatory approvals across Singapore/US/EU, and deep ESA space consortium integration.",
        "founder_leverage": "Pasi Vainikka and Juha-Pekka Pitkänen combining VTT bioprocess engineering with sovereign green transition capital.",
        "terafab_relationship": "Customer of automated power electronics and hydrogen electrolyzer control hardware.",
        "capital_path": "€78M Business Finland financing and European innovation debt funding Factory 02.",
        "asi_survival": "Very High — fundamental low-entropy caloric base for post-labor physical sovereignty.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_ark_biotech",
        "name": "Ark Biotech Inc.",
        "domain": "Cellular Agriculture, Precision Food Systems & Biomanufacturing",
        "vision": "Design and construct the world's largest commercial-scale bioreactors and operating software for cultivated meat.",
        "infrastructure_layer": "Industrial hardware engineering and bioprocess fluid dynamic digital twins.",
        "monopoly_vector": "Proprietary 250kL-1,000kL low-shear bioreactor geometries and automated process optimization software.",
        "moat_type": "Custom hydrodynamic engineering IP, CapEx reduction architectures, and specialized bioprocess CFD algorithms.",
        "founder_leverage": "Bioprocess scaling engineers decoupling cultivated meat from biopharma cost structures.",
        "terafab_relationship": "Direct consumer of precision sensors, fluid control valves, and industrial automation electronics.",
        "capital_path": "Venture-backed Series A/B scaling to infrastructure project finance.",
        "asi_survival": "High — essential physical hardware layer for high-volume mammalian tissue expansion.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_zero_acre_farms",
        "name": "Zero Acre Farms",
        "domain": "Cellular Agriculture, Precision Food Systems & Biomanufacturing",
        "vision": "Eradicate destructive vegetable seed oils through precision fermentation of high-oleic culinary cultured oil.",
        "infrastructure_layer": "Precision lipid fermentation, lipid extraction, and food-service distribution.",
        "monopoly_vector": "Proprietary metabolically engineered Yarrowia lipolytica strains yielding >90% monounsaturated culinary oils.",
        "moat_type": "Trade secrets in oleaginous yeast fermentation, high smoke-point IP, and rapid DTC/food-service brand adoption.",
        "founder_leverage": "Jeff Nobbs scaling clean-label fermentation fats with high consumer health resonance.",
        "terafab_relationship": "Downstream beneficiary of low-cost clean energy and automated bio-refining.",
        "capital_path": "Lowercarbon Capital, Fifty Years, and institutional ag-tech venture syndicates.",
        "asi_survival": "High — supplies high-stability, non-inflammatory caloric lipid substrates for human biological optimization.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_nourish_ingredients",
        "name": "Nourish Ingredients",
        "domain": "Cellular Agriculture, Precision Food Systems & Biomanufacturing",
        "vision": "Recreate the molecular essence of animal fats via precision fungal and yeast lipid synthesis (Tastilux & Creamilux).",
        "infrastructure_layer": "Specialty aroma lipid synthesis and contract biomanufacturing scale-up.",
        "monopoly_vector": "Potent specialty lipid molecules releasing authentic cooking volatile furans and thiols at 1-3% inclusion.",
        "moat_type": "FEMA GRAS clearance, 10-tonne industrial run verification with SD Guthrie, and patent estate on animal-identical aroma fats.",
        "founder_leverage": "James Petrie and Ben Leita applying synthetic genomics to animal lipid profiles.",
        "terafab_relationship": "Beneficiary of automated fermentation sensor meshes and metabolic telemetry.",
        "capital_path": "Main Sequence Ventures, Horizons Ventures, and global food corporate strategic partners.",
        "asi_survival": "High — unlocks organoleptic consumer parity for hybrid and cellular food systems.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_arkeon_biotech",
        "name": "Arkeon GmbH",
        "domain": "Cellular Agriculture, Precision Food Systems & Biomanufacturing",
        "vision": "Convert CO2 directly into pure, customizable amino acids via engineered chemolithoautotrophic archaea and bacteria.",
        "infrastructure_layer": "Direct one-step gas-to-amino acid cellular secretion systems.",
        "monopoly_vector": "Patent protected metabolic pathways for direct outer-membrane excretion of individual amino acids without cell lysis.",
        "moat_type": "Eliminates downstream cell wall disruption and high-Capex protein extraction operations.",
        "founder_leverage": "Gregor Tegl bringing advanced archaeal gas fermentation from Austrian academia to commercial deployment.",
        "terafab_relationship": "Gas recycling loop automation and automated micro-sparging sensors.",
        "capital_path": "European Innovation Council (EIC) accelerator grants and synthetic biology venture funds.",
        "asi_survival": "Very High — pure feedstock chemical synthesis directly coupling point-source carbon to protein building blocks.",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_PREDICTIONS = [
    {
        "id": "pred_media_cost_below_fifty_cents_2028",
        "claim": "Food-grade serum-free mammalian cell culture media costs will drop below $0.50/L by 2028, driven by plant isolate albumin substitution (Beefy-R) and autocrine growth factor cell line commercialization.",
        "domain": "dom_precision_food_biomanufacturing",
        "confidence": 0.88,
        "timeframe": "2026-2028",
        "evidence_for": "Empirical proof of Beefy-R at $49.70/L lab-scale dropping to $0.85/L bulk late 2026; food-grade FGF2-G3 reaching <$100/g; industrial Pichia albumin expansion.",
        "evidence_against": "Supply chain disruptions for food-grade amino acids or high upstream energy costs for fermentation plants.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_gas_fermentation_one_million_tons_2033",
        "claim": "Global chemolithoautotrophic gas fermentation capacity will surpass 1,000,000 metric tons of single-cell protein per year by 2033, driven by renewable hydrogen cost deflation below $1.50/kg.",
        "domain": "dom_precision_food_biomanufacturing",
        "confidence": 0.82,
        "timeframe": "2026-2033",
        "evidence_for": "Solar Foods Factory 02 expansion to 10k tons; European IPCEI hydrogen mandates; 10x land/water efficiency advantage over soy.",
        "evidence_against": "High capital cost of pressurized U-loop bioreactors and delays in electrolyzer gigawatt deployments.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2033-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_hybrid_meat_taste_parity_commercial_2027",
        "claim": "Blended hybrid meat products (5-15% precision fermented animal fat + extruded plant protein) will achieve blind taste test parity with commodity ground beef and pork across mainstream retail test markets by late 2027.",
        "domain": "dom_precision_food_biomanufacturing",
        "confidence": 0.91,
        "timeframe": "2026-2027",
        "evidence_for": "FEMA GRAS approval of Nourish Tastilux; industrial 10-tonne runs with SD Guthrie; culinary sensory evaluations of volatile furan/thiol release.",
        "evidence_against": "Consumer labeling resistance and pushback from legacy meat industry labeling laws in the US and Europe.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_kolmogorov_shear_cell_lysis",
        "constraint_name": "Kolmogorov Turbulent Microscale Membrane Lysis Limit",
        "domain": "dom_precision_food_biomanufacturing",
        "law": "Kolmogorov Turbulence Microscale Scaling (eta = (nu^3 / epsilon)^(1/4))",
        "current_limit": "At epsilon_max > 5.0 W/kg, eta < 20 um <= d_cell, causing mechanical hydrodynamic shear membrane rupture and cell death.",
        "theoretical_limit": "Fluid dissipation is strictly bounded by minimum bulk mixing time required to prevent local nutrient/DO starvation (kLa >= 6 h^-1).",
        "gap_opportunity": "Large D/T Elephant Ear hydrofoil impellers operating at low RPM (10-12 RPM) to suppress epsilon_max while sustaining macro-circulation."
    },
    {
        "id": "phys_hydrogen_aqueous_solubility_mass_transfer",
        "constraint_name": "Henry's Law Hydrogen Aqueous Mass Transfer Barrier",
        "domain": "dom_precision_food_biomanufacturing",
        "law": "Henry's Law and Two-Film Gas-Liquid Mass Transfer Theory (HTR = kLa * (C* - C_L))",
        "current_limit": "At 1 atm and 25°C, H2 saturation solubility in water is only 1.6 mg/L, depleting within seconds at high cell densities (>40 g DCW/L).",
        "theoretical_limit": "Solubility scales linearly with partial pressure (P_H2); temperature dependence governed by van 't Hoff enthalpy of dissolution.",
        "gap_opportunity": "High-pressure pressurized U-loop bioreactors (6-10 bar) and micro-porous sintering to expand kLa to >800 h^-1."
    },
    {
        "id": "phys_knallgas_flammability_envelope",
        "constraint_name": "Knallgas Detonation Limit and Limiting Oxygen Concentration",
        "domain": "dom_precision_food_biomanufacturing",
        "law": "Chemical Combustion Kinetics & Deflagration-to-Detonation Transition (DDT)",
        "current_limit": "H2/O2 gas mixtures are explosive between 4.0% and 75.2% H2 v/v with ignition energy as low as 0.017 mJ.",
        "theoretical_limit": "Combustion cannot propagate below Limiting Oxygen Concentration (LOC ~ 5.0% v/v) or lower flammability limit (LFL 4.0% H2).",
        "gap_opportunity": "Continuous sub-explosive oxygen-limited operating regimes (<4.0% O2) combined with ceramic catalytic recombining loops."
    }
]

NEW_CONSTRAINTS = [
    {
        "name": "Kolmogorov Microscale Rupture Barrier",
        "domain": "Bioprocess Hydrodynamics"
    },
    {
        "name": "Henry's Law H2 Insolubility Ceiling",
        "domain": "Gas Mass Transfer"
    },
    {
        "name": "Knallgas 4-75% Flammability Window",
        "domain": "Chemical Safety"
    }
]

NEW_IDEAS = [
    {
        "id": "idea_closed_loop_gas_fermentation_hub",
        "title": "Autonomous Co-Located Electrolytic Gas Fermentation Caloric Hub",
        "domain": "dom_precision_food_biomanufacturing",
        "description": "Multi-megawatt co-located PEM electrolyzer and pressurized U-loop Cupriavidus necator continuous bioreactor producing food-grade complete protein powder from electricity, water, and captured carbon dioxide.",
        "stage": "Engineering Design",
        "first_principles_basis": "Thermodynamics of Knallgas oxidation: electricity-to-biomass conversion efficiency of 28-35%, bypassing 1% photosynthetic efficiency barrier.",
        "assumptions": "Access to sub-$0.04/kWh baseload electricity, high-purity point-source or direct-air-captured CO2, and continuous water recycling.",
        "kill_conditions": "Electricity cost exceeding $0.08/kWh, catastrophic gas detonation breach, or unresolvable consumer regulatory blockade.",
        "physical_bottleneck": "Hydrogen dissolution rate (kLa) and high-pressure compressor capital expense.",
        "infrastructure_layer": "Physical biological biomanufacturing and chemical synthesis.",
        "asi_survival_score": 0.94,
        "capital_required": "$35M - $50M for 10,000 MT/year facility",
        "timeline_to_revenue": "24-36 months",
        "moat_type": "Process engineering trade secrets, U-loop hydrodynamic IP, and long-term clean power off-take agreements.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "idea_hybrid_cultivated_fat_plant_matrix",
        "title": "High-Sizzle Precision Cultivated Fat & Structured Plant Matrix",
        "domain": "dom_precision_food_biomanufacturing",
        "description": "Blended culinary meat facsimile incorporating 8-12% precision-fermented bovine adipocyte lipids / fungal Tastilux into texturized high-moisture legume protein extrudates.",
        "stage": "Commercial Scaling",
        "first_principles_basis": "Meat flavor and cooking volatiles are governed by lipid-derived volatile furans and sulfur compounds during Maillard reactions, not by pure actin/myosin protein scaffolding.",
        "assumptions": "Regulatory approval of specialty lipids (FEMA GRAS) and low-inclusion cost advantage (<$0.50/lb fat impact).",
        "kill_conditions": "Severe regulatory bans on precision-fermented fats or labeling prohibitions in primary markets.",
        "physical_bottleneck": "Lipid emulsion stability during high-temperature extrusion texturization.",
        "infrastructure_layer": "Downstream food formulation and distribution.",
        "asi_survival_score": 0.86,
        "capital_required": "$10M - $15M for commercial formulation lines",
        "timeline_to_revenue": "12-18 months",
        "moat_type": "Lipid volatile formulation patent estate and retail channel co-branding contracts.",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_CHALLENGES = [
    {
        "id": "chal_continuous_perfusion_phage_contamination",
        "target": "idea_closed_loop_gas_fermentation_hub",
        "challenge_type": "Physical & Operational Risk",
        "steel_man": "Continuous biomanufacturing runs in multi-hundred-thousand-liter vessels face catastrophic batch loss if a single bacteriophage, mycoplasma, or viral contaminant enters the feed stream.",
        "destruction_argument": "Deploy multi-barrier inline HTST thermal pasteurization, 20nm membrane filtration, and codon-recoded host chassis with non-canonical amino acids providing genetic immunity.",
        "severity": 9,
        "survival_condition": "Redundant closed-loop SIP/CIP sterilization and viral filtration barrier validation."
    },
    {
        "id": "chal_knallgas_headspace_ignition",
        "target": "idea_closed_loop_gas_fermentation_hub",
        "challenge_type": "Explosive Detonation Safety",
        "steel_man": "Mixing stoichiometric hydrogen and oxygen inside high-pressure bioreactors risks catastrophic supersonic detonation with minimum ignition energy of 0.017 mJ.",
        "destruction_argument": "Operate strictly in sub-explosive oxygen-limited regimes (<4.0% O2) with dual redundant catalytic recombining loops and certified deflagration flame arrestors.",
        "severity": 10,
        "survival_condition": "Continuous paramagnetic O2 sensor monitoring with fail-safe automated nitrogen purge valves."
    }
]

NEW_KNOWLEDGE_EPISODES = [
    {
        "id": "know_serum_free_media_sub_dollar_deflation",
        "source": "GFI Techno-Economic Models & Tufts University Kaplan Lab Formulations (2025-2026)",
        "content_summary": "Serum-free mammalian culture media costs have dropped to $0.85-$0.98/L at commercial scale, achieved by replacing FBS with Pichia-produced rBSA (<$10/kg), thermostable FGF2-G3 (half-life >72h, $95/g), and food-grade basal nutrients.",
        "domain": "dom_precision_food_biomanufacturing",
        "key_entities": "Tufts Kaplan Lab, David Kaplan, Andrew Stout, Multus Biotechnology, Wacker, FGF2-G3, Beefy-R",
        "key_insights": "Growth factor stability engineering and recombinant albumin deflation break the primary economic bottleneck of cellular agriculture, enabling sub-$10/kg hybrid meat production.",
        "contradicts": "Assumptions that cultivated meat media will indefinitely remain at hundreds of dollars per liter.",
        "supports": "Commercial viability of hybrid animal fat/plant protein matrices and continuous perfusion scale-up.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_ark_biotech_250k_hydrodynamics",
        "source": "Ark Biotech & Academic Fluid Dynamic Dissipation Audits (2025-2026)",
        "content_summary": "Scaling mammalian cell culture to 250,000 liters requires managing Kolmogorov turbulent microscales. By deploying large-diameter Elephant Ear impellers (D/T=0.48) and clamping tip speeds at <1.6 m/s, peak dissipation is capped at 0.45 W/kg, keeping eta > 35 um and eliminating hydrodynamic shear lysis.",
        "domain": "dom_precision_food_biomanufacturing",
        "key_entities": "Ark Biotech, Kolmogorov Microscale, Stirred-Tank Bioreactors, Elephant Ear Impellers, Hydrodynamic Shear",
        "key_insights": "Volumetric scaling of mammalian cells to 250kL is physically achievable through impeller geometry redesign that decouples bulk fluid circulation from micro-eddy kinetic energy dissipation.",
        "contradicts": "The dogma that mammalian cells cannot survive in stirred tanks larger than 25,000 liters.",
        "supports": "Deep CapEx reduction down to <$3.50/kg depreciation in world-scale cellular agriculture bioreactor parks.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_zero_acre_nourish_precision_lipids",
        "source": "Zero Acre Farms & Nourish Ingredients Industrial Disclosures & FEMA GRAS (2025-2026)",
        "content_summary": "Precision lipid biomanufacturing scaled to commercial reality: Zero Acre produces cultured culinary oil with >90% oleic acid and <3% PUFA via Yarrowia lipolytica; Nourish Ingredients completed a 10-tonne industrial run of Creamilux with SD Guthrie and secured FEMA GRAS for Tastilux.",
        "domain": "dom_precision_food_biomanufacturing",
        "key_entities": "Zero Acre Farms, Nourish Ingredients, SD Guthrie, Tastilux, Creamilux, Yarrowia lipolytica, FEMA GRAS",
        "key_insights": "Fats, not proteins, dictate taste, cooking aroma, and texture in alternative proteins; low-inclusion specialty lipids (1-3%) unlock sensory parity without requiring pure cultured muscle tissue.",
        "contradicts": "The premise that cellular agriculture must produce 100% whole-cut mammalian muscle tissue to win commercial markets.",
        "supports": "Hybrid food biomanufacturing roadmap and rapid displacement of tropical palm oil.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "know_solar_foods_factory01_operational",
        "source": "Solar Foods Ltd. Factory 01 Disclosures & Factory 02 Capitalization (€78M) (2024-2026)",
        "content_summary": "Solar Foods operates Factory 01 in Vantaa, Finland producing 160-230 t/y of Solein single-cell protein from H2, CO2, and electricity via Cupriavidus necator, securing €78M for Factory 02 in Lappeenranta and expanding into Singapore and US markets.",
        "domain": "dom_precision_food_biomanufacturing",
        "key_entities": "Solar Foods, Solein, Factory 01, Factory 02, Cupriavidus necator, Business Finland, ESA Terrae Novae",
        "key_insights": "Gas fermentation achieves 28-35% electricity-to-protein conversion efficiency, decoupling caloric synthesis entirely from arable agriculture and weather risk.",
        "contradicts": "The belief that agriculture must remain anchored to soil, sunlight, and petrochemical nitrogen fertilizers.",
        "supports": "Closed-loop planetary food security, deep space life support (CELSS), and energy-to-caloric civilizational abundance.",
        "ingested_at": datetime.now(timezone.utc).isoformat()
    }
]

async def main():
    logger.info("Initializing GraphEngine in write mode...")
    engine = get_safe_engine(read_only=False)

    try:
        # 1. Ingest Domain
        check_dom = "MATCH (d:Domain {id: $id}) RETURN d.id"
        existing_dom = await engine.cypher(check_dom, {"id": NEW_DOMAIN["id"]})
        if not existing_dom:
            insert_dom = """
            CREATE (d:Domain {
                id: $id,
                name: $name,
                current_state_2026: $current_state_2026,
                physical_constraints: $physical_constraints,
                capital_constraints: $capital_constraints,
                key_players: $key_players,
                prediction_2030: $prediction_2030,
                prediction_2035: $prediction_2035,
                prediction_2040: $prediction_2040,
                asi_impact: $asi_impact,
                opportunity_windows: $opportunity_windows,
                dead_zones: $dead_zones
            })
            """
            await engine.cypher(insert_dom, NEW_DOMAIN)
            logger.info(f"Created Domain: {NEW_DOMAIN['id']}")
        else:
            logger.info(f"Domain {NEW_DOMAIN['id']} already exists, skipping.")

        # 2. Ingest Technologies
        for t in NEW_TECHNOLOGIES:
            check_t = "MATCH (tech:Technology {id: $id}) RETURN tech.id"
            existing_t = await engine.cypher(check_t, {"id": t["id"]})
            if not existing_t:
                insert_t = """
                CREATE (tech:Technology {
                    id: $id,
                    name: $name,
                    domain: $domain,
                    trl: $trl,
                    description: $description,
                    physical_bottleneck: $physical_bottleneck,
                    capital_bottleneck: $capital_bottleneck,
                    when_mature: $when_mature,
                    who_owns_it: $who_owns_it,
                    opportunity_gap: $opportunity_gap,
                    asi_acceleration: $asi_acceleration
                })
                """
                await engine.cypher(insert_t, t)
                logger.info(f"Created Technology: {t['id']}")
            else:
                logger.info(f"Technology {t['id']} already exists, skipping.")

            # Wire TECH_IN_DOMAIN to primary domain
            rel_check = "MATCH (tech:Technology {id: $id})-[:TECH_IN_DOMAIN]->(dom:Domain {id: $domain}) RETURN tech.id"
            existing_rel = await engine.cypher(rel_check, {"id": t["id"], "domain": t["domain"]})
            if not existing_rel:
                rel_q = """
                MATCH (tech:Technology {id: $id}), (dom:Domain {id: $domain})
                CREATE (tech)-[:TECH_IN_DOMAIN]->(dom)
                """
                await engine.cypher(rel_q, {"id": t["id"], "domain": t["domain"]})
                logger.info(f"Connected {t['id']} -[:TECH_IN_DOMAIN]-> {t['domain']}")

            # Also link to legacy dom_cellular_agriculture for graph connectivity
            rel_legacy_check = "MATCH (tech:Technology {id: $id})-[:TECH_IN_DOMAIN]->(dom:Domain {id: 'dom_cellular_agriculture'}) RETURN tech.id"
            existing_legacy = await engine.cypher(rel_legacy_check, {"id": t["id"]})
            if not existing_legacy:
                rel_legacy_q = """
                MATCH (tech:Technology {id: $id}), (dom:Domain {id: 'dom_cellular_agriculture'})
                CREATE (tech)-[:TECH_IN_DOMAIN]->(dom)
                """
                await engine.cypher(rel_legacy_q, {"id": t["id"]})
                logger.info(f"Connected {t['id']} -[:TECH_IN_DOMAIN]-> dom_cellular_agriculture")

        # 3. Ingest Companies
        for c in NEW_COMPANIES:
            check_c = "MATCH (comp:Company {id: $id}) RETURN comp.id"
            existing_c = await engine.cypher(check_c, {"id": c["id"]})
            if not existing_c:
                insert_c = """
                CREATE (comp:Company {
                    id: $id,
                    name: $name,
                    domain: $domain,
                    vision: $vision,
                    infrastructure_layer: $infrastructure_layer,
                    monopoly_vector: $monopoly_vector,
                    moat_type: $moat_type,
                    founder_leverage: $founder_leverage,
                    terafab_relationship: $terafab_relationship,
                    capital_path: $capital_path,
                    asi_survival: $asi_survival,
                    created_at: $created_at
                })
                """
                await engine.cypher(insert_c, c)
                logger.info(f"Created Company: {c['id']}")
            else:
                logger.info(f"Company {c['id']} already exists, skipping.")

            # Wire COMP_IN_DOMAIN
            rel_check = "MATCH (comp:Company {id: $id})-[:COMP_IN_DOMAIN]->(dom:Domain {id: 'dom_precision_food_biomanufacturing'}) RETURN comp.id"
            existing_rel = await engine.cypher(rel_check, {"id": c["id"]})
            if not existing_rel:
                rel_q = """
                MATCH (comp:Company {id: $id}), (dom:Domain {id: 'dom_precision_food_biomanufacturing'})
                CREATE (comp)-[:COMP_IN_DOMAIN]->(dom)
                """
                await engine.cypher(rel_q, {"id": c["id"]})
                logger.info(f"Connected {c['id']} -[:COMP_IN_DOMAIN]-> dom_precision_food_biomanufacturing")

        # 4. Ingest Predictions
        for p in NEW_PREDICTIONS:
            check_p = "MATCH (pred:Prediction {id: $id}) RETURN pred.id"
            existing_p = await engine.cypher(check_p, {"id": p["id"]})
            if not existing_p:
                insert_p = """
                CREATE (pred:Prediction {
                    id: $id,
                    claim: $claim,
                    domain: $domain,
                    confidence: $confidence,
                    timeframe: $timeframe,
                    evidence_for: $evidence_for,
                    evidence_against: $evidence_against,
                    resolved: $resolved,
                    resolution: $resolution,
                    resolution_date: $resolution_date,
                    created_at: $created_at
                })
                """
                await engine.cypher(insert_p, p)
                logger.info(f"Created Prediction: {p['id']}")
            else:
                logger.info(f"Prediction {p['id']} already exists, skipping.")

            # Wire PRED_IN_DOMAIN
            rel_check = "MATCH (pred:Prediction {id: $id})-[:PRED_IN_DOMAIN]->(dom:Domain {id: $domain}) RETURN pred.id"
            existing_rel = await engine.cypher(rel_check, {"id": p["id"], "domain": p["domain"]})
            if not existing_rel:
                rel_q = """
                MATCH (pred:Prediction {id: $id}), (dom:Domain {id: $domain})
                CREATE (pred)-[:PRED_IN_DOMAIN]->(dom)
                """
                await engine.cypher(rel_q, {"id": p["id"], "domain": p["domain"]})
                logger.info(f"Connected {p['id']} -[:PRED_IN_DOMAIN]-> {p['domain']}")

        # 5. Ingest PhysicsConstraints
        for pc in NEW_PHYSICS_CONSTRAINTS:
            check_pc = "MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id"
            existing_pc = await engine.cypher(check_pc, {"id": pc["id"]})
            if not existing_pc:
                insert_pc = """
                CREATE (p:PhysicsConstraint {
                    id: $id,
                    constraint_name: $constraint_name,
                    domain: $domain,
                    law: $law,
                    current_limit: $current_limit,
                    theoretical_limit: $theoretical_limit,
                    gap_opportunity: $gap_opportunity
                })
                """
                await engine.cypher(insert_pc, pc)
                logger.info(f"Created PhysicsConstraint: {pc['id']}")
            else:
                logger.info(f"PhysicsConstraint {pc['id']} already exists, skipping.")

        # Ingest into Constraint table as well
        for con in NEW_CONSTRAINTS:
            check_con = "MATCH (c:Constraint {name: $name}) RETURN c.name"
            existing_con = await engine.cypher(check_con, {"name": con["name"]})
            if not existing_con:
                insert_con = """
                CREATE (c:Constraint {
                    name: $name,
                    domain: $domain
                })
                """
                await engine.cypher(insert_con, con)
                logger.info(f"Created Constraint: {con['name']}")
            else:
                logger.info(f"Constraint {con['name']} already exists, skipping.")

        # 6. Ingest Ideas
        for idea in NEW_IDEAS:
            check_idea = "MATCH (i:Idea {id: $id}) RETURN i.id"
            existing_idea = await engine.cypher(check_idea, {"id": idea["id"]})
            if not existing_idea:
                insert_idea = """
                CREATE (i:Idea {
                    id: $id,
                    title: $title,
                    domain: $domain,
                    description: $description,
                    stage: $stage,
                    first_principles_basis: $first_principles_basis,
                    assumptions: $assumptions,
                    kill_conditions: $kill_conditions,
                    physical_bottleneck: $physical_bottleneck,
                    infrastructure_layer: $infrastructure_layer,
                    asi_survival_score: $asi_survival_score,
                    capital_required: $capital_required,
                    timeline_to_revenue: $timeline_to_revenue,
                    moat_type: $moat_type,
                    created_at: $created_at
                })
                """
                await engine.cypher(insert_idea, idea)
                logger.info(f"Created Idea: {idea['id']}")
            else:
                logger.info(f"Idea {idea['id']} already exists, skipping.")

            # Wire BELONGS_TO
            rel_check = "MATCH (i:Idea {id: $id})-[:BELONGS_TO]->(dom:Domain {id: $domain}) RETURN i.id"
            existing_rel = await engine.cypher(rel_check, {"id": idea["id"], "domain": idea["domain"]})
            if not existing_rel:
                rel_q = """
                MATCH (i:Idea {id: $id}), (dom:Domain {id: $domain})
                CREATE (i)-[:BELONGS_TO]->(dom)
                """
                await engine.cypher(rel_q, {"id": idea["id"], "domain": idea["domain"]})
                logger.info(f"Connected {idea['id']} -[:BELONGS_TO]-> {idea['domain']}")

        # 7. Ingest Challenges
        for chal in NEW_CHALLENGES:
            check_chal = "MATCH (c:Challenge {id: $id}) RETURN c.id"
            existing_chal = await engine.cypher(check_chal, {"id": chal["id"]})
            if not existing_chal:
                insert_chal = """
                CREATE (c:Challenge {
                    id: $id,
                    target: $target,
                    challenge_type: $challenge_type,
                    steel_man: $steel_man,
                    destruction_argument: $destruction_argument,
                    severity: $severity,
                    survival_condition: $survival_condition
                })
                """
                await engine.cypher(insert_chal, chal)
                logger.info(f"Created Challenge: {chal['id']}")
            else:
                logger.info(f"Challenge {chal['id']} already exists, skipping.")

            # Wire CHALLENGES rel to target Idea
            rel_check = "MATCH (c:Challenge {id: $id})-[:CHALLENGES]->(i:Idea {id: $target}) RETURN c.id"
            existing_rel = await engine.cypher(rel_check, {"id": chal["id"], "target": chal["target"]})
            if not existing_rel:
                rel_q = """
                MATCH (c:Challenge {id: $id}), (i:Idea {id: $target})
                CREATE (c)-[:CHALLENGES]->(i)
                """
                await engine.cypher(rel_q, {"id": chal["id"], "target": chal["target"]})
                logger.info(f"Connected {chal['id']} -[:CHALLENGES]-> {chal['target']}")

        # 8. Ingest KnowledgeEpisodes
        for k in NEW_KNOWLEDGE_EPISODES:
            check_k = "MATCH (ep:KnowledgeEpisode {id: $id}) RETURN ep.id"
            existing_k = await engine.cypher(check_k, {"id": k["id"]})
            if not existing_k:
                insert_k = """
                CREATE (ep:KnowledgeEpisode {
                    id: $id,
                    source: $source,
                    content_summary: $content_summary,
                    domain: $domain,
                    key_entities: $key_entities,
                    key_insights: $key_insights,
                    contradicts: $contradicts,
                    supports: $supports,
                    ingested_at: $ingested_at
                })
                """
                await engine.cypher(insert_k, k)
                logger.info(f"Created KnowledgeEpisode: {k['id']}")
            else:
                logger.info(f"KnowledgeEpisode {k['id']} already exists, skipping.")

        # 9. Ingest Company -> Technology builds (COMP_BUILDS_TECH)
        company_tech_pairs = [
            ("comp_solar_foods", "tech_chemolithoautotrophic_gas_fermentation"),
            ("comp_ark_biotech", "tech_large_scale_250k_str_bioreactor"),
            ("comp_zero_acre_farms", "tech_precision_lipid_sn2_triglycerides"),
            ("comp_nourish_ingredients", "tech_precision_lipid_sn2_triglycerides"),
            ("comp_arkeon_biotech", "tech_chemolithoautotrophic_gas_fermentation")
        ]
        for comp_id, tech_id in company_tech_pairs:
            check_rel = "MATCH (c:Company {id: $c_id})-[:COMP_BUILDS_TECH]->(t:Technology {id: $t_id}) RETURN c.id"
            existing = await engine.cypher(check_rel, {"c_id": comp_id, "t_id": tech_id})
            if not existing:
                create_rel = """
                MATCH (c:Company {id: $c_id}), (t:Technology {id: $t_id})
                CREATE (c)-[:COMP_BUILDS_TECH]->(t)
                """
                await engine.cypher(create_rel, {"c_id": comp_id, "t_id": tech_id})
                logger.info(f"Connected {comp_id} -[:COMP_BUILDS_TECH]-> {tech_id}")

        # 10. Ingest CONSTRAINS (PhysicsConstraint -> Technology)
        constraint_tech_pairs = [
            ("phys_kolmogorov_shear_cell_lysis", "tech_large_scale_250k_str_bioreactor"),
            ("phys_hydrogen_aqueous_solubility_mass_transfer", "tech_chemolithoautotrophic_gas_fermentation"),
            ("phys_knallgas_flammability_envelope", "tech_chemolithoautotrophic_gas_fermentation")
        ]
        for phys_id, tech_id in constraint_tech_pairs:
            check_rel = "MATCH (p:PhysicsConstraint {id: $p_id})-[:CONSTRAINS]->(t:Technology {id: $t_id}) RETURN p.id"
            existing = await engine.cypher(check_rel, {"p_id": phys_id, "t_id": tech_id})
            if not existing:
                create_rel = """
                MATCH (p:PhysicsConstraint {id: $p_id}), (t:Technology {id: $t_id})
                CREATE (p)-[:CONSTRAINS]->(t)
                """
                await engine.cypher(create_rel, {"p_id": phys_id, "t_id": tech_id})
                logger.info(f"Connected {phys_id} -[:CONSTRAINS]-> {tech_id}")

        # 11. Ingest DEPENDS_ON (Technology -> Technology)
        tech_dependencies = [
            ("tech_serum_free_media_sub_dollar", "tech_hyperstable_fgf2_g3"),
            ("tech_large_scale_250k_str_bioreactor", "tech_serum_free_media_sub_dollar")
        ]
        for t1_id, t2_id in tech_dependencies:
            check_rel = "MATCH (t1:Technology {id: $t1_id})-[:DEPENDS_ON]->(t2:Technology {id: $t2_id}) RETURN t1.id"
            existing = await engine.cypher(check_rel, {"t1_id": t1_id, "t2_id": t2_id})
            if not existing:
                create_rel = """
                MATCH (t1:Technology {id: $t1_id}), (t2:Technology {id: $t2_id})
                CREATE (t1)-[:DEPENDS_ON]->(t2)
                """
                await engine.cypher(create_rel, {"t1_id": t1_id, "t2_id": t2_id})
                logger.info(f"Connected {t1_id} -[:DEPENDS_ON]-> {t2_id}")

        # Checkpoint graph
        await engine.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        engine.close()
        logger.info("Engine closed cleanly.")

if __name__ == "__main__":
    asyncio.run(main())
