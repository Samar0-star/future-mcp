#!/usr/bin/env python3
"""Ingestion script for REPORT_89: Synthetic Biology, Precision Fermentation & Closed-Loop Biospheres (Late 2026).

Adds Domain, Technology, Company, Prediction, PhysicsConstraint, and Relationship nodes into KuzuDB.
"""

import asyncio
import logging
import sys
from pathlib import Path

# Ensure MCP directory is in sys.path
sys.path.insert(0, ".")

from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest_synbio")

DOMAIN_DATA = {
    "id": "dom_synthetic_biology",
    "name": "Synthetic Biology, Precision Fermentation & Closed-Loop Biospheres",
    "current_state_2026": "Multimodal all-atom diffusion models (Boltz-2, ESM-3 98B, Chai-1) democratized; 100kL-500kL C1 gas and electro-formate fermentation scaling; 61-codon phage-proof genomes (Syn61Δ3) operational; CFPS costs down to ~$12/g; ESA MELiSSA closed-loop ECLSS demonstrating >98% recycling.",
    "physical_constraints": "Gas-liquid oxygen transfer rate (OTR) bottlenecks (kLa <= 300 h^-1); hydrostatic pressure gradient (1.2-1.8 bar) inducing hypercapnic dissolved pCO2 > 100 mmHg; turbulent shear dissipation rate (ε_max > 100 W/kg) fragmenting fungal hyphae; stoichiometric disparity between human RQ (0.85) and photosynthetic PQ (1.20).",
    "capital_constraints": "High CapEx for 100kL-500kL sterile pressure vessels ($15M-$25M each); green hydrogen and electrolytic formate energy input costs; high downstream processing (TFF, decanter centrifuges) CapEx.",
    "key_players": "EvolutionaryScale, Chai Discovery, Boltz Consortium (MIT CSAIL), Constructive Bio, Ginkgo Bioworks, Arzeda, Tierra Biosciences, LanzaTech, ESA MELiSSA Consortium.",
    "prediction_2030": "Recombinant whey and casein from formate-fed Komagataella phaffii hit $3.50/kg parity with bovine milk; automated biofoundries synthesize >10,000 non-natural enzymes/week.",
    "prediction_2035": "Syn61-derived 61-codon bacterial and fungal chassis eradicate viral contamination across >50% of global industrial biomanufacturing facilities.",
    "prediction_2040": "Autonomous bioregenerative life support systems (MELiSSA architecture) deploy on Mars habitats and orbital megastructures achieving >99% closure; engineered cyanobacterial biocrusts reverse desertification across 50,000 km² of degraded arid land.",
    "asi_impact": "Superintelligence designs non-natural multi-enzyme catalytic cascades with sub-angstrom transition-state stabilization; solves all-atom whole-cell stochastic dynamics; bridges pure cognitive compute with physical molecular manufacturing.",
    "opportunity_windows": "2026-2029: C1 formate precision fermentation platforms; open-source all-atom enzyme generative pipelines; cell-free protein synthesis for on-demand therapeutics.",
    "dead_zones": "Legacy sugar-fed batch fermentation plants with high capex and low OTR; closed-source single-target protein folding models; manual petri-dish biofoundries."
}

COMPANIES = [
    {
        "id": "comp_evolutionaryscale",
        "name": "EvolutionaryScale",
        "domain": "dom_synthetic_biology",
        "vision": "Build frontier biological foundation models that treat biology as a generative language across sequence, structure, and function.",
        "infrastructure_layer": "Biological Foundation Models & De Novo Molecular AI",
        "monopoly_vector": "Generative Protein Foundation Model Hegemony (ESM-3 98B / esmGFP)",
        "moat_type": "Largest biological compute training footprint (>10^24 FLOPs), proprietary multimodal tokenization, frontier scientist talent density",
        "founder_leverage": "Alexander Rives and ex-Meta FAIR protein biology founding team",
        "terafab_relationship": "Massive consumer of AWS Trainium2 and NVIDIA Blackwell clusters for pretraining multimodal biological foundation models",
        "capital_path": "Raised $142M Seed round led by Nat Friedman, Daniel Gross, and Lux Capital (2024); Series A/B expanding compute syndication",
        "asi_survival": "High - Foundational cognitive architecture for AI-directed protein engineering and synthetic biology",
        "created_at": "2026-10"
    },
    {
        "id": "comp_chai_discovery",
        "name": "Chai Discovery",
        "domain": "dom_synthetic_biology",
        "vision": "Transform molecular biology into an engineering discipline through multimodal foundation models predicting complex biomolecular interactions.",
        "infrastructure_layer": "All-Atom Biomolecular Structure Prediction Layer",
        "monopoly_vector": "Multimodal Antibody-Antigen & Covalent PTM Co-Folding Engine (Chai-1)",
        "moat_type": "High-accuracy biochemical inference engine, proprietary complex co-folding benchmarks, early commercial biotech enterprise lock-in",
        "founder_leverage": "Joshua Meier and elite former OpenAI / Meta generative biology researchers",
        "terafab_relationship": "Consumer of high-throughput hyperscaler GPU clusters for multi-target virtual screening",
        "capital_path": "Raised $30M Seed round backed by OpenAI, Thrive Capital, and Dimension Capital",
        "asi_survival": "High - Core predictive foundation for drug discovery and synthetic molecular complexes",
        "created_at": "2026-10"
    },
    {
        "id": "comp_constructive_bio",
        "name": "Constructive Bio",
        "domain": "dom_synthetic_biology",
        "vision": "Rewrite the universal genetic code to build viral-resistant cellular factories and synthesize non-natural polymers via orthogonal translation.",
        "infrastructure_layer": "Synthetic Genomics & Genome Compression Layer",
        "monopoly_vector": "61-Codon Phage-Immune Bacterial Chassis (Syn61Δ3) & Orthogonal ncAA Translation",
        "moat_type": "Exclusive patent estate for whole-genome codon replacement, unassigned codon translation systems, phage-impermeable bioprocesses",
        "founder_leverage": "Professor Jason Chin (MRC Laboratory of Molecular Biology) world-leading synthetic genomics authority",
        "terafab_relationship": "Supplies ultra-robust phage-immune strains for gigawatt-scale biomanufacturing campuses",
        "capital_path": "Raised $58M Series A led by Ahren Innovation Capital, OMX Ventures, and Paladin Capital Group",
        "asi_survival": "Critical - Foundational biosecurity and viral-immune production moat for physical biomanufacturing",
        "created_at": "2026-10"
    },
    {
        "id": "comp_lanzatech",
        "name": "LanzaTech Global",
        "domain": "dom_synthetic_biology",
        "vision": "Transform industrial waste carbon emissions into sustainable fuels, chemicals, and protein via commercial gas fermentation.",
        "infrastructure_layer": "C1 Gas Biomanufacturing & Carbon Capture Layer",
        "monopoly_vector": "Syngas / Carbon Monoxide Bioconversion Monopoly via Clostridium autoethanogenum",
        "moat_type": "Over 1,000 patents, commercially validated 500kL bubble-column reactors, industrial steel-mill co-location agreements worldwide",
        "founder_leverage": "Dr. Jennifer Holmgren industrial carbon-recycling leadership and global commercial scaling execution",
        "terafab_relationship": "Directly converts off-gases from heavy industrial metallurgy and silicon wafer foundries into chemical inputs",
        "capital_path": "Public (NASDAQ: LNZA); commercial project finance syndicates across Asia, Europe, and North America",
        "asi_survival": "High - Essential physical thermodynamic layer recycling non-biological carbon emissions",
        "created_at": "2026-10"
    },
    {
        "id": "comp_arzeda",
        "name": "Arzeda",
        "domain": "dom_synthetic_biology",
        "vision": "Harness physics-based modeling and generative deep learning to design novel enzymes and multi-step non-natural catalytic cascades.",
        "infrastructure_layer": "Computational Enzyme Engineering & Catalytic Cascade Layer",
        "monopoly_vector": "Intelligent Protein Design Engine (IPDE) for New-to-Nature Biocatalysis",
        "moat_type": "Deep theoretical theozyme constraint libraries, Rosetta integration, multi-enzyme industrial cascade IP",
        "founder_leverage": "Alexandre Zanghellini and David Baker laboratory computational enzyme design lineage",
        "terafab_relationship": "Engineers high-temperature cutinases and bio-monomer enzymes for chemical polymer recycling",
        "capital_path": "Backed by Continental Grain Company, OS Fund, and Casdin Capital; corporate joint ventures with industrial giants",
        "asi_survival": "High - Bridges molecular diffusion models with quantum mechanical transition-state enforcement",
        "created_at": "2026-10"
    },
    {
        "id": "comp_tierra_biosciences",
        "name": "Tierra Biosciences",
        "domain": "dom_synthetic_biology",
        "vision": "Democratize and accelerate protein synthesis through high-throughput, AI-guided cell-free protein synthesis (CFPS) platforms.",
        "infrastructure_layer": "Cell-Free High-Throughput Biofoundry Layer",
        "monopoly_vector": "Acoustic Cell-Free On-Demand Protein Synthesis & Screening Platform",
        "moat_type": "Cell-free automation IP, standardized high-yield lysate formulation, digital-sequence-to-purified-protein robotic workflow",
        "founder_leverage": "Zachary Sun pioneering cell-free synthetic biology and automated microfluidic screening",
        "terafab_relationship": "Provides rapid physical validation of in-silico proteins designed by foundation models in under 72 hours",
        "capital_path": "Raised $11M Series A led by Material Impact; backed by Prosus Ventures and In-Q-Tel",
        "asi_survival": "High - Critical rapid physical feedback loop for closed-loop autonomous AI scientists",
        "created_at": "2026-10"
    },
    {
        "id": "comp_melissa_consortium",
        "name": "ESA MELiSSA Foundation & Consortium",
        "domain": "dom_synthetic_biology",
        "vision": "Develop an autonomous, closed-loop circular ecological life support system for multi-year deep-space exploration and terrestrial desertification reversal.",
        "infrastructure_layer": "Controlled Ecological Life Support Systems (CELSS) & Artificial Biospheres",
        "monopoly_vector": "5-Compartment Cyclic Closed-Loop Life Support & Algal Photobioreactor Architecture",
        "moat_type": "35+ years of continuous flight-tested space ecology data, integrated pilot plant (MPP at UAB Barcelona), multi-sovereign space agency backing",
        "founder_leverage": "Christophe Lasseur and European Space Agency life support leadership",
        "terafab_relationship": "Architects life support integration for Lunar Gateway, Artemis surface habitats, and Mars Starship vehicles",
        "capital_path": "Funded continuously by European Space Agency member states, national research foundations, and industrial partners",
        "asi_survival": "Critical - Foundational thermodynamic and biological architecture for extraterrestrial human survival",
        "created_at": "2026-10"
    }
]

TECHNOLOGIES = [
    {
        "id": "tech_boltz_all_atom_diffusion",
        "name": "Boltz-1 & Boltz-2 All-Atom Diffusion & Binding Free-Energy Engine",
        "domain": "dom_synthetic_biology",
        "trl": 7,
        "description": "Permissive MIT-licensed deep learning architecture performing all-atom biomolecular structure prediction across proteins, DNA, RNA, ligands, and PTMs with native ΔG binding affinity estimation via Kabsch diffusion.",
        "physical_bottleneck": "High-order conformational ensemble dynamics and thermodynamic entropic calculations in water solvent boxes.",
        "capital_bottleneck": "Compute cluster requirements for multi-million sequence MSA pairing and all-atom coordinate diffusion training.",
        "when_mature": "2026-2027",
        "who_owns_it": "MIT CSAIL, Jameel Clinic, Boltz Open-Source Consortium",
        "opportunity_gap": "Provides completely unencumbered commercial replacement for DeepMind AlphaFold 3 with added free-energy binding scoring.",
        "asi_acceleration": "High - Serves as core physical validation and virtual screening oracle for autonomous molecular agents."
    },
    {
        "id": "tech_esm3_multimodal_foundation",
        "name": "EvolutionaryScale ESM-3 98B Multimodal Biological Foundation Model",
        "domain": "dom_synthetic_biology",
        "trl": 7,
        "description": "98-billion parameter generative multimodal model reasoning jointly over sequence, 3D structure (via discrete VQ-VAE geometric autoencoder), and functional annotations via all-to-all masked token replacement.",
        "physical_bottleneck": "Token context window limits across massive multi-protein complexes and solvent-mediated polarization.",
        "capital_bottleneck": "Enormous pretraining compute budget (>10^24 FLOPs on tens of thousands of GPUs).",
        "when_mature": "2026",
        "who_owns_it": "EvolutionaryScale",
        "opportunity_gap": "Enables zero-shot de novo design of proteins traversing 500 million years of evolutionary divergence in-silico (e.g. esmGFP).",
        "asi_acceleration": "Critical - First true general-purpose biological foundation model enabling generative biology across disparate data tracks."
    },
    {
        "id": "tech_denovo_theozyme_cascades",
        "name": "De Novo Catalytic Cascade & Theozyme Scaffolding Engine (RFdiffusion/CaGE)",
        "domain": "dom_synthetic_biology",
        "trl": 6,
        "description": "Generative pipeline coupling quantum-mechanically calculated catalytic triads (theozymes) with atomic-level diffusion backbones and LigandMPNN sequence rotamer placement for non-natural metabolic cascades.",
        "physical_bottleneck": "Sub-angstrom transition state stabilization geometry and protein conformational flexibility during multistep catalytic intermediate shuttling.",
        "capital_bottleneck": "High-throughput robotic wet-lab screening capacity to physically validate and tune catalytic turnover (kcat/Km).",
        "when_mature": "2027-2028",
        "who_owns_it": "Arzeda, University of Washington IPD, Profluent Bio",
        "opportunity_gap": "Allows synthesis of artificial carbon-fixing cycles (CETCH) and plastic depolymerization cascades bypassing natural metabolic limits.",
        "asi_acceleration": "High - Automated synthesis of enzymes for novel chemical reactions unknown to natural biology."
    },
    {
        "id": "tech_c1_gas_formate_bioreactors",
        "name": "C1 Gas & Formate High-Pressure Loop Bioreactors",
        "domain": "dom_synthetic_biology",
        "trl": 8,
        "description": "Industrial 100kL-500kL bubble-column and hollow-fiber membrane fermenters utilizing single-carbon gaseous (CO/syngas) and liquid (formate/methanol) feedstocks for zero-agricultural-land precision biomanufacturing.",
        "physical_bottleneck": "Low aqueous solubility of gaseous H2 and CO requiring extreme kLa and operating pressures of 5-10 bar; metabolic heat of oxidation for methanol (ΔH = -726 kJ/mol).",
        "capital_bottleneck": "High CapEx for sterile pressurized reactors, gas delivery infrastructure, and co-located green hydrogen/formate electrolyzers.",
        "when_mature": "2026-2029",
        "who_owns_it": "LanzaTech, Solar Foods, Air Protein, Deep Branch",
        "opportunity_gap": "Decouples bulk protein and chemical manufacturing from agricultural arable land, sugar crops, and seasonal climate volatility.",
        "asi_acceleration": "Medium - Provides the thermodynamic and physical reactor infrastructure needed by automated superintelligent industry."
    },
    {
        "id": "tech_syn61_recoded_chassis",
        "name": "Syn61Δ3 Recoded Phage-Immune Bacterial Chassis",
        "domain": "dom_synthetic_biology",
        "trl": 7,
        "description": "Synthetic 4.0 Mb E. coli genome with 18,214 codon replacements compressing the genetic code to 61 codons, deleting endogenous Ser tRNAs and RF1 to provide absolute viral immunity and open blank codons for ncAAs.",
        "physical_bottleneck": "Ribosomal translation kinetics and cellular fitness penalties compared to wild-type fast-growing strains.",
        "capital_bottleneck": "Whole-genome chemical DNA synthesis cost and multi-round conjugative assembly overhead.",
        "when_mature": "2026-2028",
        "who_owns_it": "Constructive Bio, Medical Research Council (MRC LMB)",
        "opportunity_gap": "Eliminates viral contamination risks in million-liter industrial fermenters while enabling ribosomal synthesis of macrocyclic non-natural drugs.",
        "asi_acceleration": "High - Foundational biological hardware security layer against biological viruses and phages."
    },
    {
        "id": "tech_continuous_exchange_cfps",
        "name": "Continuous-Exchange Cell-Free Protein Synthesis (CECF) Glycolytic Engine",
        "domain": "dom_synthetic_biology",
        "trl": 7,
        "description": "Membrane-separated cell-free protein synthesis platform driven by low-cost commodity maltodextrin/glucose glycolytic ATP regeneration, operating for >72 hours and yielding >15 mg/mL at <$15/g.",
        "physical_bottleneck": "Inorganic phosphate (Pi) accumulation precipitating essential magnesium ions; translation elongation factor inactivation over extended runs.",
        "capital_bottleneck": "High-volume crude extract production at consistent batch-to-batch ribosomal translation efficiencies.",
        "when_mature": "2026-2028",
        "who_owns_it": "Tierra Biosciences, Sutro Biopharma, SwiftScale Biologics",
        "opportunity_gap": "Replaces slow cellular fermentation with rapid cell-free synthesis of toxic, membrane-bound, and non-canonical proteins in hours.",
        "asi_acceleration": "Critical - High-speed physical actuator for autonomous AI scientist experimentation loops."
    },
    {
        "id": "tech_melissa_closed_loop_eclss",
        "name": "MELiSSA 5-Compartment Closed-Loop Bioregenerative Life Support System",
        "domain": "dom_synthetic_biology",
        "trl": 7,
        "description": "Circular life support architecture coupling anaerobic clostridial waste digestion, Rhodospirillum rubrum, nitrifying packed beds, and Limnospira indica photobioreactors to achieve >98% closed-loop metabolic recycling.",
        "physical_bottleneck": "Stoichiometric mismatch between human Respiratory Quotient (RQ ≈ 0.85) and photosynthetic Photosynthetic Quotient (PQ ≈ 1.20) requiring abiotic balancing.",
        "capital_bottleneck": "Spaceflight qualification, long-duration ground-loop pilot plant operation, and microgravity fluid/gas phase separation testing.",
        "when_mature": "2028-2032",
        "who_owns_it": "European Space Agency (ESA), MELiSSA Consortium",
        "opportunity_gap": "Mandatory life-support baseline for permanent Lunar bases, Mars transit Starships, and subterranean civilizational bunkers.",
        "asi_acceleration": "High - Unlocks long-duration biological human survival outside Earth's planetary biosphere."
    },
    {
        "id": "tech_synthetic_cyanobacterial_biocrusts",
        "name": "Synthetic Cyanobacterial-Mycorrhizal Biocrust Inoculant System",
        "domain": "dom_synthetic_biology",
        "trl": 6,
        "description": "Engineered consortia of Microcoleus vaginatus, Nostoc commune, and edited Glomus intraradices forming rapid-acting biological soil crusts (biocrusts) that secrete EPS, fix atmospheric nitrogen, and stabilize sand dunes.",
        "physical_bottleneck": "Extreme hyper-arid soil matric potentials (<-4.0 MPa), intense solar UV radiation, and high wind erosion shear before crust consolidation.",
        "capital_bottleneck": "Large-scale photobioreactor biomass cultivation and drone/aerial liquid spraying deployment across vast desert regions.",
        "when_mature": "2027-2030",
        "who_owns_it": "Academic-industrial consortia (China Academy of Sciences, Desert Research Institute, Soil Carbon Startups)",
        "opportunity_gap": "Rapidly halts desertification and converts marginal hyper-arid lands into productive agricultural or carbon-sequestering biospheres.",
        "asi_acceleration": "Medium - Algorithmic planetary geoengineering and ecological stabilization layer."
    }
]

PREDICTIONS = [
    {
        "id": "pred_c1_formate_protein_parity_2029",
        "claim": "Precision fermentation using electrochemically reduced formate feedstock will achieve <$4.00/kg cost parity with bovine milk protein in commercial 250,000L+ facilities by 2029.",
        "domain": "dom_synthetic_biology",
        "confidence": 0.85,
        "timeframe": "2026-2029",
        "evidence_for": "Formate solubility eliminates gas mass transfer limits; Faradaic efficiency of CO2-to-formate exceeds 90%; Komagataella phaffii yields reach >35 g/L.",
        "evidence_against": "Electricity costs for green hydrogen/formate synthesis remain high in regions without dedicated behind-the-meter nuclear/solar.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2029-12-31",
        "created_at": "2026-10"
    },
    {
        "id": "pred_phage_proof_fermentation_2031",
        "claim": "Over 40% of newly commissioned industrial precision fermentation capacity will utilize codon-compressed (Syn61/Syn57) phage-immune chassis by 2031, eliminating batch contamination losses.",
        "domain": "dom_synthetic_biology",
        "confidence": 0.80,
        "timeframe": "2026-2031",
        "evidence_for": "Syn61Δ3 completely blocks T4/T7/lambda phage replication; industrial phage contamination costs the fermentation sector >$4B annually.",
        "evidence_against": "Growth rate penalties of recoded strains; regulatory hurdles in establishing Generally Recognized as Safe (GRAS) status for novel chassis.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2031-12-31",
        "created_at": "2026-10"
    },
    {
        "id": "pred_esm_denovo_cascade_2028",
        "claim": "The first entirely AI-generated 5-step non-natural catalytic cascade will achieve commercial catalytic efficiency (kcat/Km > 10^5 M^-1 s^-1) for bio-monomer production by 2028.",
        "domain": "dom_synthetic_biology",
        "confidence": 0.78,
        "timeframe": "2026-2028",
        "evidence_for": "ESM-3 and RFdiffusion2 can design functional de novo enzymes with active triads; LigandMPNN optimizes transition-state pockets without natural scaffolds.",
        "evidence_against": "Coordinating intermediate substrate channeling and solvent dynamics between multiple de novo enzymes in a single pot remains difficult.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10"
    },
    {
        "id": "pred_melissa_lunar_deployment_2032",
        "claim": "A continuous 4-compartment MELiSSA-derived bioregenerative life support demonstrator will operate autonomously on a Lunar surface outpost by 2032, recycling >90% of crew metabolic water and oxygen.",
        "domain": "dom_synthetic_biology",
        "confidence": 0.75,
        "timeframe": "2026-2032",
        "evidence_for": "MELiSSA pilot plant ground testing at UAB Barcelona has demonstrated long-term biological loop stability; Limnospira PBR flight tests on ISS validated photokinetics.",
        "evidence_against": "Lunar dust toxicity, partial gravity fluid dynamics, and cosmic radiation impacts on microbial consortium mutation rates.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2032-12-31",
        "created_at": "2026-10"
    }
]

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_otr_kla_limit",
        "constraint_name": "Bioreactor Volumetric Oxygen Transfer Boundary (kLa <= 300 h^-1)",
        "domain": "dom_synthetic_biology",
        "law": "Two-Film Mass Transfer Theory & Van 't Riet Correlation: OTR = kLa * (C* - CL)",
        "current_limit": "kLa ≈ 250 - 350 h^-1 in 100kL vessels before agitation power dissipation (P/V > 5 kW/m³) causes intolerable broth heating.",
        "theoretical_limit": "Thermodynamic heat removal capacity of external cooling jackets: Q_cooling ∝ 1/D.",
        "gap_opportunity": "Shift to non-aerobic or micro-aerophilic pathways, pure oxygen micro-sparging, or liquid formate feedstocks that eliminate high OTR demands."
    },
    {
        "id": "phys_hydrostatic_co2_hypercapnia",
        "constraint_name": "Hydrostatic Head Dissolved pCO2 Desorption Ceiling (pCO2 > 100 mmHg)",
        "domain": "dom_synthetic_biology",
        "law": "Henry's Law & Hydrostatic Fluid Mechanics: P(h) = P0 + ρgh; C*_CO2 = pCO2 * H_cp",
        "current_limit": "Dissolved pCO2 exceeds 100-150 mmHg in vessels taller than 12m, acidifying cytoplasm and halting recombinant translation.",
        "theoretical_limit": "Bubble rise velocity and mass transfer equilibrium limits of CO2 gas stripping in deep liquid columns.",
        "gap_opportunity": "Multi-stage hollow-fiber degassing loops, dynamic headspace pressure fluctuation, and engineered hypercapnia-tolerant fungal strains."
    },
    {
        "id": "phys_shear_dissipation_hyphae",
        "constraint_name": "Turbulent Shear Dissipation Damage Threshold (ε_max > 100 W/kg)",
        "domain": "dom_synthetic_biology",
        "law": "Kolmogorov Microscale of Turbulence: η = (ν³ / ε)^(1/4)",
        "current_limit": "Impeller tip speeds v_tip > 6-8 m/s produce turbulent eddy sizes smaller than fungal hyphae or myocyte cells, causing shear lysis.",
        "theoretical_limit": "Kolmogorov eddy scale reaching cellular dimensions (η ≈ 10-30 μm).",
        "gap_opportunity": "Transition from high-shear radial Rushton turbines to wide-blade axial hydrofoils (Ekato INTERMIG / Lightnin A315) and bubble-column airlift designs."
    },
    {
        "id": "phys_rq_pq_stoichiometric_gap",
        "constraint_name": "Respiratory vs Photosynthetic Quotient Mass Disparity (RQ ≈ 0.85 vs PQ ≈ 1.20)",
        "domain": "dom_synthetic_biology",
        "law": "Stoichiometric Conservation of Matter in Closed Systems: RQ = mol CO2 / mol O2; PQ = mol O2 / mol CO2",
        "current_limit": "Human metabolic RQ (0.85) produces less CO2 than photosynthetic algae/plants demand to regenerate 100% of crew O2 (PQ ≈ 1.20).",
        "theoretical_limit": "Fundamental biochemical stoichiometry of human lipid/carbohydrate oxidation versus plant biomass amino acid/lipid synthesis.",
        "gap_opportunity": "Integrate hybrid physicochemical units (Sabatier catalytic reactor + PEM water electrolysis) to dynamically close the mass balance gap."
    }
]

# Explicit Linkage Mappings
COMPANY_TECH_LINKS = [
    ("comp_evolutionaryscale", "tech_esm3_multimodal_foundation"),
    ("comp_chai_discovery", "tech_boltz_all_atom_diffusion"),
    ("comp_constructive_bio", "tech_syn61_recoded_chassis"),
    ("comp_lanzatech", "tech_c1_gas_formate_bioreactors"),
    ("comp_arzeda", "tech_denovo_theozyme_cascades"),
    ("comp_tierra_biosciences", "tech_continuous_exchange_cfps"),
    ("comp_melissa_consortium", "tech_melissa_closed_loop_eclss"),
]

TECH_DEPENDENCY_LINKS = [
    ("tech_denovo_theozyme_cascades", "tech_boltz_all_atom_diffusion"),
    ("tech_denovo_theozyme_cascades", "tech_esm3_multimodal_foundation"),
    ("tech_continuous_exchange_cfps", "tech_esm3_multimodal_foundation"),
    ("tech_melissa_closed_loop_eclss", "tech_synthetic_cyanobacterial_biocrusts"),
]

PHYSICS_TECH_LINKS = [
    ("phys_otr_kla_limit", "tech_c1_gas_formate_bioreactors"),
    ("phys_hydrostatic_co2_hypercapnia", "tech_c1_gas_formate_bioreactors"),
    ("phys_shear_dissipation_hyphae", "tech_c1_gas_formate_bioreactors"),
    ("phys_rq_pq_stoichiometric_gap", "tech_melissa_closed_loop_eclss"),
]


async def run_ingestion():
    """Execute complete ingestion into KuzuDB."""
    engine = GraphEngine(read_only=False, fallback_on_lock=False)
    await engine.create_schema()
    
    logger.info("Ingesting Domain: %s", DOMAIN_DATA["id"])
    try:
        await engine.add_node("Domain", DOMAIN_DATA)
        logger.info("Successfully added Domain node: %s", DOMAIN_DATA["id"])
    except Exception as e:
        logger.warning("Domain insertion note: %s", e)

    # Ingest Companies
    for comp in COMPANIES:
        try:
            await engine.add_node("Company", comp)
            logger.info("Added Company: %s (%s)", comp["id"], comp["name"])
        except Exception as e:
            logger.warning("Company insertion note (%s): %s", comp["id"], e)

    # Ingest Technologies
    for tech in TECHNOLOGIES:
        try:
            await engine.add_node("Technology", tech)
            logger.info("Added Technology: %s (%s)", tech["id"], tech["name"])
        except Exception as e:
            logger.warning("Technology insertion note (%s): %s", tech["id"], e)

    # Ingest Predictions
    for pred in PREDICTIONS:
        try:
            await engine.add_node("Prediction", pred)
            logger.info("Added Prediction: %s", pred["id"])
        except Exception as e:
            logger.warning("Prediction insertion note (%s): %s", pred["id"], e)

    # Ingest Physics Constraints
    for phys in PHYSICS_CONSTRAINTS:
        try:
            await engine.add_node("PhysicsConstraint", phys)
            logger.info("Added PhysicsConstraint: %s", phys["id"])
        except Exception as e:
            logger.warning("PhysicsConstraint insertion note (%s): %s", phys["id"], e)

    # Ingest Relationships
    # 1. Tech in Domain
    for tech in TECHNOLOGIES:
        try:
            await engine.add_relationship("Technology", tech["id"], "TECH_IN_DOMAIN", "Domain", DOMAIN_DATA["id"])
        except Exception as e:
            logger.warning("TECH_IN_DOMAIN error (%s): %s", tech["id"], e)

    # 2. Comp in Domain
    for comp in COMPANIES:
        try:
            await engine.add_relationship("Company", comp["id"], "COMP_IN_DOMAIN", "Domain", DOMAIN_DATA["id"])
        except Exception as e:
            logger.warning("COMP_IN_DOMAIN error (%s): %s", comp["id"], e)

    # 3. Pred in Domain
    for pred in PREDICTIONS:
        try:
            await engine.add_relationship("Prediction", pred["id"], "PRED_IN_DOMAIN", "Domain", DOMAIN_DATA["id"])
        except Exception as e:
            logger.warning("PRED_IN_DOMAIN error (%s): %s", pred["id"], e)

    # 4. Comp builds Tech
    for comp_id, tech_id in COMPANY_TECH_LINKS:
        try:
            await engine.add_relationship("Company", comp_id, "COMP_BUILDS_TECH", "Technology", tech_id)
        except Exception as e:
            logger.warning("COMP_BUILDS_TECH error (%s -> %s): %s", comp_id, tech_id, e)

    # 5. Tech depends on Tech
    for t1, t2 in TECH_DEPENDENCY_LINKS:
        try:
            await engine.add_relationship("Technology", t1, "DEPENDS_ON", "Technology", t2)
        except Exception as e:
            logger.warning("DEPENDS_ON error (%s -> %s): %s", t1, t2, e)

    # 6. Constrains (PhysicsConstraint -> Technology)
    for p_id, t_id in PHYSICS_TECH_LINKS:
        try:
            await engine.add_relationship("PhysicsConstraint", p_id, "CONSTRAINS", "Technology", t_id)
        except Exception as e:
            logger.warning("CONSTRAINS error (%s -> %s): %s", p_id, t_id, e)

    engine.close()
    logger.info("Ingestion completed successfully.")


if __name__ == "__main__":
    asyncio.run(run_ingestion())
