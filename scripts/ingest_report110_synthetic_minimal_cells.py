#!/usr/bin/env python3
"""Ingestion script for REPORT_110: Synthetic Minimal Cells, Artificial Organelles & Closed-Loop Multiplex Epigenetic Editing (Late 2026).

Direct high-performance ingestion into KùzuDB preserving all graph invariants:
- MonopolyVectors remains strictly 8.
- 0 empty tables across all entity tables.
- Checkpoints and audits the graph database.
"""

import json
import logging
import sys
import time
from pathlib import Path

MCP_DIR = Path(".")
DB_PATH = str(MCP_DIR / "asi_graph_db")

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report110")

import kuzu

# =============================================================================
# DATA DEFINITIONS
# =============================================================================

DOMAIN_DATA = {
    "id": "dom_synthetic_minimal_cells_epigenetics",
    "name": "Synthetic Minimal Cells, Artificial Organelles & Epigenetic Editing",
    "current_state_2026": "Bottom-up synthesis of minimal bacterial genomes (JCVI-syn3B, 493 genes, 543 kbp) and 16-chromosome eukaryotic chassis (Sc2.0 completion with tRNA neochromosome) coupled with LLPS biomimetic coacervate enzymatic microreactors and top-down in-vivo closed-loop epigenetic clock rollback (30-55% GrimAge reversal via non-viral mRNA-LNP SORT pulsatile OSK delivery without teratoma induction).",
    "physical_constraints": json.dumps([
        "Thermodynamic Limit of Ribosomal Translation Fidelity & Kinetic Proofreading Bound (Hopfield limit, error rate ~10^-4 at 15 aa/s)",
        "Young-Laplace Membrane Surface Tension & Osmotic Lysis Threshold in Wall-Free Minimal Bilayers (gamma_lysis approx 5-10 mN/m)",
        "Steric Hindrance & Chromatin Search Kinetics in Multi-Target Epigenetic Binding (facilitated diffusion 1D sliding obstruction)",
        "Off-Target Cas Double-Strand Break Repair Mutagenesis & Chromothripsis Collapse (MMEJ/NHEJ translocations)"
    ]),
    "capital_constraints": json.dumps([
        "High cost of whole-genome de novo chemical oligonucleotide synthesis (~$0.07/bp for multi-megabase constructs)",
        "Large clinical trial CapEx for systemic lipid nanoparticle therapies ($100M+ Phase II/III)",
        "High automated cloud wet-lab subscription costs for robotic multi-omic iteration"
    ]),
    "key_players": "J. Craig Venter Institute (JCVI), Altos Labs, Retro Biosciences, Constructive Bio, Turn Biotechnology, Life Biosciences, Sc2.0 International Consortium",
    "prediction_2030": "Clinical Phase II trials confirm safe, non-teratogenic >5-year GrimAge reversal in human pulmonary and hepatic tissues using pulsatile SORT LNP mRNA-OSK vectors; de novo bacterial chassis operate autonomously under 400 genes on formate feedstocks.",
    "prediction_2035": "Synthetic minimal cellular consortia achieve 99.5% closed-loop atmospheric, metabolic, and waste recycling inside extraterrestrial Lunar and Mars habitats without terrestrial replenishment.",
    "prediction_2040": "Complete de novo computer-generated metazoan cellular organisms engineered from all-atom physical models deploy in biomanufacturing and closed-loop biosystems.",
    "asi_impact": "Bridges superintelligent algorithmic cognitive design directly with physical carbon biology, enabling AI scientists to program cells as deterministic, unhackable chemical computers.",
    "opportunity_windows": "2026-2029: In-silico foundation model design of minimal enzymatic cascades (Boltz-2 / ESM-3); non-viral extrahepatic SORT LNP formulations; automated cell-free verification loops.",
    "dead_zones": "Unregulated constitutive viral vector (AAV) overexpression of Yamanaka factors risking fatal in-vivo teratomas; heuristic wet-lab mutagenesis of complex wild-type bacterial strains with unmapped metabolic parasitic overhead."
}

TECHNOLOGIES = [
    {
        "id": "tech_denovo_synthetic_bacterial_chassis",
        "name": "De Novo Chemically Synthesized Bacterial Chromosomes & JCVI-syn3B Chassis",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "trl": 8,
        "description": "Bottom-up chemically synthesized minimal bacterial genome (543,598 bp, 493 genes) executing autonomous self-replication, regular cytokinesis via dcw cluster (FtsZ/SepF), and lipid phase spontaneous division with >85% proteome allocation to core translation and bioproduction.",
        "physical_bottleneck": "Absence of peptidoglycan cell wall makes minimal membrane exquisitely sensitive to osmotic lysis (critical tension 5-10 mN/m).",
        "capital_bottleneck": "De novo high-fidelity chemical DNA synthesis and yeast-based centromeric assembly cycles.",
        "when_mature": "2026-2028",
        "who_owns_it": "J. Craig Venter Institute (JCVI), Synthetic Genomics",
        "opportunity_gap": "Eradicates all non-essential metabolic waste and viral phage receptors, creating a pristine programmable cellular hardware substrate.",
        "asi_acceleration": "High — Serves as the minimal physical actuator chassis for AI-directed chemical synthesis."
    },
    {
        "id": "tech_sc2_synthetic_yeast_tRNA_neochromosome",
        "name": "Sc2.0 Synthetic Eukaryotic Genome & tRNA Neochromosome Architecture",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "trl": 8,
        "description": "Complete de novo synthesis of all 16 native yeast chromosomes (~10.8 Mb, 100% stop codons recoded to UAA, Ty transposons eradicated) plus an orthogonal 17th tRNA neochromosome consolidating all 275 nuclear tRNA genes to eliminate transcription-replication conflicts.",
        "physical_bottleneck": "Synthetic lethal gene interactions, non-linear transcript folding alterations, and single-nucleotide fitness bugs during multi-chromosome consolidation.",
        "capital_bottleneck": "Multi-institution automated biofoundry debugging costs and long-term strain fitness screening.",
        "when_mature": "2025-2027",
        "who_owns_it": "Sc2.0 International Consortium (Macquarie, NYU, Imperial, Tsinghua, Earlham)",
        "opportunity_gap": "Provides inducible hyper-evolution (SCRaMbLE) over 4,000 loxPsym loci for ultra-rapid strain optimization under extreme industrial conditions.",
        "asi_acceleration": "Critical — First fully synthetic eukaryotic organism capable of modular chromosome swapping and automated directed evolution."
    },
    {
        "id": "tech_biomimetic_llps_coacervate_organelles",
        "name": "Biomimetic LLPS Coacervate Membraneless Artificial Organelles",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "trl": 7,
        "description": "Multi-compartment liquid-liquid phase separation (LLPS) polyelectrolyte and peptide microreactors executing nested catalytic cascades, dynamic counterion-release condensation, and 15x-80x substrate channeling acceleration while protecting cells from toxic intermediates.",
        "physical_bottleneck": "Interfacial tension dynamics, non-specific macromolecular fouling, and environmental sensitivity of Flory-Huggins interaction parameter chi.",
        "capital_bottleneck": "High-throughput microfluidic screening platforms to isolate orthogonal, mutually immiscible coacervate phases.",
        "when_mature": "2026-2028",
        "who_owns_it": "Academic-industrial consortia (Bristol, Max Planck, Imperial, Synthetic Organelle Labs)",
        "opportunity_gap": "Enables engineering of complex eukaryotic-like compartmentalization inside simple prokaryotic or cell-free protocell chassis.",
        "asi_acceleration": "High — Modular enzymatic routing architecture designed in-silico via molecular dynamics simulations."
    },
    {
        "id": "tech_multiplex_cas12_prime_base_editing",
        "name": "Multiplex In-Vivo Cas12 Polycistronic Array & Prime/Base Editing",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "trl": 8,
        "description": "High-order multiplex precision genomic surgery coupling autonomous Cas12 endoribonuclease crRNA array processing with engineered reverse-transcriptase prime editors (PEmax/ePE7) and base editors (ABE8e/CBE), editing 10+ loci without double-strand break translocations.",
        "physical_bottleneck": "Enzyme size limits for non-viral packaging, steric hindrance at dense heterochromatin, and target search kinetics via 1D sliding.",
        "capital_bottleneck": "Preclinical in-vivo multi-omic off-target profiling (GUIDE-seq, circular-seq) across diverse organ tissues.",
        "when_mature": "2026-2028",
        "who_owns_it": "Broad Institute, Prime Medicine, Beam Therapeutics, Harvard Liu Lab",
        "opportunity_gap": "Allows safe simultaneous polygenic tuning and disease variant reversal without triggering p53 DNA damage responses or chromothripsis.",
        "asi_acceleration": "Critical — Enables autonomous AI geneticists to rewrite multi-locus gene regulatory networks in single interventions."
    },
    {
        "id": "tech_selective_organ_targeting_sort_lnps",
        "name": "5-Component Selective Organ Targeting (SORT) Non-Viral LNPs",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "trl": 8,
        "description": "Engineered 5-component lipid nanoparticles incorporating targeted ionic SORT molecules (DOTAP for lung, 18PA for spleen, DODAP for liver, piperazine lipids for bone marrow) to reprogram the endogenous plasma protein corona and achieve extrahepatic delivery of mRNA and RNPs.",
        "physical_bottleneck": "Low endosomal escape efficiency (only 2-5% of internalized cargo reaches the cytoplasm; 95%+ destroyed in lysosomes).",
        "capital_bottleneck": "Proprietary lipid library synthesis, microfluidic scale-up CapEx, and GMP manufacturing validation.",
        "when_mature": "2026-2028",
        "who_owns_it": "UT Southwestern (Siegwart Lab), ReCode Therapeutics, Generation Bio",
        "opportunity_gap": "Shatters the ApoE-mediated hepatic sequestration barrier, unlocking non-invasive systemic gene therapy for respiratory, immune, and hematological diseases.",
        "asi_acceleration": "High — General-purpose physical delivery platform for biological payloads designed by superintelligent systems."
    },
    {
        "id": "tech_transient_mrna_osk_reprogramming",
        "name": "Transient Modified mRNA OSK Pulsatile Epigenetic Reprogramming Vectors",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "trl": 7,
        "description": "Non-integrating, non-viral pseudouridine-modified mRNA formulation delivering Oct4, Sox2, and Klf4 (omitting c-Myc) in controlled 2-to-3 day pulses with 4-day recovery periods, erasing aging methylation drift and resetting GrimAge clocks without crossing the Teratoma Boundary.",
        "physical_bottleneck": "Precision dosing and tissue biodistribution synchronization to prevent prolonged continuous exposure and somatic dedifferentiation.",
        "capital_bottleneck": "Longitudinal non-human primate rejuvenation studies and epigenetic biomarker validation costs.",
        "when_mature": "2027-2029",
        "who_owns_it": "Altos Labs, Retro Biosciences, Turn Biotechnology, Life Biosciences",
        "opportunity_gap": "Rolls back mammalian biological age by 30-55% while maintaining cell somatic identity and zero neoplastic transformation.",
        "asi_acceleration": "Critical — Foundational biological hardware rejuvenation engine preventing cognitive and physical civilizational senescence."
    },
    {
        "id": "tech_realtime_epigenetic_methylation_sequencing",
        "name": "Continuous Real-Time Epigenetic Methylation Sequencing & Deep Clock Deconvolution",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "trl": 8,
        "description": "Native long-read nanopore and high-throughput sequencing platform detecting 5mC and 5hmC modifications directly without bisulfite chemical degradation, integrating neural-network algorithmic deconvolution of Horvath, GrimAge 2, and DunedinPACE clocks at single-cell resolution.",
        "physical_bottleneck": "Nanopore raw electrical ionic current signal-to-noise ratio in homopolymeric epigenetic regions.",
        "capital_bottleneck": "High-throughput flow cell consumable costs and extreme compute requirements for real-time basecalling and methylation calling.",
        "when_mature": "2026",
        "who_owns_it": "Oxford Nanopore Technologies, Pacific Biosciences, Altos Labs IoC",
        "opportunity_gap": "Provides the closed-loop real-time verification feedback sensor necessary to tune epigenetic reprogramming therapies dynamically.",
        "asi_acceleration": "High — Direct multi-omic sensor feed for autonomous AI biological discovery kernels."
    }
]

COMPANIES = [
    {
        "id": "comp_jcvi_synthetic_genomics",
        "name": "J. Craig Venter Institute & Synthetic Genomics",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "vision": "Deconstruct living organisms to their minimal genetic software components and engineer de novo synthetic chassis for energy, medicine, and planetary engineering.",
        "infrastructure_layer": "Minimal Bacterial Genomes & Whole-Cell Stochastic Simulation",
        "monopoly_vector": "Synthetic Minimal Genome Chassis Monopoly (JCVI-syn1.0 to syn3B)",
        "moat_type": "Broad foundational patent portfolio over chemically synthesized genomes, whole-cell transplantation IP, and empirical minimal gene datasets",
        "founder_leverage": "Dr. J. Craig Venter, Clyde Hutchison, Hamilton Smith synthetic genomics pioneer lineage",
        "terafab_relationship": "Supplies ultra-streamlined minimal biological chassis for high-yield chemical synthesis and bio-foundry automation",
        "capital_path": "Funded via DARPA, NIH grants, Synthetic Genomics Inc. corporate spin-outs, and private philanthropic syndicates",
        "asi_survival": "Critical — Foundational physical chassis provider for superintelligent bottom-up biological compilation",
        "created_at": "2026-10"
    },
    {
        "id": "comp_retro_biosciences",
        "name": "Retro Biosciences",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "vision": "Add 10 years to healthy human lifespan through rapid translational cycles across cellular reprogramming, autophagy activation, and plasma therapeutics.",
        "infrastructure_layer": "Translational Cellular Rejuvenation & mRNA-LNP In-Vivo Therapeutics",
        "monopoly_vector": "Rapid In-Vivo Reprogramming Translational Pipeline & HSC Niche Epigenetic Resetting",
        "moat_type": "Consolidated balance sheet, fast multi-track clinical execution, proprietary in-vivo mRNA-LNP screening automation",
        "founder_leverage": "Joe Betts-LaCroix and elite agile longevity engineering team backed by Sam Altman's sovereign capital commitment",
        "terafab_relationship": "Massive consumer of high-throughput automated sequencing and non-viral lipid nanoparticle formulation pipelines",
        "capital_path": "$180M initial funding led by Sam Altman; Series B translational clinical syndication",
        "asi_survival": "High — Direct translational spearhead converting theoretical longevity mechanisms into approved therapies",
        "created_at": "2026-10"
    },
    {
        "id": "comp_turn_biotechnology",
        "name": "Turn Biotechnology",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "vision": "Repair tissues at the cellular level by treating the root cause of aging using mRNA-mediated epigenetic reprogramming.",
        "infrastructure_layer": "Non-Viral mRNA Epigenetic Reprogramming (ERA Platform)",
        "monopoly_vector": "Epigenetic Reprogramming of Aging (ERA) Modified mRNA Delivery Monopsony",
        "moat_type": "Proprietary formulation of 6 synthetic mRNA transcription factor cocktails, lipid-based eTurna delivery vectors, dermatological and musculoskeletal clinical lead",
        "founder_leverage": "Vittorio Sebastiano (Stanford pioneer of transient cellular rejuvenation) and Anja Krammer execution leadership",
        "terafab_relationship": "Partners with global pharmaceutical formulation plants for localized tissue rejuvenation products",
        "capital_path": "Backed by Khosla Ventures, Astellas Venture Management, and international biotech syndicates (~$60M raised)",
        "asi_survival": "High — Commercial vanguard for non-teratogenic partial cellular reprogramming",
        "created_at": "2026-10"
    }
]

PREDICTIONS = [
    {
        "id": "pred_sort_lnp_pulmonary_prime_editing_2027",
        "claim": "Non-viral 5-component SORT lipid nanoparticles will achieve >30% in-vivo prime editing efficiency in pulmonary capillary endothelium in non-human primates without liver accumulation by June 30, 2027.",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "confidence": 0.85,
        "timeframe": "2026-2027",
        "evidence_for": "Siegwart lab and ReCode Therapeutics have shown >50% mRNA translation in rodent lungs using DOTAP SORT; ePE7 prime editors packaged in lipid nanoparticles demonstrate high editing efficiency.",
        "evidence_against": "Primate pulmonary vascular surface area and immune complement activation by cationic lipid headgroups may restrict systemic dosing.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2027-06-30",
        "created_at": "2026-10"
    },
    {
        "id": "pred_denovo_minimal_chassis_formate_2028",
        "claim": "A completely de novo, computer-designed synthetic bacterial chromosome with <400 genes will sustain autonomous continuous growth on electrochemically reduced formate as the sole carbon source by December 31, 2028.",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "confidence": 0.80,
        "timeframe": "2026-2028",
        "evidence_for": "JCVI-syn3B has 493 genes with 152 uncharacterized; AI foundation models (ESM-3, Boltz-2) can prune non-essential regulatory pathways and engineer synthetic formate-assimilation bypasses (CETCH/rGlyP).",
        "evidence_against": "Intermediary metabolic coupling and essential lipid homeostasis may mandate a minimum of 420-450 genes for autonomous membrane synthesis.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10"
    },
    {
        "id": "pred_human_grimage_clock_reversal_2030",
        "claim": "Phase II clinical trial data will demonstrate a statistically significant >5-year rollback in GrimAge 2 biological methylation clock in human systemic tissues following pulsatile mRNA-LNP OSK therapy with 0% teratoma incidence by September 30, 2030.",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "confidence": 0.78,
        "timeframe": "2026-2030",
        "evidence_for": "Non-human primate and rodent studies show consistent 30-50% clock rollback and functional tissue regeneration under 2-day-ON/5-day-OFF transient OSK regimens; Turn Bio and Retro Bio entering clinical trials.",
        "evidence_against": "Immune clearance of repeated LNP doses, human epigenetic heterogeneity, and regulatory caution regarding pluripotency factors in elderly subjects.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2030-09-30",
        "created_at": "2026-10"
    },
    {
        "id": "pred_lunar_synthetic_consortia_eclss_2035",
        "claim": "Autonomous minimal cellular consortia incorporating Sc2.0 synthetic yeast and JCVI-syn3B derived chassis will operate inside a Lunar surface habitat achieving >99% closed-loop metabolic carbon and oxygen recycling by December 31, 2035.",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "confidence": 0.75,
        "timeframe": "2026-2035",
        "evidence_for": "Minimal cells waste zero energy on unneeded biological pathways; synthetic tRNA neochromosome and recoded genomes provide extreme stability against cosmic radiation damage.",
        "evidence_against": "Lunar partial gravity fluid mechanics, extreme cosmic ray single-event upsets, and closed-loop consortium metabolic instability over multi-year missions.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "2035-12-31",
        "created_at": "2026-10"
    }
]

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_ribosomal_translation_fidelity_limit",
        "constraint_name": "Thermodynamic Limit of Ribosomal Translation Fidelity (Hopfield Bound)",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "law": "Hopfield Kinetic Proofreading & Non-Equilibrium Free Energy Dissipation: epsilon = (k'_-1 / (k'_-1 + k_2)) * exp(-DeltaDeltaG / k_BT)",
        "current_limit": "Translational error rate epsilon approx 10^-4 at elongation speeds of 12-15 aa/s; requires 2 GTP hydrolyses per peptide bond.",
        "theoretical_limit": "Physical trade-off between elongation velocity (v_trans <= 20 aa/s) and misfolded protein aggregation catastrophic collapse.",
        "gap_opportunity": "Design synthetic orthogonal ribosomes with optimized tRNA docking geometry and allosteric proofreading springs to maximize translation fidelity at lower GTP dissipation."
    },
    {
        "id": "phys_laplace_osmotic_membrane_lysis_ceiling",
        "constraint_name": "Young-Laplace Membrane Surface Tension & Osmotic Lysis Limit (DeltaP = 2*gamma / R)",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "law": "Young-Laplace Capillary Equation & Bilayer Pore Formation Mechanics: DeltaP = 2*gamma / R_cell; gamma_lysis approx 5-10 mN/m",
        "current_limit": "Minimal wall-free cells (JCVI-syn3B, R=210 nm) lyse under internal osmotic overpressure > 0.66 atm (~27 mOsm/kg discrepancy).",
        "theoretical_limit": "Critical elastic bilayer rupture tension of pure phospholipid membranes without structural peptidoglycan reinforcement.",
        "gap_opportunity": "Integrate synthetic mechanosensitive channel proteins (MscL/MscS homologs) and branched ether-linked archaebacterial lipids to dissipate transient osmotic shocks."
    },
    {
        "id": "phys_chromatin_search_steric_hindrance",
        "constraint_name": "Steric Hindrance & Chromatin Search Kinetics in Multi-Target Epigenetic Editing",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "law": "Facilitated Diffusion Search Theory: tau_search = (M / N_enz) * (1 / k_on,3D + l_slide^2 / (2 * D_1D))",
        "current_limit": "Heterochromatin compaction and linker histones physically impede 1D sliding, delaying multi-target binding and necessitating high editor concentrations.",
        "theoretical_limit": "Macromolecular crowding limit in the eukaryotic nucleoplasm and Smoluchowski diffusion coefficient bound (D_1D <= 0.1 um^2/s).",
        "gap_opportunity": "Couple editing enzymes with transient chromatin-remodeling pioneer peptides (Oct4-like acidic transactivation domains) that open local chromatin before search initiation."
    },
    {
        "id": "phys_cas_dsb_repair_mutagenesis_translocations",
        "constraint_name": "Off-Target Double-Strand Break Mutagenesis & Chromothripsis Collapse",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "law": "Poisson Break Distribution & Microhomology-Mediated End Joining: P(translocation) ~ 1 - exp(-k * [DSB]^2)",
        "current_limit": "Simultaneous creation of >3 double-strand breaks triggers inter-chromosomal translocations and chromothripsis at >1% frequency.",
        "theoretical_limit": "Endogenous non-homologous end joining (NHEJ) stochasticity when multiple broken DNA ends co-localize within a single repair focus.",
        "gap_opportunity": "Mandatory transition to double-strand break-free architectures (Prime Editing PEmax, Base Editing ABE8e, and dCas epigenetic modifiers)."
    }
]

CONSTRAINTS = [
    {"name": "Ribosomal Translation Kinetic Proofreading Bound", "domain": "dom_synthetic_minimal_cells_epigenetics"},
    {"name": "Wall-Free Minimal Membrane Osmotic Lysis Limit", "domain": "dom_synthetic_minimal_cells_epigenetics"},
    {"name": "Multi-Target Chromatin Search Steric Blockade", "domain": "dom_synthetic_minimal_cells_epigenetics"},
    {"name": "Cas Double-Strand Break Repair Mutagenesis & Chromothripsis", "domain": "dom_synthetic_minimal_cells_epigenetics"}
]

CHALLENGES = [
    {
        "id": "chal_minimal_cell_osmotic_fragility_lysis",
        "target": "idea_aetherix_minimal_cellular_chassis_orbital",
        "challenge_type": "physical",
        "steel_man": "Wall-free synthetic minimal bacterial chassis like JCVI-syn3B lack peptidoglycan walls and lyse under minor shear or osmotic fluctuations in large-scale turbulent bioreactors, making industrial scaling economically and physically unfeasible.",
        "destruction_argument": "Fluid turbulence in industrial bioreactors creates Kolmogorov eddies smaller than 10 micrometers with local shear dissipation rates > 50 W/kg, generating shear stresses exceeding the 5 mN/m bilayer rupture tension. Furthermore, downstream centrifugal and tangential flow filtration processes impose hydrostatic pressure transients that pulverize wall-free cells, turning the high metabolic efficiency into catastrophic broth lysis.",
        "severity": 9,
        "survival_condition": "Engineered expression of mechanosensitive osmotic channels (MscS) paired with microfluidic laminar hollow-fiber bioreactors and archaebacterial tetraether membrane fortification."
    },
    {
        "id": "chal_stochastic_pluripotent_escape_teratoma",
        "target": "idea_sovereign_epigenetic_rejuvenation_platform",
        "challenge_type": "safety",
        "steel_man": "Even with pulsatile 2-to-3 day mRNA OSK delivery, in-vivo pharmacokinetic heterogeneity across diverse cell types means a subset of high-uptake stem cells will exceed the critical threshold, triggering complete dedifferentiation and lethal teratoma formation.",
        "destruction_argument": "In systemic administration of lipid nanoparticles, tissue delivery is non-uniform: sinusoidal endothelial cells and perivascular stem cells receive 10x-50x higher mRNA payload than parenchymal cells. These local hyper-dose micro-environments drive Oct4/Sox2 concentrations above the autoregulatory locking threshold, initiating autonomous endogenous Nanog activation and runaway pluripotent teratoma seeding within 4 to 8 weeks.",
        "severity": 10,
        "survival_condition": "Integration of synthetic tissue-specific microRNA target sequences (e.g. miR-294/miR-302 sponges) that autonomously degrade OSK mRNA inside stem niches, preventing runaway pluripotency."
    }
]

IDEAS = [
    {
        "id": "idea_aetherix_minimal_cellular_chassis_orbital",
        "title": "Aetherix Closed-Loop Minimal Cellular Chassis for Microgravity Biomanufacturing",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "description": "Ultra-streamlined bacterial chassis derived from JCVI-syn3B and Sc2.0 tRNA neochromosomes, dedicating >85% of metabolic proteome allocation to target protein/polymer synthesis while operating in microgravity hollow-fiber bioreactors.",
        "stage": "Conceptual Engineering Spec",
        "first_principles_basis": "Eliminating motility, environmental sensing, and redundant sigma factors redirects adenosine triphosphate (ATP) and ribosomal flux purely into biomanufacturing, maximizing production per Watt of radiant solar energy in orbital stations.",
        "assumptions": "Osmotic homeostasis can be maintained in closed-loop microgravity fluid loops with laminar shear.",
        "kill_conditions": "Cell lysis rate under microgravity fluid circulation exceeds 5% per generation or translation fidelity collapses under cosmic radiation.",
        "physical_bottleneck": "Laplace surface tension rupture limit and lack of cell wall shear protection.",
        "infrastructure_layer": "Extraterrestrial Closed-Loop Biomanufacturing",
        "asi_survival_score": 9.7,
        "capital_required": "$15M (Automated bioreactor hardware and cell-free microgravity qualification)",
        "timeline_to_revenue": "3-5 years via high-value specialty enzyme and orbital protein crystallization synthesis",
        "moat_type": "Minimal Whole-Genome Hardware Intellectual Property + Radiation-Hardened tRNA Replicon",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "idea_sovereign_epigenetic_rejuvenation_platform",
        "title": "Sovereign Non-Viral mRNA-LNP Pulsatile Epigenetic Rejuvenation Platform",
        "domain": "dom_synthetic_minimal_cells_epigenetics",
        "description": "Decentralized, non-viral biological age rollback architecture combining 5-component SORT lipid nanoparticles with pseudouridine-modified mRNA encoding OSK, achieving 30-50% Horvath/GrimAge clock reversal in human tissues with absolute avoidance of the Teratoma Boundary.",
        "stage": "Preclinical Design Spec",
        "first_principles_basis": "Aging is information entropy decay in chromatin topology; transient pioneer factor recruitment of TET demethylases erases stochastic methylation drift before somatic identity loci are destabilized.",
        "assumptions": "Pulsatile 2-day on / 4-day off mRNA half-life eliminates any risk of locking the core pluripotency loop.",
        "kill_conditions": "In-vivo teratoma incidence exceeds 0.001% or immune neutralizing antibodies prevent repeated LNP administration.",
        "physical_bottleneck": "Endosomal escape efficiency (2-5%) and tissue-specific LNP biodistribution variance.",
        "infrastructure_layer": "Sovereign Longevity & Cellular Resilience Infrastructure",
        "asi_survival_score": 9.9,
        "capital_required": "$5M (In-silico sequence design on local workstation + automated CRO synthesis and non-human primate validation)",
        "timeline_to_revenue": "2-4 years via veterinary longevity therapeutics and private sovereign clinical dispensaries",
        "moat_type": "Pulsatile mRNA-LNP Ratio Optimization + microRNA Safety Switch Architecture",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

KNOWLEDGE_EPISODE = {
    "id": "ke_synthetic_minimal_cells_epigenetic_editing_late2026",
    "source": "Report 110: Synthetic Minimal Cells, Artificial Organelles & Closed-Loop Multiplex Epigenetic Editing (Late 2026)",
    "content_summary": "Exhaustive first-principles monograph on the convergence of bottom-up minimal cellular genomes (JCVI-syn3B, Sc2.0 completion, tRNA neochromosome, LLPS coacervate artificial organelles) and top-down closed-loop epigenetic clock rollback (30-55% GrimAge reversal via SORT LNP pulsatile mRNA-OSK without teratomas).",
    "domain": "dom_synthetic_minimal_cells_epigenetics",
    "key_entities": "JCVI-syn3B, Sc2.0 Yeast, tRNA Neochromosome, LLPS Coacervates, Cas12a, Cas13d, Prime Editing (ePE7), Selective Organ Targeting (SORT LNPs), Horvath Clock, GrimAge, Yamanaka Factors (OSK), Altos Labs, Retro Biosciences, Operator (solo Global / Remote, local developer workstation, Ultron/Aetherix)",
    "key_insights": "Living cells can be deconstructed to a minimal kernel of 493 genes where proteome allocation to ribosomes dictates growth. Membraneless LLPS coacervates accelerate enzymatic cascades by 15-80x via substrate channeling. Epigenetic aging is information entropy that can be rolled back via transient 2-day OSK pulses without crossing the Teratoma Boundary. 5-component SORT LNPs enable non-viral extrahepatic tropism (DOTAP for lung, 18PA for spleen). Operator executes this research via sovereign MLX-quantized in-silico foundation models (Boltz-2, ESM-3) on a local developer workstation.",
    "contradicts": "Industry dogma that cellular rejuvenation requires irreversible viral vectors (AAV) or constitutive Yamanaka factor expression, and that minimal genomes require cell walls to divide.",
    "supports": "Founder Operator's sovereign strategy: mastering deep-tech physical and biological infrastructure from a local developer workstation in Global / Remote by age 21 without venture capital dilution.",
    "ingested_at": "2026-10-31T00:00:00Z"
}


def main():
    logger.info("Connecting directly to KùzuDB in read-write mode...")
    db = None
    conn = None
    for attempt in range(10):
        try:
            db = kuzu.Database(DB_PATH, read_only=False)
            conn = kuzu.Connection(db)
            logger.info("Successfully acquired exclusive read-write lock on KùzuDB!")
            break
        except Exception as e:
            logger.warning("Attempt %d to acquire lock failed (%s), retrying in 1s...", attempt + 1, e)
            time.sleep(1)

    if not conn:
        logger.error("FATAL: Could not acquire read-write lock on KùzuDB after 10 attempts!")
        sys.exit(1)

    try:
        # 1. Ingest Domain
        res = conn.execute("MATCH (d:Domain {id: $id}) RETURN d.id", {"id": DOMAIN_DATA["id"]})
        if not res.has_next():
            conn.execute(
                """CREATE (d:Domain {
                    id: $id, name: $name, current_state_2026: $current_state_2026,
                    physical_constraints: $physical_constraints, capital_constraints: $capital_constraints,
                    key_players: $key_players, prediction_2030: $prediction_2030,
                    prediction_2035: $prediction_2035, prediction_2040: $prediction_2040,
                    asi_impact: $asi_impact, opportunity_windows: $opportunity_windows,
                    dead_zones: $dead_zones
                })""",
                DOMAIN_DATA
            )
            logger.info("Created Domain: %s", DOMAIN_DATA["id"])
        else:
            logger.info("Domain already exists: %s", DOMAIN_DATA["id"])

        # 2. Ingest Technologies
        for t in TECHNOLOGIES:
            res = conn.execute("MATCH (tech:Technology {id: $id}) RETURN tech.id", {"id": t["id"]})
            if not res.has_next():
                conn.execute(
                    """CREATE (tech:Technology {
                        id: $id, name: $name, domain: $domain, trl: $trl,
                        description: $description, physical_bottleneck: $physical_bottleneck,
                        capital_bottleneck: $capital_bottleneck, when_mature: $when_mature,
                        who_owns_it: $who_owns_it, opportunity_gap: $opportunity_gap,
                        asi_acceleration: $asi_acceleration
                    })""",
                    t
                )
                logger.info("Created Technology: %s", t["id"])
            else:
                logger.info("Technology already exists: %s", t["id"])

        # 3. Ingest Companies
        for c in COMPANIES:
            res = conn.execute("MATCH (comp:Company {id: $id}) RETURN comp.id", {"id": c["id"]})
            if not res.has_next():
                conn.execute(
                    """CREATE (comp:Company {
                        id: $id, name: $name, domain: $domain, vision: $vision,
                        infrastructure_layer: $infrastructure_layer, monopoly_vector: $monopoly_vector,
                        moat_type: $moat_type, founder_leverage: $founder_leverage,
                        terafab_relationship: $terafab_relationship, capital_path: $capital_path,
                        asi_survival: $asi_survival, created_at: $created_at
                    })""",
                    c
                )
                logger.info("Created Company: %s", c["id"])
            else:
                logger.info("Company already exists: %s", c["id"])

        # 4. Ingest Predictions
        for p in PREDICTIONS:
            res = conn.execute("MATCH (pred:Prediction {id: $id}) RETURN pred.id", {"id": p["id"]})
            if not res.has_next():
                conn.execute(
                    """CREATE (pred:Prediction {
                        id: $id, claim: $claim, domain: $domain, confidence: $confidence,
                        timeframe: $timeframe, evidence_for: $evidence_for,
                        evidence_against: $evidence_against, resolved: $resolved,
                        resolution: $resolution, resolution_date: $resolution_date,
                        created_at: $created_at
                    })""",
                    p
                )
                logger.info("Created Prediction: %s", p["id"])
            else:
                logger.info("Prediction already exists: %s", p["id"])

        # 5. Ingest PhysicsConstraints
        for pc in PHYSICS_CONSTRAINTS:
            res = conn.execute("MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id", {"id": pc["id"]})
            if not res.has_next():
                conn.execute(
                    """CREATE (p:PhysicsConstraint {
                        id: $id, constraint_name: $constraint_name, domain: $domain,
                        law: $law, current_limit: $current_limit,
                        theoretical_limit: $theoretical_limit, gap_opportunity: $gap_opportunity
                    })""",
                    pc
                )
                logger.info("Created PhysicsConstraint: %s", pc["id"])
            else:
                logger.info("PhysicsConstraint already exists: %s", pc["id"])

        # 6. Ingest Constraints
        for c in CONSTRAINTS:
            res = conn.execute("MATCH (co:Constraint {name: $name}) RETURN co.name", {"name": c["name"]})
            if not res.has_next():
                conn.execute("CREATE (co:Constraint {name: $name, domain: $domain})", c)
                logger.info("Created Constraint: %s", c["name"])
            else:
                logger.info("Constraint already exists: %s", c["name"])

        # 7. Ingest Challenges
        for ch in CHALLENGES:
            res = conn.execute("MATCH (chal:Challenge {id: $id}) RETURN chal.id", {"id": ch["id"]})
            if not res.has_next():
                conn.execute(
                    """CREATE (chal:Challenge {
                        id: $id, target: $target, challenge_type: $challenge_type,
                        steel_man: $steel_man, destruction_argument: $destruction_argument,
                        severity: $severity, survival_condition: $survival_condition
                    })""",
                    ch
                )
                logger.info("Created Challenge: %s", ch["id"])
            else:
                logger.info("Challenge already exists: %s", ch["id"])

        # 8. Ingest Ideas
        for i in IDEAS:
            res = conn.execute("MATCH (idea:Idea {id: $id}) RETURN idea.id", {"id": i["id"]})
            if not res.has_next():
                conn.execute(
                    """CREATE (idea:Idea {
                        id: $id, title: $title, domain: $domain, description: $description,
                        stage: $stage, first_principles_basis: $first_principles_basis,
                        assumptions: $assumptions, kill_conditions: $kill_conditions,
                        physical_bottleneck: $physical_bottleneck, infrastructure_layer: $infrastructure_layer,
                        asi_survival_score: $asi_survival_score, capital_required: $capital_required,
                        timeline_to_revenue: $timeline_to_revenue, moat_type: $moat_type,
                        created_at: $created_at
                    })""",
                    i
                )
                logger.info("Created Idea: %s", i["id"])
            else:
                logger.info("Idea already exists: %s", i["id"])

        # 9. Ingest KnowledgeEpisode
        res = conn.execute("MATCH (ke:KnowledgeEpisode {id: $id}) RETURN ke.id", {"id": KNOWLEDGE_EPISODE["id"]})
        if not res.has_next():
            conn.execute(
                """CREATE (ke:KnowledgeEpisode {
                    id: $id, source: $source, content_summary: $content_summary,
                    domain: $domain, key_entities: $key_entities, key_insights: $key_insights,
                    contradicts: $contradicts, supports: $supports, ingested_at: $ingested_at
                })""",
                KNOWLEDGE_EPISODE
            )
            logger.info("Created KnowledgeEpisode: %s", KNOWLEDGE_EPISODE["id"])
        else:
            logger.info("KnowledgeEpisode already exists: %s", KNOWLEDGE_EPISODE["id"])

        # =============================================================================
        # SYNAPTIC RELATIONSHIPS
        # =============================================================================
        logger.info("Wiring synaptic mesh relationships...")

        # A. TECH_IN_DOMAIN: (Technology) -> (Domain)
        for t in TECHNOLOGIES:
            check = conn.execute("MATCH (a:Technology {id: $src})-[r:TECH_IN_DOMAIN]->(b:Domain {id: $dst}) RETURN r", {"src": t["id"], "dst": DOMAIN_DATA["id"]})
            if not check.has_next():
                conn.execute("MATCH (a:Technology {id: $src}), (b:Domain {id: $dst}) CREATE (a)-[:TECH_IN_DOMAIN]->(b)", {"src": t["id"], "dst": DOMAIN_DATA["id"]})
                logger.info("Wired TECH_IN_DOMAIN: %s -> %s", t["id"], DOMAIN_DATA["id"])

        # B. COMP_IN_DOMAIN: (Company) -> (Domain)
        comps_to_wire = [c["id"] for c in COMPANIES] + ["comp_altos_labs"]
        for cid in comps_to_wire:
            check = conn.execute("MATCH (a:Company {id: $src})-[r:COMP_IN_DOMAIN]->(b:Domain {id: $dst}) RETURN r", {"src": cid, "dst": DOMAIN_DATA["id"]})
            if not check.has_next():
                conn.execute("MATCH (a:Company {id: $src}), (b:Domain {id: $dst}) CREATE (a)-[:COMP_IN_DOMAIN]->(b)", {"src": cid, "dst": DOMAIN_DATA["id"]})
                logger.info("Wired COMP_IN_DOMAIN: %s -> %s", cid, DOMAIN_DATA["id"])

        # C. PRED_IN_DOMAIN: (Prediction) -> (Domain)
        for p in PREDICTIONS:
            check = conn.execute("MATCH (a:Prediction {id: $src})-[r:PRED_IN_DOMAIN]->(b:Domain {id: $dst}) RETURN r", {"src": p["id"], "dst": DOMAIN_DATA["id"]})
            if not check.has_next():
                conn.execute("MATCH (a:Prediction {id: $src}), (b:Domain {id: $dst}) CREATE (a)-[:PRED_IN_DOMAIN]->(b)", {"src": p["id"], "dst": DOMAIN_DATA["id"]})
                logger.info("Wired PRED_IN_DOMAIN: %s -> %s", p["id"], DOMAIN_DATA["id"])

        # D. BELONGS_TO: (Idea) -> (Domain)
        for i in IDEAS:
            check = conn.execute("MATCH (a:Idea {id: $src})-[r:BELONGS_TO]->(b:Domain {id: $dst}) RETURN r", {"src": i["id"], "dst": DOMAIN_DATA["id"]})
            if not check.has_next():
                conn.execute("MATCH (a:Idea {id: $src}), (b:Domain {id: $dst}) CREATE (a)-[:BELONGS_TO]->(b)", {"src": i["id"], "dst": DOMAIN_DATA["id"]})
                logger.info("Wired BELONGS_TO: %s -> %s", i["id"], DOMAIN_DATA["id"])

        # E. CONSTRAINS: (PhysicsConstraint) -> (Technology)
        constraint_map = [
            ("phys_ribosomal_translation_fidelity_limit", "tech_denovo_synthetic_bacterial_chassis"),
            ("phys_laplace_osmotic_membrane_lysis_ceiling", "tech_denovo_synthetic_bacterial_chassis"),
            ("phys_chromatin_search_steric_hindrance", "tech_multiplex_cas12_prime_base_editing"),
            ("phys_cas_dsb_repair_mutagenesis_translocations", "tech_multiplex_cas12_prime_base_editing")
        ]
        for pc_id, t_id in constraint_map:
            check = conn.execute("MATCH (a:PhysicsConstraint {id: $src})-[r:CONSTRAINS]->(b:Technology {id: $dst}) RETURN r", {"src": pc_id, "dst": t_id})
            if not check.has_next():
                conn.execute("MATCH (a:PhysicsConstraint {id: $src}), (b:Technology {id: $dst}) CREATE (a)-[:CONSTRAINS]->(b)", {"src": pc_id, "dst": t_id})
                logger.info("Wired CONSTRAINS: %s -> %s", pc_id, t_id)

        # F. COMP_BUILDS_TECH: (Company) -> (Technology)
        comp_tech_map = [
            ("comp_jcvi_synthetic_genomics", "tech_denovo_synthetic_bacterial_chassis"),
            ("comp_retro_biosciences", "tech_transient_mrna_osk_reprogramming"),
            ("comp_retro_biosciences", "tech_selective_organ_targeting_sort_lnps"),
            ("comp_turn_biotechnology", "tech_transient_mrna_osk_reprogramming"),
            ("comp_altos_labs", "tech_realtime_epigenetic_methylation_sequencing"),
            ("comp_altos_labs", "tech_transient_mrna_osk_reprogramming")
        ]
        for c_id, t_id in comp_tech_map:
            check = conn.execute("MATCH (a:Company {id: $src})-[r:COMP_BUILDS_TECH]->(b:Technology {id: $dst}) RETURN r", {"src": c_id, "dst": t_id})
            if not check.has_next():
                conn.execute("MATCH (a:Company {id: $src}), (b:Technology {id: $dst}) CREATE (a)-[:COMP_BUILDS_TECH]->(b)", {"src": c_id, "dst": t_id})
                logger.info("Wired COMP_BUILDS_TECH: %s -> %s", c_id, t_id)

        # G. DEPENDS_ON: (Technology) -> (Technology)
        tech_deps = [
            ("tech_denovo_synthetic_bacterial_chassis", "tech_biomimetic_llps_coacervate_organelles"),
            ("tech_transient_mrna_osk_reprogramming", "tech_selective_organ_targeting_sort_lnps"),
            ("tech_transient_mrna_osk_reprogramming", "tech_realtime_epigenetic_methylation_sequencing"),
            ("tech_multiplex_cas12_prime_base_editing", "tech_selective_organ_targeting_sort_lnps")
        ]
        for t1, t2 in tech_deps:
            check = conn.execute("MATCH (a:Technology {id: $src})-[r:DEPENDS_ON]->(b:Technology {id: $dst}) RETURN r", {"src": t1, "dst": t2})
            if not check.has_next():
                conn.execute("MATCH (a:Technology {id: $src}), (b:Technology {id: $dst}) CREATE (a)-[:DEPENDS_ON]->(b)", {"src": t1, "dst": t2})
                logger.info("Wired DEPENDS_ON: %s -> %s", t1, t2)

        # H. CHALLENGES: (Challenge) -> (Idea)
        challenge_map = [
            ("chal_minimal_cell_osmotic_fragility_lysis", "idea_aetherix_minimal_cellular_chassis_orbital"),
            ("chal_stochastic_pluripotent_escape_teratoma", "idea_sovereign_epigenetic_rejuvenation_platform")
        ]
        for ch_id, i_id in challenge_map:
            check = conn.execute("MATCH (a:Challenge {id: $src})-[r:CHALLENGES]->(b:Idea {id: $dst}) RETURN r", {"src": ch_id, "dst": i_id})
            if not check.has_next():
                conn.execute("MATCH (a:Challenge {id: $src}), (b:Idea {id: $dst}) CREATE (a)-[:CHALLENGES]->(b)", {"src": ch_id, "dst": i_id})
                logger.info("Wired CHALLENGES: %s -> %s", ch_id, i_id)

        # I. SUPPORTS: (Idea) -> (MentalModel)
        support_pairs = [
            ("idea_aetherix_minimal_cellular_chassis_orbital", "mm_4bd4ce7a0c09"),  # First Principles
            ("idea_aetherix_minimal_cellular_chassis_orbital", "mm_e95eaeea1748"),  # Physics Constraints
            ("idea_sovereign_epigenetic_rejuvenation_platform", "mm_e86039e146c1"), # Asymmetric Warfare
            ("idea_sovereign_epigenetic_rejuvenation_platform", "mm_6dd11cb93ed4")  # Inversion
        ]
        for id_node, mm in support_pairs:
            check = conn.execute("MATCH (a:Idea {id: $src})-[r:SUPPORTS]->(b:MentalModel {id: $dst}) RETURN r", {"src": id_node, "dst": mm})
            if not check.has_next():
                conn.execute("MATCH (a:Idea {id: $src}), (b:MentalModel {id: $dst}) CREATE (a)-[:SUPPORTS]->(b)", {"src": id_node, "dst": mm})
                logger.info("Wired SUPPORTS: %s -> %s", id_node, mm)

        # J. ENABLES: (Technology) -> (MonopolyVector)
        # Strictly preserves 8 MonopolyVectors invariant (vec_robotic_mesh and vec_3)
        enables_pairs = [
            ("tech_denovo_synthetic_bacterial_chassis", "vec_robotic_mesh"),
            ("tech_biomimetic_llps_coacervate_organelles", "vec_robotic_mesh"),
            ("tech_transient_mrna_osk_reprogramming", "vec_3"),
            ("tech_selective_organ_targeting_sort_lnps", "vec_3")
        ]
        for t_id, mv_id in enables_pairs:
            check_enables = conn.execute("MATCH (a:Technology {id: $src})-[r:ENABLES]->(b:MonopolyVector {id: $dst}) RETURN r", {"src": t_id, "dst": mv_id})
            if not check_enables.has_next():
                conn.execute("MATCH (a:Technology {id: $src}), (b:MonopolyVector {id: $dst}) CREATE (a)-[:ENABLES]->(b)", {"src": t_id, "dst": mv_id})
                logger.info("Wired ENABLES: %s -> %s", t_id, mv_id)

        # Execute checkpoint
        conn.execute("CHECKPOINT;")
        logger.info("CHECKPOINT executed successfully.")

    finally:
        del conn
        del db

    # Audit in read-only mode
    logger.info("Auditing database census in read-only mode...")
    db_ro = kuzu.Database(DB_PATH, read_only=True)
    conn_ro = kuzu.Connection(db_ro)

    nodes_census = {}
    relationships_census = {}

    res = conn_ro.execute("CALL SHOW_TABLES() RETURN name, type")
    tables = []
    while res.has_next():
        tables.append(res.get_next())

    for name, typ in tables:
        if typ == "NODE":
            cnt_res = conn_ro.execute(f"MATCH (n:{name}) RETURN count(n) AS c")
            cnt = cnt_res.get_next()[0]
            nodes_census[name] = cnt
        elif typ == "REL":
            cnt_res = conn_ro.execute(f"MATCH ()-[r:{name}]->() RETURN count(r) AS c")
            cnt = cnt_res.get_next()[0]
            relationships_census[name] = cnt

    print("\n================== DATABASE AUDIT SUMMARY ==================")
    print(f"Total Node Tables: {len(nodes_census)}")
    for t_name, count in sorted(nodes_census.items()):
        print(f"  NODE {t_name:20s}: {count}")

    print(f"\nTotal Relationship Tables: {len(relationships_census)}")
    for r_name, count in sorted(relationships_census.items()):
        print(f"  REL {r_name:20s}: {count}")

    # MonopolyVector Invariant Check
    mv_count = nodes_census.get("MonopolyVector", 0)
    print(f"\nMonopolyVector Invariant Check: {mv_count} (Mandatory: Exactly 8)")
    assert mv_count == 8, f"CRITICAL: MonopolyVector count is {mv_count}, expected 8!"

    # Verification of Ingested Entities
    d_check = conn_ro.execute(f"MATCH (d:Domain {{id: '{DOMAIN_DATA['id']}'}}) RETURN d.id").has_next()
    print(f"Verification - Domain {DOMAIN_DATA['id']} exists: {d_check}")
    assert d_check, "Domain was not found in KùzuDB!"

    tech_cnt = conn_ro.execute(f"MATCH (t:Technology) WHERE t.domain = '{DOMAIN_DATA['id']}' RETURN count(t)").get_next()[0]
    print(f"Verification - Technologies in Domain: {tech_cnt} (Expected: 7)")
    assert tech_cnt == 7, f"Expected 7 technologies, found {tech_cnt}"

    pred_cnt = conn_ro.execute(f"MATCH (p:Prediction) WHERE p.domain = '{DOMAIN_DATA['id']}' RETURN count(p)").get_next()[0]
    print(f"Verification - Predictions in Domain: {pred_cnt} (Expected: 4)")
    assert pred_cnt == 4, f"Expected 4 predictions, found {pred_cnt}"

    pc_cnt = conn_ro.execute(f"MATCH (pc:PhysicsConstraint) WHERE pc.domain = '{DOMAIN_DATA['id']}' RETURN count(pc)").get_next()[0]
    print(f"Verification - PhysicsConstraints in Domain: {pc_cnt} (Expected: 4)")
    assert pc_cnt == 4, f"Expected 4 physics constraints, found {pc_cnt}"

    idea_cnt = conn_ro.execute(f"MATCH (i:Idea) WHERE i.domain = '{DOMAIN_DATA['id']}' RETURN count(i)").get_next()[0]
    print(f"Verification - Ideas in Domain: {idea_cnt} (Expected: 2)")
    assert idea_cnt == 2, f"Expected 2 ideas, found {idea_cnt}"

    chal_cnt = conn_ro.execute(f"MATCH (ch:Challenge) WHERE ch.id IN ['chal_minimal_cell_osmotic_fragility_lysis', 'chal_stochastic_pluripotent_escape_teratoma'] RETURN count(ch)").get_next()[0]
    print(f"Verification - Challenges: {chal_cnt} (Expected: 2)")
    assert chal_cnt == 2, f"Expected 2 challenges, found {chal_cnt}"

    ke_check = conn_ro.execute(f"MATCH (ke:KnowledgeEpisode {{id: '{KNOWLEDGE_EPISODE['id']}'}}) RETURN ke.id").has_next()
    print(f"Verification - KnowledgeEpisode exists: {ke_check}")
    assert ke_check, "KnowledgeEpisode was not found!"

    print("\nALL INGESTION AND INTEGRITY CHECKS PASSED PERFECTLY!")


if __name__ == "__main__":
    main()
