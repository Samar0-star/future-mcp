#!/usr/bin/env python3
"""Ingest Report 95: Deep Earth Megaprojects, Gyrotron Drilling & Supercritical Geothermal (Late 2026).

Adds:
- 1 Domain: dom_deep_earth_megaprojects
- 6 Technologies: Millimeter-wave gyrotron thermal spallation, corrugated HE11 waveguide,
  supercritical geothermal cycle, Inconel 625 cladding, 4000m hydraulic riser, Coandă harvester
- 3 Companies: Kyoto Fusioneering, Allseas Deepsea Technologies, Fervo Energy
- 3 Predictions: Quaise Project Obsidian (2028), TMC USA NOAA permit (2027), Supercritical LCOE (2032)
- 3 Constraints / 3 PhysicsConstraints
- 2 Ideas & 3 Challenges
- All cross-entity relationships (TECH_IN_DOMAIN, COMP_IN_DOMAIN, PRED_IN_DOMAIN, COMP_BUILDS_TECH,
  DEPENDS_ON, CONSTRAINS, CHALLENGES, BELONGS_TO)

Uses GraphEngine from future.graph.engine.
"""

import asyncio
import json
import logging
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import kuzu
from future.config import settings
from future.graph.engine import GraphEngine

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ingest-report95")

NEW_DOMAIN = {
    "id": "dom_deep_earth_megaprojects",
    "name": "Deep Earth Megaprojects & Supercritical Geothermal",
    "current_state_2026": "Quaise Energy 118m continuous granite ablation milestone in Texas (July 2025), $25M DOE award for Project Obsidian (Oregon Cascades) targeting 50 MWe at >400°C; Allseas/TMC 4,000m hydraulic riser pilot on Hidden Gem; U.S. NOAA DSHMRA commercial permit publication (August 2026).",
    "physical_constraints": "Water supercritical phase boundary (374.15°C, 22.064 MPa; brine 407°C, 29.8 MPa), corrugated HE11 waveguide ohmic attenuation (<0.35 dB/km), high-temperature HCl/HF acidic flash corrosion, two-phase Durand slurry critical deposition velocity.",
    "capital_constraints": "High upfront deep exploratory drilling capex ($15M-$25M/well), fusion-grade continuous-wave gyrotron tube manufacturing, deepwater drillship dayrates ($400k-$500k/day).",
    "key_players": "Quaise Energy, Nabors Industries, Kyoto Fusioneering, The Metals Company (TMC), Allseas Group, Fervo Energy, U.S. Department of Energy (DOE), U.S. NOAA.",
    "prediction_2030": "First commercial 50 MWe supercritical geothermal power plant enters continuous baseload service in Western US; deep-sea nodule harvesting supplies >10% of Western battery nickel and cobalt.",
    "prediction_2035": "Millimeter-wave gyrotron drilling reaches 10-15 km depths globally, unlocking universal 24/7 supercritical baseload at LCOE <$25/MWh co-located with multi-gigawatt datacenter campuses.",
    "prediction_2040": "Supercritical geothermal becomes dominant continental baseload power source (>250 GWe globally), while abyssal nodules replace 100% of high-carbon terrestrial nickel laterite strip mining.",
    "asi_impact": "Foundational — supplies non-intermittent, gigawatt-scale, zero-surface-footprint baseload thermal energy and critical battery/robotics metals for supercomputing clusters and embodied agent fleets.",
    "opportunity_windows": "Continuous-wave gyrotron downhole optics, real-time MMW phase alignment telemetry, Inconel 625 roll-clad supercritical casing strings, and automated subsea slurry riser stabilization.",
    "dead_zones": "Conventional mechanical rotary drill bits in basement granite at >250°C, low-enthalpy subcritical hydrothermal plays without tectonic uplift, and unmitigated midwater nodule sediment discharge."
}

NEW_TECHNOLOGIES = [
    {
        "id": "tech_mmw_gyrotron_thermal_ablation_drilling",
        "name": "Continuous-Wave Millimeter-Wave Gyrotron Granite Thermal Spallation & Ablation Drilling",
        "domain": "dom_deep_earth_megaprojects",
        "trl": 6,
        "description": "Directed electromagnetic energy drilling utilizing 1-2 MW continuous-wave gyrotrons (170 GHz, lambda = 1.764 mm) generating steep thermal gradients (>10^4 K/cm) to induce anisotropic alpha-beta quartz expansion spallation and melting in crystalline basement rock at rates >15 m/hr without mechanical drill bits.",
        "physical_bottleneck": "Ablation slag aerosol backscattering, high-temperature quartz spallation yield under lithostatic confinement (>300 MPa), and molten rock quench mechanics.",
        "capital_bottleneck": "Multi-megawatt industrial gyrotron vacuum tube fabrication, cryogen-free 7T superconducting magnets, and hybrid rig field mobilization.",
        "when_mature": "2028",
        "who_owns_it": "Quaise Energy / Kyoto Fusioneering / Nabors Industries",
        "opportunity_gap": "Eliminates mechanical cutter wear and multi-day drill string trips, opening crystalline basement rock down to 10-20 km crustal depths.",
        "asi_acceleration": "Critical — provides non-contact deep crustal penetration to tap planetary-scale thermodynamic baseload energy for ASI clusters."
    },
    {
        "id": "tech_corrugated_waveguide_he11_power_delivery",
        "name": "Low-Loss Corrugated Waveguide HE11 Hybrid Mode Downhole Power Delivery",
        "domain": "dom_deep_earth_megaprojects",
        "trl": 6,
        "description": "Overmoded metallic circular waveguide string (63.5 mm ID) with quarter-wavelength circumferential corrugations (d = 0.44 mm, p = 0.58 mm) enforcing zero electric field wall boundary conditions, propagating pure HE11 hybrid mode with ohmic attenuation <0.3 dB/km over 10-20 km depths.",
        "physical_bottleneck": "Thermally induced waveguide axial expansion causing mode conversion into lossy high-order modes at misaligned pipe joints.",
        "capital_bottleneck": "Precision CNC internal slot machining across thousands of meters of high-conductivity aluminum/copper alloy pipe joints.",
        "when_mature": "2027",
        "who_owns_it": "Quaise Energy / General Atomics / MIT PSFC Heritage",
        "opportunity_gap": "Transmits megawatt-scale electromagnetic power into ultra-deep boreholes with >50-65% bottom-hole delivery efficiency.",
        "asi_acceleration": "High — establishes physical high-energy conduit for deep-crust directed energy applications."
    },
    {
        "id": "tech_supercritical_geothermal_binary_flash_cycle",
        "name": "Supercritical Water (>374°C, >22.1 MPa) 10x Enthalpy Geothermal Power Cycle",
        "domain": "dom_deep_earth_megaprojects",
        "trl": 5,
        "description": "Advanced thermodynamic extraction cycle tapping supercritical fluids (450-550°C, 25-40 MPa) where fluid viscosity drops by 90% (3e-5 Pa·s) and specific enthalpy exceeds 3,200 kJ/kg, producing 50-80 MWe net electric output per production well (10x subcritical EGS).",
        "physical_bottleneck": "Retrograde quartz precipitation and aggressive silica scaling during wellbore decompression and temperature drops.",
        "capital_bottleneck": "Supercritical steam turbine fabrication using high-alloy rotors, deep multi-stage casing strings, and high-pressure wellhead valving.",
        "when_mature": "2029",
        "who_owns_it": "Quaise Energy / Fervo Energy / Iceland Deep Drilling Project (IDDP)",
        "opportunity_gap": "Delivers baseload electricity at $20-$35/MWh with 98% capacity factor and 10x lower surface pad footprint than conventional geothermal.",
        "asi_acceleration": "Foundational — provides unconstrained, non-intermittent terawatt-scale energy abundance for sovereign AI datacenters."
    },
    {
        "id": "tech_inconel_625_supercritical_casing_metallurgy",
        "name": "Corrosion-Immune Inconel 625 Roll-Clad Supercritical Wellbore Casing Metallurgy",
        "domain": "dom_deep_earth_megaprojects",
        "trl": 6,
        "description": "Bimetallic wellbore casing combining structural API P110 carbon steel with a 3-4 mm internal roll-clad liner of nickel-chromium-molybdenum alloy Inconel 625 (UNS N06625, PREN >= 52), resisting chloride stress corrosion cracking, H2S embrittlement, and pH 1.5 volcanic HCl condensation up to 550°C.",
        "physical_bottleneck": "Differential thermal expansion stresses between nickel cladding and steel substrate during thermal shock shut-in cycles.",
        "capital_bottleneck": "Specialized hot roll-bonding and metallurgical explosive clad pipe manufacturing capacity for heavy-wall casing strings.",
        "when_mature": "2027",
        "who_owns_it": "Special Metals Corporation / Sandvik Materials Technology / Tenaris",
        "opportunity_gap": "Extends supercritical well casing design lifetime from <3 months (carbon steel) to >30 years in extreme volcanic brine chemistry.",
        "asi_acceleration": "High — provides durable subterranean containment for deep thermal energy extraction."
    },
    {
        "id": "tech_abyssal_hydraulic_riser_two_phase_slurry",
        "name": "4,000m Abyssal Two-Phase Solid-Liquid Slurry Hydraulic Lift Riser System",
        "domain": "dom_deep_earth_megaprojects",
        "trl": 6,
        "description": "Vertical API 5L X80 steel riser pipe (16-20 in OD) deploying submerged multi-stage centrifugal slurry lift pumps at 1,000m depth (2x 2.5 MW drives), conveying polymetallic nodule slurries (Cv = 12-15%, upward velocity 4.5-5.5 m/s) over 4,000m depth with helical VIV suppression strakes.",
        "physical_bottleneck": "Slurry bed deposition and bridging risk during emergency pump shut-downs and high top-tension cyclic bending fatigue under sea swells.",
        "capital_bottleneck": "High-horsepower subsea electrical umbilical drives, heavy-wall titanium/steel riser joints, and deepwater DP-2 support vessels.",
        "when_mature": "2027",
        "who_owns_it": "Allseas Group / The Metals Company (TMC) / TechnipFMC",
        "opportunity_gap": "Enables continuous 500+ ton/hr vertical slurry extraction of battery-grade polymetallic nodules from the abyssal ocean floor.",
        "asi_acceleration": "High — supplies mass-unconstrained battery metals for embodied robotics and planetary grid electrification."
    },
    {
        "id": "tech_benthic_coanda_diffuser_nodule_harvester",
        "name": "Coandă-Effect Hydrodynamic Benthic Nodule Harvester with Low-Turbidity Diffuser Exhaust",
        "domain": "dom_deep_earth_megaprojects",
        "trl": 6,
        "description": "Subsea tracked crawler vehicle operating at 4,000m depth (ground pressure <20 kPa) using non-contact Coandă hydrodynamic fluidization to lift polymetallic nodules while directing low-velocity diffuser exhausts into crawler tracks, confining benthic sediment plumes below 4m elevation.",
        "physical_bottleneck": "Hydrodynamic lift efficiency across variable nodule size distributions (20-100 mm) in ultra-soft siliceous ooze sediments.",
        "capital_bottleneck": "Deep-submergence pressure-compensated electronics, titanium hydraulic manifold fabrication, and abyssal tether handling systems.",
        "when_mature": "2027",
        "who_owns_it": "The Metals Company (TMC) / Allseas Group",
        "opportunity_gap": "Reduces seafloor sediment disturbance by 80% compared to mechanical scraper dredgers, satisfying stringent benthic environmental regulations.",
        "asi_acceleration": "Medium — unlocks sustainable critical mineral supply chains with minimized environmental friction."
    }
]

NEW_COMPANIES = [
    {
        "id": "comp_kyoto_fusioneering",
        "name": "Kyoto Fusioneering",
        "domain": "dom_deep_earth_megaprojects",
        "vision": "Commercialize high-power fusion heating hardware and advanced gyrotron systems for clean geothermal deep drilling and fusion power.",
        "infrastructure_layer": "Directed Energy Gyrotron & Fusion Thermal Hardware",
        "monopoly_vector": "Industrial High-Power CW Gyrotron Engineering Monopoly",
        "moat_type": "Fusion-grade continuous-wave millimeter-wave tube manufacturing IP and high-efficiency collector recuperation systems.",
        "founder_leverage": "Direct engineering bridge between nuclear fusion heating and crustal deep-energy spallation drilling.",
        "terafab_relationship": "Supplies continuous-wave megawatt gyrotron components and ceramic window optics for deep drilling rigs.",
        "capital_path": "Backed by Japanese venture syndicates and international energy partnerships; major commercial supply contract signed with Quaise Energy in 2026.",
        "asi_survival": "Critical — foundational hardware provider for directed-energy crustal access.",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_allseas_deepsea_technologies",
        "name": "Allseas Deepsea Technologies",
        "domain": "dom_deep_earth_megaprojects",
        "vision": "Pioneer heavy offshore lifting, subsea dynamic riser systems, and abyssal mineral recovery vessels for energy transition materials.",
        "infrastructure_layer": "Ultra-Deepwater Offshore Engineering & Riser Systems",
        "monopoly_vector": "Abyssal Hydraulic Lift Riser & Collector Integration Monopoly",
        "moat_type": "Proprietary 4,000m vertical slurry lift riser IP, Hidden Gem drillship conversion assets, and automated tracked subsea crawlers.",
        "founder_leverage": "Unmatched deepwater maritime engineering operational capabilities executing at 40 MPa hydrostatic pressure.",
        "terafab_relationship": "Marine logistics and riser manufacturing alliance for critical mineral extraction.",
        "capital_path": "Privately held global offshore leader; strategic equity and operational partnership with The Metals Company (TMC).",
        "asi_survival": "High — controls the physical subsea logistics conduit for oceanic mineral access.",
        "created_at": "2026-10-31"
    },
    {
        "id": "comp_fervo_energy_cape_station",
        "name": "Fervo Energy",
        "domain": "dom_deep_earth_megaprojects",
        "vision": "Deploy next-generation enhanced and supercritical geothermal systems to supply 24/7 carbon-free baseload power to global hyperscale compute.",
        "infrastructure_layer": "Continental Baseload Clean Geothermal Power Generation",
        "monopoly_vector": "Horizontal Multi-Stage Geothermal Stimulation IP Monopoly",
        "moat_type": "Proprietary multi-well horizontal pad drilling, high-temperature downhole telemetry, and Google/Meta gigawatt-scale PPAs.",
        "founder_leverage": "Rapid adaptation of shale oil and gas horizontal multi-stage fracturing technology to geothermal crystalline rock.",
        "terafab_relationship": "Primary baseload clean electricity provider for continental AI datacenter clusters (400 MW Cape Station).",
        "capital_path": "Upsized $1.89B IPO in 2026; backed by Devon Energy, Galvanize Climate Solutions, and hyperscaler energy off-take agreements.",
        "asi_survival": "Critical — reliable, continuous baseload thermodynamic electricity generator.",
        "created_at": "2026-10-31"
    }
]

NEW_PREDICTIONS = [
    {
        "id": "pred_quaise_project_obsidian_supercritical_2028",
        "claim": "Quaise Energy Project Obsidian will validate continuous supercritical geothermal fluid extraction (>374°C, >22.1 MPa) in Central Oregon by late 2028.",
        "domain": "dom_deep_earth_megaprojects",
        "confidence": 0.75,
        "timeframe": "2026-2028",
        "evidence_for": "['Successful 118m continuous granite ablation pilot in Texas in July 2025', '$25M U.S. DOE award finalized in late 2026 for Obsidian multi-well flow testing', 'Commercial gyrotron procurement from Kyoto Fusioneering secured in August 2026', '$180M Series B capitalization closed']",
        "evidence_against": "['High-temperature casing corrosion in Oregon volcanic brines', 'Waveguide alignment tolerance maintenance over multi-kilometer depths', 'Downhole quartz scaling during pilot depressurization']",
        "resolved": False,
        "resolution": "In progress — field site preparation and DOE-backed drilling underway in Central Oregon.",
        "resolution_date": "2028-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_tmc_commercial_production_permit_noaa_2027",
        "claim": "The Metals Company (TMC USA) will receive commercial recovery license certification under the U.S. NOAA DSHMRA framework by late 2027.",
        "domain": "dom_deep_earth_megaprojects",
        "confidence": 0.70,
        "timeframe": "2026-2027",
        "evidence_for": "['Consolidated application published in Federal Register in August 2026 covering 65,000 km²', 'U.S. Title III Defense Production Act critical mineral prioritization', 'ITLOS July 2026 ruling affirming lawful contract rights and due process', 'Proven 4,000m pilot riser recovery on Hidden Gem']",
        "evidence_against": "['International legal challenges from ISA moratorium coalition countries', 'Midwater plume environmental impact litigation by environmental NGOs', 'Congressional oversight debates on high-seas treaty jurisdiction']",
        "resolved": False,
        "resolution": "In review — NOAA conducting environmental impact assessment following August 2026 Federal Register notice.",
        "resolution_date": "2027-12-31",
        "created_at": "2026-10-31"
    },
    {
        "id": "pred_supercritical_geothermal_lcoe_under_35_2032",
        "claim": "Supercritical geothermal LCOE will drop below $35/MWh for mature multi-well baseload fields (>50 MWe/well) by 2032.",
        "domain": "dom_deep_earth_megaprojects",
        "confidence": 0.80,
        "timeframe": "2026-2032",
        "evidence_for": "['10x power output per wellbore (50-80 MWe) amortizing drilling capex over massive kilowatt-hour volume', 'In-situ borehole vitrification eliminating conventional casing strings', 'Low viscosity of supercritical water surging reservoir flow rates by 4-5x']",
        "evidence_against": "['High initial cost of Inconel 625 and titanium alloy downhole casing strings', 'Silica scale mitigation operating costs', 'High early-stage exploratory dry-hole risk']",
        "resolved": False,
        "resolution": "Long-range projection — pilot cost metrics tracking favorable capital cost learning curves.",
        "resolution_date": "2032-12-31",
        "created_at": "2026-10-31"
    }
]

NEW_CONSTRAINTS = [
    {
        "name": "Supercritical Water Criticality Barrier",
        "domain": "dom_deep_earth_megaprojects"
    },
    {
        "name": "Corrugated Waveguide Cutoff & Wall Current Ceiling",
        "domain": "dom_deep_earth_megaprojects"
    },
    {
        "name": "Abyssal Slurry Settling & Durand Friction Limit",
        "domain": "dom_deep_earth_megaprojects"
    }
]

NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_water_supercritical_thermodynamic_criticality",
        "constraint_name": "Water Supercritical Criticality Barrier & Enthalpy Multiplier (Tc = 374.15°C, Pc = 22.064 MPa)",
        "domain": "dom_deep_earth_megaprojects",
        "law": "Thermodynamic state transition at critical point: surface tension collapses to zero (sigma = 0), kinematic viscosity plunges by order of magnitude (nu = mu/rho -> 8e-8 m²/s), specific enthalpy surges to >3,200 kJ/kg.",
        "current_limit": "Conventional geothermal operates subcritical at <240°C and 5 MPa, limited to ~850 kJ/kg enthalpy and 5-8 MWe per production well.",
        "theoretical_limit": "Supercritical fluid flow governed by enhanced Darcy mobility (k/mu) yields 50-80 MWe per production wellbore at >450°C.",
        "gap_opportunity": "10x electrical output per wellbore slashing baseload LCOE to $20-$35/MWh, powering continental AI datacenters with minimal footprint."
    },
    {
        "id": "phys_corrugated_waveguide_he11_ohmic_attenuation",
        "constraint_name": "HE11 Corrugated Waveguide Wall Electric Field Zero Boundary & Ohmic Attenuation Limit",
        "domain": "dom_deep_earth_megaprojects",
        "law": "alpha_HE11 = (R_s / a) * (lambda / (2.405 * a))^2; quarter-wavelength corrugations (d = lambda/4) enforce anisotropic surface reactance Z_z = 0, Z_phi -> infty, suppressing tangential wall E-field to zero.",
        "current_limit": "Smooth-walled circular waveguides experience prohibitive attenuation (>5-10 dB/km) and higher-order mode degeneration over deep drill strings.",
        "theoretical_limit": "HE11 mode in 63.5mm corrugated pipe achieves attenuation <0.3 dB/km at 170 GHz, delivering >50-65% beam power to 10-20km depths.",
        "gap_opportunity": "Enables non-contact directed energy rock vaporization and spallation through hardest crystalline basement rock without bit trips."
    },
    {
        "id": "phys_durand_slurry_critical_settling_gradient",
        "constraint_name": "Durand-Condolios Slurry Friction Gradient & Critical Deposition Velocity at 4,000m Depth",
        "domain": "dom_deep_earth_megaprojects",
        "law": "v_critical >= 4.5 * v_terminal = 4.5 * sqrt((4 * g * d_p * (s - 1)) / (3 * C_D)); Durand hydraulic gradient i = i_w * [1 + 82 * C_v * (g * D * (s - 1) / (v^2 * sqrt(C_D)))^1.5].",
        "current_limit": "Two-phase solid-liquid flow faces catastrophic particle bridging and bed settling if upward velocity drops below 3.5 m/s, causing catastrophic riser plugging.",
        "theoretical_limit": "Multi-stage submerged centrifugal slurry pumps operating at 5.0 m/s upward velocity maintain stable homogeneous flow at 12-15% volumetric solid loading.",
        "gap_opportunity": "Continuous 500+ metric ton/hour vertical nodule transport from 4,000m abyssal depth to surface processing vessels."
    }
]

NEW_IDEAS = [
    {
        "id": "idea_supercritical_deep_geothermal_powerhouse",
        "title": "500 MWe Supercritical Gyrotron-Drilled Baseload Datacenter Powerhouse",
        "domain": "dom_deep_earth_megaprojects",
        "description": "Integrated gigawatt-scale compute campus powered by an 8-well supercritical geothermal field (500 MWe baseload at 450°C, PUE 1.02) drilled via 170 GHz continuous-wave gyrotrons into crystalline granite basement rock at 10 km depth.",
        "stage": "System Architecture",
        "first_principles_basis": "Supercritical water enthalpy flux (E_dot = m_dot * Delta h) scales 10x over subcritical steam; gyrotron thermal spallation penetrates crystalline basement without drill bit replacement.",
        "assumptions": "Inconel 625 clad casings survive 30-year exposure to volcanic chloride brines; quartz scaling can be controlled via flash crystallizers.",
        "kill_conditions": "Catastrophic wellbore collapse under lithostatic shear stresses (>300 MPa) or unmanageable silica scaling clogging turbine nozzles within hours.",
        "physical_bottleneck": "Retrograde quartz solubility causing silica precipitation during fluid expansion.",
        "infrastructure_layer": "Planetary Deep Baseload Energy Infrastructure",
        "asi_survival_score": 9.8,
        "capital_required": "$450M (8 supercritical wells, 500 MWe binary-flash plant, and gyrotron drilling string)",
        "timeline_to_revenue": "3-4 years",
        "moat_type": "Supercritical Reservoir Thermodynamic Modeling + In-Situ Waveguide Spallation Patents",
        "created_at": "2026-10-31"
    },
    {
        "id": "idea_abyssal_polymetallic_hydraulic_mining_platform",
        "title": "Autonomous 4,000m Abyssal Nodule Hydraulic Lift Harvesting System",
        "domain": "dom_deep_earth_megaprojects",
        "description": "Continuous seabed-to-surface mineral extraction system deploying Coandă-effect benthic crawlers and a 4,000m vertical hydraulic slurry lift riser (Durand gradient, subsea pumps at 1,000m depth) harvesting 3M metric tons/year of polymetallic nodules with abyssal sediment re-injection at 3,500m depth.",
        "stage": "System Architecture",
        "first_principles_basis": "Clarion-Clipperton Zone contains more Ni and Co than all terrestrial reserves; two-phase solid-liquid upward velocity >4.5 m/s prevents particle settling in 16-inch riser; abyssal re-injection prevents mesopelagic plume dispersion.",
        "assumptions": "NOAA DSHMRA commercial recovery permit provides secure legal title; subsea slurry pumps withstand 10,000 hours of abrasive wear.",
        "kill_conditions": "Riser catastrophic VIV fatigue failure during sea state 7 storm or international naval blockade preventing high-seas extraction.",
        "physical_bottleneck": "High top-tension cyclic bending fatigue at riser couplings and slurry bridging upon pump shutdown.",
        "infrastructure_layer": "Abyssal Oceanic Critical Mineral Extraction",
        "asi_survival_score": 9.6,
        "capital_required": "$600M (Hidden Gem class DP-2 vessel, 4,000m API 5L X80 riser string, and subsea crawler fleet)",
        "timeline_to_revenue": "2-3 years",
        "moat_type": "NOAA DSHMRA Commercial Recovery Concession + Subsea Slurry Hydraulic Riser IP",
        "created_at": "2026-10-31"
    }
]

NEW_CHALLENGES = [
    {
        "id": "chal_supercritical_silica_quartz_wellbore_scaling",
        "target": "idea_supercritical_deep_geothermal_powerhouse",
        "challenge_type": "Thermodynamic Scaling & Deposition",
        "steel_man": "At 450°C and 30 MPa, quartz solubility in water exceeds 2,500 mg/kg; as fluid ascends the wellbore and undergoes flash depressurization, quartz solubility plunges retrogradely, causing instantaneous polymerization into colloidal amorphous silica that glazes casing walls and chokes wellhead control valves within 72 hours.",
        "destruction_argument": "If silica scale deposition rates exceed 1 mm/day, production well flow rates will decline by 80% within two weeks, requiring frequent acidizing washes with hazardous hydrofluoric acid (HF) that destroy casing metallurgy and bankrupt plant unit economics.",
        "severity": 9,
        "survival_condition": "High-pressure isobaric heat exchangers maintaining fluid pressure strictly above 23 MPa throughout surface heat transfer, combined with downhole pH-modification (caustic soda seeding) and fluidized bed crystallizer scale-catchers."
    },
    {
        "id": "chal_waveguide_thermal_expansion_mode_mismatch",
        "target": "idea_supercritical_deep_geothermal_powerhouse",
        "challenge_type": "Electromagnetic Mode Purity Loss",
        "steel_man": "Over a 10 km borehole, thermal elongation of the metallic waveguide string exceeds 25 meters under geothermal temperature gradients (Delta L = L * alpha * Delta T); thermal buckling or angular deflection of just 0.1 degrees at threaded coupling joints induces catastrophic mode conversion from HE11 to lossy TE01/TM11 modes, increasing transmission attenuation from 0.3 dB/km to >5 dB/km.",
        "destruction_argument": "Beam degradation absorbs megawatts of RF energy directly into the waveguide wall rather than the rock face, melting the aluminum drill pipe downhole and terminating drilling operations.",
        "severity": 8,
        "survival_condition": "Deploying prestressed bellows expansion slip joints with dielectric centering bearings and continuous real-time subsea optical phase-alignment telemetry."
    },
    {
        "id": "chal_abyssal_slurry_bridging_pump_trip_collapse",
        "target": "idea_abyssal_polymetallic_hydraulic_mining_platform",
        "challenge_type": "Two-Phase Hydrodynamic Bed Collapse",
        "steel_man": "If the subsea slurry lift pump trips unexpectedly during 500 t/hr production, the suspended solid nodule mass (over 120 metric tons of dense rock inside the 4,000m vertical riser) begins falling at terminal settling velocity (vt ~ 0.8 m/s); particles bridge and wedge into a compacted solid plug at the riser base, causing catastrophic hydrostatic overpressure and permanently destroying the riser.",
        "destruction_argument": "A single unmanaged pump trip produces an irreversible pipe blockage requiring abandonment of a $100M riser string and months of offshore downtime.",
        "severity": 9,
        "survival_condition": "Automated fail-safe bottom-hole dump valves that actuate in <500ms upon loss of electrical drive power, discharging suspended nodule inventory into the abyssal water column and preventing plug formation."
    }
]

async def main():
    db_path = settings.KUZU_DB_PATH
    logger.info(f"Opening GraphEngine for ingestion at {db_path}...")
    engine = GraphEngine(db_path=db_path, read_only=False)

    try:
        # 1. Ingest Domain
        dom_check = await engine.cypher("MATCH (d:Domain {id: $id}) RETURN d.id", {"id": NEW_DOMAIN["id"]})
        if not dom_check:
            await engine.add_node("Domain", NEW_DOMAIN)
            logger.info(f"Created Domain: {NEW_DOMAIN['id']}")
        else:
            logger.info(f"Domain {NEW_DOMAIN['id']} already exists, skipping.")

        # 2. Ingest Technologies
        for tech in NEW_TECHNOLOGIES:
            t_check = await engine.cypher("MATCH (t:Technology {id: $id}) RETURN t.id", {"id": tech["id"]})
            if not t_check:
                await engine.add_node("Technology", tech)
                logger.info(f"Created Technology: {tech['id']}")
            else:
                logger.info(f"Technology {tech['id']} already exists, skipping.")

        # 3. Ingest Companies
        for comp in NEW_COMPANIES:
            c_check = await engine.cypher("MATCH (c:Company {id: $id}) RETURN c.id", {"id": comp["id"]})
            if not c_check:
                await engine.add_node("Company", comp)
                logger.info(f"Created Company: {comp['id']}")
            else:
                logger.info(f"Company {comp['id']} already exists, skipping.")

        # 4. Ingest Predictions
        for pred in NEW_PREDICTIONS:
            p_check = await engine.cypher("MATCH (p:Prediction {id: $id}) RETURN p.id", {"id": pred["id"]})
            if not p_check:
                await engine.add_node("Prediction", pred)
                logger.info(f"Created Prediction: {pred['id']}")
            else:
                logger.info(f"Prediction {pred['id']} already exists, skipping.")

        # 5. Ingest Constraints
        for c in NEW_CONSTRAINTS:
            c_check = await engine.cypher("MATCH (c:Constraint {name: $name}) RETURN c.name", {"name": c["name"]})
            if not c_check:
                await engine.add_node("Constraint", c)
                logger.info(f"Created Constraint: {c['name']}")
            else:
                logger.info(f"Constraint {c['name']} already exists, skipping.")

        # Ingest PhysicsConstraints
        for pc in NEW_PHYSICS_CONSTRAINTS:
            pc_check = await engine.cypher("MATCH (pc:PhysicsConstraint {id: $id}) RETURN pc.id", {"id": pc["id"]})
            if not pc_check:
                await engine.add_node("PhysicsConstraint", pc)
                logger.info(f"Created PhysicsConstraint: {pc['id']}")
            else:
                logger.info(f"PhysicsConstraint {pc['id']} already exists, skipping.")

        # 6. Ingest Ideas
        for idea in NEW_IDEAS:
            i_check = await engine.cypher("MATCH (i:Idea {id: $id}) RETURN i.id", {"id": idea["id"]})
            if not i_check:
                await engine.add_node("Idea", idea)
                logger.info(f"Created Idea: {idea['id']}")
            else:
                logger.info(f"Idea {idea['id']} already exists, skipping.")

        # Ingest Challenges
        for chal in NEW_CHALLENGES:
            ch_check = await engine.cypher("MATCH (ch:Challenge {id: $id}) RETURN ch.id", {"id": chal["id"]})
            if not ch_check:
                await engine.add_node("Challenge", chal)
                logger.info(f"Created Challenge: {chal['id']}")
            else:
                logger.info(f"Challenge {chal['id']} already exists, skipping.")

        # 7. Wire Relationships

        # A. TECH_IN_DOMAIN: Technology -> Domain
        for tech in NEW_TECHNOLOGIES:
            await engine.add_relationship("Technology", tech["id"], "TECH_IN_DOMAIN", "Domain", "dom_deep_earth_megaprojects")
            logger.info(f"Wired TECH_IN_DOMAIN: {tech['id']} -> dom_deep_earth_megaprojects")

        # B. COMP_IN_DOMAIN: Company -> Domain
        for comp in NEW_COMPANIES:
            await engine.add_relationship("Company", comp["id"], "COMP_IN_DOMAIN", "Domain", "dom_deep_earth_megaprojects")
            logger.info(f"Wired COMP_IN_DOMAIN: {comp['id']} -> dom_deep_earth_megaprojects")

        # Also wire existing related companies to dom_deep_earth_megaprojects
        for ex_comp in ["comp_quaise", "comp_quaise_energy", "comp_the_metals_company"]:
            await engine.add_relationship("Company", ex_comp, "COMP_IN_DOMAIN", "Domain", "dom_deep_earth_megaprojects")
            logger.info(f"Wired COMP_IN_DOMAIN: {ex_comp} -> dom_deep_earth_megaprojects")

        # C. PRED_IN_DOMAIN: Prediction -> Domain
        for pred in NEW_PREDICTIONS:
            await engine.add_relationship("Prediction", pred["id"], "PRED_IN_DOMAIN", "Domain", "dom_deep_earth_megaprojects")
            logger.info(f"Wired PRED_IN_DOMAIN: {pred['id']} -> dom_deep_earth_megaprojects")

        # D. BELONGS_TO: Idea -> Domain
        for idea in NEW_IDEAS:
            await engine.add_relationship("Idea", idea["id"], "BELONGS_TO", "Domain", "dom_deep_earth_megaprojects")
            logger.info(f"Wired BELONGS_TO: {idea['id']} -> dom_deep_earth_megaprojects")

        # E. COMP_BUILDS_TECH: Company -> Technology
        comp_tech_map = [
            ("comp_kyoto_fusioneering", "tech_mmw_gyrotron_thermal_ablation_drilling"),
            ("comp_kyoto_fusioneering", "tech_corrugated_waveguide_he11_power_delivery"),
            ("comp_allseas_deepsea_technologies", "tech_abyssal_hydraulic_riser_two_phase_slurry"),
            ("comp_allseas_deepsea_technologies", "tech_benthic_coanda_diffuser_nodule_harvester"),
            ("comp_fervo_energy_cape_station", "tech_supercritical_geothermal_binary_flash_cycle"),
            ("comp_quaise", "tech_mmw_gyrotron_thermal_ablation_drilling"),
            ("comp_quaise", "tech_corrugated_waveguide_he11_power_delivery"),
            ("comp_quaise", "tech_supercritical_geothermal_binary_flash_cycle"),
            ("comp_the_metals_company", "tech_abyssal_hydraulic_riser_two_phase_slurry"),
            ("comp_the_metals_company", "tech_benthic_coanda_diffuser_nodule_harvester")
        ]
        for c_id, t_id in comp_tech_map:
            await engine.add_relationship("Company", c_id, "COMP_BUILDS_TECH", "Technology", t_id)
            logger.info(f"Wired COMP_BUILDS_TECH: {c_id} -> {t_id}")

        # F. DEPENDS_ON: Technology -> Technology
        tech_deps = [
            ("tech_mmw_gyrotron_thermal_ablation_drilling", "tech_corrugated_waveguide_he11_power_delivery"),
            ("tech_supercritical_geothermal_binary_flash_cycle", "tech_inconel_625_supercritical_casing_metallurgy"),
            ("tech_supercritical_geothermal_binary_flash_cycle", "tech_mmw_gyrotron_thermal_ablation_drilling"),
            ("tech_abyssal_hydraulic_riser_two_phase_slurry", "tech_benthic_coanda_diffuser_nodule_harvester")
        ]
        for t1, t2 in tech_deps:
            await engine.add_relationship("Technology", t1, "DEPENDS_ON", "Technology", t2)
            logger.info(f"Wired DEPENDS_ON: {t1} -> {t2}")

        # G. CONSTRAINS: PhysicsConstraint -> Technology
        phys_constraints = [
            ("phys_water_supercritical_thermodynamic_criticality", "tech_supercritical_geothermal_binary_flash_cycle"),
            ("phys_corrugated_waveguide_he11_ohmic_attenuation", "tech_corrugated_waveguide_he11_power_delivery"),
            ("phys_durand_slurry_critical_settling_gradient", "tech_abyssal_hydraulic_riser_two_phase_slurry")
        ]
        for pc_id, t_id in phys_constraints:
            await engine.add_relationship("PhysicsConstraint", pc_id, "CONSTRAINS", "Technology", t_id)
            logger.info(f"Wired CONSTRAINS: {pc_id} -> {t_id}")

        # H. CHALLENGES: Challenge -> Idea
        for chal in NEW_CHALLENGES:
            await engine.add_relationship("Challenge", chal["id"], "CHALLENGES", "Idea", chal["target"])
            logger.info(f"Wired CHALLENGES: {chal['id']} -> {chal['target']}")

        await engine.cypher("CHECKPOINT;")
        logger.info("Database checkpoint executed successfully.")

    finally:
        engine.close()
        logger.info("GraphEngine connection closed.")

    # Census and db_stats.json update
    logger.info("Performing final database census...")
    db_ro = kuzu.Database(db_path, read_only=True)
    conn_ro = kuzu.Connection(db_ro)

    nodes_census = {}
    relationships_census = {}

    res = conn_ro.execute("CALL SHOW_TABLES() RETURN name, type")
    tables = []
    while res.has_next():
        tables.append(res.get_next())

    for name, typ in tables:
        if typ == "NODE":
            count_res = conn_ro.execute(f"MATCH (n:{name}) RETURN count(n) AS c")
            cnt = count_res.get_next()[0]
            nodes_census[name] = cnt
        elif typ == "REL":
            count_res = conn_ro.execute(f"MATCH (a)-[r:{name}]->(b) RETURN count(r) AS c")
            cnt = count_res.get_next()[0]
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
    for k, v in sorted(nodes_census.items()):
        logger.info(f"Node Table {k}: {v}")

    # Safe backup
    backup_path = ROOT_DIR / "asi_graph_db.safe_checkpoint.bak"
    logger.info(f"Updating safe checkpoint backup at {backup_path}...")
    if backup_path.exists():
        if backup_path.is_dir():
            shutil.rmtree(backup_path)
        else:
            backup_path.unlink()
    shutil.copy2(db_path, backup_path)
    logger.info("Backup successfully written.")

if __name__ == "__main__":
    asyncio.run(main())
