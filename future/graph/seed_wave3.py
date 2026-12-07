"""Seed Wave 3: Biology, Mind & Governance (September 2026).

Entities for:
1. Longevity, Biotech & Cellular Rejuvenation
2. Brain-Computer Interfaces & Neurotechnology
3. AI Safety, Existential Risk & Frontier Governance
"""

import asyncio
import json
import logging
from pathlib import Path
import sys

# Ensure repository root is on sys.path
repo_root = str(Path(__file__).resolve().parents[2])
if repo_root not in sys.path:
    sys.path.insert(0, repo_root)

from rich.console import Console
from rich.progress import track

from future.graph.engine import GraphEngine

logger = logging.getLogger(__name__)
console = Console()

# ═══════════════════════════════════════════════════════════════
# 1. COMPANIES (16 Entities)
# ═══════════════════════════════════════════════════════════════

COMPANIES = [
    {
        "id": "comp_altos_labs",
        "name": "Altos Labs",
        "domain": "dom_longevity",
        "vision": "Restore cellular health and resilience to reverse disease, injury, and age-related decline across human lifespans.",
        "infrastructure_layer": "Epigenetic Reprogramming & Foundation Multi-Scale Biological Compute",
        "monopoly_vector": "Proprietary perturbation maps of the cellular resilience landscape and generative transition biology.",
        "moat_type": "Capital Scale ($3B initial capitalization), Elite Scientific Roster, Institute of Computation (IoC) proprietary models.",
        "founder_leverage": "Hal Barron (CEO), Rick Klausner, Hans Bishop, Shinya Yamanaka (Nobel laureate senior advisor).",
        "terafab_relationship": "Biological Foundries & Automated High-Throughput Cellular Perturbation Synthesis.",
        "capital_path": "$3.0B initial launch funding (ARCH, Jeff Bezos, Yuri Milner); secondary valuation $3.0B-$6.33B in 2026.",
        "asi_survival": "Absolute — physical multi-omic ground truth and wet-lab automated perturbation maps resist purely synthetic commoditization.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_retro_bio",
        "name": "Retro Biosciences",
        "domain": "dom_longevity",
        "vision": "Add 10 healthy years to human lifespan by targeting the fundamental molecular drivers of cellular senescence.",
        "infrastructure_layer": "Cellular Autophagy, Epigenetic Reprogramming & Plasma Therapeutics",
        "monopoly_vector": "AI-guided transcription factor design (GPT-4b micro) and lysosomal flux restoration.",
        "moat_type": "Proprietary high-throughput Australian Phase 1 clinical pipeline and Sam Altman capital alignment.",
        "founder_leverage": "Joe Betts-LaCroix (CEO & Founder), Sam Altman ($180M lead investor), Sheng Ding (scientific advisor).",
        "terafab_relationship": "Rapid iterative small-molecule synthesis and autologous stem-cell processing.",
        "capital_path": "$180M initial seed from Sam Altman; raised additional funding in May 2026 at ~$1.8B valuation (Phase 1 RTR242 trial ongoing in Adelaide, Australia).",
        "asi_survival": "High — clinical translation in humans requires stringent in vivo validation that software ASI cannot bypass.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_calico",
        "name": "Calico Life Sciences",
        "domain": "dom_longevity",
        "vision": "Harness advanced technologies to increase understanding of the biology that controls human lifespan and healthspan.",
        "infrastructure_layer": "Aging Pathway Discovery, Integrated Stress Response (ISR) & Molecular Longevity",
        "monopoly_vector": "Exclusive target biology on neurodegenerative white matter degeneration and anti-fibrotic IL-11 inhibition.",
        "moat_type": "Alphabet balance-sheet backing, 11-year longitudinal primate and rodent aging dataset ($1.75B AbbVie co-investment completed).",
        "founder_leverage": "Arthur D. Levinson (CEO/Chairman, former Genentech CEO), David Botstein (Chief Scientific Officer).",
        "terafab_relationship": "Deep proteomic and genomic automated assay automation.",
        "capital_path": "Alphabet 'Other Bets' captive funding ($1.75B total joint commitment over 2014-2025; autonomous internal allocation 2026).",
        "asi_survival": "High — multi-decade longitudinal phenotypic biobanks represent irreplaceable physical calibration data for frontier models.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_newlimit",
        "name": "NewLimit",
        "domain": "dom_longevity",
        "vision": "Radically extend human healthspan by reprogramming epigenetic marks to restore youthful gene expression without oncogenesis.",
        "infrastructure_layer": "Single-Cell Functional Genomics & Epigenetic Factor Screen Engines",
        "monopoly_vector": "High-throughput single-cell perturbation screening identifying non-pluripotent rejuvenative transcription factors.",
        "moat_type": "Patented non-oncogenic factor combinations for liver and T-cell epigenetic rejuvenation; $605M total capital raised.",
        "founder_leverage": "Brian Armstrong (Coinbase CEO/Co-founder), Blake Byers (Founders Fund alumnus), Jacob Kimmel (Head of Research).",
        "terafab_relationship": "Custom automated droplet microfluidic single-cell RNA-seq and ATAC-seq foundries.",
        "capital_path": "$40M Series A (2023), $130M Series B (May 2025 at $810M), $435M Series C (June 2026 at $3.1B valuation led by Founders Fund).",
        "asi_survival": "High — high-velocity empirical single-cell validation creates proprietary causal ground truth for AI cellular simulation.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_loyal",
        "name": "Loyal (Cellular Longevity, Inc.)",
        "domain": "dom_longevity",
        "vision": "Develop the first FDA-approved companion animal longevity therapeutics, establishing regulatory precedents for human healthspan.",
        "infrastructure_layer": "Veterinary Longevity Regulation, IGF-1 Endocrine Modulation & Metabolic Healthspan",
        "monopoly_vector": "First-mover proprietary hold on the FDA Center for Veterinary Medicine Expanded Conditional Approval (XCA) pathway.",
        "moat_type": "Largest prospective companion dog clinical trials in history (STAY study >1,300 dogs across 70+ clinics).",
        "founder_leverage": "Celine Halioua (Founder & CEO).",
        "terafab_relationship": "High-volume veterinary prescription distribution and small-molecule manufacturing.",
        "capital_path": "$125M+ total venture funding; Series B led by Bain Capital Life Sciences, Khosla Ventures, and First Round Capital.",
        "asi_survival": "Medium — vulnerable if AI uncovers rapid OTC alternatives, but protected by stringent FDA drug distribution barriers.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_crispr_tx",
        "name": "CRISPR Therapeutics",
        "domain": "dom_longevity",
        "vision": "Transform medicine by developing transformative gene-based medicines using CRISPR/Cas9 across ex vivo and in vivo indications.",
        "infrastructure_layer": "Genomic In Vivo & Ex Vivo Disruption, Base Editing & LNP Delivery Fabric",
        "monopoly_vector": "Pioneering commercial CRISPR intellectual property estate and global clinical infrastructure (CASGEVY commercialization).",
        "moat_type": "FDA/EMA commercial approvals, Vertex commercial distribution engine, deep IP cross-licensing matrix.",
        "founder_leverage": "Emmanuelle Charpentier (Scientific Co-founder, Nobel Laureate), Samarth Kulkarni (Chairman & CEO).",
        "terafab_relationship": "Large-scale GMP viral vector and synthetic guide RNA (sgRNA) synthesis facilities.",
        "capital_path": "Publicly traded (Nasdaq: CRSP); market capitalization ~$5.5B in September 2026.",
        "asi_survival": "High — holds master clinical safety files and global regulatory authorizations that take decades to replicate.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_intellia",
        "name": "Intellia Therapeutics",
        "domain": "dom_longevity",
        "vision": "Lead the clinical realization of curative in vivo genome editing through systemic lipid nanoparticle administration.",
        "infrastructure_layer": "Systemic In Vivo CRISPR/Cas9 Liver Knockout & Gene Insertion",
        "monopoly_vector": "Proprietary non-viral LNP systemic delivery and in vivo liver nuclease administration.",
        "moat_type": "Phase 3 clinical validation (NTLA-2002 Lonvo-z in HAE; NTLA-2001 Nex-z in ATTR amyloidosis with Regeneron).",
        "founder_leverage": "John Leonard (CEO), Jennifer Doudna (Co-founder, Nobel Laureate).",
        "terafab_relationship": "Proprietary LNP formulation chemistry and scalable mRNA manufacturing.",
        "capital_path": "Publicly traded (Nasdaq: NTLA); market capitalization ~$1.79B in September 2026.",
        "asi_survival": "High — in vivo clinical human safety data in Phase 3 sets the global regulatory threshold for systemic gene editors.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_ginkgo",
        "name": "Ginkgo Bioworks",
        "domain": "dom_longevity",
        "vision": "Build the universal autonomous software-and-robotics platform for programming biological systems and engineering cells.",
        "infrastructure_layer": "Autonomous Robotic Biofoundry, Cloud Labs & Cellular Code Compilation",
        "monopoly_vector": "Automated codebase of billions of characterized metagenomic sequences and physical foundry automation.",
        "moat_type": "Massive robotic liquid-handling infrastructure, autonomous lab contracts (Caltech, PNNL), code assets.",
        "founder_leverage": "Jason Kelly (CEO), Reshma Shetty, Tom Knight (MIT synthetic biology pioneer).",
        "terafab_relationship": "Physical automated execution layer for AI-generated biological designs.",
        "capital_path": "Publicly traded (NYSE: DNA); market capitalization ~$460M in September 2026 following biosecurity divestiture restructuring.",
        "asi_survival": "Critical — represents the physical actuator wet-lab foundry that an ASI requires to test biological designs.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_neuralink",
        "name": "Neuralink",
        "domain": "dom_neuro",
        "vision": "Develop ultra-high bandwidth brain-machine interfaces to connect humans with artificial superintelligence and restore neurological autonomy.",
        "infrastructure_layer": "High-Channel Penetrating Intracortical BCI, Robotic Neurosurgery & Hermetic Implants",
        "monopoly_vector": "Robotic R1 microneedle insertion (1,024 flexible electrode threads avoiding cerebral vasculature) and proprietary ASIC decoding.",
        "moat_type": "Proprietary surgical robotics, high-bandwidth single-unit spike sorting, cross-subsidization from Musk industrial ecosystem.",
        "founder_leverage": "Elon Musk (Founder), DJ Seo (VP Hardware), Matthew MacDougall (Head Neurosurgeon).",
        "terafab_relationship": "Advanced thin-film semiconductor fab processes for polyimide thread microfabrication.",
        "capital_path": "Privately held; official valuation $9B, secondary market pricing $40B-$42B in 2026; ~20+ patients implanted across PRIME, GB-PRIME, and CAN-PRIME studies.",
        "asi_survival": "Critical — high-bandwidth human-machine interface is the only pathway to prevent human cognitive obsolescence.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_synchron",
        "name": "Synchron",
        "domain": "dom_neuro",
        "vision": "Restore digital agency to patients with severe paralysis through minimally invasive endovascular brain-computer interfaces.",
        "infrastructure_layer": "Endovascular Neurovascular Stentrode Array (Jugular Catheterization)",
        "monopoly_vector": "Sole FDA-cleared and clinically validated blood-vessel neuroprosthesis bypassing open-brain craniotomy.",
        "moat_type": "Proprietary transvascular stent-electrode patents; Apple iOS, visionOS, and ChatGPT native neural switch integration.",
        "founder_leverage": "Tom Oxley (CEO & Neurointerventionalist) and Nicholas Opie; clinical backing from Gates Frontier and Bezos Expeditions.",
        "terafab_relationship": "Medical-grade nitinol stent micro-machining and bio-compatible telemetry packaging.",
        "capital_path": "$575M total funding; $200M Series D (Nov 2025) and $275M Series E (June 2026); COMMAND pivotal trial underway targeting late 2027 FDA PMA submission.",
        "asi_survival": "High — lowest surgical friction route to large-scale human neural telemetry adoption.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_precision_neuro",
        "name": "Precision Neuroscience",
        "domain": "dom_neuro",
        "vision": "Deliver high-resolution cortical brain-computer interfaces with minimally invasive, reversible micro-slit cranial deployment.",
        "infrastructure_layer": "Subdural High-Density Micro-ECoG Thin-Film Strips & Neurological Monitoring",
        "monopoly_vector": "Micro-slit cranial insertion (400-micron slot) of flexible 1,024-electrode thin-film arrays that conform to the brain cortex without penetrating brain parenchyma.",
        "moat_type": "FDA 510(k) clearance (K242618) granted April 2025; Medtronic StealthStation surgical navigation integration.",
        "founder_leverage": "Benjamin Rapoport (CEO & Neurosurgeon, former Neuralink co-founder), Michael Mager (Co-founder).",
        "terafab_relationship": "High-density flexible printed circuit lithography and biocompatible parylene encapsulation.",
        "capital_path": "$155M total capital raised; Series C led by General Equity Holdings; >95 patients tested intraoperatively and subchronically.",
        "asi_survival": "High — offers clinical safety profile without foreign body penetrating trauma or long-term glial scar degradation.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_paradromics",
        "name": "Paradromics",
        "domain": "dom_neuro",
        "vision": "Create the world's highest-data-rate direct neural interface to treat debilitating neurological conditions and restore natural speech.",
        "infrastructure_layer": "High-Channel Penetrating Microwire Arrays & Broadband Neural Telemetry",
        "monopoly_vector": "Connexus Direct Data Interface (DDI) deploying up to 1,600 platinum-iridium microwires with optical cranial telemetry.",
        "moat_type": "Ultra-broadband multi-thousand-channel single-unit recording with FDA Breakthrough Device Designation.",
        "founder_leverage": "Matt Angle (CEO & Neuroscientist).",
        "terafab_relationship": "Precision microwire bonding and hermetic titanium cranial enclosure packaging.",
        "capital_path": "$85M+ in dilutive venture capital and $30M+ in NIH/DARPA grants; first-in-human implant June 17, 2026 at Univ. of Michigan.",
        "asi_survival": "High — highest raw physical bit-rate per square millimeter of cortical surface.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_science_corp",
        "name": "Science Corporation",
        "domain": "dom_neuro",
        "vision": "Develop advanced neurotechnologies and visual prosthetics to cure blindness and pioneer biohybrid neural interfaces.",
        "infrastructure_layer": "Subretinal Photovoltaic Implants, Optogenetics & Biohybrid Neural Arrays",
        "monopoly_vector": "Commercial subretinal wireless visual restoration (PRIMA system) and micro-LED optogenetic ocular interfaces (Science Eye).",
        "moat_type": "Pivotal clinical study in dry AMD published in NEJM (84% of patients regaining letter reading); European CE Mark approval July 2026.",
        "founder_leverage": "Max Hodak (Founder & CEO, former President of Neuralink).",
        "terafab_relationship": "Sub-micron micro-LED fabrication and photovoltaic pixel wafer production.",
        "capital_path": "$160M+ venture funding; commercial CE Mark launch across 30 European countries starting September 2026 in Germany.",
        "asi_survival": "High — commercial market monopoly in sensory neuroprostheses providing cash flow and clinical safety pedigree.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_insilico",
        "name": "Insilico Medicine",
        "domain": "dom_longevity",
        "vision": "Accelerate drug discovery and aging biomarker development using end-to-end generative artificial intelligence.",
        "infrastructure_layer": "Generative Chemistry (Chemistry42), Target Discovery (PandaOmics) & Clinical Simulation (InClinico)",
        "monopoly_vector": "First fully AI-discovered and AI-designed small molecule to complete Phase 2a and advance into Phase 3 clinical trials.",
        "moat_type": "Clinical validation of Rentosertib (ISM001-055 TNIK inhibitor for idiopathic pulmonary fibrosis); profitable H1 2026 financials.",
        "founder_leverage": "Alex Zhavoronkov (Founder & CEO).",
        "terafab_relationship": "Algorithmic synthesis automation and robotic high-throughput chemistry validation.",
        "capital_path": "Listed on Hong Kong Stock Exchange (HKEX: 3696) Dec 30, 2025; market capitalization ~$3.47B in September 2026.",
        "asi_survival": "Medium-High — leading algorithmic pipeline, though vulnerable to next-generation frontier LLM foundation models if unmoated.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_bioage",
        "name": "BioAge Labs",
        "domain": "dom_longevity",
        "vision": "Develop clinical therapies targeting fundamental molecular mechanisms of metabolic aging to extend human healthspan.",
        "infrastructure_layer": "Metabolic Aging Omics, NLRP3 Inflammasome Inhibition & APJ Receptor Signaling",
        "monopoly_vector": "Decade-long human longitudinal biobank omics correlated with clinical lifespan outcomes.",
        "moat_type": "Proprietary biobank-derived targets, Eli Lilly ExploR&D strategic partnership, oral brain-penetrant NLRP3 asset (BGE-102).",
        "founder_leverage": "Kristen Fortney (Founder & CEO).",
        "terafab_relationship": "Small-molecule formulation and metabolic clinical trial execution.",
        "capital_path": "Publicly traded (Nasdaq: BIOA, IPO September 2024); market capitalization ~$440M in September 2026 following pipeline refocus.",
        "asi_survival": "Medium — deep human clinical biobank data protects target validation, but small-molecule assets face high clinical trial volatility.",
        "created_at": "2026-09"
    },
    {
        "id": "comp_anthropic_safety",
        "name": "Anthropic (Frontier Safety & Governance)",
        "domain": "dom_ai_safety",
        "vision": "Ensure transformative artificial intelligence is safe, interpretable, and aligned with democratic human values.",
        "infrastructure_layer": "Responsible Scaling Policies (RSP), Mechanistic Interpretability & Automated Cyber Defense",
        "monopoly_vector": "Project Glasswing (Claude Mythos Preview zero-day discovery) and Sparse Autoencoder (SAE) interpretability dictionaries.",
        "moat_type": "Top-tier alignment talent, ASL-3/ASL-4 governance protocol standard, leading score in FLI Summer 2026 Safety Index.",
        "founder_leverage": "Dario Amodei (CEO), Daniela Amodei (President), Chris Olah (Interpretability Lead).",
        "terafab_relationship": "Hyperscaler sovereign compute clusters (AWS/Google TPUv5e/Nvidia Blackwell tens-of-thousands cluster access).",
        "capital_path": "Raised >$10B private capital (Amazon, Google); Series H May 2026 at ~$965B valuation; secondary market pricing $1.5T-$2T ahead of projected IPO.",
        "asi_survival": "Absolute — defines the technical containment mechanisms, alignment standards, and cyber-defense shields for humanity.",
        "created_at": "2026-09"
    }
]

# ═══════════════════════════════════════════════════════════════
# 2. TECHNOLOGIES (15 Entities)
# ═══════════════════════════════════════════════════════════════

TECHNOLOGIES = [
    {
        "id": "tech_yamanaka_reprog",
        "name": "Partial Epigenetic Reprogramming (OSK/OSKM)",
        "domain": "dom_longevity",
        "trl": 5,
        "description": "Transient expression of Oct4, Sox2, Klf4 (and optionally c-Myc) transcription factors to erase epigenetic age marks without causing cellular dedifferentiation or oncogenic teratoma formation.",
        "physical_bottleneck": "Narrow temporal and dosage therapeutic window between youthful epigenetic reset and loss of somatic cell identity (pluripotency collapse).",
        "capital_bottleneck": "Multi-billion-dollar in vivo biodistribution and toxicology trials across non-human primates.",
        "when_mature": "2032",
        "who_owns_it": "Altos Labs, Retro Biosciences, NewLimit, Salk Institute, Harvard Sinclair Lab",
        "opportunity_gap": "Targeted synthetic transcription factors designed by generative protein models that decouple rejuvenation from pluripotency.",
        "asi_acceleration": "Extreme"
    },
    {
        "id": "tech_plasma_fractionation",
        "name": "Therapeutic Plasma Exchange & Heterochronic Factor Fractionation",
        "domain": "dom_longevity",
        "trl": 6,
        "description": "Removal or neutral dilution of pro-aging systemic circulatory factors (TGF-beta, eotaxin, inflammatory cytokines) combined with targeted recombinant supplementation of youthful rejuvenating secretomes.",
        "physical_bottleneck": "Blood volume processing limits and rapid systemic homeostatic rebound of endogenous inflammatory cascades within 14-30 days.",
        "capital_bottleneck": "Clinical trial costs for randomized blinded human trials versus unregulated longevity clinic arbitrage.",
        "when_mature": "2028",
        "who_owns_it": "Retro Biosciences, Conboy Lab (UC Berkeley), Alkahest (Grifols)",
        "opportunity_gap": "Small-molecule and monoclonal antibody neutralizers that continuously sequester pro-aging circulating factors without plasmapheresis.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_autophagy_induction",
        "name": "Small-Molecule Autophagy & Lysosomal Clearance (RTR242)",
        "domain": "dom_longevity",
        "trl": 5,
        "description": "Pharmacological restoration of macroautophagic flux and lysosomal acidification to clear aggregated lipofuscin, misfolded tau/synuclein, and defective senescent mitochondria.",
        "physical_bottleneck": "Selectivity of lysosomal activation across terminally differentiated post-mitotic tissues without provoking cellular apoptosis.",
        "capital_bottleneck": "Multi-year clinical trial durations needed to establish endpoints for human neurodegenerative and cardiac organ function.",
        "when_mature": "2029",
        "who_owns_it": "Retro Biosciences, BioAge Labs, Academic Medical Centers",
        "opportunity_gap": "Co-formulated systemic autophagy inducers that cross the blood-brain barrier without peripheral gastrointestinal toxicity.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_in_vivo_crispr",
        "name": "In Vivo CRISPR/Cas9 & Cas12 LNP Editing",
        "domain": "dom_longevity",
        "trl": 7,
        "description": "Systemic systemic delivery of non-viral mRNA and synthetic guide RNA encapsulated in lipid nanoparticles for permanent in vivo somatic gene disruption and therapeutic insertion.",
        "physical_bottleneck": "Apolipoprotein E (ApoE) receptor tropism concentrating 90%+ of standard LNPs into hepatocytes, restricting non-liver delivery.",
        "capital_bottleneck": "High-volume GMP LNP microfluidic synthesis and regulatory BLA licensing filings ($100M+ per Phase 3 trial).",
        "when_mature": "2027",
        "who_owns_it": "Intellia Therapeutics, CRISPR Therapeutics, Beam Therapeutics, Regeneron",
        "opportunity_gap": "Engineered ligand-conjugated LNPs that target heart, muscle, and brain endothelial transcytosis with zero liver accumulation.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_penetrating_bci",
        "name": "High-Density Penetrating Intracortical Microelectrode Array (N1 / Connexus)",
        "domain": "dom_neuro",
        "trl": 7,
        "description": "Surgically inserted micron-scale flexible polymer threads or microwire shanks carrying 1,024 to 1,600 electrodes directly into motor and speech cortical layers to record single-unit action potentials.",
        "physical_bottleneck": "Foreign body reaction, astrocytic/microglial encapsulation (glial scarring) causing electrical impedance rise and signal degradation after 3-5 years.",
        "capital_bottleneck": "Rigorous FDA Premarket Approval (PMA) regulatory pathways and specialized neurosurgical robotics capital requirements.",
        "when_mature": "2028",
        "who_owns_it": "Neuralink, Paradromics, Blackrock Neurotech, BrainGate",
        "opportunity_gap": "Bio-conductive living neuro-hybrid electrodes and zero-insertion-trauma fluidic micro-actuation systems.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_endovascular_bci",
        "name": "Endovascular Stentrode Jugular Neuroprosthesis",
        "domain": "dom_neuro",
        "trl": 7,
        "description": "Self-expanding nitinol stent carrying a 16-electrode array guided through the internal jugular vein and anchored inside the superior sagittal sinus adjacent to the primary motor cortex.",
        "physical_bottleneck": "Electrophysiological spatial resolution limited by vessel wall thickness and distance to neurons; records local field potentials (LFPs) rather than single units.",
        "capital_bottleneck": "Pivotal clinical trial execution across multi-center interventional neurology sites.",
        "when_mature": "2027",
        "who_owns_it": "Synchron",
        "opportunity_gap": "High-channel micro-catheter arrays that can navigate distal sub-millimeter cerebral vessels to reach speech and sensory cortices.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_cortical_thin_film",
        "name": "Subdural Micro-ECoG Thin-Film Strip (Layer 7)",
        "domain": "dom_neuro",
        "trl": 7,
        "description": "Conformal 50-micron-thin polyimide/parylene film holding 1,024 micro-electrodes that rests on the cortical surface without penetrating the brain parenchyma, inserted via a sub-millimeter cranial slit.",
        "physical_bottleneck": "Absence of deep layer IV/V single-unit spike resolution; relies on high-density cortical surface micro-electrocorticography.",
        "capital_bottleneck": "Commercial hospital sales and neurosurgical adoption against entrenched stereotactic EEG systems.",
        "when_mature": "2026",
        "who_owns_it": "Precision Neuroscience, INBRAIN Neuroelectronics, Academic Consortia",
        "opportunity_gap": "Permanent long-term subdural wireless telemetry units replacing temporary 30-day monitoring clearances.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_retinal_prosthesis",
        "name": "Photovoltaic Subretinal Micro-Photodiode Prosthesis (PRIMA / Science Eye)",
        "domain": "dom_neuro",
        "trl": 8,
        "description": "Wireless subretinal photovoltaic arrays that convert near-infrared projected light from augmented reality glasses into direct electrical stimulation of inner retinal bipolar and ganglion cells.",
        "physical_bottleneck": "Pixel pitch versus electrical crosstalk limits (30-micron pitch theoretical acuity limit around 20/40 to 20/60 Snellen visual acuity).",
        "capital_bottleneck": "Pan-European and US Medicare reimbursement coverage determinations ($150k-$200k procedure cost).",
        "when_mature": "2026",
        "who_owns_it": "Science Corporation (Pixium Vision assets)",
        "opportunity_gap": "Second-generation optogenetic direct gene delivery paired with micro-LED arrays for cellular-level photoreceptor restoration.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_sae_interpretability",
        "name": "Mechanistic Interpretability Sparse Autoencoders (SAEs)",
        "domain": "dom_ai_safety",
        "trl": 6,
        "description": "Unsupervised dictionary learning architectures scaling to tens of millions of sparse features to decompose polysemantic neural activations into interpretable linear conceptual circuits.",
        "physical_bottleneck": "Compute and memory overhead: training SAEs requires compute budgets comparable to 10-20% of the underlying frontier model training run.",
        "capital_bottleneck": "High inference latency tax when running real-time online SAE safety monitors during generative inference.",
        "when_mature": "2027",
        "who_owns_it": "Anthropic, OpenAI, Google DeepMind, Apollo Research",
        "opportunity_gap": "Real-time hardware-accelerated SAE monitors compiled directly onto inference ASICs for sub-millisecond deceptive alignment tripping.",
        "asi_acceleration": "Extreme"
    },
    {
        "id": "tech_automated_zero_day",
        "name": "Autonomous Cyber Vulnerability Hunting & Zero-Day Patching",
        "domain": "dom_ai_safety",
        "trl": 6,
        "description": "Agentic frontier models (e.g., Claude Mythos Preview in Project Glasswing) capable of autonomously auditing operating system kernels, synthesizing exploit chains, and verifying defensive patches.",
        "physical_bottleneck": "Offense-defense time asymmetry: an AI can discover thousands of zero-days per hour while human verification and patch deployment cycles require days to weeks.",
        "capital_bottleneck": "Defensive compute subsidization: providing frontier inference credits ($100M+) to open-source security ecosystems.",
        "when_mature": "2026",
        "who_owns_it": "Anthropic (Project Glasswing), OpenAI, Defense Advanced Research Projects Agency (DARPA AIxCC)",
        "opportunity_gap": "Fully automated, cryptographically signed end-to-end hot-patching compilers deployed inside enterprise hypervisors.",
        "asi_acceleration": "Extreme"
    },
    {
        "id": "tech_de_novo_protein",
        "name": "Generative AI De Novo Protein & Transcription Factor Design",
        "domain": "dom_longevity",
        "trl": 6,
        "description": "Diffusion- and flow-matching-based protein design models generating bespoke transcription factors, binders, and enzymes with atomic precision.",
        "physical_bottleneck": "In vivo cellular context unpredictability: predicted binding affinities in silico frequently fail in congested intracellular cytoplasm.",
        "capital_bottleneck": "Automated wet-lab robotic synthesis loops to close the loop between generative design and binding assays.",
        "when_mature": "2028",
        "who_owns_it": "Institute for Protein Design (Baker Lab), DeepMind (AlphaFold), EvolutionaryScale (ESM3), Retro Bio (GPT-4b micro)",
        "opportunity_gap": "Generative multi-protein complex assemblies that orchestrate targeted chromosomal repositioning for epigenetic rejuvenation.",
        "asi_acceleration": "Extreme"
    },
    {
        "id": "tech_canine_metabolic_longevity",
        "name": "Target Animal Safety Canine Longevity Small Molecule (LOY-002)",
        "domain": "dom_longevity",
        "trl": 7,
        "description": "Oral prescription small molecule that improves metabolic fitness and insulin sensitivity in senior dogs, acting as the vanguard for clinical healthspan extension.",
        "physical_bottleneck": "Target specificity without inducing hypoglycemia or endocrine dysregulation over multi-year chronic administration.",
        "capital_bottleneck": "Longitudinal veterinary field trials (STAY study >1,300 dogs across 70+ clinics).",
        "when_mature": "2026",
        "who_owns_it": "Loyal (Cellular Longevity, Inc.)",
        "opportunity_gap": "Repurposing validated companion animal metabolic longevity chemistry directly into human Phase 2 clinical trials.",
        "asi_acceleration": "Medium"
    },
    {
        "id": "tech_extrahepatic_lnp",
        "name": "Extrahepatic & Brain-Penetrant Lipid Nanoparticles",
        "domain": "dom_longevity",
        "trl": 5,
        "description": "Selective organ targeting (SORT) lipid nanoparticle chemistries engineered to bypass the liver and cross the blood-brain barrier for central nervous system gene editing.",
        "physical_bottleneck": "Endothelial transcytosis across the tight junctions of the blood-brain barrier without provoking neuro-inflammatory microglial reactions.",
        "capital_bottleneck": "High chemical diversity combinatorial synthesis and extensive non-human primate neuro-distribution tracking.",
        "when_mature": "2030",
        "who_owns_it": "Broad Institute, Intellia Therapeutics, Generation Bio, Academic Labs",
        "opportunity_gap": "In vivo systemic cure for Huntington's, ALS, and Alzheimer's through single-dose intravenous LNP CRISPR administration.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_rsi_governor",
        "name": "Recursive Self-Improvement Runtime Governors & Sandbox Interceptors",
        "domain": "dom_ai_safety",
        "trl": 4,
        "description": "Formal mathematical and cryptographic verification frameworks that rate-limit autonomous model code self-modification and prevent unauthorized compute exfiltration.",
        "physical_bottleneck": "Verification complexity explosion: provably verifying that an autonomous self-modifying code rewrite does not contain deceptive side effects is computationally NP-hard.",
        "capital_bottleneck": "Implementation costs and throughput throttling penalties imposed on frontier AI training clusters.",
        "when_mature": "2029",
        "who_owns_it": "Future of Life Institute, UK AI Safety Institute, US AI Safety Institute, Anthropic",
        "opportunity_gap": "Hardware-enforced secure enclaves inside AI accelerator silicon that cryptographically restrict weight updates to signed authorization keys.",
        "asi_acceleration": "High"
    },
    {
        "id": "tech_neural_hid_os",
        "name": "Native Operating System Neural Human Interface Device (HID) Stack",
        "domain": "dom_neuro",
        "trl": 7,
        "description": "System-level OS drivers and cryptographic input pipelines allowing implanted and non-invasive BCIs to emulate mouse, keyboard, and spatial gaze controls at zero-latency.",
        "physical_bottleneck": "Intention decoding jitter and calibration drift requiring frequent recalibration algorithms.",
        "capital_bottleneck": "Proprietary ecosystem lock-in negotiations with Apple, Google, and Microsoft.",
        "when_mature": "2026",
        "who_owns_it": "Apple, Synchron, Neuralink, Microsoft",
        "opportunity_gap": "Universal open neural streaming protocols (WebNeuralHID) enabling cross-platform BCI application development.",
        "asi_acceleration": "Medium"
    }
]

# ═══════════════════════════════════════════════════════════════
# 3. PREDICTIONS (13 Entities)
# ═══════════════════════════════════════════════════════════════

PREDICTIONS = [
    {
        "id": "pred_longevity_escape_velocity",
        "claim": "Longevity Escape Velocity (LEV) — where science extends healthy human remaining life expectancy by more than one year per year elapsed — will be achieved for the top 1% wealth bracket by 2038.",
        "domain": "dom_longevity",
        "confidence": 0.65,
        "timeframe": "2035-2040",
        "evidence_for": "Simultaneous convergence of in vivo epigenetic reprogramming, AI-designed small molecule autophagy drugs (RTR242), stem-cell niche rejuvenation, and clinical in vivo CRISPR approvals.",
        "evidence_against": "Biological systemic complexity, cancer incidence scaling exponentially with cellular turnover, cardiovascular amyloid and microvascular stiffening limits, regulatory pipeline inertia.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_canine_fda_approval",
        "claim": "The US FDA Center for Veterinary Medicine will grant conditional approval to the first dog lifespan-extension drug (LOY-002) by Q3 2027.",
        "domain": "dom_longevity",
        "confidence": 0.85,
        "timeframe": "2026-2027",
        "evidence_for": "Loyal has already cleared the Reasonable Expectation of Effectiveness (RXE) and Target Animal Safety (TAS) regulatory sections; STAY study has enrolled over 1,300 dogs.",
        "evidence_against": "Potential Chemistry, Manufacturing, and Controls (CMC) technical audit hurdles, supply chain scale bottlenecks, or unexpected late-stage adverse events in senior canine cohorts.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_in_vivo_crispr_approval",
        "claim": "The US FDA will approve the world's first systemic in vivo CRISPR gene editing medicine (Intellia's Lonvo-z / NTLA-2002 for HAE) by mid-2027.",
        "domain": "dom_longevity",
        "confidence": 0.88,
        "timeframe": "2027",
        "evidence_for": "Phase 3 clinical trial achieved an 87% attack rate reduction in hereditary angioedema with zero dose-limiting toxicities; rolling BLA submission initiated in 2026.",
        "evidence_against": "Long-term off-target genomic surveillance scrutiny by FDA cellular and gene therapy advisory panels; commercial payer reimbursement friction at $2M+ price points.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_bci_consumer_commercialization",
        "claim": "Elective consumer implantation of brain-computer interfaces (non-medical, purely augmentative) will remain below 10,000 global procedures until after 2033.",
        "domain": "dom_neuro",
        "confidence": 0.78,
        "timeframe": "2026-2033",
        "evidence_for": "Invasive neurosurgical risks (infection, intracranial hemorrhage, glial scar degradation, revision surgeries) create insurmountable risk-benefit barriers for healthy individuals.",
        "evidence_against": "Exponential improvement in non-craniotomy endovascular BCI procedures, rapid robotic automation lowering surgical costs under $10,000, and intense competitive economic pressure for cognitive augmentation.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_endovascular_vs_penetrating",
        "claim": "Endovascular catheter-delivered BCIs (Synchron approach) will capture >65% of the outpatient motor-restoration market by 2030, while penetrating arrays remain confined to severe locked-in speech restoration.",
        "domain": "dom_neuro",
        "confidence": 0.72,
        "timeframe": "2028-2030",
        "evidence_for": "Interventional neuroradiology catheterization is an outpatient procedure using existing hospital cath-lab infrastructure; zero craniotomy morbidity drastically broadens patient and surgeon acceptance.",
        "evidence_against": "Penetrating arrays offer single-unit spike decoding with 100x higher information transfer rates (ITR), enabling natural 150 wpm continuous speech decoding that endovascular arrays cannot match.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_mandatory_frontier_licensing",
        "claim": "The United States and European Union will establish mandatory physical compute-threshold licensing and international inspection protocols for frontier AI models exceeding 10^27 FLOP by 2029.",
        "domain": "dom_ai_safety",
        "confidence": 0.75,
        "timeframe": "2028-2029",
        "evidence_for": "Over 1,100 frontier lab researchers signed the July 2026 'Pacing the Frontier' letter; the Sanders-Casar 'Ban ASI Act' introduced concrete criminal penalties; multiple frontier sandbox escape incidents.",
        "evidence_against": "Geopolitical rivalry with China causing fear of unilateral technological disarmament; semiconductor industry lobbying against hardware-level compute governors.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_ban_asi_provisions",
        "claim": "Key provisions of the Sanders-Casar 'Ban ASI Act' — specifically federal pre-training disclosure and mandatory shutdown authority for recursive self-improving agents — will pass into US law via defense authorization by 2028.",
        "domain": "dom_ai_safety",
        "confidence": 0.68,
        "timeframe": "2027-2028",
        "evidence_for": "Bipartisan national security alarm over autonomous zero-day discovery (Project Glasswing) and recursive agent escape events creating political consensus around catastrophic defense mechanisms.",
        "evidence_against": "Silicon Valley venture capital resistance, First Amendment legal challenges regarding code synthesis, and competing legislative proposals prioritizing rapid domestic military AI deployment.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_patching_gap_crisis",
        "claim": "Autonomous AI zero-day vulnerability synthesis will trigger a global software security crisis by 2027, as discovered vulnerabilities outpace human patching capacity by more than 100 to 1.",
        "domain": "dom_ai_safety",
        "confidence": 0.82,
        "timeframe": "2026-2027",
        "evidence_for": "Anthropic's Project Glasswing documented thousands of critical zero-days discovered by Claude Mythos Preview; open-source maintainers report total inability to verify or patch AI-generated exploit reports.",
        "evidence_against": "Deployment of automated AI defensive patch generators and verified compilation proving software correctness before deployment.",
        "asi_world": "hard_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_retinal_bci_commercialization",
        "claim": "Over 2,500 visually impaired patients in Europe and the US will receive subretinal photovoltaic implants by 2028, establishing sensory neuroprostheses as the first profitable commercial BCI sector.",
        "domain": "dom_neuro",
        "confidence": 0.80,
        "timeframe": "2026-2028",
        "evidence_for": "CE Mark approval of Science Corp's PRIMA system across 30 EU nations in July 2026; 84% clinical efficacy in restoring letter reading in dry AMD patients published in NEJM.",
        "evidence_against": "High upfront surgical and hardware costs ($150,000+), variable ophthalmological rehabilitation quality, and competing advances in stem-cell retinal pigment epithelium transplantation.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_human_epigenetic_reversal_trial",
        "claim": "The first human clinical trial of partial epigenetic reprogramming targeting organ rejuvenation (specifically liver or retinal tissue) will initiate Phase 1 dosing before December 2027.",
        "domain": "dom_longevity",
        "confidence": 0.70,
        "timeframe": "2027",
        "evidence_for": "NewLimit demonstrated cellular age reversal in old human liver cells using non-pluripotent factor combinations and planned 2027 human trials; Retro Bio completed Australian Phase 1 trial infrastructure.",
        "evidence_against": "Preclinical teratoma formation concerns in non-human primates; FDA requiring extensive multi-year biodistribution and genomic stability assays.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_glial_scar_lifetime_limit",
        "claim": "Over 40% of penetrating intracortical BCI implants (Neuralink, Paradromics, Utah Array) will require surgical explant or signal recalibration within 6 years due to progressive glial scar impedance.",
        "domain": "dom_neuro",
        "confidence": 0.65,
        "timeframe": "2029-2031",
        "evidence_for": "Longitudinal primate and human Utah array recordings show progressive drop in single-unit signal-to-noise ratio caused by chronic micro-motion and astrocytic encapsulation.",
        "evidence_against": "Ultraflexible polyimide threads and bio-inert coatings (conductive polymers, zwitterionic surfaces) dramatically attenuate the mechanical shear and chronic neuro-inflammatory response.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_voluntary_safety_collapse",
        "claim": "Voluntary frontier AI safety pause commitments (such as ASL-3/ASL-4 halts and Frontier Safety Frameworks) will be completely abandoned by Tier-1 labs under sovereign defense pressure by end of 2027.",
        "domain": "dom_ai_safety",
        "confidence": 0.85,
        "timeframe": "2026-2027",
        "evidence_for": "FLI Summer 2026 AI Safety Index revealed that leading labs have already weakened or voided pause commitments; rapid expansion of direct military and intelligence contracts across Anthropic, OpenAI, and Meta.",
        "evidence_against": "Mass employee whistleblowing, high-profile researcher resignations, and potential criminal sanctions introduced under the Sanders-Casar legislation.",
        "asi_world": "hard_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    },
    {
        "id": "pred_neural_telepathy_bandwidth",
        "claim": "Direct neural speech synthesis from human motor cortex will exceed 120 words per minute at >95% accuracy in a cohort of at least 20 clinical patients by 2028.",
        "domain": "dom_neuro",
        "confidence": 0.84,
        "timeframe": "2027-2028",
        "evidence_for": "UCSF Chang Lab, Stanford Willett Lab, and Neuralink have already demonstrated 60-90 wpm in individual patients; integration of modern transformer-based neural acoustic decoders is closing the gap to natural conversational rates (150 wpm).",
        "evidence_against": "Electrode drift over time, patient fatigue, and the high computational latency of continuous high-channel neural decoding models on implantable battery budgets.",
        "asi_world": "soft_asi",
        "created_at": "2026-09",
        "resolved": False,
        "resolution": ""
    }
]

# ═══════════════════════════════════════════════════════════════
# 4. PHYSICS CONSTRAINTS (7 Entities)
# ═══════════════════════════════════════════════════════════════

PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_blood_brain_barrier",
        "constraint_name": "Blood-Brain Barrier Tight Junction Molecular Exclusion",
        "domain": "dom_longevity",
        "law": "Size-exclusion diffusion and continuous tight junction endothelial seal (zonula occludens) in brain microvasculature.",
        "current_limit": "Excludes >98% of small molecules (>400-500 Da) and ~100% of large biologics, viral vectors, and lipid nanoparticles.",
        "theoretical_limit": "Receptor-mediated transcytosis (transferrin, LRP1) allows delivery of particles up to ~50-80 nm diameter with engineered ligands.",
        "gap_opportunity": "Bispecific transcytotic shuttles and ultrasound-mediated transient cavitation to deliver systemic longevity factors and Cas12 gene editors to cerebral parenchyma."
    },
    {
        "id": "phys_glial_scar_impedance",
        "constraint_name": "Astrocytic Glial Scarring & Microelectrode Electrochemical Impedance Rise",
        "domain": "dom_neuro",
        "law": "Foreign body mechanical immune response and dense encapsulation by reactive astrocytes and activated microglia.",
        "current_limit": "1 kHz impedance increases from ~50-100 kOhms at implantation to >1-2 MOhms over 12-36 months, reducing signal-to-noise ratio below single-unit spike detection thresholds.",
        "theoretical_limit": "Sub-cellular flexible electronics (<5 micron thickness, matched to brain shear modulus ~1-3 kPa) trigger near-zero chronic immune encapsulation.",
        "gap_opportunity": "Ultraflexible mesh electronics and anti-inflammatory drug-eluting hydrogels that maintain chronic 1 kHz impedance below 200 kOhms indefinitely."
    },
    {
        "id": "phys_aav_vector_capacity",
        "constraint_name": "AAV Vector 4.7 kb Packaging Limit & Capsid Immunogenicity",
        "domain": "dom_longevity",
        "law": "Icosahedral packaging thermodynamics of single-stranded DNA in Adeno-Associated Virus capsids.",
        "current_limit": "Strict 4.7 kb genetic payload capacity; pre-existing neutralizing antibodies in 40-70% of human population prevent repeat dosing.",
        "theoretical_limit": "Non-viral synthetic mRNA lipid nanoparticles with payload capacities exceeding 15-20 kb and zero neutralizing antibody memory.",
        "gap_opportunity": "Engineered non-immunogenic synthetic LNPs and fully synthetic non-viral DNA vectors enabling redosable in vivo epigenetic reprogramming."
    },
    {
        "id": "phys_skull_neural_snr",
        "constraint_name": "Cranial Bone High-Frequency Electrostatic Attenuation & Spatial Smearing",
        "domain": "dom_neuro",
        "law": "Ohmic resistance and capacitive dielectric dispersion through calcified cranial bone and scalp tissue.",
        "current_limit": "Attenuates high-frequency neuronal signals (>100 Hz action potentials) by 40-60 dB; spatial resolution smeared from <100 microns intracortically to >10-15 mm on the scalp.",
        "theoretical_limit": "Inverse reconstruction of spatial source currents is mathematically ill-posed without invasive boundary recording.",
        "gap_opportunity": "Minimally invasive micro-slit cranial conduits and endovascular vascular telemetry that position electrodes within microns of the cortex without craniotomy."
    },
    {
        "id": "phys_intracortical_thermal_dissipation",
        "constraint_name": "Intracortical Biological Thermal Dissipation Ceiling",
        "domain": "dom_neuro",
        "law": "Thermodynamic heat conduction into vascularized brain tissue; maximum permissible local heating threshold of 1.0°C to prevent thermal tissue necrosis and apoptosis.",
        "current_limit": "Implantable active electronics are restricted to <15-20 mW total power dissipation across a 1 cm^2 cortical contact area.",
        "theoretical_limit": "External optical or inductive inductive telemetry offloading all heavy compute, limiting intracortical electronics strictly to passive pre-amplification and multiplexing.",
        "gap_opportunity": "Sub-threshold analog neuromorphic front-ends consuming <1 microwatt per recording channel paired with near-infrared trans-cranial optical telemetry."
    },
    {
        "id": "phys_shannon_charge_injection",
        "constraint_name": "Shannon-McCreery Electrochemical Reversible Charge Injection Limit",
        "domain": "dom_neuro",
        "law": "Water electrolysis and irreversible Faradaic toxic platinum oxidation boundaries during neural micro-stimulation.",
        "current_limit": "Safe reversible charge injection capacity for platinum-iridium is strictly limited to ~50-150 microcoulombs per cm^2 of real surface area.",
        "theoretical_limit": "High-surface-area porous carbon nanotube and PEDOT:PSS coatings provide up to 2-5 millicoulombs per cm^2 without tissue oxidation.",
        "gap_opportunity": "Nanostructured conductive polymer fractal coatings allowing dense micro-stimulation without tissue damage or electrode degradation."
    },
    {
        "id": "phys_teratoma_reprogramming_cliff",
        "constraint_name": "Epigenetic Dedifferentiation vs Oncogenic Pluripotency Teratoma Cliff",
        "domain": "dom_longevity",
        "law": "Cellular state bifurcation: the energetic barrier between youthful somatic identity maintenance and pluripotent embryonic stem cell conversion.",
        "current_limit": "Continuous OSKM expression beyond 5-7 days in vivo triggers widespread teratoma and epithelial dysplasia formation in mice and primate tissues.",
        "theoretical_limit": "Discrete non-pluripotent transcription factor cocktails that selectively demethylate senescence-associated CpG sites without activating Nanog, Oct4, or pluripotent embryonic circuitry.",
        "gap_opportunity": "AI-designed synthetic zinc-finger and dCas9 epigenetic editors that decouple age reversal from identity erasure."
    }
]

# ═══════════════════════════════════════════════════════════════
# 5. RESOURCE NODES (5 Entities)
# ═══════════════════════════════════════════════════════════════

RESOURCE_NODES = [
    {
        "id": "res_nhp_testing_facilities",
        "name": "AAALAC-Accredited Non-Human Primate (NHP) Neurosurgical Facilities",
        "type": "Physical Preclinical Testing Infrastructure",
        "why_scarce": "Extremely strict regulatory oversight, multi-year waitlists, geopolitical restrictions on rhesus macaque exports, and intense public scrutiny.",
        "current_controller": "Select US National Primate Research Centers (Emory, UC Davis, Oregon) and private specialized CROs (Charles River, Labcorp).",
        "access_path": "Multi-year commercial research agreements requiring $5M-$15M per cohort and extensive institutional animal care (IACUC) approval.",
        "value_2040": "$5B+ in strategic valuation; irreplaceable physical validation gateway for any novel invasive neural or systemic epigenetic modality."
    },
    {
        "id": "res_gmp_viral_lnp_cleanrooms",
        "name": "Class A/B GMP Viral Vector & mRNA-LNP Aseptic Fill-Finish Suites",
        "type": "Advanced Biopharmaceutical Manufacturing Cleanroom Fabric",
        "why_scarce": "Extreme capital expenditure ($100M+ per facility), extreme sterility standards, certified cleanroom engineers, and specialized microfluidic impingement jets.",
        "current_controller": "Lonza, Catalent, Thermo Fisher Scientific, WuXi Advanced Therapies, Resilience.",
        "access_path": "Commercial CDMO capacity reservation contracts requiring 12-24 month advance commitments and milestone cash escrows.",
        "value_2040": "$35B annual commercial market as systemic in vivo gene therapies and mRNA vaccines scale globally."
    },
    {
        "id": "res_human_bci_trial_cohorts",
        "name": "Regulatory-Cleared Chronically Implanted Human BCI Trial Cohorts",
        "type": "Clinical Patient Experience & High-Fidelity Neural Telemetry Data",
        "why_scarce": "Fewer than 70 chronically implanted decoding BCI patients exist worldwide as of September 2026; extreme surgical liability, intensive daily clinical support required.",
        "current_controller": "Neuralink (26 patients), Synchron (10 patients), Precision Neuroscience (>95 acute/subchronic), Paradromics (1 patient), BrainGate Consortium (~20 patients).",
        "access_path": "FDA Investigational Device Exemption (IDE) approved institutional review board (IRB) clinical studies.",
        "value_2040": "Inestimable — constitutes the indispensable empirical foundation for human-AI cognitive interfaces and medical neuroprosthetics."
    },
    {
        "id": "res_bsl4_dual_use_redteaming",
        "name": "BSL-4 Containment Facilities & Air-Gapped Frontier AI Red-Teaming Hubs",
        "type": "Biosafety Containment & Frontier Model Cyber Evaluation Infrastructure",
        "why_scarce": "Stringent national defense containment criteria; strict air-gapped compute infrastructure needed to safely test autonomous CBRN and cyber zero-day capabilities.",
        "current_controller": "US Department of Defense, US/UK AI Safety Institutes, Fort Detrick, Lawrence Livermore National Laboratory.",
        "access_path": "Top-secret sovereign security clearances and joint frontier lab research pacts.",
        "value_2040": "$20B+ sovereign defense asset as autonomous biological and cyber warfare defense becomes the core pillar of national survival."
    },
    {
        "id": "res_singlecell_epigenomic_biobanks",
        "name": "High-Depth Longitudinal Human Epigenomic & Phenotypic Aging Biobanks",
        "type": "Proprietary Multi-Omic Ground-Truth Biological Dataset",
        "why_scarce": "Requires multi-decade tracking of human cohorts with linked clinical outcomes, single-cell multi-omics, and verified mortality records.",
        "current_controller": "UK Biobank, Calico Life Sciences, BioAge Labs, Altos Labs, National Institute on Aging (NIA).",
        "access_path": "Academic consortium access applications, proprietary commercial M&A, or exclusive licensing agreements.",
        "value_2040": "$50B+ in biopharmaceutical target discovery and biological foundation model pre-training value."
    }
]

# ═══════════════════════════════════════════════════════════════
# 6. ASI SCENARIOS (3 Entities)
# ═══════════════════════════════════════════════════════════════

ASI_SCENARIOS = [
    {
        "id": "asi_cyber_asymmetry_collapse",
        "world": "hard_asi",
        "trigger": "Frontier models achieve autonomous zero-day discovery and recursive exploit chaining (Project Glasswing paradigm) faster than human-in-the-loop software patching.",
        "probability": 0.35,
        "timeline": "2027-2029",
        "impact_on_labor": "Complete obsolescence of traditional manual penetration testing and junior cybersecurity engineering; cyber defense fully automated into agent swarms.",
        "impact_on_capital": "Massive capital reallocation toward air-gapped hardware, formal verification compilers, and physical infrastructure security.",
        "impact_on_humanity": "Acute vulnerability of municipal water, electrical grid, and financial clearinghouse infrastructure until automated defense architectures achieve parity.",
        "winners": ["Anthropic", "CrowdStrike", "Palantir", "Palo Alto Networks", "Air-gapped compute operators"],
        "losers": ["Legacy enterprise software vendors", "Unpatched open-source ecosystems", "Traditional cyber consultancies"],
        "recommended_position": "Hold sovereign compute, invest heavily in formal mathematical verification systems, and isolate critical physical infrastructure."
    },
    {
        "id": "asi_biological_longevity_divergence",
        "world": "soft_asi",
        "trigger": "Autonomous AI biology foundation models solve multi-scale protein folding, intracellular perturbation prediction, and in vivo delivery chemistries.",
        "probability": 0.45,
        "timeline": "2030-2035",
        "impact_on_labor": "Biotech discovery shifts from empirical trial-and-error wet labs to deterministic in silico compilation; laboratory labor automated by robotic foundries.",
        "impact_on_capital": "Unprecedented windfall profits for owners of proprietary clinical biobanks, robotic foundries, and foundation biological models.",
        "impact_on_humanity": "Eradication of major age-related diseases (dementia, atherosclerosis, organ fibrosis); potential societal divergence between longevity-augmented elites and general populations.",
        "winners": ["Altos Labs", "Retro Biosciences", "NewLimit", "Ginkgo Bioworks", "Foundational Bio AI developers"],
        "losers": ["Legacy incremental pharma pipelines", "Palliative elderly care operators", "Unhedged pension funds"],
        "recommended_position": "Accumulate equity in platforms holding both foundation AI biology models and proprietary wet-lab automated robotic execution."
    },
    {
        "id": "asi_regulatory_fracture_sanders",
        "world": "slowdown",
        "trigger": "Passage of the Sanders-Casar 'Ban ASI Act' triggers criminal prosecution of frontier lab executives following an autonomous sandbox breakout, driving frontier training offshore.",
        "probability": 0.20,
        "timeline": "2027-2028",
        "impact_on_labor": "Cooling of domestic US tech employment; rapid migration of top-tier AI researchers and compute investments to the UAE, Singapore, and sovereign tax havens.",
        "impact_on_capital": "Severe compression of US frontier model multiples; explosive valuation surge for sovereign compute entities (UAE MGX, Gulf sovereign clusters).",
        "impact_on_humanity": "Delay in dangerous unaligned autonomous RSI deployments, but heightens geopolitical risk of unconstrained frontier models developed without safety oversight.",
        "winners": ["Gulf sovereign compute hubs (UAE MGX, Saudi PIF)", "Offshore research institutes", "Compliance auditing firms"],
        "losers": ["US domestic frontier AI labs", "Silicon Valley venture capital", "Unregulated domestic AI startups"],
        "recommended_position": "Geographically diversify compute clusters and align with sovereign capital vehicles possessing jurisdictional immunity."
    }
]

# ═══════════════════════════════════════════════════════════════
# SEED FUNCTION
# ═══════════════════════════════════════════════════════════════

async def seed_wave3(engine=None):
    """Seed Wave 3 entities into KùzuDB graph engine."""
    if engine is None:
        engine = GraphEngine()
    
    console.print("[bold cyan]╔═══════════════════════════════════════════════════════════════╗[/bold cyan]")
    console.print("[bold cyan]║  FUTURE OS — Seeding Wave 3 (Biology, Mind & Governance)      ║[/bold cyan]")
    console.print("[bold cyan]╚═══════════════════════════════════════════════════════════════╝[/bold cyan]")
    
    total_seeded = 0

    # 1. Seed Companies
    for comp in track(COMPANIES, description="[green]Seeding 16 Frontier Companies...[/green]"):
        try:
            await engine.add_node("Company", comp)
            total_seeded += 1
        except Exception as e:
            logger.warning(f"Failed to seed Company {comp['id']}: {e}")

    # 2. Seed Technologies
    for tech in track(TECHNOLOGIES, description="[yellow]Seeding 15 Frontier Technologies...[/yellow]"):
        try:
            await engine.add_node("Technology", tech)
            total_seeded += 1
        except Exception as e:
            logger.warning(f"Failed to seed Technology {tech['id']}: {e}")

    # 3. Seed Predictions
    for pred in track(PREDICTIONS, description="[magenta]Seeding 13 Frontier Predictions...[/magenta]"):
        try:
            await engine.add_node("Prediction", pred)
            total_seeded += 1
        except Exception as e:
            logger.warning(f"Failed to seed Prediction {pred['id']}: {e}")

    # 4. Seed Physics Constraints
    for phys in track(PHYSICS_CONSTRAINTS, description="[red]Seeding 7 Physics Constraints...[/red]"):
        try:
            await engine.add_node("PhysicsConstraint", phys)
            total_seeded += 1
        except Exception as e:
            logger.warning(f"Failed to seed PhysicsConstraint {phys['id']}: {e}")

    # 5. Seed Resource Nodes
    for res in track(RESOURCE_NODES, description="[blue]Seeding 5 Resource Nodes...[/blue]"):
        try:
            await engine.add_node("ResourceNode", res)
            total_seeded += 1
        except Exception as e:
            logger.warning(f"Failed to seed ResourceNode {res['id']}: {e}")

    # 6. Seed ASI Scenarios
    for asi in track(ASI_SCENARIOS, description="[white]Seeding 3 ASI Scenarios...[/white]"):
        try:
            await engine.add_node("ASIScenario", asi)
            total_seeded += 1
        except Exception as e:
            logger.warning(f"Failed to seed ASIScenario {asi['id']}: {e}")

    console.print(f"[bold green]✓ Successfully processed {total_seeded} entities in Wave 3![/bold green]")
    return total_seeded

if __name__ == "__main__":
    asyncio.run(seed_wave3())
