import sys
from pathlib import Path

content = '''"""Wave 5 Seed Data for Future OS Knowledge Graph.

Covers:
1. AI Drug Discovery & Computational Biology (Isomorphic, Xaira, Insilico, Recursion, Eikon, Genesis, insitro, Chai, Iambic, Generate, Schrodinger, XtalPi)
2. Next-Generation Nuclear: Fission Goes Small & Restarts (Oklo, NuScale, TerraPower, X-energy, Kairos, Rolls-Royce, Westinghouse, GE Vernova Hitachi, CNNC, Crane/TMI-1, Palisades)
3. The Geothermal Renaissance (Fervo Energy, Quaise Energy, Sage Geosystems)
4. Space Resources & Asteroid Mining (AstroForge, TransAstra)

Includes:
- 28 Company nodes
- 18 Technology nodes
- 14 Prediction nodes
- 8 PhysicsConstraint nodes
- 8 ResourceNode nodes
- 3 ASIScenario nodes
- seed_wave5(engine) function to insert all entities into KùzuDB.
"""

from __future__ import annotations

import json
import logging
from typing import Any, Dict, List

logger = logging.getLogger(__name__)

# =============================================================================
# 1. COMPANIES (28 ENTITIES)
# =============================================================================

COMPANIES: List[Dict[str, Any]] = [
    # --- AI Drug Discovery & Computational Biology ---
    {
        "id": "comp_isomorphic",
        "name": "Isomorphic Labs",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Transform drug discovery into a computable information-processing problem using multimodal biological foundation models.",
        "infrastructure_layer": "Biological Foundation Models & De Novo Molecular Design",
        "monopoly_vector": "IsoDDE Multimodal Structural Prediction & De Novo Biologics Synthesis",
        "moat_type": "AlphaFold 3 lineage, proprietary IsoDDE design engine, DeepMind compute co-location, Demis Hassabis Nobel-tier talent density",
        "founder_leverage": "Demis Hassabis (2024 Nobel Chemistry) sovereign AI standing and Alphabet multi-gigawatt compute access",
        "terafab_relationship": "Priority access to Google Cloud TPU v5e/v6 Trillium clusters for all-atom conformational dynamic diffusion runs",
        "capital_path": "Commercial Alphabet subsidiary. Raised $600M external round in April 2025; completed $2.1B Series B in May 2026 led by Thrive Capital and Alphabet. Holds partnerships with Eli Lilly ($45M upfront, up to $1.7B) and Novartis ($37.5M upfront, up to $1.2B). Public commitment to initiate human Phase 1 dosing by late 2026.",
        "asi_survival": "High - First-principles biological computation forms the foundation for automated post-biological therapeutics",
        "created_at": "2026-09",
    },
    {
        "id": "comp_xaira",
        "name": "Xaira Therapeutics",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Re-engineer medicine from first principles by designing synthetic, non-natural proteins and multi-specific biologics.",
        "infrastructure_layer": "De Novo Structural Biologics & Cellular Foundation Models",
        "monopoly_vector": "De Novo Protein Diffusion & Virtual Cell Phenotypic Simulation",
        "moat_type": "Exclusive commercial rights to Baker Lab RFdiffusion/RFantibody, 25.6M-cell X-Cell virtual cell model, ARCH/Foresite $1B+ balance sheet",
        "founder_leverage": "David Baker (2024 Nobel Chemistry) structural bio design + Marc Tessier-Lavigne (ex-Genentech CSO, ex-Rockefeller/Stanford Pres)",
        "terafab_relationship": "Custom GPU clusters running equivariant SE(3) diffusion for antibody CDR loop generation",
        "capital_path": "Launched April 2024 with >$1.0B committed capital co-incubated by ARCH Venture Partners and Foresite Labs. Backed by F-Prime, NEA, Sequoia, Lux, Lightspeed.",
        "asi_survival": "High - Generative de novo protein design replaces random evolutionary search with engineered molecular nanotechnology",
        "created_at": "2026-09",
    },
    {
        "id": "comp_insilico",
        "name": "Insilico Medicine",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Automate end-to-end preclinical drug discovery from causal target identification to generative chemistry and automated wet-lab validation.",
        "infrastructure_layer": "Generative Chemistry & Closed-Loop Robotic Biofoundries",
        "monopoly_vector": "End-to-End Generative Small Molecule Synthesis & Clinical Translation",
        "moat_type": "Proprietary PandaOmics target engine, Chemistry42 molecular generator, fully autonomous Life Star robotic wet-lab in Suzhou",
        "founder_leverage": "Alex Zhavoronkov longevity science leadership and dual-hub US/Asia capital mobilization",
        "terafab_relationship": "Hybrid cloud compute optimizing generative reinforcement learning chemistry workflows",
        "capital_path": "Raised >$400M private equity. Lead drug rentosertib (ISM001-055, TNIK inhibitor for IPF) went from concept to Phase 1 in 30 months for <$2.6M. Positive Phase IIa published in Nature Medicine June 2025 (+98.4 mL FVC). Initiated global registrational Phase III trial on July 7, 2026.",
        "asi_survival": "High - First platform to deliver a clinically validated de novo target and de novo molecule into registrational human Phase 3",
        "created_at": "2026-09",
    },
    {
        "id": "comp_recursion",
        "name": "Recursion Pharmaceuticals",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Decode biology to radically improve lives by industrializing biological experimentation through phenomics and high-content imaging.",
        "infrastructure_layer": "Phenomic Computer Vision & Industrial Automated Wet Labs",
        "monopoly_vector": "High-Throughput Cell-Painting Data Monopsony & Phenotypic Drug Rescue",
        "moat_type": "BioHive-2 supercomputer (4,032 NVIDIA H100 GPUs), proprietary 50+ petabyte phenomic image database, Exscientia precision chemistry integration",
        "founder_leverage": "Najat Khan (CEO, ex-J&J CDSO) clinical rigor and Chris Gibson (Executive Chairman) platform vision",
        "terafab_relationship": "BioHive-2 on-premise supercomputing cluster delivering >2 exaflops of FP8 AI compute",
        "capital_path": "Public (NASDAQ: RXRX, ~$1.81B market cap Sep 2026). Acquired Exscientia for $688M in Nov 2024. Restructured pipeline in May/June 2025 following REC-994 Phase 2 discontinuation; Najat Khan assumed CEO role Jan 1, 2026.",
        "asi_survival": "Medium-High - Scale phenomics provides vast foundational training data but faces ongoing human clinical translation friction",
        "created_at": "2026-09",
    },
    {
        "id": "comp_eikon",
        "name": "Eikon Therapeutics",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Track single-molecule dynamics in living cells to drug historically intractable protein-protein interactions.",
        "infrastructure_layer": "Super-Resolution Live-Cell Imaging & Quantitative Pharmacology",
        "monopoly_vector": "Single-Molecule Tracking Microscopy & Kinetic Binding Profiling",
        "moat_type": "Proprietary Eric Betzig super-resolution fluorescence microscopy patents, ex-Merck R&D leadership (Roger Perlmutter)",
        "founder_leverage": "Dr. Roger Perlmutter (ex-Merck R&D President who drove Keytruda development)",
        "terafab_relationship": "GPU-accelerated optical image processing transforming terabytes of live-cell laser video into kinetic binding trajectories",
        "capital_path": "Public (NASDAQ: EIKN). Completed upsized $381M IPO on Feb 5, 2026; aggregate private and public funding exceeds $1.5B. Lead asset EIK1001 (TLR7/8 agonist) in Phase 2/3 trials.",
        "asi_survival": "Medium-High - Real-time observation of living intracellular dynamics bypasses static crystalline approximations",
        "created_at": "2026-09",
    },
    {
        "id": "comp_genesis",
        "name": "Genesis Therapeutics",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Harness 3D spatial graph neural networks and molecular simulation to generate small molecules for undruggable targets.",
        "infrastructure_layer": "Physics-Informed Spatial Graph Neural Networks",
        "monopoly_vector": "GEMS 3D Generative Molecular Structural Optimization",
        "moat_type": "Proprietary GEMS spatial equivariant architecture, deep commercial partnerships with Eli Lilly ($670M), Genentech ($670M), Gilead ($35M)",
        "founder_leverage": "Evan Feinberg Stanford AI/biophysics pedigree and backing from a16z, Rock Springs, NVIDIA NVentures",
        "terafab_relationship": "Cloud GPU clusters running iterative 3D GNN molecular dynamics",
        "capital_path": "Private. Raised >$280M total venture capital ($200M Series B in August 2023 co-led by a16z and Rock Springs). Multiple milestone-bearing pharma alliances.",
        "asi_survival": "Medium - Highly specialized structural engine that must prove clinical superiority over open diffusion baselines",
        "created_at": "2026-09",
    },
    {
        "id": "comp_insitro",
        "name": "insitro",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Apply machine learning to pooled CRISPR genetic perturbation and cellular disease modeling to discover novel therapeutics.",
        "infrastructure_layer": "Functional Genomics & Machine Learning Perturbation Biology",
        "monopoly_vector": "Cellular Genetic Perturbation Mapping & Target Identification",
        "moat_type": "Daphne Koller machine learning leadership, proprietary high-throughput pooled screening automation, Bristol Myers Squibb alliance ($2B+)",
        "founder_leverage": "Daphne Koller (MacArthur Fellow, Coursera co-founder, Stanford AI Professor)",
        "terafab_relationship": "High-throughput cloud compute processing multi-modal single-cell transcriptomic and imaging datasets",
        "capital_path": "Private. Raised >$750M in venture funding (a16z, ARCH, Temasek, SoftBank) + >$140M in collaboration upfronts. Internal preclinical metabolic lead BAT-01 in IND-enabling studies.",
        "asi_survival": "Medium-High - Pioneer in causal functional genomics, but reliant on external pharma partners for clinical development",
        "created_at": "2026-09",
    },
    {
        "id": "comp_chai",
        "name": "Chai Discovery",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Build open molecular foundation models that predict and reprogram biological molecular interactions.",
        "infrastructure_layer": "Open Molecular Foundation Models & Generative Antibody Engineering",
        "monopoly_vector": "Open Multimodal Molecular Complex Prediction & Commercial Enterprise Design",
        "moat_type": "Chai-1 foundation model (competitive with AlphaFold 3 across proteins, nucleic acids, ligands), lean engineering velocity, OpenAI/Thrive backing",
        "founder_leverage": "Joshua Meier (ex-OpenAI, ex-Meta FAIR lead author of ESM language models)",
        "terafab_relationship": "Massive GPU training runs across Azure/Oracle clusters for multimodal diffusion foundation models",
        "capital_path": "Private. Founded in 2024 with $30M seed (OpenAI, Thrive Capital); closed $400M Series C at $3.8B valuation in July 2026 led by Index Ventures.",
        "asi_survival": "High - Open-source base model combined with high-margin enterprise design contracts challenges proprietary black-box lab models",
        "created_at": "2026-09",
    },
    {
        "id": "comp_iambic",
        "name": "Iambic Therapeutics",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Unify quantum physics simulation and deep generative learning to synthesize best-in-class selective clinical therapeutics.",
        "infrastructure_layer": "Physics-Informed Deep Generative Chemistry",
        "monopoly_vector": "Kinase Subtype Selectivity & Brain-Penetrant Molecular Design",
        "moat_type": "NeuralWave and Enchant platforms, NVIDIA co-development and technical integration, clinical differentiation on CNS oncology targets",
        "founder_leverage": "Tom Miller (Caltech Chemistry Professor) biophysical simulation authority",
        "terafab_relationship": "NVIDIA GPU acceleration utilizing TensorRT for molecular energy surface modeling",
        "capital_path": "Private. Raised >$150M+ (Series B $100M in 2023 co-led by Ascenta/Abingworth with NVIDIA). Lead asset IAM1363 (selective brain-penetrant HER2 inhibitor) in Phase 1/1b clinical trials (NCT06253871).",
        "asi_survival": "Medium - Proven clinical selectivity in humans, but faces fierce competition from large pharma kinase pipelines",
        "created_at": "2026-09",
    },
    {
        "id": "comp_generate",
        "name": "Generate:Biomedicines",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Pioneer generative biology to program proteins with tailored structural and therapeutic attributes on demand.",
        "infrastructure_layer": "Generative Protein Diffusion & Engineered Biologics",
        "monopoly_vector": "Chroma De Novo Protein Diffusion & Engineered Monoclonal Antibodies",
        "moat_type": "Chroma generative diffusion platform, Flagship Pioneering institutional scaling machine, lead biologic in registrational Phase 3",
        "founder_leverage": "Mike Nally (CEO, ex-Merck CMO) and Noubar Afeyan (Flagship Pioneering founder)",
        "terafab_relationship": "High-density cloud GPU clusters running generative diffusion on 3D protein atomic coordinates",
        "capital_path": "Public (NASDAQ: GENB). Completed $400M IPO in Feb 2026; raised >$700M prior venture capital. Lead de novo mAb GB-0895 (anti-TSLP for severe asthma) actively enrolling registrational Phase 3 SOLAIRIA trials.",
        "asi_survival": "High - First generative diffusion player with a de novo designed macromolecule in active global Phase 3 clinical trials",
        "created_at": "2026-09",
    },
    {
        "id": "comp_schrodinger",
        "name": "Schrödinger",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Provide the global physics-based computational operating system for molecular modeling and material discovery.",
        "infrastructure_layer": "Physics-Based Free Energy Perturbation (FEP+) Simulation",
        "monopoly_vector": "Computational Chemistry Software Standard & Industrial FEP+ Monopsony",
        "moat_type": "Ubiquitous deployment across top-20 global pharma, WaterMap and FEP+ patent moat, recurring high-margin software cash flow",
        "founder_leverage": "Ramy Farid computational biophysics tenure and deep integration with global pharmaceutical medicinal chemistry departments",
        "terafab_relationship": "Massive consumer of cloud HPC instances running rigorous quantum-mechanical and thermodynamic free-energy simulations",
        "capital_path": "Public (NASDAQ: SDGR, ~$1.4B market cap Sep 2026). Profitable software business subsidizes internal pipeline. SGR-1505 (MALT1 inhibitor) granted FDA Fast Track; SGR-2921 discontinued Aug 2025 due to target-related clinical toxicity.",
        "asi_survival": "Medium-High - Foundational software layer remains indispensable, but must integrate deep generative diffusion to prevent model bypass",
        "created_at": "2026-09",
    },
    {
        "id": "comp_xtalpi",
        "name": "XtalPi",
        "domain": "AI Drug Discovery & Computational Biology",
        "vision": "Integrate quantum physics, artificial intelligence, and robotic automation to accelerate molecular and advanced materials discovery.",
        "infrastructure_layer": "Quantum Chemical Physics & High-Throughput Robotic Wet Labs",
        "monopoly_vector": "Automated Chemical Synthesis Robotics & Crystal Polymorph Screening",
        "moat_type": "Historic HKEX Chapter 18C specialist listing, massive automated synthesis robot farm in Shenzhen, Pfizer Paxlovid polymorph validation",
        "founder_leverage": "Shuhao Wen quantum physics background and dual capital access to Chinese industrial manufacturing and global pharma",
        "terafab_relationship": "Hybrid cloud supercomputing clusters coupled with physical robotic microfluidic synthesis workstations",
        "capital_path": "Public (HKEX: 2228, ~$3.2B market cap Sep 2026). Listed June 13, 2024 as the first Specialist Technology Company under Chapter 18C. Profitable commercial services engine serving Pfizer and global chemical conglomerates.",
        "asi_survival": "High - Robotic synthesis automation grounds computational predictions in physical chemical reality, avoiding pure software hallucination",
        "created_at": "2026-09",
    },

    # --- Next-Generation Nuclear & Micro-Fission ---
    {
        "id": "comp_oklo",
        "name": "Oklo Inc.",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Deploy fast-neutron microreactors to provide zero-carbon baseload electricity and industrial heat directly to AI hyperscalers.",
        "infrastructure_layer": "Fast Fission Microreactors & Behind-the-Meter Datacenter Baseload",
        "monopoly_vector": "On-Site Liquid Sodium Microreactor Colocation & Dedicated Datacenter PPAs",
        "moat_type": "Sam Altman capital network, passive safety design, fuel recycling authorization, Aurora powerhouse small footprint",
        "founder_leverage": "Sam Altman (Chairman, early backer) and Jacob DeWitte (MIT nuclear engineering PhD)",
        "terafab_relationship": "Direct behind-the-meter colocation partner for Microsoft/OpenAI and Meta AI datacenter campuses",
        "capital_path": "Public (NYSE: OKLO, ~$7.7B market cap Sep 2026). Closed SPAC merger May 2024; holds ~$3B in balance sheet liquidity. Signed 500 MW Equinix agreement ($25M prepayment) and 1.2 GW Meta Ohio campus agreement (Jan 2026). Centrus HALEU LOI signed June 2026.",
        "asi_survival": "Critical - Dedicated modular nuclear power bypasses 7-year grid interconnection queues for gigawatt AI superclusters",
        "created_at": "2026-09",
    },
    {
        "id": "comp_nuscale",
        "name": "NuScale Power",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Commercialize modular light-water small reactors to replace retiring coal plants and power heavy industrial infrastructure.",
        "infrastructure_layer": "Modular Integral Light-Water SMRs",
        "monopoly_vector": "NRC Standard Design Approved Modular Light Water Reactor Fleet",
        "moat_type": "Only SMR designer with full NRC Design Certification and 77 MWe Standard Design Approval (SDA), Fluor Corporation engineering backing",
        "founder_leverage": "John Hopkins executive leadership and institutional regulatory navigation",
        "terafab_relationship": "Potential grid power supplier to regional transmission organizations serving cloud datacenters",
        "capital_path": "Public (NYSE: SMR, ~$3.5B market cap Sep 2026). Survived cancellation of UAMPS CFPP in Nov 2023. Restructured via ENTRA1 Energy global partnership; actively executing RoPower 462 MWe FEED in Romania and evaluating 6 GW program with TVA.",
        "asi_survival": "Medium - Proven LWR technology faces economic headwinds and high CapEx/MWh compared to rapid geothermal deployment",
        "created_at": "2026-09",
    },
    {
        "id": "comp_terrapower",
        "name": "TerraPower",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Scale advanced sodium-cooled fast reactors with integrated molten salt thermal storage to deliver flexible gigawatt power.",
        "infrastructure_layer": "Advanced Fast Neutron Fission & Molten Salt Energy Storage",
        "monopoly_vector": "Natrium Fast Reactor Dispatchable Baseload & Megawatt Peaking",
        "moat_type": "Bill Gates balance sheet and advocacy, DOE ARDP $2B cost-share grant, Kemmerer Wyoming brownfield site transmission rights",
        "founder_leverage": "Bill Gates (Founder & Chairman) patient multi-decade capital backing",
        "terafab_relationship": "Targeted supplier for Meta's multi-gigawatt Midwest and Western AI compute campuses",
        "capital_path": "Private. Raised >$1B private capital + $2B DOE ARDP award. Executed Jan 2026 agreement with Meta for up to 8 Natrium plants (2.8 GW baseload, 4.0 GW peak). NRC issued Kemmerer Unit 1 Construction Permit on March 4, 2026; nuclear construction commenced April 23, 2026.",
        "asi_survival": "High - Molten salt thermal buffer provides 500 MWe peak output matching dynamic AI training and inference load surges",
        "created_at": "2026-09",
    },
    {
        "id": "comp_xenergy",
        "name": "X-energy",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Deploy high-temperature gas-cooled pebble-bed reactors and meltdown-proof TRISO fuel for industrial power and clean hydrogen.",
        "infrastructure_layer": "High-Temperature Gas-Cooled Pebble-Bed Reactors (HTGR)",
        "monopoly_vector": "TRISO-X Fuel Fabrication & Modular High-Temperature Process Heat",
        "moat_type": "Meltdown-proof TRISO fuel IP, Amazon Climate Pledge Fund backing, Dow industrial chemical site co-location",
        "founder_leverage": "Kam Ghaffarian (Co-founder, serial deep-tech founder of Axiom Space, Intuitive Machines)",
        "terafab_relationship": "Anchor nuclear partner for Amazon Web Services (Energy Northwest 320-960 MWe project)",
        "capital_path": "Private. Raised $500M Series C-1 in Oct 2024 led by Amazon Climate Pledge Fund. Long Mott Seadrift TX CPA submitted March 2025; NRC issued Environmental FONSI in May 2026. Targeting >5 GW of SMR capacity with Amazon by 2039.",
        "asi_survival": "High - High-temperature steam and electricity enables co-located AI computing and zero-carbon industrial chemical refining",
        "created_at": "2026-09",
    },
    {
        "id": "comp_kairos",
        "name": "Kairos Power",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Commercialize low-pressure fluoride salt-cooled high-temperature reactors utilizing ceramic pebble fuel for cost-competitive clean energy.",
        "infrastructure_layer": "Fluoride Salt-Cooled High-Temperature Reactors (KP-FHR)",
        "monopoly_vector": "Low-Pressure Molten FLiBe Salt Cooling & Google Corporate Offtake",
        "moat_type": "First corporate SMR master PPA with Google (500 MW), dual NRC Construction Permits for Hermes 1 & Hermes 2 test reactors in Oak Ridge TN",
        "founder_leverage": "Mike Laufer (CEO) and Per Peterson (UC Berkeley nuclear chair) technical salt-cooling authority",
        "terafab_relationship": "Exclusive corporate SMR fleet provider powering Google Cloud datacenter clusters across the TVA territory",
        "capital_path": "Private. Backed by private equity and DOE ARDP awards. Signed landmark 500 MW master PPA with Google in Oct 2024. Hermes 1 CP issued Dec 2023; Hermes 2 CP issued Nov 2024; ground broken on Hermes 2 in April 2026.",
        "asi_survival": "High - Low-pressure coolant eliminates heavy containment vessels, accelerating fabrication and reducing capital costs",
        "created_at": "2026-09",
    },
    {
        "id": "comp_rolls_royce_smr",
        "name": "Rolls-Royce SMR",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Standardize factory-manufactured modular pressurized water reactors to re-industrialize European civil nuclear capacity.",
        "infrastructure_layer": "Factory-Fabricated Modular Pressurized Water Reactors",
        "monopoly_vector": "European Sovereign Nuclear Fleet & Industrial Consortium Standardization",
        "moat_type": "Rolls-Royce naval submarine nuclear engineering heritage, Czech ČEZ 20% equity stake (3 GW pipeline), UK Great British Energy selection",
        "founder_leverage": "Rolls-Royce plc institutional brand and UK/European sovereign balance sheet backing",
        "terafab_relationship": "Sovereign baseload supplier for proposed UK and European AI gigawatt compute hubs",
        "capital_path": "Corporate subsidiary. Funded by Rolls-Royce, BNF Resources, Constellation, and UK Government (£210M). ČEZ acquired 20% equity in late 2024. Selected as preferred tech for Wylfa site in 2026.",
        "asi_survival": "Medium - High regulatory pedigree in Europe, but faces commercial operation delivery dates in the mid-2030s",
        "created_at": "2026-09",
    },
    {
        "id": "comp_westinghouse",
        "name": "Westinghouse Electric Company",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Scale the global nuclear fleet across gigawatt-scale AP1000s, AP300 SMRs, and eVinci transportable microreactors.",
        "infrastructure_layer": "Global Nuclear Fleet Licensing & Transportable Heat-Pipe Microreactors",
        "monopoly_vector": "AP300 SMR Global Utility Fleet & eVinci Military Microreactors",
        "moat_type": "Brookfield Renewable / Cameco joint ownership, installed nuclear fuel base, US Army Janus microreactor selection for Fort Drum",
        "founder_leverage": "Patrick Fragman institutional leadership and Cameco fuel supply integration",
        "terafab_relationship": "Direct commercial supplier of nuclear electricity and heat pipes for defense and edge AI datacenters",
        "capital_path": "Acquired by Brookfield and Cameco for $7.9B in 2023. Confidentially filed for US IPO in July 2026 targeting $20B+ valuation. eVinci completed zero-power criticality testing at NCERC in Aug 2026.",
        "asi_survival": "High - Vertical integration with Cameco (uranium/LEU) insulates Westinghouse from nuclear fuel supply bottlenecks",
        "created_at": "2026-09",
    },
    {
        "id": "comp_ge_vernova_hitachi",
        "name": "GE Vernova Hitachi Nuclear Energy",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Deploy boiling water small modular reactors using passive natural circulation safety systems for commercial grid power.",
        "infrastructure_layer": "Natural-Circulation Boiling Water SMRs (BWRX-300)",
        "monopoly_vector": "BWRX-300 Commercial Grid Deployment & North American SMR Fleet",
        "moat_type": "Ontario Power Generation (OPG) 4-unit Darlington build, Canadian CNSC construction license, standard 5% LEU fuel compatibility",
        "founder_leverage": "GE Vernova power generation hegemony and Hitachi heavy electrical manufacturing",
        "terafab_relationship": "Darlington SMR fleet positioned to power Ontario's expanding AI cloud and quantum compute corridor",
        "capital_path": "Joint venture between GE Vernova (NYSE: GEV) and Hitachi. Construction underway at Darlington (Canada); basemat concrete poured, CNSC license approved April 2025; 20-year operating license filed March 2026. Target COD 2030.",
        "asi_survival": "High - Standard 5% LEU fuel bypasses the HALEU enrichment chokepoint, enabling the earliest commercial grid sync among Western SMRs",
        "created_at": "2026-09",
    },
    {
        "id": "comp_cnnc_linglong",
        "name": "China National Nuclear Corporation (CNNC)",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Establish global dominance in state-directed modular nuclear reactor fabrication, deployment, and export.",
        "infrastructure_layer": "State-Directed Modular Fission (Linglong One / ACP100)",
        "monopoly_vector": "World's First Commercial Land-Based SMR Construction & Multi-Purpose SMR Fleets",
        "moat_type": "State sovereign financing, full domestic supply chain integration, world's first land-based SMR grid connection in Hainan",
        "founder_leverage": "Chinese Central State-Owned Enterprise (SASAC) balance sheet and Belt and Road energy diplomacy",
        "terafab_relationship": "Dedicated power supplier for national AI compute clusters in Southern and Western China",
        "capital_path": "Sovereign state-owned enterprise. Linglong One (Changjiang, Hainan) completed cold functional tests Oct 2025 and non-nuclear steam tests Dec 2025; hot functional testing underway for late 2026 commercial grid synchronization.",
        "asi_survival": "High - Rapid domestic execution and state-directed capital achieves commercial deployment years ahead of Western counterparts",
        "created_at": "2026-09",
    },
    {
        "id": "comp_constellation_restart",
        "name": "Constellation Energy",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Restore decommissioned baseload nuclear capacity to power AI hyperscale computing under long-term corporate PPAs.",
        "infrastructure_layer": "Brownfield Nuclear Plant Recommissioning & Dedicated Data Center PPAs",
        "monopoly_vector": "Crane Clean Energy Center (TMI Unit 1) 20-Year Microsoft PPA",
        "moat_type": "Existing 10 CFR Part 50 nuclear operating license, intact 835 MWe nuclear island, $1.6B refurbishment funded by $1B DOE loan",
        "founder_leverage": "Joe Dominguez (CEO) pioneer of behind-the-meter nuclear compute colocation and utility PPAs",
        "terafab_relationship": "Supplying 100% of the 835 MWe output of TMI Unit 1 directly to Microsoft's PJM cloud datacenters",
        "capital_path": "Public (NASDAQ: CEG, ~$78B market cap Sep 2026). Executed 20-year dedicated PPA with Microsoft in Sep 2024; secured $1.0B DOE clean energy loan in Nov 2025. On track for commercial restart in 2027–2028.",
        "asi_survival": "Critical - Delivering 835 MW of clean firm power years faster than any new-build SMR can achieve",
        "created_at": "2026-09",
    },
    {
        "id": "comp_holtec_palisades",
        "name": "Holtec International",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "vision": "Execute the first successful decommissioning reversal and nuclear restart in American history.",
        "infrastructure_layer": "Decommissioned Commercial Nuclear Plant Recommissioning",
        "monopoly_vector": "Palisades 800 MWe Nuclear Recommissioning & Federal Loan Guarantees",
        "moat_type": "$1.52B DOE Loan Programs Office conditional loan guarantee, Michigan state legislative backing ($300M), long-term off-take PPAs",
        "founder_leverage": "Kris Singh engineering authority and aggressive nuclear asset acquisition strategy",
        "terafab_relationship": "Grid-injected baseload supporting industrial manufacturing and regional Midwest datacenter expansion",
        "capital_path": "Private. Secured $1.52B conditional loan guarantee from DOE LPO in March 2024 (finalized 2025); signed long-term PPAs with Wolverine Power Cooperative and Hoosier Energy. Commercial restart on track for late 2025 / 2026.",
        "asi_survival": "High - Sets the precedent for brownfield recommissioning as the fastest pathway to gigawatt-scale clean energy",
        "created_at": "2026-09",
    },

    # --- The Geothermal Renaissance ---
    {
        "id": "comp_fervo",
        "name": "Fervo Energy",
        "domain": "The Geothermal Renaissance",
        "vision": "Scale Enhanced Geothermal Systems (EGS) to unlock gigawatts of 24/7 carbon-free firm baseload anywhere on Earth.",
        "infrastructure_layer": "Enhanced Geothermal Systems (EGS) & Horizontal Granite Drilling",
        "monopoly_vector": "Shale-Adapted Horizontal Geothermal Drilling & Hyperscale Clean Baseload PPAs",
        "moat_type": "Proprietary horizontal multi-stage fracturing in crystalline granite, Cape Station 400 MW Utah asset, upsized $1.89B IPO, Google 396 MW PPA",
        "founder_leverage": "Tim Latimer (CEO, ex-BHP petroleum engineer) adapting shale oilfield technology to geothermal physics",
        "terafab_relationship": "Supplying 24/7 firm baseload directly to Google's Nevada (Project Red) and Utah hyperscale AI datacenters",
        "capital_path": "Public (NASDAQ: FRVO, >$10B valuation Sep 2026). Completed upsized $1.89B IPO on May 13, 2026 (70M shares @ $27.00). Announced 396 MW PPA with Google on Sep 1, 2026 (expandable to ~1 GW by 2030) alongside 320 MW SCE PPA. Cape Station Phase 1 (100 MW) online Q4 2026 / early 2027.",
        "asi_survival": "Critical - Shipping real commercial megawatts to AI datacenters years ahead of advanced SMRs and fusion",
        "created_at": "2026-09",
    },
    {
        "id": "comp_quaise",
        "name": "Quaise Energy",
        "domain": "The Geothermal Renaissance",
        "vision": "Vaporize rock using high-power millimeter-wave gyrotrons to drill 10-20 km deep into superhot rock for infinite energy.",
        "infrastructure_layer": "Millimeter-Wave Directed Energy Deep Drilling",
        "monopoly_vector": "Superhot Rock (>374°C) Deep Gyrotron Drilling & Supercritical Geothermal Enthalpy",
        "moat_type": "MIT Plasma Science and Fusion Center spinout patents, high-power gyrotron ablation IP, supercritical steam enthalpy advantage",
        "founder_leverage": "Carlos Araque (CEO, ex-Schlumberger) and Paul Woskov (MIT fusion physicist)",
        "terafab_relationship": "Long-term candidate to supply gigawatt-scale supercritical baseload directly to mega-compute campuses",
        "capital_path": "Private. Raised >$280M total capital ($134M Series B tranche in July 2026). Successfully drilled 118m through Texas granite via gyrotron rock vaporization in 2025; targeting 1km depth in 2026 and 50 MW Project Obsidian by 2030.",
        "asi_survival": "Medium - High-risk, transformative physics moonshot that could unlock 10x geothermal energy density if materials limits are solved",
        "created_at": "2026-09",
    },
    {
        "id": "comp_sage_geo",
        "name": "Sage Geosystems",
        "domain": "The Geothermal Renaissance",
        "vision": "Combine deep geopressured geothermal heat harvesting with subsurface mechanical energy storage to provide dispatchable clean power.",
        "infrastructure_layer": "Geopressured Geothermal Systems & Subsurface Mechanical Storage",
        "monopoly_vector": "EarthStore Subsurface Mechanical Energy Storage & East-of-Rockies Geothermal",
        "moat_type": "Halliburton technical and commercial backing, EarthStore fluid-elastic mechanical storage IP, Meta 150 MW agreement",
        "founder_leverage": "Cindy Taff (CEO, 35-year Shell veteran) operational oilfield scale execution",
        "terafab_relationship": "Direct clean firm power and subsurface storage provider for Meta's expanding Texas datacenter fleet",
        "capital_path": "Private. Backed by Halliburton, Chesapeake Energy, and Nabors. Signed landmark 150 MW agreement with Meta in August 2024 to deploy geopressured geothermal in Texas, with Phase 1 operational by 2027.",
        "asi_survival": "High - Enables geothermal deployment outside traditional volcanic tectonic zones, directly in major oil & gas basins",
        "created_at": "2026-09",
    },

    # --- Space Resources & Asteroid Mining ---
    {
        "id": "comp_astroforge",
        "name": "AstroForge",
        "domain": "Space Resources & Asteroid Mining",
        "vision": "Mine platinum-group metals from metallic asteroids to preserve Earth's environment and fuel the off-world economy.",
        "infrastructure_layer": "Pulsed Laser Ablation & Magnetic Refining in Microgravity",
        "monopoly_vector": "Deep-Space Asteroid Prospecting & In-Situ Platinum Group Metal Separation",
        "moat_type": "Pulsed laser vaporization patent portfolio, launch integration partnerships with Intuitive Machines and SpaceX",
        "founder_leverage": "Matthew Gialich and Jose Acain (ex-SpaceX, NASA JPL propulsion engineers)",
        "terafab_relationship": "Potential long-term supplier of industrial PGMs for advanced catalytic and semiconductor fabrication",
        "capital_path": "Private. Raised ~$55M+ venture capital. Brokkr-1 (2023) and Odin probe (Feb 2025) suffered comms/bus failures; Vestri mission targeting 2026/2027 launch on Intuitive Machines IM-3 to attempt first commercial metallic asteroid landing.",
        "asi_survival": "Medium - High technological attrition in deep space, but pioneering commercial asteroid prospecting protocols",
        "created_at": "2026-09",
    },
    {
        "id": "comp_transastra",
        "name": "TransAstra",
        "domain": "Space Resources & Asteroid Mining",
        "vision": "Harvest water from asteroids and orbital debris using optical mining to build a cislunar propellant infrastructure.",
        "infrastructure_layer": "Solar Thermal Optical Mining & Orbital Volatile Refining",
        "monopoly_vector": "Apis Optical Mining Concentrators & In-Space Propellant Harvesting",
        "moat_type": "CaptureBag™ volatile containment IP (microgravity tested on ISS Sep 2025), Omnivore solar thermal propulsion, Space Force Sutter SSA contracts",
        "founder_leverage": "Dr. Joel Sercel (ex-NASA JPL, Caltech) space systems and solar thermal propulsion authority",
        "terafab_relationship": "Supplying cislunar propellant depots enabling heavy orbital transport of compute satellites",
        "capital_path": "Private. Funded via NASA NIAC Phase I-III grants, NASA SBIR Ignite, and US Space Force/AFWERX TACFI contracts for Sutter Space Situational Awareness.",
        "asi_survival": "High - Off-world water extraction provides the essential reaction mass and propellant needed to sustain a cislunar industrial civilization",
        "created_at": "2026-09",
    },
]

# =============================================================================
# 2. TECHNOLOGIES (18 ENTITIES)
# =============================================================================

TECHNOLOGIES: List[Dict[str, Any]] = [
    {
        "id": "tech_isodde_af3",
        "name": "AlphaFold 3 & IsoDDE All-Atom Molecular Diffusion",
        "domain": "AI Drug Discovery & Computational Biology",
        "trl": 8,
        "description": "Multimodal generative diffusion predicting 3D joint complexes across proteins, nucleic acids, small ligands, and ions without pocket templates.",
        "physical_bottleneck": "Dynamic conformational free energy ensembles and desolvation entropic penalties in physiological solvents",
        "capital_bottleneck": "$100M+ GPU training runs and access to proprietary co-crystal structural validation assays",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["comp_isomorphic", "comp_deepmind"]),
        "opportunity_gap": "Automated de novo design of small molecules modulating dynamic protein-protein interfaces",
        "asi_acceleration": "Extreme",
    },
    {
        "id": "tech_rfdiffusion_denovo",
        "name": "RFdiffusion & De Novo Protein Scaffolding",
        "domain": "AI Drug Discovery & Computational Biology",
        "trl": 8,
        "description": "Score-based SE(3) generative diffusion on rigid bodies generating bespoke, non-natural protein backbones tailored to specific target epitopes.",
        "physical_bottleneck": "In vivo immunogenicity (anti-drug antibodies) against non-natural protein sequence motifs",
        "capital_bottleneck": "Multi-hundred-million-dollar wet-lab clinical development infrastructure",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["comp_xaira", "University of Washington IPD"]),
        "opportunity_gap": "De novo engineered antibodies and multi-specific biologics targeting un-druggable transmembrane receptors",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_generative_tnik_chemistry",
        "name": "Generative Small-Molecule Target Discovery (PandaOmics + Chemistry42)",
        "domain": "AI Drug Discovery & Computational Biology",
        "trl": 9,
        "description": "End-to-end multi-omics causal target inference combined with reinforcement-learning generative chemistry for small-molecule synthesis.",
        "physical_bottleneck": "Late-stage human physiological clinical attrition and patient disease endotype heterogeneity",
        "capital_bottleneck": "$100M+ registrational Phase 3 global clinical trial execution costs",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_insilico"]),
        "opportunity_gap": "Validation of generative small-molecule platforms via first-in-class Phase 3 clinical readouts in idiopathic pulmonary fibrosis",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_superres_cell_tracking",
        "name": "Super-Resolution Single-Molecule Live-Cell Tracking",
        "domain": "AI Drug Discovery & Computational Biology",
        "trl": 7,
        "description": "High-throughput optical super-resolution fluorescence microscopy tracking real-time kinetic binding trajectories of individual protein complexes in living cells.",
        "physical_bottleneck": "Photobleaching limits and optical diffraction limits under high laser illumination flux",
        "capital_bottleneck": "Extreme custom optical hardware fabrication and massive GPU image-processing pipelines",
        "when_mature": "2028",
        "who_owns_it": json.dumps(["comp_eikon"]),
        "opportunity_gap": "Direct measurement of target engagement kinetics inside living cells without cell lysis artifacts",
        "asi_acceleration": "Medium",
    },
    {
        "id": "tech_chroma_diffusion_mabs",
        "name": "Chroma Generative Biology & De Novo Monoclonal Antibodies",
        "domain": "AI Drug Discovery & Computational Biology",
        "trl": 8,
        "description": "Generative diffusion models designing full-length monoclonal antibodies and therapeutic proteins with optimized biophysical properties.",
        "physical_bottleneck": "Aggregation propensity, viscosity at high concentrations, and formulation stability in vials",
        "capital_bottleneck": "Bioreactor scale-up and GMP manufacturing of therapeutic biologics",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["comp_generate"]),
        "opportunity_gap": "Developing long-acting de novo antibodies requiring only biannual dosing for severe chronic inflammatory disease",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_natrium_fast_reactor",
        "name": "Natrium Sodium-Cooled Fast Reactor with Molten Salt Storage",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "trl": 7,
        "description": "345 MWe liquid sodium fast-neutron reactor paired with a 1 GWh molten salt thermal energy storage system boosting output to 500 MWe peak.",
        "physical_bottleneck": "Liquid sodium chemical reactivity with air/water; neutron damage and embrittlement of structural steels",
        "capital_bottleneck": "Domestic HALEU enrichment availability (<20% U-235) and multi-billion-dollar FOAK nuclear construction costs",
        "when_mature": "2031",
        "who_owns_it": json.dumps(["comp_terrapower", "Bechtel"]),
        "opportunity_gap": "Dynamic peaking baseload matching high-fluctuation AI model training and inference workloads",
        "asi_acceleration": "Critical",
    },
    {
        "id": "tech_xe100_pebble_bed",
        "name": "Xe-100 High-Temperature Gas-Cooled Pebble-Bed Reactor (HTGR)",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "trl": 7,
        "description": "80 MWe modular helium-cooled high-temperature reactor utilizing meltdown-proof TRISO pebble fuel for electricity and 565°C process steam.",
        "physical_bottleneck": "Helium leak containment at high pressures and temperatures; graphite dust generation in pebble-bed core",
        "capital_bottleneck": "Commercial TRISO-X fuel fabrication facility financing and NRC construction permit docketing",
        "when_mature": "2030",
        "who_owns_it": json.dumps(["comp_xenergy"]),
        "opportunity_gap": "Dual-use high-temperature industrial steam and power co-located with datacenter campuses and petrochemical plants",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_kpfhr_fluoride_salt",
        "name": "Fluoride Salt-Cooled High-Temperature Reactor (KP-FHR)",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "trl": 7,
        "description": "Low-pressure molten fluoride salt (FLiBe) cooled reactor utilizing TRISO ceramic pebble fuel for high-efficiency thermal power generation.",
        "physical_bottleneck": "Beryllium toxicity and corrosion of metallic alloys in high-temperature molten fluoride salt environments",
        "capital_bottleneck": "Enriched lithium-7 supply chain and commercial salt purification infrastructure",
        "when_mature": "2030",
        "who_owns_it": json.dumps(["comp_kairos"]),
        "opportunity_gap": "Low-pressure operation eliminates catastrophic pressure-vessel rupture failure modes, dramatically reducing containment costs",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_oklo_aurora_fast_micro",
        "name": "Aurora Fast-Neutron Sodium Microreactor",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "trl": 6,
        "description": "15 to 50 MWe compact fast-fission microreactor operating on metallic HALEU fuel with passive heat pipes and natural circulation.",
        "physical_bottleneck": "Fast-neutron moderation control and thermal dissipation in ultra-compact core geometries",
        "capital_bottleneck": "NRC custom microreactor licensing pathways and domestic HALEU enrichment allocation",
        "when_mature": "2030",
        "who_owns_it": json.dumps(["comp_oklo"]),
        "opportunity_gap": "Plug-and-play modular powerhouses installed directly on AI datacenter property behind the utility meter",
        "asi_acceleration": "Critical",
    },
    {
        "id": "tech_bwrx300_natural_circ",
        "name": "BWRX-300 Natural-Circulation Boiling Water SMR",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "trl": 8,
        "description": "300 MWe modular boiling water reactor relying entirely on natural circulation passive cooling without active motor-driven reactor coolant pumps.",
        "physical_bottleneck": "Two-phase steam-water flow stability in tall, slender natural-circulation reactor pressure vessels",
        "capital_bottleneck": "Supply chain queues for heavy nuclear forgings and on-site concrete containment slip-forming",
        "when_mature": "2030",
        "who_owns_it": json.dumps(["comp_ge_vernova_hitachi", "Ontario Power Generation"]),
        "opportunity_gap": "Uses standard commercial 5% LEU fuel, completely bypassing the global HALEU enrichment shortage",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_brownfield_nuclear_restart",
        "name": "Brownfield Commercial Nuclear Recommissioning (Crane / Palisades)",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "trl": 9,
        "description": "Engineering refurbishment, regulatory re-licensing, and restart of retired commercial gigawatt-scale pressurized water reactors.",
        "physical_bottleneck": "Reactor pressure vessel neutron embrittlement, steam generator tube degradation, and obsolete analog control wiring",
        "capital_bottleneck": "$1.5B to $2.0B capital refurbishment expenditure per plant prior to initial power generation",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_constellation_restart", "comp_holtec_palisades"]),
        "opportunity_gap": "Injecting 1.6+ GW of firm carbon-free power into the grid between 2026 and 2028, years ahead of new-build SMRs",
        "asi_acceleration": "Critical",
    },
    {
        "id": "tech_horizontal_egs_granite",
        "name": "Horizontal Multi-Stage Enhanced Geothermal Systems (EGS)",
        "domain": "The Geothermal Renaissance",
        "trl": 8,
        "description": "Directional horizontal drilling into deep crystalline basement rock (granite) stimulated via multi-stage hydraulic fracturing to create an engineered subsurface heat exchanger.",
        "physical_bottleneck": "Downhole drill bit thermal degradation at >200°C; induced seismicity risk during high-pressure hydraulic stimulation",
        "capital_bottleneck": "Drilling rig availability and upfront capital costs per multi-well GeoBlock ($20M to $50M per cluster)",
        "when_mature": "2026",
        "who_owns_it": json.dumps(["comp_fervo"]),
        "opportunity_gap": "Delivering 24/7 firm clean baseload power at $60-$70/MWh LCOE on a 3-year project timeline using standard oilfield services",
        "asi_acceleration": "Critical",
    },
    {
        "id": "tech_gyrotron_deep_drilling",
        "name": "Millimeter-Wave Gyrotron Rock Vaporization Drilling",
        "domain": "The Geothermal Renaissance",
        "trl": 5,
        "description": "High-power electromagnetic directed energy (100–300 GHz) vaporizing and spalling hard crystalline rock to penetrate 10 to 20 km depths for superhot geothermal enthalpy.",
        "physical_bottleneck": "Vaporized rock ash purging, downhole waveguide transmission losses, and ductile rock creep under lithostatic pressure",
        "capital_bottleneck": "Megawatt-class industrial gyrotron hardware capitalization and downhole optics engineering",
        "when_mature": "2032",
        "who_owns_it": json.dumps(["comp_quaise"]),
        "opportunity_gap": "Tapping 400°C+ supercritical geothermal fluids delivering 10x higher energy density per well compared to conventional hydrothermal wells",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_geopressured_earthstore",
        "name": "Geopressured Geothermal & Subsurface Mechanical Storage (EarthStore)",
        "domain": "The Geothermal Renaissance",
        "trl": 7,
        "description": "Closed-loop fluid injection into hot tight formations combining geothermal heat harvesting with mechanical fluid-pressure energy storage.",
        "physical_bottleneck": "Fracture fluid leak-off rates and reservoir pressure retention over thousands of charge-discharge cycles",
        "capital_bottleneck": "High-pressure surface pumping spreads and multi-well pad development capital",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["comp_sage_geo"]),
        "opportunity_gap": "Enables geothermal energy and utility-scale storage east of the Rocky Mountains using existing oil and gas well configurations",
        "asi_acceleration": "Medium",
    },
    {
        "id": "tech_asteroid_laser_refining",
        "name": "Pulsed Laser Ablation & Magnetic Refining in Microgravity",
        "domain": "Space Resources & Asteroid Mining",
        "trl": 5,
        "description": "High-energy pulsed laser vaporization of metallic asteroid regolith paired with magnetic field deflection to separate iron/nickel from platinum group metals.",
        "physical_bottleneck": "Lack of gravitational buoyancy separation; condensation fouling of laser optical windows in vacuum",
        "capital_bottleneck": "Deep-space launch rideshare procurement and high spacecraft attrition rates during interplanetary transit",
        "when_mature": "2030",
        "who_owns_it": json.dumps(["comp_astroforge"]),
        "opportunity_gap": "Extracting high-value industrial catalytic metals in-situ without transporting heavy mechanical crushing equipment into orbit",
        "asi_acceleration": "Medium",
    },
    {
        "id": "tech_optical_mining_apis",
        "name": "Solar Thermal Optical Mining & CaptureBag™ Volatile Extraction",
        "domain": "Space Resources & Asteroid Mining",
        "trl": 6,
        "description": "Inflatable parabolic solar concentrators focusing multi-kilowatt sunlight onto encapsulated asteroids to thermally spall and vaporize up to 100t of volatile water ice.",
        "physical_bottleneck": "Explosive sublimation pressure differentials and high radiator area requirements for vacuum vapor condensation",
        "capital_bottleneck": "Flight demonstration capitalization and cislunar rendezvous mission operational costs",
        "when_mature": "2029",
        "who_owns_it": json.dumps(["comp_transastra"]),
        "opportunity_gap": "In-situ water extraction for orbital propellant depots, bypassing the 11.2 km/s Earth escape gravity well",
        "asi_acceleration": "High",
    },
    {
        "id": "tech_omnivore_solar_propulsion",
        "name": "Omnivore Solar Thermal High-Isp Propulsion",
        "domain": "Space Resources & Asteroid Mining",
        "trl": 6,
        "description": "Solar thermal propulsion heating water or asteroid volatiles to >2,000 K in an optical cavity to generate clean reaction mass at 400-500s specific impulse.",
        "physical_bottleneck": "Thermal stress on optical heat exchanger windows and high-temperature material creep",
        "capital_bottleneck": "In-space validation flights and orbital propellant refueling interfaces",
        "when_mature": "2028",
        "who_owns_it": json.dumps(["comp_transastra"]),
        "opportunity_gap": "Enables space tugs to maneuver massive asteroid payloads using water as fuel without requiring expensive chemical bipropellants",
        "asi_acceleration": "Medium",
    },
    {
        "id": "tech_triso_fuel_pebble",
        "name": "Tristructural-Isotropic (TRISO-X) Fuel Pebble Fabrication",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "trl": 8,
        "description": "High-Assay Low-Enriched Uranium kernels coated in carbon and silicon carbide layers that cannot melt under any operational accident scenario.",
        "physical_bottleneck": "Silicon carbide shell integrity under high burnup and neutron irradiation; fissile gas retention at >1,600°C",
        "capital_bottleneck": "NRC Category II special nuclear material licensing for commercial fuel fabrication facilities",
        "when_mature": "2027",
        "who_owns_it": json.dumps(["comp_xenergy"]),
        "opportunity_gap": "Enables walk-away safe nuclear reactors that eliminate the need for expensive high-pressure external containment structures",
        "asi_acceleration": "High",
    },
]

# =============================================================================
# 3. PREDICTIONS (14 ENTITIES)
# =============================================================================

PREDICTIONS: List[Dict[str, Any]] = [
    {
        "id": "pred_isomorphic_dosing_2026",
        "claim": "Isomorphic Labs will initiate its first Phase 1 clinical trial and dose its first human patient by late 2026/early 2027.",
        "domain": "AI Drug Discovery & Computational Biology",
        "confidence": 0.85,
        "timeframe": "2026-2027",
        "evidence_for": json.dumps(["Demis Hassabis public commitment early 2026", "$2.1B Series B funding completed May 2026", "IND-enabling toxicology studies in progress"]),
        "evidence_against": json.dumps(["Standard GLP toxicology and safety pharmacology delays", "Regulatory IND review cycles typically taking 6-12 months"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Pending late 2026 / Q1 2027 trial registry posting",
    },
    {
        "id": "pred_insilico_phase3_rerating",
        "claim": "Positive Phase 3 readout for Insilico's rentosertib in IPF will fundamentally re-rate the AI drug discovery sector, triggering massive pharma platform acquisitions.",
        "domain": "AI Drug Discovery & Computational Biology",
        "confidence": 0.80,
        "timeframe": "2027-2028",
        "evidence_for": json.dumps(["Phase IIa FVC improvement +98.4 mL published in Nature Medicine June 2025", "Global Phase 3 trial initiated July 7 2026", "Dual novel target (TNIK) and de novo chemical structure"]),
        "evidence_against": json.dumps(["Idiopathic pulmonary fibrosis high historical Phase 3 attrition", "Patient population heterogeneity over 52-week clinical endpoints"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Trial underway",
    },
    {
        "id": "pred_big_tech_nuclear_15gw",
        "claim": "Hyperscaler contracted clean firm baseload nuclear and EGS capacity will surpass 15 GW before the end of 2027.",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "confidence": 0.90,
        "timeframe": "2027",
        "evidence_for": json.dumps(["Verified 11.35 GW already committed by Meta, Amazon, Microsoft, Google, Oracle", "PJM interconnection queues forcing behind-the-meter bilateral PPAs", "Meta 1.2 GW Oklo and 2.8 GW TerraPower deals"]),
        "evidence_against": json.dumps(["FERC regulatory scrutiny over behind-the-meter colocation cost-shifting (Talen Susquehanna precedent)", "High utility transmission upgrade fees"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Tracking toward 15 GW threshold",
    },
    {
        "id": "pred_haleu_bottleneck_delay",
        "claim": "Domestic US HALEU supply constraints will delay full commercial deployment of advanced fast reactors (Natrium, Xe-100) until at least 2031.",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "confidence": 0.95,
        "timeframe": "2028-2031",
        "evidence_for": json.dumps(["Prohibiting Russian Uranium Imports Act cut off TENEX", "Centrus demonstration produced only ~1.9 tons HALEU vs 15-20 tons needed per single Natrium core", "TerraPower pushed COD from 2028 to Feb 2031"]),
        "evidence_against": json.dumps(["Accelerated DOE HALEU enrichment awards ($2.7B program ramp-up)", "Potential temporary presidential national security waiver for allied fuel blending"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Confirmed ongoing timeline slip to 2031",
    },
    {
        "id": "pred_fervo_1gw_cape_station",
        "claim": "Fervo Energy's Cape Station in Utah will deliver the full 1 GW clean firm power envelope to Google and regional grids by 2030.",
        "domain": "The Geothermal Renaissance",
        "confidence": 0.88,
        "timeframe": "2026-2030",
        "evidence_for": json.dumps(["Google 396 MW PPA signed Sep 1 2026 with 600 MW expansion option", "Drilling times down 70% to 5-7 days per well", "Upsized $1.89B IPO provides full funding for Phase 1-2 buildout"]),
        "evidence_against": json.dumps(["Subsurface induced seismicity events exceeding regulatory thresholds", "High-temperature downhole tool failures at massive scale"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Phase 1 commissioning Q4 2026",
    },
    {
        "id": "pred_quaise_superhot_1km",
        "claim": "Quaise Energy will validate continuous gyrotron rock vaporization at 1 km depth by early 2027, unlocking next-stage deep superhot pilot funding.",
        "domain": "The Geothermal Renaissance",
        "confidence": 0.70,
        "timeframe": "2026-2027",
        "evidence_for": json.dumps(["118m granite vaporization milestone in Texas in 2025", "$134M Series B tranche closed July 2026", "Project Obsidian 50 MW pilot site acquired at Newberry Volcano"]),
        "evidence_against": json.dumps(["Vaporized rock ash evacuation backpressure at depth", "Waveguide mode purity breakdown over deep distances"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Drilling in progress",
    },
    {
        "id": "pred_first_private_asteroid_touch",
        "claim": "AstroForge's Vestri mission will achieve the first commercial private spacecraft landing or close proximity operation on a metallic asteroid by 2027.",
        "domain": "Space Resources & Asteroid Mining",
        "confidence": 0.60,
        "timeframe": "2026-2027",
        "evidence_for": json.dumps(["Booked payload on Intuitive Machines IM-3 rideshare", "Iterative learning from Brokkr-1 and Odin telemetries", "Flight hardware integration underway"]),
        "evidence_against": json.dumps(["Loss of previous two missions (Brokkr-1 comms failure, Odin deep space electrical failure)", "Extreme navigation uncertainty during autonomous asteroid rendezvous"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Mission targeting launch",
    },
    {
        "id": "pred_cislunar_water_depot_2032",
        "claim": "The first operational commercial water-ice propellant depot in cislunar space will be established before 2032, driven by Starship lunar logistics.",
        "domain": "Space Resources & Asteroid Mining",
        "confidence": 0.75,
        "timeframe": "2030-2032",
        "evidence_for": json.dumps(["TransAstra CaptureBag ISS microgravity test completed Sep 2025", "Space Force SDA and ISRU operational mandates", "Massive delta-v advantage of sourcing propellant outside Earth gravity well"]),
        "evidence_against": json.dumps(["Cancellation of NASA/DARPA DRACO nuclear thermal rocket program in July 2025", "High upfront capital requirements for orbital propellant liquefaction"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Pre-commercial R&D phase",
    },
    {
        "id": "pred_smr_lcoe_premium",
        "claim": "First-of-a-kind SMR electricity costs ($110-$150/MWh) will remain at a 50%+ premium over Enhanced Geothermal ($60-$75/MWh) through 2032.",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "confidence": 0.90,
        "timeframe": "2026-2032",
        "evidence_for": json.dumps(["NuScale CFPP cost escalation from $58 to $89/MWh", "Nuclear heavy forging backlogs and ASME Section III QA costs", "Fervo Cape Station drilling cost falling >50% via shale learning rates"]),
        "evidence_against": json.dumps(["Factory series manufacturing benefits kicking in after 10+ identical SMR modules", "Federal loan guarantees subsidizing capital costs"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Market LCOE divergence actively widening",
    },
    {
        "id": "pred_palisades_restart_precedent",
        "claim": "The successful restart of Palisades (800 MW) and Crane (835 MW) will prompt at least three additional retired US nuclear plants to seek recommissioning by 2028.",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "confidence": 0.85,
        "timeframe": "2026-2028",
        "evidence_for": json.dumps(["NextEra actively evaluating Duane Arnold (615 MW BWR in Iowa)", "DOE Loan Programs Office $1.52B Palisades model validated", "Datacenter operators willing to pay $100+/MWh for firm zero-carbon power"]),
        "evidence_against": json.dumps(["Severe component obsolescence and reactor pressure vessel embrittlement on older retired assets", "Shortage of certified commercial nuclear reactor operators"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Duane Arnold feasibility underway",
    },
    {
        "id": "pred_generative_biologics_shift",
        "claim": "By 2030, over 40% of newly entered clinical-stage monoclonal antibodies and protein therapeutics will be generated de novo via AI rather than animal immunization.",
        "domain": "AI Drug Discovery & Computational Biology",
        "confidence": 0.85,
        "timeframe": "2028-2030",
        "evidence_for": json.dumps(["Generate:Biomedicines GB-0895 Phase 3 progression", "Xaira X-Cell and RFantibody generative precision", "Chai Discovery open foundation model scaling"]),
        "evidence_against": json.dumps(["In vivo developability hurdles (aggregation, serum half-life, immunogenicity)", "Regulatory familiarity with established humanized rodent platforms"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Accelerating pipeline adoption",
    },
    {
        "id": "pred_lunar_resource_conflict_2030",
        "claim": "The United States (Artemis Accords) and China (ILRS) will face their first formal diplomatic/operational resource conflict over lunar South Pole 'Safety Zones' by 2030.",
        "domain": "Space Resources & Asteroid Mining",
        "confidence": 0.82,
        "timeframe": "2028-2030",
        "evidence_for": json.dumps(["Shackleton Crater and Malapert Mountain geographic chokepoints (Peaks of Eternal Light <100m wide)", "Artemis Accords Sec 11 Safety Zones viewed by China as de facto annexation", "Lack of enforceable international space resource arbitration"]),
        "evidence_against": json.dumps(["Delays in both Artemis III/IV and Chinese crewed lunar landing schedules", "Potential bilateral technical coordination agreements"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Lunar south pole landing sites overlapping",
    },
    {
        "id": "pred_virtual_cell_breakthrough",
        "claim": "A foundation 'Virtual Cell' model will accurately predict systemic multi-omics response to drug combinations across >10 cell types with >85% accuracy by 2029.",
        "domain": "AI Drug Discovery & Computational Biology",
        "confidence": 0.75,
        "timeframe": "2027-2029",
        "evidence_for": json.dumps(["Xaira X-Cell trained on 25.6M perturbed single cells", "Recursion BioHive-2 generating petabytes of phenomic image perturbations", "Integration of spatial transcriptomics with foundation models"]),
        "evidence_against": json.dumps(["Non-equilibrium cellular biology and epigenetic memory variance", "High noise and batch effects across single-cell sequencing technologies"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Virtual cell models in active training",
    },
    {
        "id": "pred_datacenter_gas_dirty_bridge",
        "claim": "Behind-the-meter natural gas aeroderivative turbines will provide over 5 GW of interim power to US datacenters between 2025 and 2028 before clean baseload arrives.",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "confidence": 0.92,
        "timeframe": "2025-2028",
        "evidence_for": json.dumps(["5-8 year transmission queue wait times in PJM and ERCOT", "Hyperscalers procuring GE Vernova LM6000 and 7HA turbines for on-site microgrids", "FERC rejection of Amazon Susquehanna nuclear colocation tariff"]),
        "evidence_against": json.dumps(["Corporate net-zero carbon pledges", "Air quality permitting limits (NOx emissions) in non-attainment counties"]),
                "created_at": "2026-09",
        "resolved": False,
        "resolution": "Widespread turbine procurement actively documented",
    },
]

# =============================================================================
# 4. PHYSICS CONSTRAINTS (8 ENTITIES)
# =============================================================================

PHYSICS_CONSTRAINTS: List[Dict[str, Any]] = [
    {
        "id": "phys_protein_folding_free_energy",
        "constraint_name": "Biological Dynamic Conformational Free Energy Landscape",
        "domain": "AI Drug Discovery & Computational Biology",
        "law": "Second Law of Thermodynamics / Boltzmann Distribution (P(x) proportional to exp(-deltaG / kBT))",
        "current_limit": "AI models predict ground-state static crystalline snapshots; physiological signaling involves transient, high-energy non-equilibrium conformations",
        "theoretical_limit": "Continuous quantum-mechanical thermodynamic free-energy perturbation of millions of solvent and ion atoms",
        "gap_opportunity": "Developing generative diffusion models conditioned on molecular dynamics trajectory ensembles rather than static PDB crystals",
    },
    {
        "id": "phys_endosomal_escape_barrier",
        "constraint_name": "LNP Endosomal Entrapment & Cytosolic Delivery Barrier",
        "domain": "AI Drug Discovery & Computational Biology",
        "law": "Membrane Electrostatics & Lipid Bilayer Fusion Thermodynamics",
        "current_limit": "98% to 99% of therapeutic macromolecular payload (mRNA, oligonucleotides, antibodies) trapped in endosomes and degraded in lysosomes (<1-2% escape)",
        "theoretical_limit": "100% stoichiometric cytosolic translocation via pH-dependent proton sponge or membrane-disrupting fusogenic peptides",
        "gap_opportunity": "De novo computational design of pH-triggered ionizable lipids and fusogenic peptide cages that selectively destabilize endosomal membranes",
    },
    {
        "id": "phys_haleu_neutron_economy",
        "constraint_name": "Fast Reactor HALEU Critical Mass & Neutron Moderation",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "law": "Neutron Transport Equation & Criticality Conditions (k_eff = 1.0)",
        "current_limit": "Compact fast reactors require 15% to 19.75% U-235 enrichment to sustain criticality without massive water moderators; domestic enrichment is in low single-digit tons/yr",
        "theoretical_limit": "Breeder reactor fuel cycles producing net-positive fissile material (Pu-239 from U-238) with zero external enrichment requirement",
        "gap_opportunity": "Establishing domestic high-capacity centrifuge cascades (Centrus/Urenco) and metallic fuel fabrication infrastructure",
    },
    {
        "id": "phys_molten_salt_corrosion",
        "constraint_name": "Fluoride Salt High-Temperature Materials Degradation",
        "domain": "Next-Generation Nuclear & Micro-Fission",
        "law": "Thermodynamics of Redox Potentials & Halide Corrosion Kinetics",
        "current_limit": "FLiBe salts at >650°C aggressively corrode standard structural nickel alloys, releasing tellurium and chromium into the coolant",
        "theoretical_limit": "Thermodynamically inert refractory metals (molybdenum, tungsten) or silicon carbide ceramic matrix composites",
        "gap_opportunity": "In-situ chemical redox control systems maintaining beryllium reduction state to arrest structural alloy dissolution",
    },
    {
        "id": "phys_granite_drilling_thermo",
        "constraint_name": "Hard Crystalline Rock Mechanical Drilling Wear Limit",
        "domain": "The Geothermal Renaissance",
        "law": "Mohs Hardness & Friction-Induced Thermal Degradation (PDC Binder Cobalt Extrusion)",
        "current_limit": "PDC drill bits fail rapidly above 200°C in abrasive granite due to thermal expansion mismatch between diamond tables and cobalt binders",
        "theoretical_limit": "Thermally stable polycrystalline (TSP) diamond cutters with silicon carbide leaching surviving >1,000°C downhole",
        "gap_opportunity": "High-flow mud surface chillers and thermally insulated drill strings maintaining downhole tools below critical degradation thresholds",
    },
    {
        "id": "phys_rock_vaporization_enthalpy",
        "constraint_name": "Latent Heat of Rock Vaporization & Specific Energy Penalty",
        "domain": "The Geothermal Renaissance",
        "law": "Specific Heat of Phase Change (Latent Heat of Fusion and Vaporization)",
        "current_limit": "Vaporizing crystalline granite requires 35 to 45 GJ/m³, which is 200 to 400 times more energy-intensive than mechanical fracturing (~100 MJ/m³)",
        "theoretical_limit": "Thermal spallation: inducing volumetric phase-change micro-fractures (alpha-to-beta quartz at 573°C) at 1 to 3 GJ/m³",
        "gap_opportunity": "Tuning millimeter-wave pulse frequencies to trigger thermal spallation rather than full phase-change vaporization, slashing required input power by 90%",
    },
    {
        "id": "phys_microgravity_buoyancy_zero",
        "constraint_name": "Zero-Buoyancy Slag Separation Failure in Microgravity",
        "domain": "Space Resources & Asteroid Mining",
        "law": "Archimedes' Buoyancy Principle (F_b = (rho_2 - rho_1) * V * g; at g approx 0, F_b = 0)",
        "current_limit": "Pyrometallurgical smelting fails in microgravity because slag does not float on molten metal, trapping impurities in an emulsion",
        "theoretical_limit": "Centrifugal artificial gravity furnaces creating radial 1g fields for continuous phase separation",
        "gap_opportunity": "Pulsed laser ablation and electromagnetic magnetic deflection, completely avoiding bulk molten bath smelting",
    },
    {
        "id": "phys_vacuum_sublimation_ejection",
        "constraint_name": "Asteroid Volatile Flash Sublimation & Pressure Ejection",
        "domain": "Space Resources & Asteroid Mining",
        "law": "Clausius-Clapeyron Equation & Gas Expansion Ratios in Vacuum (1:1600 vol expansion)",
        "current_limit": "Heating carbonaceous asteroid regolith in vacuum causes explosive volatile ice sublimation, ejecting high-velocity debris that damages spacecraft optics",
        "theoretical_limit": "Isothermal sealed containment envelopes maintaining positive backpressure to allow controlled liquid/vapor phase draw",
        "gap_opportunity": "Deployable high-tensile fabric CaptureBags™ that equalize sublimation pressure and condense steam into closed fluid manifolds",
    },
]

# =============================================================================
# 5. RESOURCE NODES (8 ENTITIES)
# =============================================================================

RESOURCE_NODES: List[Dict[str, Any]] = [
    {
        "id": "res_haleu_uranium",
        "name": "High-Assay Low-Enriched Uranium (HALEU)",
        "type": "Nuclear Fuel & Strategic Fissile Material",
        "why_scarce": "Enriched to 5%-19.75% U-235. Russia's TENEX was the sole commercial supplier; US production (Centrus) is currently <2 metric tons/yr vs >100 tons/yr fleet demand.",
        "current_controller": "United States DOE / Centrus Energy / Orano / Urenco",
        "access_path": "DOE Advanced Nuclear Fuel Availability program contracts and commercial centrifuge cascades in Ohio and New Mexico",
        "value_2040": "$50 Billion+ (The essential fuel substrate for advanced commercial fast SMRs and military microreactors)",
    },
    {
        "id": "res_hot_dry_granite_basement",
        "name": "Deep Crystalline Granite Basement Formations",
        "type": "Geothermal Thermal Energy Substrate",
        "why_scarce": "Accessible high-temperature dry rock (>200°C) within 3-5 km drilling depths located in favorable state regulatory jurisdictions (Utah, Nevada, Texas).",
        "current_controller": "Bureau of Land Management (BLM) / Private Mineral Leaseholders / Fervo Energy",
        "access_path": "State and federal geothermal exploration leases and directional drilling rights adjacent to high-voltage transmission lines",
        "value_2040": "$200 Billion+ (The foundation for terawatts of 24/7 firm zero-carbon baseload electricity for post-labor AI datacenters)",
    },
    {
        "id": "res_cislunar_water_ice",
        "name": "Cislunar Water Ice & Near-Earth Asteroid Volatiles",
        "type": "Off-World Propellant & Chemical Feedstock",
        "why_scarce": "Sits outside Earth's 11.2 km/s gravity well. Located in lunar Permanently Shadowed Regions (PSRs) and Near-Earth Carbonaceous Asteroids (NEAs).",
        "current_controller": "Unclaimed international space commons (Article II Outer Space Treaty); contested under Artemis Accords vs ILRS",
        "access_path": "Commercial lunar robotic landers (CLPS) and optical mining rendezvous spacecraft (TransAstra, AstroForge)",
        "value_2040": "$500 Billion+ (The lifeblood propellant enabling continuous cislunar and interplanetary transport without launch penalties)",
    },
    {
        "id": "res_single_cell_perturbation_data",
        "name": "Proprietary Genome-Wide Perturbational Single-Cell Datasets",
        "type": "AI Training Compute & Biological Ground Truth",
        "why_scarce": "Requires high-throughput automated robotic biofoundries executing millions of CRISPR knockouts and compound screens across primary human tissue.",
        "current_controller": "Xaira Therapeutics / Recursion Pharmaceuticals / Insilico Medicine",
        "access_path": "Proprietary automated wet-lab biofoundries and exclusive pharma collaborative research agreements",
        "value_2040": "$100 Billion+ (The critical training tokens required to build accurate foundation 'Virtual Cell' models)",
    },
    {
        "id": "res_brownfield_nuclear_licenses",
        "name": "Retired Commercial 10 CFR Part 50 Nuclear Operating Licenses",
        "type": "Regulatory & Grid Interconnection Asset",
        "why_scarce": "Pre-existing approved nuclear sites with intact cooling water rights, containment structures, and multi-gigawatt transmission line rights-of-way.",
        "current_controller": "Constellation Energy / Holtec International / NextEra Energy",
        "access_path": "Bilateral utility corporate mergers, license reinstatement dockets before the US NRC, and long-term tech hyperscaler PPAs",
        "value_2040": "$75 Billion+ (The fastest commercial shortcut to energizing 1 GW+ AI datacenter clusters in the 2025-2029 window)",
    },
    {
        "id": "res_flibe_molten_salt",
        "name": "Purified FLiBe Molten Salt (Lithium-7 Fluoride & Beryllium Fluoride)",
        "type": "Advanced Nuclear Coolant",
        "why_scarce": "Requires highly isotopically enriched Lithium-7 (>99.995%) to prevent tritium generation under neutron irradiation; global production is extremely constrained.",
        "current_controller": "Kairos Power / Specialized Chemical Synthesis Refineries / China State Nuclear Labs",
        "access_path": "Commercial electrochemical lithium isotope separation and specialized industrial chemical purification contracts",
        "value_2040": "$15 Billion+ (The essential coolant fluid for walk-away safe molten-salt high-temperature reactors)",
    },
    {
        "id": "res_triso_coated_pebbles",
        "name": "TRISO Coated Particle Ceramic Nuclear Fuel",
        "type": "Advanced Meltdown-Proof Nuclear Fuel",
        "why_scarce": "Requires specialized chemical vapor deposition furnaces applying nanoscale carbon and silicon carbide shells around uranium oxycarbide kernels.",
        "current_controller": "X-energy (TRISO-X) / BWXT / Framatome",
        "access_path": "Commercial licensing through NRC-licensed Category II fuel fabrication facilities",
        "value_2040": "$30 Billion+ (Enables modular nuclear reactors to be built without costly reinforced secondary containment domes)",
    },
    {
        "id": "res_metallic_asteroid_pgm_deposits",
        "name": "Near-Earth Metallic (M-Type) Asteroid Platinum-Group Metal Ore",
        "type": "Extraterrestrial Mineral Wealth",
        "why_scarce": "Dense fragments of differentiated protoplanetary cores containing thousands of tons of platinum, iridium, rhodium, and nickel unhindered by planetary core settling.",
        "current_controller": "Unclaimed space resources (Outer Space Treaty Article II jurisdiction)",
        "access_path": "Autonomous deep-space prospecting probes and pulsed laser ablation extraction spacecraft (AstroForge)",
        "value_2040": "$250 Billion+ (In-situ catalytic material and structural metals for orbital manufacturing megastructures)",
    },
]

# =============================================================================
# 6. ASI SCENARIOS (3 ENTITIES)
# =============================================================================

ASI_SCENARIOS: List[Dict[str, Any]] = [
    {
        "id": "asi_wetlab_computational_asymptote",
        "world": "soft_asi",
        "trigger": "Generative biological foundation models solve all macromolecular structural design, but physical clinical trials and in vivo delivery remain an empirical 18-month biological asymptote.",
        "probability": 0.65,
        "timeline": "2026-2032",
        "impact_on_labor": "Eliminates traditional medicinal chemistry screening labor; massive expansion in robotic wet-lab automation and regulatory clinical trial management.",
        "impact_on_capital": "Massive capital concentration into mega-platforms controlling proprietary human perturbation datasets (Xaira, Isomorphic, Insilico); collapse of legacy small-molecule contract research organizations (CROs).",
        "impact_on_humanity": "Cure rates for monogenic diseases approach 100%; significant clinical extension of healthy healthspan, though multigenic aging diseases take decades of human observation to validate.",
        "winners": json.dumps(["Isomorphic Labs", "Xaira Therapeutics", "Insilico Medicine", "Google DeepMind", "Flagship Pioneering"]),
        "losers": json.dumps(["Traditional blind high-throughput screening CROs", "Legacy small-molecule screening biotechs without foundation model architectures"]),
        "recommended_position": "Own the multimodal biological foundation models and the closed-loop automated robotic biofoundries that generate causal ground-truth validation data.",
    },
    {
        "id": "asi_gigawatt_datacenter_nuclear_divide",
        "world": "hard_asi",
        "trigger": "Frontier AI scaling hits the electrical grid wall, causing hyperscalers that secured dedicated behind-the-meter nuclear and EGS geothermal capacity (Meta, Microsoft, Google, Amazon) to pull into an unbridgeable compute monopoly.",
        "probability": 0.80,
        "timeline": "2026-2030",
        "impact_on_labor": "Power engineers, nuclear physicists, directional drilling crews, and high-voltage substation specialists become the highest-compensated industrial workforce on Earth.",
        "impact_on_capital": "Energy infrastructure and AI compute merge into a unified asset class; utility market capitalizations are dwarfed by private tech energy conglomerates.",
        "impact_on_humanity": "Accelerates the deployment of next-generation clean baseload power by 30 years, permanently retiring gigawatts of coal and gas generation, but concentrates frontier AGI compute among 4 sovereign tech conglomerates.",
        "winners": json.dumps(["Fervo Energy", "Constellation Energy", "Oklo Inc.", "TerraPower", "Google", "Meta", "Microsoft"]),
        "losers": json.dumps(["AI startups reliant on public utility interconnect queues", "Unhedged regional electrical utilities", "Commodity GPU cloud providers without dedicated power"]),
        "recommended_position": "Direct capital into shovel-ready firm baseload providers (EGS geothermal and brownfield nuclear restarts) that possess immediate transmission and interconnection rights.",
    },
    {
        "id": "asi_cislunar_propellant_singularity",
        "world": "hard_asi",
        "trigger": "Starship cadence and commercial optical mining of asteroid volatiles establish abundant off-world water propellant, collapsing in-space transport costs and triggering an orbital industrial expansion.",
        "probability": 0.40,
        "timeline": "2030-2038",
        "impact_on_labor": "Transition of aerospace engineering from launch vehicle rocketry to in-space autonomous robotics, remote tele-operation, and microgravity chemical refining.",
        "impact_on_capital": "Trillions of dollars of capital migrate off-planet into space manufacturing, orbital compute hubs, and cislunar logistics infrastructure.",
        "impact_on_humanity": "Human industrial activity decouples from Earth's biosphere; heavy polluting chemical synthesis and high-heat compute migrate into permanent orbit.",
        "winners": json.dumps(["SpaceX", "TransAstra", "AstroForge", "Axiom Space", "Blue Origin"]),
        "losers": json.dumps(["Terrestrial mining operators facing off-world supply competition", "Traditional non-reusable launch providers"]),
        "recommended_position": "Control the orbital volatile harvesting and cislunar propellant depot architecture that gates access to deep-space logistics.",
    },
]

# =============================================================================
# SEED FUNCTION
# =============================================================================

async def seed_wave5(engine=None) -> Dict[str, int]:
    """Inserts all Wave 5 entities into KùzuDB."""
    if engine is None:
        from future.graph.engine import GraphEngine
        engine = GraphEngine()

    results = {
        "Company": 0,
        "Technology": 0,
        "Prediction": 0,
        "PhysicsConstraint": 0,
        "ResourceNode": 0,
        "ASIScenario": 0,
    }

    # 1. Seed Companies
    for comp in COMPANIES:
        try:
            await engine.add_node("Company", comp)
            results["Company"] += 1
        except Exception as e:
            logger.debug(f"Company insertion note ({comp['id']}): {e}")

    # 2. Seed Technologies
    for tech in TECHNOLOGIES:
        try:
            await engine.add_node("Technology", tech)
            results["Technology"] += 1
        except Exception as e:
            logger.debug(f"Technology insertion note ({tech['id']}): {e}")

    # 3. Seed Predictions
    for pred in PREDICTIONS:
        try:
            await engine.add_node("Prediction", pred)
            results["Prediction"] += 1
        except Exception as e:
            if "asi_world" in str(e).lower() and "asi_world" in pred:
                try:
                    filtered = {k: v for k, v in pred.items() if k != "asi_world"}
                    await engine.add_node("Prediction", filtered)
                    results["Prediction"] += 1
                except Exception as inner_e:
                    logger.debug(f"Prediction retry note ({pred['id']}): {inner_e}")
            else:
                logger.debug(f"Prediction insertion note ({pred['id']}): {e}")

    # 4. Seed Physics Constraints
    for phys in PHYSICS_CONSTRAINTS:
        try:
            await engine.add_node("PhysicsConstraint", phys)
            results["PhysicsConstraint"] += 1
        except Exception as e:
            logger.debug(f"PhysicsConstraint insertion note ({phys['id']}): {e}")

    # 5. Seed Resource Nodes
    for res in RESOURCE_NODES:
        try:
            await engine.add_node("ResourceNode", res)
            results["ResourceNode"] += 1
        except Exception as e:
            logger.debug(f"ResourceNode insertion note ({res['id']}): {e}")

    # 6. Seed ASI Scenarios
    for asi in ASI_SCENARIOS:
        try:
            await engine.add_node("ASIScenario", asi)
            results["ASIScenario"] += 1
        except Exception as e:
            logger.debug(f"ASIScenario insertion note ({asi['id']}): {e}")

    return results

if __name__ == "__main__":
    import asyncio
    logging.basicConfig(level=logging.INFO)
    print("Seeding Wave 5 entities...")
    res = asyncio.run(seed_wave5())
    print("Wave 5 Seeding Complete:", res)
'''

target_path = Path("future/graph/seed_wave5.py")
target_path.write_text(content, encoding="utf-8")
print(f"Successfully generated {target_path} ({len(content)} bytes)")
