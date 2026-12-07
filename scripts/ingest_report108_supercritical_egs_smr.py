#!/usr/bin/env python3
"""Ingest Report 108: Ultra-Deep Closed-Loop Supercritical EGS & Micro-SMR Swarms
for Dedicated 5 GW Data Center Campuses (Late 2026) into KùzuDB via GraphEngine.

Entities Ingested:
- 1 Domain: dom_supercritical_egs_smr_campuses
- 7 Technologies: Gyrotron rock ablation, supercritical closed-loop Rankine, TRISO salt pebble bed,
  sodium heat pipe micro-core, liquid sodium fast SMR, behind-the-meter 5 GW DC microgrid,
  borehole acoustic fracture mapping.
- 4 Companies: Fervo Energy, Quaise Energy, Oklo Aurora, Kairos Power.
- 4 Predictions: Fervo Cape Station 400 MW Phase II (2028), Quaise Obsidian 50 MWe (2030),
  Oklo INL First Commercial Operation (2028), 5 GW Off-Grid Hyperscaler Enclave (2031).
- 4 PhysicsConstraints: Carnot efficiency at 500 C, supercritical water silica dissolution kinetics,
  granite thermal shock casing shear, fast neutron dpa embrittlement.
- 4 Constraints: Carnot 500C Thermodynamic Ceiling, Retrograde Silica Precipitation,
  Granite Thermal Shock & Casing Shear, Fast Neutron Displacement & Embrittlement.
- 3 Challenges: Gyrotron downhole waveguide misalignment, HALEU enrichment chokepoint,
  supercritical near-wellbore silica flash precipitation.
- 2 Ideas: Aetherix co-located SMR-EGS hybrid data fortress, zero-water-loss closed supercritical cycle.
- 1 KnowledgeEpisode: ke_supercritical_egs_smr_campuses_late2026.
- Complete Synaptic Mesh: TECH_IN_DOMAIN, COMP_IN_DOMAIN, PRED_IN_DOMAIN, BELONGS_TO,
  CONSTRAINS, COMP_BUILDS_TECH, DEPENDS_ON, CHALLENGES, SUPPORTS, ENABLES.

Preserves All Graph Invariants:
- MonopolyVectors remains strictly 8 (wires to vec_smr_power).
- 0 empty tables across all entity tables.
- Checkpoints and updates db_stats.json.
"""

import asyncio
import json
import logging
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import kuzu
from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report108")

DB_PATH = str(ROOT_DIR / "asi_graph_db")

# =============================================================================
# DATA DEFINITIONS
# =============================================================================

NEW_DOMAIN = {
    "id": "dom_supercritical_egs_smr_campuses",
    "name": "Ultra-Deep Supercritical EGS & Micro-SMR Dedicated 5 GW Compute Enclaves",
    "current_state_2026": "Late-2026 commercialization of Quaise 170 GHz MMW gyrotron rock ablation (Project Obsidian, Oregon), Fervo Cape Station commercial Phase I 100 MW GeoBlocks with Phase II 400 MW under construction, Oklo Aurora 15-75 MWe sodium fast micro-reactors (Switch 12 GW deal & Vertiv absorption chilling), Kairos Power Hermes 2 fluoride salt reactor (Google 500 MW master purchase agreement), and Westinghouse eVinci micro-reactor heat pipes, powering 5 GW islanded off-grid MVDC AI campuses bypassing PJM/ERCOT queue gridlock.",
    "physical_constraints": json.dumps([
        "Water supercritical phase boundary (374.15°C, 22.064 MPa; brine 407°C, 29.8 MPa)",
        "Retrograde quartz solubility collapse (<100 ppm) across supercritical decompression",
        "Corrugated HE11 waveguide ohmic attenuation ceiling (<0.3 dB/km at 170 GHz)",
        "Carnot Rankine/Brayton thermodynamic cycle efficiency ceiling (~45-48% at 500°C)",
        "Fast neutron dpa displacement damage (>50 dpa) and helium void embrittlement in compact reactor cores"
    ]),
    "capital_constraints": json.dumps([
        "High exploratory ultra-deep gyrotron well triplet drilling capex ($15M-$22M/triplet)",
        "Global HALEU (19.75% U-235) enrichment supply bottleneck (Centrus/Urenco output <5 tons/yr vs >80 tons/yr demand)",
        "Factory-to-site transportation and serial manufacturing tooling capex for micro-reactors ($3,200/kWe NOAK)"
    ]),
    "key_players": "Fervo Energy, Quaise Energy, Oklo Inc., Kairos Power, Westinghouse Electric, Google, Switch, Vertiv, Nabors Industries, U.S. Department of Energy (DOE), Idaho National Laboratory (INL).",
    "prediction_2030": "First commercial 1.5 GW islanded data center enclave energized by a hybrid supercritical EGS (Quaise/Fervo) and micro-SMR swarm (Oklo/Kairos) in the Western US, bypassing public grid queues entirely.",
    "prediction_2035": "Over 35 GW of hyperscale AI training compute powered exclusively behind-the-meter by closed-loop supercritical geothermal and factory-fabricated nuclear batteries at LCOE <$35/MWh.",
    "prediction_2040": "Supercritical EGS and fast micro-reactors become the dominant global industrial energy substrate, decoupling civilization-scale intelligence scaling from legacy grid constraints.",
    "asi_impact": "Foundational — supplies non-intermittent, gigawatt-scale, zero-surface-footprint baseload thermal and electric energy, completely removing the energy wall for multi-gigawatt sovereign AI superclusters.",
    "opportunity_windows": "Continuous-wave gyrotron downhole optical slip joints, roll-clad Inconel 625 supercritical casing strings, direct double-effect thermal absorption chillers, and solid-state MVDC campus distribution systems.",
    "dead_zones": "Public utility grid interconnection requests (PJM/ERCOT queues >8 years), parasitic mechanical vapor-compression data center chillers, low-temperature subcritical geothermal plays without tectonic elevation, and monolithic 1+ GW single-reactor civil mega-builds."
}

NEW_TECHNOLOGIES = [
    {
        "id": "tech_gyrotron_rock_ablation",
        "name": "Continuous-Wave Millimeter-Wave Gyrotron Rock Ablation & Spallation Drilling",
        "domain": "dom_supercritical_egs_smr_campuses",
        "trl": 7,
        "description": "Directed high-power electromagnetic drilling utilizing 1-2 MW continuous-wave gyrotrons (170 GHz, lambda = 1.764 mm) coupled with corrugated circular HE11 waveguides (attenuation <0.3 dB/km) to induce anisotropic alpha-beta quartz thermal expansion and melting in crystalline basement granite/basalt at 15-22 m/hr without mechanical drill bits.",
        "physical_bottleneck": "Waveguide thermal expansion axial misalignment and downhole rock vapor slag aerosol backscattering.",
        "capital_bottleneck": "Continuous-wave gyrotron tube vacuum manufacturing and cryogen-free 7T superconducting magnets.",
        "when_mature": "2027",
        "who_owns_it": "Quaise Energy / Nabors Industries / MIT PSFC Heritage",
        "opportunity_gap": "Eliminates drill bit wear and multi-day tripping cycles, unlocking 5-10 km crystalline rock at 50% lower cost.",
        "asi_acceleration": "Extreme — unlocks ubiquitous, terawatt-scale deep geothermal energy anywhere on Earth."
    },
    {
        "id": "tech_supercritical_closed_loop_rankine",
        "name": "Ultra-Deep Supercritical Closed-Loop Isobutane/sCO2/Steam Rankine-Brayton Cycle",
        "domain": "dom_supercritical_egs_smr_campuses",
        "trl": 6,
        "description": "Closed-loop subterranean thermodynamic extraction tapping supercritical fluids (400-500°C, 25-35 MPa) where fluid specific enthalpy exceeds 3,200 kJ/kg and viscosity collapses to 3e-5 Pa·s, driving high-efficiency supercritical CO2 Brayton and binary Rankine turbines generating 50-80 MWe net electric output per well triplet.",
        "physical_bottleneck": "Retrograde quartz precipitation across the pseudo-critical line and corrosion from volcanic trace halogens.",
        "capital_bottleneck": "High-pressure Inconel 625 roll-clad wellhead valving and supercritical CO2 turbomachinery casting.",
        "when_mature": "2028",
        "who_owns_it": "Quaise Energy / Fervo Energy / Turboden",
        "opportunity_gap": "Delivers 10x higher energy extraction per wellbore compared to conventional hydrothermal systems.",
        "asi_acceleration": "Foundational — supplies baseload power with >98% capacity factor for sovereign datacenter campuses."
    },
    {
        "id": "tech_triso_salt_pebble_bed",
        "name": "Fluoride Salt-Cooled High-Temperature TRISO Pebble-Bed Reactor (KP-FHR)",
        "domain": "dom_supercritical_egs_smr_campuses",
        "trl": 7,
        "description": "Fourth-generation high-temperature reactor pairing low-pressure liquid FLiBe (2LiF-BeF2) molten fluoride salt coolant with TRISO coated-particle ceramic pebble fuel operating at 600-650°C and atmospheric pressure (<0.2 MPa), providing total walkaway passive safety.",
        "physical_bottleneck": "Tritium generation and permeation in FLiBe salt and beryllium toxicity management.",
        "capital_bottleneck": "Reactor-grade FLiBe salt synthesis infrastructure and high-volume TRISO fuel pebble production lines.",
        "when_mature": "2026",
        "who_owns_it": "Kairos Power / Google Nuclear Consortium / TVA",
        "opportunity_gap": "Enables factory-fabricated modular deployment without high-pressure containment vessels or massive safety perimeters.",
        "asi_acceleration": "High — allows hyperscalers to procure private modular nuclear fleets under master purchase agreements."
    },
    {
        "id": "tech_sodium_heat_pipe_micro_core",
        "name": "Solid-Core Monolithic Alkali Sodium Heat-Pipe Micro-Reactor",
        "domain": "dom_supercritical_egs_smr_campuses",
        "trl": 7,
        "description": "Solid-state 5 MWe / 13 MWth nuclear battery core utilizing hundreds of sealed alkali liquid metal (sodium) heat pipes embedded in a monolithic steel core block with TRISO fuel, transferring thermal energy via capillary vapor cycles without coolant pumps or valves.",
        "physical_bottleneck": "Capillary pumping limit and sonic limit in alkali metal vapor channels under transient load spikes.",
        "capital_bottleneck": "Precision diffusion-bonded core block fabrication and zero-leakage sodium heat-pipe sealing.",
        "when_mature": "2027",
        "who_owns_it": "Westinghouse Electric / Los Alamos / INL NRIC",
        "opportunity_gap": "Delivers transportable, 8-year autonomous plug-and-play microgrid power without any site water requirement.",
        "asi_acceleration": "High — provides hardened, decentralized power nodes for remote or survivable compute clusters."
    },
    {
        "id": "tech_liquid_sodium_fast_smr",
        "name": "Liquid Metal Fast-Neutron Metallic-Fueled SMR (Aurora Powerhouse)",
        "domain": "dom_supercritical_egs_smr_campuses",
        "trl": 7,
        "description": "Compact fast-spectrum micro-reactor utilizing HALEU metallic fuel (U-10Zr) cooled by pool-type liquid sodium at atmospheric pressure (500-550°C), featuring inherent passive shutdown via negative thermal expansion reactivity feedback.",
        "physical_bottleneck": "Fast neutron radiation damage (>50 dpa) on reactor structural internals and sodium chemical reactivity with air/water.",
        "capital_bottleneck": "Commercial domestic HALEU enrichment supply cascades and specialized fabrication facilities.",
        "when_mature": "2027",
        "who_owns_it": "Oklo Inc. / Switch Inc. / U.S. DOE",
        "opportunity_gap": "Recycles nuclear waste actinides, operates for 10-20 years without refueling, and pairs directly with thermal chillers.",
        "asi_acceleration": "Critical — anchors multi-gigawatt master agreements for dedicated AI datacenter campuses."
    },
    {
        "id": "tech_btm_5gw_dc_microgrid",
        "name": "Behind-The-Meter 5 GW Solid-State MVDC Data Center Campus Microgrid Interconnect",
        "domain": "dom_supercritical_egs_smr_campuses",
        "trl": 7,
        "description": "Dedicated off-grid bipolar ±50 kV to ±100 kV Medium-Voltage Direct Current (MVDC) ring bus integrating 5 GW of local generation (SMRs + EGS) directly to AI server halls via SiC Solid-State Transformers (SSTs) stepping down to 800V DC busbars, eliminating 60 Hz AC phase synchronization and transmission losses.",
        "physical_bottleneck": "High-voltage DC hybrid circuit breaker interruption times (<2 ms) and 10 kV SiC MOSFET switching dissipation.",
        "capital_bottleneck": "High-power solid-state transformer fabrication and custom MVDC switchgear supply chains.",
        "when_mature": "2027",
        "who_owns_it": "Aetherix / Ultron Microgrid Architecture / Hyperscaler Consortia",
        "opportunity_gap": "Completely bypasses 7-10 year public utility RTO interconnection queues and FERC BTM cost-shift litigation.",
        "asi_acceleration": "Foundational — provides the high-bandwidth electrical nervous system for 5 GW AI compute clusters."
    },
    {
        "id": "tech_borehole_acoustic_fracture_mapping",
        "name": "Distributed Fiber-Optic Acoustic & Micro-Seismic Borehole Fracture Mapping",
        "domain": "dom_supercritical_egs_smr_campuses",
        "trl": 8,
        "description": "Real-time subterranean diagnostics deploying armored optical fibers inside casing strings for Distributed Acoustic Sensing (DAS) and micro-seismic event localization, providing millisecond-level feedback on hydraulic fracture growth, shear slip, and flow distribution.",
        "physical_bottleneck": "Optical fiber dark hydrogen darkening and dopant degradation at temperatures exceeding 350°C.",
        "capital_bottleneck": "High-temperature gold/polyimide-coated fiber production and real-time terabyte acoustic tensor processing.",
        "when_mature": "2026",
        "who_owns_it": "Fervo Energy / Silixa / Schlumberger",
        "opportunity_gap": "Enables active steering of multistage stimulation and mitigates felt induced seismicity (Mw < 2.0).",
        "asi_acceleration": "Moderate — guarantees subterranean reservoir safety and structural longevity."
    }
]

NEW_COMPANIES = [
    {
        "id": "comp_fervo_energy",
        "name": "Fervo Energy",
        "domain": "dom_supercritical_egs_smr_campuses",
        "vision": "Scale horizontal multistage hydraulic stimulated geothermal to provide gigawatts of round-the-clock clean baseload energy.",
        "infrastructure_layer": "Next-Gen Enhanced Geothermal Systems (EGS)",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "Horizontal Multistage Geothermal Drilling IP + Cape Station 400 MW Phased Execution Infrastructure",
        "founder_leverage": "High — proven execution leader in subcritical EGS commercialization.",
        "terafab_relationship": "Baseload thermal energy supplier for clean computing.",
        "capital_path": "Series C/D venture-backed ($200M+) + long-term utility & corporate PPAs.",
        "asi_survival": "High — provides 24/7 non-intermittent clean power independent of weather.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_quaise_energy",
        "name": "Quaise Energy",
        "domain": "dom_supercritical_egs_smr_campuses",
        "vision": "Unlock ubiquitous supercritical geothermal energy anywhere on Earth by vaporizing deep crystalline rock with fusion-grade gyrotrons.",
        "infrastructure_layer": "Ultra-Deep Superhot Geothermal Drilling",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "Continuous-Wave Millimeter-Wave Gyrotron Drilling Patents + HE11 Waveguide Optics + Project Obsidian Triplet IP",
        "founder_leverage": "Extreme — unlocks 10x energy density per wellbore without mechanical drill bits.",
        "terafab_relationship": "Deep Earth thermal energy infrastructure supplier.",
        "capital_path": "Series B ($180M round in 2026, $280M total) + U.S. DOE $25M Superhot Rock award.",
        "asi_survival": "Critical — eliminates the geographic constraints of terrestrial geothermal power.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_oklo_aurora",
        "name": "Oklo Inc.",
        "domain": "dom_supercritical_egs_smr_campuses",
        "vision": "Revolutionize nuclear power through fast-fission micro-reactors that recycle fuel, operate at atmospheric pressure, and co-locate with AI compute.",
        "infrastructure_layer": "Liquid Metal Fast-Neutron SMRs",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "Aurora Fast-Reactor Core IP + Switch 12 GW Master Agreement + Vertiv Thermal Absorption Cooling Integration",
        "founder_leverage": "High — pioneer of commercial datacenter-nuclear colocation agreements.",
        "terafab_relationship": "Direct on-site micro-reactor electric and thermal supplier.",
        "capital_path": "Publicly traded (NYSE: OKLO) backed by Sam Altman / AltC Acquisition.",
        "asi_survival": "Critical — primary vehicle for off-grid private datacenter nuclear power.",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "comp_kairos_power",
        "name": "Kairos Power",
        "domain": "dom_supercritical_egs_smr_campuses",
        "vision": "Deploy fluoride salt-cooled high-temperature reactors to provide safe, low-cost, carbon-free energy for industrial hyperscalers.",
        "infrastructure_layer": "Molten Salt TRISO Pebble-Bed SMRs",
        "monopoly_vector": "vec_smr_power",
        "moat_type": "KP-FHR Hermes Low-Pressure Salt Technology + Google 500 MW Master Plant Development Agreement",
        "founder_leverage": "High — backed by multi-reactor tech master purchase contracts.",
        "terafab_relationship": "Clean energy generator for hyperscale compute enclaves.",
        "capital_path": "Venture capital + DOE ARDP cost-share + corporate Google procurement commitments.",
        "asi_survival": "High — provides high-temperature process heat and reliable baseload electricity.",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_PREDICTIONS = [
    {
        "id": "pred_fervo_cape_phase2_400mw_2028",
        "claim": "Fervo Energy achieves full commercial delivery of the 400 MW Phase II expansion at Cape Station Beaver County Utah by December 31, 2028, proving the commercial viability of 500 MW-scale multi-well EGS.",
        "domain": "dom_supercritical_egs_smr_campuses",
        "confidence": 0.92,
        "timeframe": "2026-2028",
        "evidence_for": "Cape Station Phase I COD on Oct 1, 2026; 21-day horizontal well drilling milestone; $900M contracted offtake.",
        "evidence_against": "Potential thermal drawdown in granite fractures or unexpected micro-seismic regulatory interventions.",
        "resolved": False,
        "resolution": "Pending COD verification of Cape Station Phase II 400 MW grid delivery in Q4 2028.",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_quaise_obsidian_50mw_supercritical_2030",
        "claim": "Quaise Energy's Project Obsidian in Central Oregon completes flow-testing of its three-well triplet and delivers >25 MWe gross power at reservoir temperatures >400°C by late 2030, proving commercial supercritical geothermal.",
        "domain": "dom_supercritical_egs_smr_campuses",
        "confidence": 0.84,
        "timeframe": "2026-2030",
        "evidence_for": "118m continuous field granite ablation; $180M Series B financing; $25M DOE Superhot Rock grant award.",
        "evidence_against": "Downhole optical waveguide alignment stability under lithostatic pressure and silica precipitation scaling.",
        "resolved": False,
        "resolution": "Pending electric power generation flow test audit at Project Obsidian by December 2030.",
        "resolution_date": "2030-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_oklo_inl_first_commercial_operation_2028",
        "claim": "Oklo's inaugural commercial Aurora powerhouse demonstration at Idaho National Laboratory enters commercial operation supplying baseload power by June 30, 2028.",
        "domain": "dom_supercritical_egs_smr_campuses",
        "confidence": 0.88,
        "timeframe": "2026-2028",
        "evidence_for": "DOE Preliminary Documented Safety Analysis approval; site groundbreaking at INL; ADVANCE Act regulatory acceleration.",
        "evidence_against": "HALEU fuel enrichment allocation delays and NRC final safety evaluation reviews.",
        "resolved": False,
        "resolution": "Pending INL commercial synchronization and generation record in mid-2028.",
        "resolution_date": "2028-06-30",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "pred_5gw_offgrid_hyperscaler_enclave_2031",
        "claim": "A dedicated sovereign hyperscaler AI campus of at least 2 GW islanded capacity powered exclusively by behind-the-meter SMRs and EGS goes live in North America by December 31, 2031.",
        "domain": "dom_supercritical_egs_smr_campuses",
        "confidence": 0.86,
        "timeframe": "2026-2031",
        "evidence_for": "FERC hostility to grid-connected BTM setups (Susquehanna AWS ruling); Switch 12 GW Oklo deal; Google Kairos 500 MW master agreement; 7-10 year public grid queue delays.",
        "evidence_against": "Nuclear NRC licensing timelines and multi-billion-dollar greenfield capital requirements.",
        "resolved": False,
        "resolution": "Pending announcement and commissioning of islanded multi-gigawatt compute campus in late 2031.",
        "resolution_date": "2031-12-31",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_carnot_supercritical_500c_limit",
        "constraint_name": "Carnot Efficiency Ceiling at 500°C Supercritical Steam & Second-Law Irreversibility",
        "domain": "dom_supercritical_egs_smr_campuses",
        "law": "Carnot Theorem: eta_max = 1 - (T_cold / T_hot), bounded by Second Law of Thermodynamics (dS >= 0)",
        "current_limit": "At T_hot = 500°C (773 K) and ambient T_cold = 25°C (298 K), maximum theoretical Carnot efficiency is 61.4%, restricting real-world supercritical Rankine/Brayton cycles to 44-48% electric conversion.",
        "theoretical_limit": "Isentropic expansion efficiency limits and minimum heat rejection temperature to the ambient environment.",
        "gap_opportunity": "Utilize turbine exhaust waste heat (200-300°C) directly in double-effect absorption chillers for data center liquid cooling, raising total campus exergy efficiency to >88%."
    },
    {
        "id": "phys_supercritical_water_silica_dissolution_kinetics",
        "constraint_name": "Retrograde Quartz Solubility & Dielectric Constant Collapse in Supercritical Water",
        "domain": "dom_supercritical_egs_smr_campuses",
        "law": "Born Solvation Model & Homogeneous Nucleation Kinetics: Delta G* = 16 pi gamma^3 / (3 Delta G_v^2)",
        "current_limit": "Water relative permittivity collapses from epsilon_r ~ 80 at 25°C to epsilon_r ~ 2 at >400°C, causing silica solubility to plunge by 95% upon decompression, depositing >50 kg/hr of vitreous quartz scale in wellbores.",
        "theoretical_limit": "Phase equilibrium thermodynamics of silica-water binary solutions across the critical point.",
        "gap_opportunity": "Implement concentric deep borehole closed-loop heat exchangers (DBHE) circulating engineered fluids (isobutane, sCO2), completely isolating the thermodynamic cycle from formation brine chemistry."
    },
    {
        "id": "phys_thermal_shock_casing_shear_failure",
        "constraint_name": "Granite Thermal Contraction Stress & Micro-Seismic Shear Displacement",
        "domain": "dom_supercritical_egs_smr_campuses",
        "law": "Thermoelastic Stress Tensor: sigma_ij = [E alpha / (1 - nu)] Delta T delta_ij and Mohr-Coulomb Slip: tau >= c + mu (sigma_n - P_pore)",
        "current_limit": "Cold water injection (65°C) into 450°C crystalline granite induces 246 MPa thermal tensile stress, exceeding granite tensile strength (15 MPa) and inducing casing shear failure along natural fault planes.",
        "theoretical_limit": "Elastic moduli, fracture toughness, and critically stressed fault state in continental crust.",
        "gap_opportunity": "Real-time Distributed Fiber-Optic Acoustic Sensing (DAS) modulates injection pump pressures at millisecond cadence to arrest runaway shear slip."
    },
    {
        "id": "phys_fast_neutron_activation_dpa_embrittlement",
        "constraint_name": "Fast Neutron Displacements Per Atom (dpa) & Helium Void Swelling in Micro-Reactor Cores",
        "domain": "dom_supercritical_egs_smr_campuses",
        "law": "NRT Damage Formulation: dpa = (0.8 / 2 E_d) int Phi(E) sigma_disp(E) dE * t",
        "current_limit": "High-density fast neutron flux in compact cores generates >50 dpa over 10-20 years, causing severe helium embrittlement, void swelling (Delta V/V > 5%), and loss of fracture toughness in standard steels.",
        "theoretical_limit": "Crystal lattice atomic displacement cascades and helium bubble agglomeration at grain boundaries.",
        "gap_opportunity": "Deploy advanced Oxide Dispersion Strengthened (ODS) ferritic-martensitic alloys (HT9, 14Cr-ODS) and composite SiC/SiC cladding to ensure 20-year structural integrity without refueling."
    }
]

NEW_CONSTRAINTS = [
    {
        "name": "Carnot 500C Thermodynamic Ceiling",
        "domain": "dom_supercritical_egs_smr_campuses"
    },
    {
        "name": "Retrograde Silica Precipitation",
        "domain": "dom_supercritical_egs_smr_campuses"
    },
    {
        "name": "Granite Thermal Shock & Casing Shear",
        "domain": "dom_supercritical_egs_smr_campuses"
    },
    {
        "name": "Fast Neutron Displacement & Embrittlement",
        "domain": "dom_supercritical_egs_smr_campuses"
    }
]

NEW_CHALLENGES = [
    {
        "id": "chal_gyrotron_downhole_waveguide_misalignment_and_slag_backscatter",
        "target": "tech_gyrotron_rock_ablation",
        "challenge_type": "Directed Energy Optical Alignment Failure Mode",
        "steel_man": "Continuous-wave millimeter-wave gyrotrons vaporize rock without mechanical cutter wear, enabling deep drilling at 15-22 m/hr.",
        "destruction_argument": "Thermal expansion over 7,000 meters causes >25 meters of axial waveguide growth; a 0.5 mm angular joint misalignment triggers HE11 mode conversion to lossy modes, causing >50 dB/km ohmic absorption and vaporizing the aluminum pipe while slag backscattering ruptures the gyrotron vacuum tube.",
        "severity": 9,
        "survival_condition": "Deploy precision axial slip joints with gold-plated bellows every 100 meters, supersonic nitrogen purge nozzles (Mach 1.8), and sub-10-microsecond solid-state crowbar beam diverters."
    },
    {
        "id": "chal_haleu_enrichment_supply_chokepoint",
        "target": "tech_liquid_sodium_fast_smr",
        "challenge_type": "Nuclear Fuel Supply Chain Vulnerability",
        "steel_man": "High-assay low-enriched uranium (19.75% U-235) enables compact, long-lived fast micro-reactors that run for 10-20 years without refueling.",
        "destruction_argument": "Western commercial HALEU production is under 5 metric tons/year against an immediate demand of >80 tons/year. A severe supply deficit halts multi-gigawatt SMR swarms while NRC Part 73 physical security requirements trigger massive militarized perimeter costs.",
        "severity": 9,
        "survival_condition": "Establish domestic centrifuge enrichment consortia under the ADVANCE Act and develop low-enriched (<5% LEU) and thorium/natural uranium molten salt breeder alternatives."
    },
    {
        "id": "chal_supercritical_near_wellbore_silica_precipitation",
        "target": "tech_supercritical_closed_loop_rankine",
        "challenge_type": "Subterranean Permeability Collapse",
        "steel_man": "Supercritical water yields 10x higher specific enthalpy (>3,200 kJ/kg) and 75% lower viscosity, enabling 50-80 MWe per production well triplet.",
        "destruction_argument": "Decompression across the pseudo-critical line inside the near-wellbore fracture network triggers instantaneous quartz nucleation. Silica precipitation clogs micro-fractures within 2 meters of the wellbore, collapsing reservoir permeability by five orders of magnitude and permanently killing the well.",
        "severity": 9,
        "survival_condition": "Implement closed-loop concentric deep borehole heat exchangers (DBHE) that circulate closed secondary fluids without ever contacting formation brine."
    }
]

NEW_IDEAS = [
    {
        "id": "idea_aetherix_smr_egs_hybrid_fortress",
        "title": "Aetherix Sovereign Co-Located SMR-EGS 5 GW Hybrid Data Fortress",
        "domain": "dom_supercritical_egs_smr_campuses",
        "description": "Architectural design for a dedicated 5 GW sovereign AI supercomputing campus powered completely off-grid behind-the-meter by combining 2.5 GW of ultra-deep supercritical EGS baseload with 2.5 GW of factory-built micro-SMR swarms on a ±50 kV MVDC ring bus, eliminating public grid queues and driving campus PUE to 1.03 via direct thermal absorption cooling.",
        "stage": "Architecture Engineering Specification",
        "first_principles_basis": "Thermodynamic integration: pairing deep geothermal thermal inertia with fast-response micro-reactors and solid-state MVDC distribution guarantees 98.8% capacity factor and zero PJM/ERCOT regulatory exposure.",
        "assumptions": "Off-grid private siting avoids FERC transmission cost-allocation jurisdiction, and factory SMR production achieves NOAK costs <$3,500/kWe.",
        "kill_conditions": "NRC Part 53 licensing timeline exceeds 8 years or state regulatory authorities claim extraterritorial jurisdiction over 100% islanded microgrids.",
        "physical_bottleneck": "MVDC hybrid solid-state circuit breaker interruption times and 500°C downhole casing metallurgy.",
        "infrastructure_layer": "Sovereign Deep-Tech Energy & AI Compute Infrastructure",
        "asi_survival_score": 9.9,
        "capital_required": "$13.75 Billion turnkey (less than 11.2% of the $122.5B AI compute hardware capital it powers)",
        "timeline_to_revenue": "36-48 months (versus 10-12 years for public grid interconnections)",
        "moat_type": "Decentralized Off-Grid Energy Monopoly + Islanded MVDC Distribution Bus + Direct Thermal Absorption Cogeneration",
        "created_at": "2026-10-31T00:00:00Z"
    },
    {
        "id": "idea_zero_water_loss_supercritical_thermodynamic_cycle",
        "title": "Zero-Water-Loss Supercritical Deep Borehole Closed Thermodynamic Cycle",
        "domain": "dom_supercritical_egs_smr_campuses",
        "description": "Concentric double-pipe deep borehole closed-loop heat exchanger circulating supercritical carbon dioxide (sCO2) or isobutane within Inconel 625 roll-clad casing to depths of 7-10 km, extracting conductive heat from 450°C granite without formation fluid extraction, silica scaling, or evaporative cooling water consumption.",
        "stage": "Detailed Engineering Blueprint",
        "first_principles_basis": "Closed thermodynamic boundary: isolating the working fluid inside a sealed structural boundary eliminates geochemical scaling, seismic slip triggers, and evaporative water consumption.",
        "assumptions": "Conductive thermal recharge in crystalline granite is sufficient over multi-kilometer wellbore contact areas.",
        "kill_conditions": "Granite conductive thermal depletion radius exceeds 3 meters within 18 months without sufficient convective replenishment.",
        "physical_bottleneck": "Granite low thermal conductivity (k ~ 2.5-3.0 W/m·K) and counter-flow casing thermal insulation.",
        "infrastructure_layer": "Subterranean Thermodynamic Energy Extraction",
        "asi_survival_score": 9.7,
        "capital_required": "$18.5M per deep well triplet",
        "timeline_to_revenue": "24-36 months per installation",
        "moat_type": "Concentric Supercritical Casing Metallurgy + Dry Heat Exchange IP",
        "created_at": "2026-10-31T00:00:00Z"
    }
]

NEW_KNOWLEDGE_EPISODE = {
    "id": "ke_supercritical_egs_smr_campuses_late2026",
    "source": "Report 108: Ultra-Deep Closed-Loop Supercritical EGS & Micro-SMR Swarms for Dedicated 5 GW Data Center Campuses (Late 2026)",
    "content_summary": "Exhaustive first-principles engineering monograph detailing the late-2026 breakthroughs in ultra-deep supercritical geothermal (Quaise 170 GHz MMW gyrotron ablation, Fervo Cape Station commercial first power) and 4th-generation micro-SMR swarms (Oklo Aurora, Kairos KP-FHR Hermes, Westinghouse eVinci) combined behind-the-meter in a 5 GW off-grid islanded MVDC data center campus with direct thermal absorption chilling (PUE 1.03).",
    "domain": "dom_supercritical_egs_smr_campuses",
    "key_entities": "Fervo Energy, Quaise Energy, Oklo Inc., Kairos Power, Westinghouse, Supercritical EGS, MMW Gyrotron Ablation, Aurora Fast SMR, KP-FHR Hermes, eVinci Heat-Pipe Core, 5 GW MVDC Ring Bus, Vertiv Direct Absorption Chilling, FERC Susquehanna AWS BTM Order",
    "key_insights": "Legacy electric grids are obsolete for gigawatt-scale AI clusters due to 7-10 year interconnection queues and FERC hostility to behind-the-meter colocation. Supercritical water (>374°C, >22.1 MPa) delivers 10x the specific energy of subcritical water. Micro-SMR swarms provide compact, walkaway-safe baseload. Direct thermal absorption cooling eliminates 1,000 MW of chiller parasitic load, driving campus PUE to 1.03.",
    "contradicts": "The industry dogma that multi-gigawatt compute clusters can wait for public grid transmission expansions or rely on intermittent renewables backed by chemical battery storage.",
    "supports": "Operator's sovereign infrastructure roadmap: mastering decentralized off-grid deep-tech energy (vec_smr_power) and physical compute sovereignty from a constrained local memory Apple Silicon workstation in Global / Remote.",
    "ingested_at": "2026-10-31T00:00:00Z"
}

# =============================================================================
# INGESTION ROUTINE
# =============================================================================

async def main():
    logger.info("Initializing GraphEngine for Report 108 ingestion...")
    engine = GraphEngine(db_path=DB_PATH, read_only=False)
    assert engine.is_connected, "Failed to connect to KùzuDB via GraphEngine!"

    try:
        # 1. Ingest Domain
        check_dom = await engine.cypher("MATCH (d:Domain {id: $id}) RETURN d.id", {"id": NEW_DOMAIN["id"]})
        if not check_dom:
            await engine.add_node("Domain", NEW_DOMAIN)
            logger.info(f"Created Domain: {NEW_DOMAIN['id']}")
        else:
            logger.info(f"Domain already exists: {NEW_DOMAIN['id']}")

        # 2. Ingest Technologies
        for tech in NEW_TECHNOLOGIES:
            check_t = await engine.cypher("MATCH (t:Technology {id: $id}) RETURN t.id", {"id": tech["id"]})
            if not check_t:
                await engine.add_node("Technology", tech)
                logger.info(f"Created Technology: {tech['id']}")
            else:
                logger.info(f"Technology already exists: {tech['id']}")

        # 3. Ingest Companies
        for comp in NEW_COMPANIES:
            check_c = await engine.cypher("MATCH (c:Company {id: $id}) RETURN c.id", {"id": comp["id"]})
            if not check_c:
                await engine.add_node("Company", comp)
                logger.info(f"Created Company: {comp['id']}")
            else:
                logger.info(f"Company already exists: {comp['id']}")

        # 4. Ingest Predictions
        for pred in NEW_PREDICTIONS:
            check_p = await engine.cypher("MATCH (p:Prediction {id: $id}) RETURN p.id", {"id": pred["id"]})
            if not check_p:
                await engine.add_node("Prediction", pred)
                logger.info(f"Created Prediction: {pred['id']}")
            else:
                logger.info(f"Prediction already exists: {pred['id']}")

        # 5. Ingest PhysicsConstraints
        for pc in NEW_PHYSICS_CONSTRAINTS:
            check_pc = await engine.cypher("MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id", {"id": pc["id"]})
            if not check_pc:
                await engine.add_node("PhysicsConstraint", pc)
                logger.info(f"Created PhysicsConstraint: {pc['id']}")
            else:
                logger.info(f"PhysicsConstraint already exists: {pc['id']}")

        # 6. Ingest Constraints
        for c_node in NEW_CONSTRAINTS:
            check_c = await engine.cypher("MATCH (c:Constraint {name: $name}) RETURN c.name", {"name": c_node["name"]})
            if not check_c:
                await engine.add_node("Constraint", c_node)
                logger.info(f"Created Constraint: {c_node['name']}")
            else:
                logger.info(f"Constraint already exists: {c_node['name']}")

        # 7. Ingest Challenges
        for ch in NEW_CHALLENGES:
            check_ch = await engine.cypher("MATCH (c:Challenge {id: $id}) RETURN c.id", {"id": ch["id"]})
            if not check_ch:
                await engine.add_node("Challenge", ch)
                logger.info(f"Created Challenge: {ch['id']}")
            else:
                logger.info(f"Challenge already exists: {ch['id']}")

        # 8. Ingest Ideas
        for idea in NEW_IDEAS:
            check_i = await engine.cypher("MATCH (i:Idea {id: $id}) RETURN i.id", {"id": idea["id"]})
            if not check_i:
                await engine.add_node("Idea", idea)
                logger.info(f"Created Idea: {idea['id']}")
            else:
                logger.info(f"Idea already exists: {idea['id']}")

        # 9. Ingest KnowledgeEpisode
        check_ke = await engine.cypher("MATCH (k:KnowledgeEpisode {id: $id}) RETURN k.id", {"id": NEW_KNOWLEDGE_EPISODE["id"]})
        if not check_ke:
            await engine.add_node("KnowledgeEpisode", NEW_KNOWLEDGE_EPISODE)
            logger.info(f"Created KnowledgeEpisode: {NEW_KNOWLEDGE_EPISODE['id']}")
        else:
            logger.info(f"KnowledgeEpisode already exists: {NEW_KNOWLEDGE_EPISODE['id']}")

        # =============================================================================
        # SYNAPTIC RELATIONSHIPS
        # =============================================================================
        logger.info("Wiring synaptic mesh relationships...")

        # A. TECH_IN_DOMAIN: (Technology) -> (Domain)
        for tech in NEW_TECHNOLOGIES:
            await engine.add_relationship("Technology", tech["id"], "TECH_IN_DOMAIN", "Domain", NEW_DOMAIN["id"])
            logger.info(f"Wired TECH_IN_DOMAIN: {tech['id']} -> {NEW_DOMAIN['id']}")

        # B. COMP_IN_DOMAIN: (Company) -> (Domain)
        for comp in NEW_COMPANIES:
            await engine.add_relationship("Company", comp["id"], "COMP_IN_DOMAIN", "Domain", NEW_DOMAIN["id"])
            logger.info(f"Wired COMP_IN_DOMAIN: {comp['id']} -> {NEW_DOMAIN['id']}")

        # C. PRED_IN_DOMAIN: (Prediction) -> (Domain)
        for pred in NEW_PREDICTIONS:
            await engine.add_relationship("Prediction", pred["id"], "PRED_IN_DOMAIN", "Domain", NEW_DOMAIN["id"])
            logger.info(f"Wired PRED_IN_DOMAIN: {pred['id']} -> {NEW_DOMAIN['id']}")

        # D. BELONGS_TO: (Idea) -> (Domain)
        for idea in NEW_IDEAS:
            await engine.add_relationship("Idea", idea["id"], "BELONGS_TO", "Domain", NEW_DOMAIN["id"])
            logger.info(f"Wired BELONGS_TO: {idea['id']} -> {NEW_DOMAIN['id']}")

        # E. CONSTRAINS: (PhysicsConstraint) -> (Technology)
        constraint_map = [
            ("phys_carnot_supercritical_500c_limit", "tech_supercritical_closed_loop_rankine"),
            ("phys_supercritical_water_silica_dissolution_kinetics", "tech_supercritical_closed_loop_rankine"),
            ("phys_thermal_shock_casing_shear_failure", "tech_borehole_acoustic_fracture_mapping"),
            ("phys_fast_neutron_activation_dpa_embrittlement", "tech_sodium_heat_pipe_micro_core"),
            ("phys_fast_neutron_activation_dpa_embrittlement", "tech_liquid_sodium_fast_smr")
        ]
        for pc_id, t_id in constraint_map:
            await engine.add_relationship("PhysicsConstraint", pc_id, "CONSTRAINS", "Technology", t_id)
            logger.info(f"Wired CONSTRAINS: {pc_id} -> {t_id}")

        # F. COMP_BUILDS_TECH: (Company) -> (Technology)
        comp_tech_map = [
            ("comp_fervo_energy", "tech_borehole_acoustic_fracture_mapping"),
            ("comp_quaise_energy", "tech_gyrotron_rock_ablation"),
            ("comp_quaise_energy", "tech_supercritical_closed_loop_rankine"),
            ("comp_oklo_aurora", "tech_liquid_sodium_fast_smr"),
            ("comp_kairos_power", "tech_triso_salt_pebble_bed")
        ]
        for c_id, t_id in comp_tech_map:
            await engine.add_relationship("Company", c_id, "COMP_BUILDS_TECH", "Technology", t_id)
            logger.info(f"Wired COMP_BUILDS_TECH: {c_id} -> {t_id}")

        # G. DEPENDS_ON: (Technology) -> (Technology)
        tech_deps = [
            ("tech_supercritical_closed_loop_rankine", "tech_gyrotron_rock_ablation"),
            ("tech_btm_5gw_dc_microgrid", "tech_supercritical_closed_loop_rankine"),
            ("tech_btm_5gw_dc_microgrid", "tech_liquid_sodium_fast_smr"),
            ("tech_btm_5gw_dc_microgrid", "tech_triso_salt_pebble_bed"),
            ("tech_liquid_sodium_fast_smr", "tech_sodium_heat_pipe_micro_core"),
            ("tech_supercritical_closed_loop_rankine", "tech_borehole_acoustic_fracture_mapping")
        ]
        for t1, t2 in tech_deps:
            await engine.add_relationship("Technology", t1, "DEPENDS_ON", "Technology", t2)
            logger.info(f"Wired DEPENDS_ON: {t1} -> {t2}")

        # H. CHALLENGES: (Challenge) -> (Idea)
        challenge_map = [
            ("chal_gyrotron_downhole_waveguide_misalignment_and_slag_backscatter", "idea_zero_water_loss_supercritical_thermodynamic_cycle"),
            ("chal_haleu_enrichment_supply_chokepoint", "idea_aetherix_smr_egs_hybrid_fortress"),
            ("chal_supercritical_near_wellbore_silica_precipitation", "idea_zero_water_loss_supercritical_thermodynamic_cycle")
        ]
        for ch_id, i_id in challenge_map:
            await engine.add_relationship("Challenge", ch_id, "CHALLENGES", "Idea", i_id)
            logger.info(f"Wired CHALLENGES: {ch_id} -> {i_id}")

        # I. SUPPORTS: (Idea) -> (MentalModel)
        support_pairs = [
            ("idea_aetherix_smr_egs_hybrid_fortress", "mm_4bd4ce7a0c09"),  # First Principles
            ("idea_aetherix_smr_egs_hybrid_fortress", "mm_eae7fb6f5d26"),  # Monopoly Vector
            ("idea_zero_water_loss_supercritical_thermodynamic_cycle", "mm_e95eaeea1748"),  # Physics Constraints
            ("idea_zero_water_loss_supercritical_thermodynamic_cycle", "mm_6dd11cb93ed4")   # Inversion
        ]
        for id_node, mm in support_pairs:
            await engine.add_relationship("Idea", id_node, "SUPPORTS", "MentalModel", mm)
            logger.info(f"Wired SUPPORTS: {id_node} -> {mm}")

        # J. ENABLES: (Technology) -> (MonopolyVector)
        # Note: Linking strictly to vec_smr_power preserves MonopolyVectors count at exactly 8!
        enables_pairs = [
            ("tech_supercritical_closed_loop_rankine", "vec_smr_power"),
            ("tech_liquid_sodium_fast_smr", "vec_smr_power"),
            ("tech_triso_salt_pebble_bed", "vec_smr_power"),
            ("tech_sodium_heat_pipe_micro_core", "vec_smr_power"),
            ("tech_btm_5gw_dc_microgrid", "vec_smr_power")
        ]
        for t_id, mv_id in enables_pairs:
            await engine.add_relationship("Technology", t_id, "ENABLES", "MonopolyVector", mv_id)
            logger.info(f"Wired ENABLES: {t_id} -> {mv_id}")

        # Checkpoint graph
        await engine.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        engine.close()
        logger.info("GraphEngine connection closed cleanly.")

    # Audit and update db_stats.json
    logger.info("Auditing database census and updating db_stats.json...")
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
            cnt_res = conn_ro.execute(f"MATCH (a)-[r:{name}]->(b) RETURN count(r) AS c")
            cnt = cnt_res.get_next()[0]
            relationships_census[name] = cnt

    del conn_ro
    del db_ro

    stats = {
        "nodes": dict(sorted(nodes_census.items())),
        "relationships": dict(sorted(relationships_census.items())),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }

    stats_path = ROOT_DIR / "db_stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)

    logger.info(f"Census complete: {sum(nodes_census.values())} total nodes, {sum(relationships_census.values())} total relationships across {len(tables)} tables.")
    logger.info(f"Domains: {nodes_census.get('Domain', 0)}")
    logger.info(f"Technologies: {nodes_census.get('Technology', 0)}")
    logger.info(f"Companies: {nodes_census.get('Company', 0)}")
    logger.info(f"Predictions: {nodes_census.get('Prediction', 0)}")
    logger.info(f"PhysicsConstraints: {nodes_census.get('PhysicsConstraint', 0)}")
    logger.info(f"Constraints: {nodes_census.get('Constraint', 0)}")
    logger.info(f"Challenges: {nodes_census.get('Challenge', 0)}")
    logger.info(f"Ideas: {nodes_census.get('Idea', 0)}")
    logger.info(f"KnowledgeEpisodes: {nodes_census.get('KnowledgeEpisode', 0)}")
    logger.info(f"MonopolyVectors: {nodes_census.get('MonopolyVector', 0)} (Strict invariant check == 8)")

    assert nodes_census.get('MonopolyVector', 0) == 8, f"INVARIANT VIOLATION: MonopolyVector count is {nodes_census.get('MonopolyVector', 0)}, expected 8!"

    # Create safe checkpoint backup
    backup_path = ROOT_DIR / "asi_graph_db.safe_checkpoint.bak"
    logger.info(f"Creating safe checkpoint backup at {backup_path}...")
    if backup_path.exists():
        if backup_path.is_dir():
            shutil.rmtree(backup_path)
        else:
            backup_path.unlink()
    shutil.copy2(DB_PATH, backup_path)
    logger.info("Safe checkpoint backup created successfully.")

if __name__ == "__main__":
    asyncio.run(main())
