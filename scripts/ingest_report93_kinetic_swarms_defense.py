#!/usr/bin/env python3
"""Ingest Report 93: Autonomous Kinetic Swarms, Counter-UAS & Sovereign Compute Fortresses (Late 2026).

Adds Domain, Technologies, Companies, Predictions, PhysicsConstraints, Challenges,
and their connecting relationships into the KùzuDB graph database at ./asi_graph_db.
"""

import asyncio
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
logger = logging.getLogger("ingest-report93")

NEW_DOMAIN = {
    "id": "dom_kinetic_swarms_c_uas",
    "name": "Autonomous Kinetic Swarms, C-UAS & Sovereign Defense Compute",
    "current_state_2026": "GPS-denied VIO, massed attritable swarms, solid-state GaN HPM (Epirus Leonidas Gen II), Mach 0.85 reusable VTOL interceptors (Roadrunner-M), containerized MIL-STD-188-125-1 compute, and Starshield optical cross-link LEO mesh.",
    "physical_constraints": "Sub-5nm gate oxide dielectric breakdown under pulsed RF, atmospheric laser thermal blooming, micro-fiber tether mechanical shearing, battery/jet fuel volume vs sprint kinematics.",
    "capital_constraints": "Legacy cost-plus procurement friction vs multi-year fixed-price commercial offtake contracts ($20B Anduril framework, US Replicator).",
    "key_players": "Anduril Industries, Epirus, SpaceX Starshield, Palantir Technologies, Shield AI, RTX Raytheon, Rafael Advanced Defense Systems.",
    "prediction_2030": "Complete deprecation of manned frontline combat aircraft and surface ships in favor of fully autonomous distributed kinetic swarms.",
    "prediction_2035": "Autonomous algorithmic battle management operating at microsecond speeds with zero human in the loop for tactical engagements.",
    "prediction_2040": "Subterranean and orbital sovereign compute fortresses anchoring global deterrence architectures.",
    "asi_impact": "Critical — the physical enforcement layer of sovereign AI systems; who controls autonomous kinetic mass dictates physical containment and sovereignty.",
    "opportunity_windows": "Solid-state GaN HPM arrays, reusable VTOL drone-hunting interceptors, optical/neuromorphic VIO guidance chips, containerized HEMP-hardened edge datacenters.",
    "dead_zones": "Cost-plus manned defense platforms, unhardened commercial cloud reliance in theater, RF-dependent teleoperated drones."
}

NEW_TECHNOLOGIES = [
    {
        "id": "tech_vio_neuromorphic_terminal_homing",
        "name": "Neuromorphic Event-Stereo Factor-Graph VIO (GPS-Denied Guidance)",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 8,
        "description": "Asynchronous microsecond event camera and shutterless radiometric LWIR stereo sensor fusion using MSCKF factor-graph optimization. Delivers <0.12% drift over 50+ km in complete GPS-denied contested EW environments.",
        "physical_bottleneck": "Optical particulate scattering in dense dust/smoke and IMU thermal drift during sustained 15G high-speed turns.",
        "capital_bottleneck": "High cost of mil-spec tactical-grade MEMS IMUs and custom event-sensor silicon fab runs.",
        "when_mature": "2026",
        "who_owns_it": "Shield AI / Anduril / Prophesee / Defense Research Primes",
        "opportunity_gap": "Ultra-low-power neuromorphic ASIC integration enabling true fire-and-forget sub-meter precision on $500 attritable drones.",
        "asi_acceleration": "High — direct edge-perception foundation for physical autonomous agents in GPS-denied environments."
    },
    {
        "id": "tech_vicsek_lyapunov_swarm_mesh",
        "name": "Decentralized Swarm Cohesion & 60 GHz mmWave LPI/LPD MANET",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 8,
        "description": "Non-equilibrium active matter swarm control utilizing modified Morse potential APF and Cucker-Smale alignment, cross-linked over directional 60 GHz oxygen-attenuated mmWave and UWB ranging matrices with Byzantine fault-tolerant DAG consensus.",
        "physical_bottleneck": "Percolation threshold collapse under >65% packet loss and high atmospheric attenuation in precipitation.",
        "capital_bottleneck": "Advanced phased-array millimeter-wave steerable antenna packaging on expendable munitions.",
        "when_mature": "2026",
        "who_owns_it": "Anduril / Shield AI / DARPA OFFSET Program Alumni",
        "opportunity_gap": "Self-healing collective kinetic swarms capable of simultaneous time-on-target salvo saturation with zero central node.",
        "asi_acceleration": "Critical — mathematical framework for multi-agent embodied coordination and collective emergent behaviors."
    },
    {
        "id": "tech_augmented_proportional_navigation_apn",
        "name": "3D Augmented Proportional Navigation & Zero-Effort-Miss (ZEM) Homing",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 9,
        "description": "Differential game-theoretic terminal guidance algorithm combining line-of-sight angular rate with estimated target 3D acceleration vectors, driving optimal control minimum-effort terminal interception of high-G maneuvering threats.",
        "physical_bottleneck": "Actuator bandwidth limits, control surface aero-heating, and latency of target acceleration estimation filters.",
        "capital_bottleneck": "Hardware-in-the-loop (HIL) supersonic wind tunnel validation and live-fire aerial target testing.",
        "when_mature": "2026",
        "who_owns_it": "Raytheon RTX / Anduril / MBDA",
        "opportunity_gap": "Sub-millisecond embedded C++ guidance kernels running on low-power ARM microcontrollers on micro-interceptors.",
        "asi_acceleration": "Moderate — foundational kinetic control primitive for autonomous interception."
    },
    {
        "id": "tech_epirus_leonidas_gen2_gan_hpm",
        "name": "Epirus Leonidas Gen II Solid-State GaN High-Power Microwave (HPM)",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 8,
        "description": "Solid-state active electronically steered array featuring 4,096 S-band GaN MMIC power amplifiers generating >12.3 GW peak ERP. Induces catastrophic dielectric gate-oxide breakdown in drone avionics and neutralizes 50+ drone swarms per pulse.",
        "physical_bottleneck": "GaN MMIC heat dissipation during sustained high-PRF pulsing and aperture breakdown in humid sea-level atmosphere.",
        "capital_bottleneck": "Multi-million-dollar foundry runs for high-power S-band GaN-on-SiC wafers and prime contractor vehicle integration.",
        "when_mature": "2026",
        "who_owns_it": "Epirus / US Army RCCTO (IFPC-HPM)",
        "opportunity_gap": "Mobile vehicle-mounted and shipboard solid-state HPM arrays providing infinite-magazine swarm area defense.",
        "asi_acceleration": "High — primary defensive countermeasure against rogue or adversary autonomous kinetic swarms."
    },
    {
        "id": "tech_spectral_combining_fiber_laser_dew",
        "name": "Multi-Kilowatt Spectral Beam Combining High-Energy Fiber Laser (Iron Beam Class)",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 8,
        "description": "Tactical directed energy laser combining multiple Yb-doped single-mode fiber lasers at 1,060-1,080 nm into a single diffraction-limited 100 kW+ beam. Achieves target burn-through (CFRP in ~1 ms, aluminum in ~200 ms) at $2.50-$12.00 per shot.",
        "physical_bottleneck": "Atmospheric thermal blooming, aerosol particulate scattering, and thermal lens deformation in optical output windows.",
        "capital_bottleneck": "Precision adaptive optics fabrication and multi-megawatt mobile pulsed power generators.",
        "when_mature": "2026",
        "who_owns_it": "Rafael Advanced Defense Systems / Lockheed Martin / UK DragonFire Consortium",
        "opportunity_gap": "Speed-of-light point defense against loitering munitions, cruise missiles, and mortar salvos at near-zero marginal cost.",
        "asi_acceleration": "Moderate — critical energy-directed defense against physical kinetic attacks on sovereign data centers."
    },
    {
        "id": "tech_anduril_roadrunner_m_vtol",
        "name": "Reusable Twin-Turbojet VTOL Kinetic Interceptor (Anduril Roadrunner-M)",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 8,
        "description": "Vertical takeoff and landing modular autonomous air vehicle powered by twin micro-turbojets (500+ lbf thrust). Reaches Mach 0.85+ sprint velocity with >15G terminal turn authority; features automated abort return-to-base and vertical nest landing.",
        "physical_bottleneck": "Specific fuel consumption of compact turbojets limiting loiter time to ~1.5 hours and thermal soak on vertical landing.",
        "capital_bottleneck": "Automated micro-turbojet production lines and modular multi-pack Nest ground support hardware.",
        "when_mature": "2026",
        "who_owns_it": "Anduril Industries",
        "opportunity_gap": "Slashes the cost-curve of air defense from $4.5M per shot (Patriot) to <$2,500 on abort and ~$450k on kinetic kill.",
        "asi_acceleration": "High — exemplar of reusable, software-native autonomous physical robotics operating at military speeds."
    },
    {
        "id": "tech_rtx_coyote_block2c_rm",
        "name": "Solid-Rocket-Sustained High-G Kinetic Interceptor (RTX Coyote Block 2C+RM / Block 3NK)",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 9,
        "description": "Tube-launched counter-UAS interceptor upgraded with a high-impulse solid rocket motor sustainment stage for Mach 1.5+ breakout speeds, guided by KuRFS 360-degree radar, featuring proximity airburst and non-kinetic RF burst payloads.",
        "physical_bottleneck": "Solid propellant grain geometry burn rate and aerodynamic fin control authority at transonic transition.",
        "capital_bottleneck": "Solid rocket motor supply chain and high-volume Ku-band active radar seeker production.",
        "when_mature": "2026",
        "who_owns_it": "RTX (Raytheon) / US Army LIDS Program",
        "opportunity_gap": "Rapid-scramble interceptor capable of defeating dive-bombing loitering munitions before point-defense envelopes are breached.",
        "asi_acceleration": "Moderate — kinetic interceptor architecture protecting tactical sovereign formations."
    },
    {
        "id": "tech_micro_fiber_optic_strike_tether",
        "name": "Jam-Proof Spool-Fed Micro-Fiber-Optic Kinetic Strike Drone (Knyaz Vandal Class)",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 9,
        "description": "Kinetic FPV strike drone unspooling a 15-20 km strand of 80/150 um single-mode optical fiber in flight. Achieves 100% immunity to all radio-frequency jamming, spoofing, and spectrum warfare while delivering uncompressed 4K visual guidance.",
        "physical_bottleneck": "Mechanical tensile strength of micro-optical glass fiber (snapping risk on obstacles) and spooling friction drag at >150 km/h.",
        "capital_bottleneck": "Precision high-speed optical fiber winding machines and specialized silica glass drawing lines.",
        "when_mature": "2026",
        "who_owns_it": "Russian MoD / HIGHCAT / Anduril / Commercial Off-The-Shelf Defense Modders",
        "opportunity_gap": "Absolute defeat of tactical electronic warfare barriers; zero RF signature during entire flight corridor.",
        "asi_acceleration": "Moderate — physical hardwired data-link bypassing electronic warfare constraints."
    },
    {
        "id": "tech_jetson_thor_ruggedized_t5000",
        "name": "Ruggedized Edge AI Mission Computer (NVIDIA Jetson Thor T5000 / MIL-STD-810H)",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 8,
        "description": "Blackwell-architecture embedded computing module delivering 2,070 TFLOPS FP4, 14-core Arm Neoverse V3AE CPU, and 128 GB LPDDR5X at 273 GB/s bandwidth in a sealed conduction-cooled MIL-DTL-38999 circular connector chassis operating at -40C to +85C.",
        "physical_bottleneck": "Thermal conduction transfer from BGA die through cold-plates under sealed, fanless environmental constraints.",
        "capital_bottleneck": "Foundry wafer allocation at TSMC 4NP and defense-grade packaging certifications.",
        "when_mature": "2026",
        "who_owns_it": "NVIDIA / 7STARLAKE / Forecr / Syslogic",
        "opportunity_gap": "Runs 70B parameter reasoning models and multi-camera 3D VLA pipelines entirely on the weapon platform or tactical vehicle.",
        "asi_acceleration": "Critical — hardware substrate enabling embodied AI reasoning and real-time sensor-actuator synthesis in harsh environments."
    },
    {
        "id": "tech_mil_std_188_125_datacenter_container",
        "name": "Containerized Sovereign AI Fortress (MIL-STD-188-125-1 HEMP Hardened)",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 8,
        "description": "Mobile 20ft/40ft ISO container datacenter with continuous seam-welded 12-gauge steel Faraday cage achieving >=100 dB attenuation from 10 kHz to 1 GHz, waveguide-beyond-cutoff vents (136 dB attenuation), two-phase immersion cooling, and 72-hour SOFC island power.",
        "physical_bottleneck": "Weight of structural shielding steel (container mass > 18 tonnes) and heat dissipation without open-air exchange.",
        "capital_bottleneck": "Specialized EMP testing chambers and high-capacity dielectric immersion tank infrastructure.",
        "when_mature": "2026",
        "who_owns_it": "Palantir (TITAN Hubs) / General Dynamics / Anduril / Schneider Electric Defense",
        "opportunity_gap": "Survival of tactical AI intelligence hubs against high-altitude nuclear EMPs and directed microwave strikes.",
        "asi_acceleration": "High — physical survival container for sovereign weights and tactical command-and-control."
    },
    {
        "id": "tech_starshield_optical_isl_mesh",
        "name": "Space-Based Hardened Optical Crossbar (SpaceX Starshield OISL)",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 8,
        "description": "Classified LEO satellite constellation utilizing 1,550 nm optical inter-satellite links (>100 Gbps cross-plane bandwidth) with pointing precision <1.5 microradians, creating an unjammable global space backbone directly linking tactical edge nodes to command centers.",
        "physical_bottleneck": "Laser acquisition and tracking jitter under satellite reaction wheel micro-vibrations, and orbital thermal cycles.",
        "capital_bottleneck": "Dedicated Falcon 9 / Starship national security launch cadence and space-qualified laser terminal manufacturing.",
        "when_mature": "2026",
        "who_owns_it": "SpaceX Starshield / US Space Force (SDA) / NRO",
        "opportunity_gap": "Complete bypass of vulnerable subsea fiber optic cables and easily jammed terrestrial RF relays.",
        "asi_acceleration": "Critical — the orbital high-bandwidth nervous system for planetary-scale multi-domain coordination."
    },
    {
        "id": "tech_drl_cognitive_rf_electronic_warfare",
        "name": "Deep Reinforcement Learning Cognitive RF Electronic Attack & Jamming",
        "domain": "dom_kinetic_swarms_c_uas",
        "trl": 8,
        "description": "Wideband SDR architecture executing real-time deep reinforcement learning to predict FHSS hop sequences and generate targeted, microsecond follower-jamming pulses across 100 MHz to 40 GHz, optimizing spectral power efficiency.",
        "physical_bottleneck": "Wideband ADC/DAC dynamic range, quantization noise, and FPGA inference latency (< 5 microseconds required).",
        "capital_bottleneck": "Advanced direct RF sampling RFSoC hardware (AMD/Xilinx Zynq UltraScale+ RFSoC) and spectral wargame training pipelines.",
        "when_mature": "2026",
        "who_owns_it": "L3Harris / Northrop Grumman / BAE Systems / Anduril",
        "opportunity_gap": "Denial of adversary swarm communications and tactical datalinks using fraction-of-watt surgical RF pulses.",
        "asi_acceleration": "High — autonomous algorithmic warfare in the electromagnetic spectrum."
    }
]

NEW_COMPANIES = [
    {
        "id": "comp_anduril_industries",
        "name": "Anduril Industries",
        "domain": "dom_kinetic_swarms_c_uas",
        "vision": "Build the software-native defense prime; replace exquisite legacy platforms with mass-manufactured, autonomous, attritable air, sea, and land systems orchestrated by Lattice OS.",
        "infrastructure_layer": "Layer 4 (Physical Actuation & Kinetic Autonomous Edge)",
        "monopoly_vector": "Hardware-software integration moat in defense; multi-domain autonomous C2 (Lattice) + high-cadence factory manufacturing (Arsenal-1).",
        "moat_type": "Software OS Moat + Fixed-Price Procurement Lineage + Replicable Manufacturing",
        "founder_leverage": "Palmer Luckey / Trae Stephens — high founder conviction, Silicon Valley venture backing ($61B->$100B), aggressive talent density.",
        "terafab_relationship": "Heavy consumer of advanced TSMC edge silicon for onboard Lattice perception engines and custom GaN/solid-rocket guidance chips.",
        "capital_path": "Venture scale (Series F/G) transitioning to public markets / massive $20B 10-year US Army C2 offtake agreements.",
        "asi_survival": "High — owns the physical kinetic enforcement and defense robotics platforms required for sovereign territorial survival.",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "comp_epirus",
        "name": "Epirus",
        "domain": "dom_kinetic_swarms_c_uas",
        "vision": "Dominate directed energy defense with solid-state GaN High-Power Microwave technology, rendering electronic drone swarms obsolete.",
        "infrastructure_layer": "Layer 3 (Directed Energy Defense & Counter-Electronics)",
        "monopoly_vector": "Proprietary GaN SSPA architecture and pulse-shaping algorithms for resonant electronic neutralization.",
        "moat_type": "Hardware Semiconductor Architecture & Patent Moat in Solid-State HPM",
        "founder_leverage": "Venture-backed defense pioneer transitioning from specialized R&D to multi-battery US Army IFPC-HPM programs.",
        "terafab_relationship": "Heavy dependent on specialized domestic GaN-on-SiC foundries (Wolfspeed, Qorvo, Macom).",
        "capital_path": "Private defense tech rounds (~$1.5B valuation) backed by 8VC, L3Harris, and DoD RCCTO production contracts.",
        "asi_survival": "High — provides the non-kinetic electronic shield essential for protecting critical sovereign compute nodes against saturation swarms.",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "comp_spacex_starshield",
        "name": "SpaceX Starshield",
        "domain": "dom_kinetic_swarms_c_uas",
        "vision": "Build the indestructible space-based optical cross-link nervous system for sovereign and national security multi-domain operations.",
        "infrastructure_layer": "Layer 1/2 (Orbital Communication Mesh & Earth Observation)",
        "monopoly_vector": "Launch cost monopoly (Falcon 9 / Starship) enabling unbeatable megaconstellation replenishment and optical laser crossbars.",
        "moat_type": "Orbital Lift Cost Hegemony + Spaceborne Laser Mesh Scale Moat",
        "founder_leverage": "Elon Musk / Gwynne Shotwell — absolute vertical integration from rocket launch to satellite manufacturing and cryptographic software.",
        "terafab_relationship": "Consumes massive volumes of custom satellite SDR and optical transceiver chips fabricated across global foundries.",
        "capital_path": "Funded through multi-billion dollar classified NRO/SDA defense contracts and SpaceX internal cash flows.",
        "asi_survival": "Critical — the orbital communication backbone that survives terrestrial EMPs, fiber cuts, and ground warfare.",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "comp_shield_ai",
        "name": "Shield AI",
        "domain": "dom_kinetic_swarms_c_uas",
        "vision": "Build the world's best AI pilot (Hivemind) to operate swarms of autonomous aircraft in GPS-denied, communications-denied environments.",
        "infrastructure_layer": "Layer 4 (Autonomous Flight Autonomy & Tactical Edge Pilot)",
        "monopoly_vector": "Deep reinforcement learning flight autonomy algorithms proven in supersonic dogfights and multi-agent V-BAT swarm maneuvers.",
        "moat_type": "Algorithmic Edge Pilot Software Moat + Real-World Tactical Flight Telemetry",
        "founder_leverage": "Ryan Tseng / Brandon Tseng (Navy SEAL) — deep tactical domain expertise combined with bleeding-edge robotic autonomy engineering.",
        "terafab_relationship": "Utilizes NVIDIA Jetson edge processors for embedded Hivemind inference.",
        "capital_path": "Series G ($12.7B valuation) backed by top defense and growth funds, major US Air Force and Navy CCA contracts.",
        "asi_survival": "High — core AI piloting algorithms essential for autonomous airframes in contested battlespaces.",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "comp_rtx_raytheon",
        "name": "RTX (Raytheon Technologies)",
        "domain": "dom_kinetic_swarms_c_uas",
        "vision": "Modernize legacy air defense through high-rate attritable interceptors (Coyote family) and 360-degree Ku-band active radar tracking.",
        "infrastructure_layer": "Layer 3 (Kinetic Air Defense & Radar Sensing Infrastructure)",
        "monopoly_vector": "Deep institutional integration with DoD program executive offices and massive global defense missile inventory.",
        "moat_type": "Defense Procurement Moat + Radar Precision Manufacturing",
        "founder_leverage": "Legacy institutional prime pivoting toward low-cost kinetic C-UAS to survive software-first competition.",
        "terafab_relationship": "Major customer of advanced radar MMICs and missile guidance ASICs.",
        "capital_path": "Public aerospace conglomerate ($170B+ market cap) with high-volume US Army LIDS line-item funding.",
        "asi_survival": "Moderate — threatened by Silicon Valley primes, but entrenched via missile propellant manufacturing and KuRFS radar networks.",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "comp_rafael_advanced_defense",
        "name": "Rafael Advanced Defense Systems",
        "domain": "dom_kinetic_swarms_c_uas",
        "vision": "Pioneer operational tactical directed energy, making Iron Beam the global benchmark for laser air defense against saturation rockets and drones.",
        "infrastructure_layer": "Layer 3 (Speed-of-Light Directed Energy Defense)",
        "monopoly_vector": "Proprietary spectral beam combination optics and operational live-fire laser interception battle experience.",
        "moat_type": "Combat-Proven High-Energy Laser IP + Sovereign State Partnership",
        "founder_leverage": "Israeli state defense laboratory lineage with extreme operational urgency and combat testing cycles.",
        "terafab_relationship": "Relies on high-purity optical crystal growth and specialized fiber laser amplifiers.",
        "capital_path": "State-owned enterprise with major US foreign military financing (FMF) and co-development deals with Lockheed Martin.",
        "asi_survival": "High — owns the lowest marginal cost-per-kill speed-of-light defense effector on Earth.",
        "created_at": "2026-10-31T12:00:00Z"
    }
]

NEW_PREDICTIONS = [
    {
        "id": "pred_swarm_saturation_breach_2027",
        "claim": "By Q3 2027, an autonomous swarm salvo of >300 coordinated drones operating without GNSS will successfully breach a tier-1 legacy SAM defense perimeter (Patriot/S-400), causing operational doctrine to abandon SAM-only protection.",
        "domain": "dom_kinetic_swarms_c_uas",
        "confidence": 0.92,
        "timeframe": "2027-09-30",
        "evidence_for": "Saturation kinematics mathematical proof: magazine depletion occurs within 90 seconds against coordinated simultaneous time-on-target arrivals.",
        "evidence_against": "Rapid emergency fielding of solid-state GaN HPM and 30mm programmable airburst systems at key bases.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "pred_hpm_standardization_brigades_2028",
        "claim": "By end of 2028, solid-state GaN High-Power Microwave (HPM) systems will be standard issue across 100% of US and allied frontline combat brigade formations as mandatory swarm armor.",
        "domain": "dom_kinetic_swarms_c_uas",
        "confidence": 0.88,
        "timeframe": "2028-12-31",
        "evidence_for": "Epirus Leonidas Gen II success in IFPC-HPM live-fire tests, single-pulse neutralization of 50+ drones, and near-zero cost per shot.",
        "evidence_against": "Vehicle integration electrical power constraints and supply chain bottlenecks for high-power GaN MMICs.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "pred_edge_sovereign_container_datacenters_2027",
        "claim": "By end of 2027, forward tactical military command hubs will entirely abandon cloud-tethered architectures, transitioning 100% to MIL-STD-188-125-1 EMP-hardened containerized edge AI compute running 70B+ parameter quantized reasoning models locally.",
        "domain": "dom_kinetic_swarms_c_uas",
        "confidence": 0.95,
        "timeframe": "2027-12-31",
        "evidence_for": "Severed communication links in peer conflicts; NVIDIA Jetson Thor delivering 2,070 TFLOPS FP4 within sealed conduction-cooled chassis.",
        "evidence_against": "Shortage of tactical diesel fuel for islanded microgrids and rapid obsolescence of quantized model weights.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "pred_laser_inter_satellite_c2_hegemony_2028",
        "claim": "By 2028, over 80% of tactical multi-domain C2 data will transition to low-Earth orbit optical crossbars (Starshield / SDA Tranche 2), rendering terrestrial and RF satellite uplink jamming ineffective.",
        "domain": "dom_kinetic_swarms_c_uas",
        "confidence": 0.90,
        "timeframe": "2028-12-31",
        "evidence_for": "Deployment pace of Starshield satellites, physics of 1,550 nm laser immunity to RF jamming, and multi-gigabit throughput.",
        "evidence_against": "Anti-satellite kinetic ASAT proliferation and high-altitude nuclear EMP threats to unshielded commercial satellite buses.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "",
        "created_at": "2026-10-31T12:00:00Z"
    },
    {
        "id": "pred_attritable_vtol_interceptor_parity_2027",
        "claim": "By end of 2027, reusable VTOL interceptors (Roadrunner-M lineage) will drop marginal cost-per-kill against high-speed cruise missiles and Group 3 UAS below $50,000 per engagement through automated recovery nests.",
        "domain": "dom_kinetic_swarms_c_uas",
        "confidence": 0.85,
        "timeframe": "2027-12-31",
        "evidence_for": "Anduril scaling of automated Nest infrastructure and turbojet recovery dynamics; flight abort costs under $2,500.",
        "evidence_against": "High attrition rates during live kinetic engagements preventing recovery, and turbojet turbine blade stress wear.",
        "resolved": False,
        "resolution": "",
        "resolution_date": "",
        "created_at": "2026-10-31T12:00:00Z"
    }
]

NEW_PHYSICS_CONSTRAINTS = [
    {
        "id": "phys_dielectric_breakdown_cmos",
        "constraint_name": "Gate Oxide Dielectric Breakdown in Sub-5nm CMOS Under Pulsed RF",
        "domain": "dom_kinetic_swarms_c_uas",
        "law": "Fowler-Nordheim Tunneling & Dielectric Breakdown (E_crit = V_bd / t_ox)",
        "current_limit": "E_crit ~ 10-25 kV/m incident field; gate oxide thickness t_ox < 1.2 nm suffers breakdown at transient voltages > 3.5 V.",
        "theoretical_limit": "Quantum mechanical electron tunneling occurs instantaneously when local electric field exceeds 10 MV/cm across the dielectric.",
        "gap_opportunity": "Engineering conductive chassis Faraday coatings, transient suppression diodes, and wide-bandgap silicon-carbide/diamond substrates."
    },
    {
        "id": "phys_laser_thermal_blooming_and_diffraction",
        "constraint_name": "Atmospheric Thermal Blooming and Diffraction of High-Energy Lasers",
        "domain": "dom_kinetic_swarms_c_uas",
        "law": "Diffraction Limit (theta = 1.22 lambda / D) & Non-linear Refractive Thermal Blooming (dn/dT < 0)",
        "current_limit": "Peak focal intensity saturates at ~10-15 kW/cm2 over 2 km due to self-induced heated air defocusing.",
        "theoretical_limit": "Diffraction limit set by aperture diameter D and wavelength lambda (1,064 nm).",
        "gap_opportunity": "Kilohertz closed-loop adaptive optics, multi-aperture coherent combining, and aerodynamic beam-shearing wind mitigation."
    },
    {
        "id": "phys_swarm_packet_loss_percolation_threshold",
        "constraint_name": "Thermodynamic Swarm Consensus Collapse under Directed Percolation Loss",
        "domain": "dom_kinetic_swarms_c_uas",
        "law": "Directed Percolation Phase Transition & Vicsek Order Parameter Collapse",
        "current_limit": "Swarm collective polarization Phi drops to 0 when communication packet erasure probability p exceeds p_crit ~ 0.65.",
        "theoretical_limit": "Percolation threshold of random geometric graphs in 3D (p_c = 1 - e^(-eta * V_comm)).",
        "gap_opportunity": "Hybrid optical LiFi / directional mmWave links and decentralized asynchronous BFT consensus operating with zero synchrony assumptions."
    },
    {
        "id": "phys_hemp_e1_induced_field_coupling",
        "constraint_name": "MIL-STD-188-125-1 High-Altitude EMP E1 Waveform Coupling and Skin Depth",
        "domain": "dom_kinetic_swarms_c_uas",
        "law": "Electromagnetic Skin Effect (delta = sqrt(2 / (omega * mu * sigma))) & Waveguide Cutoff (f_c = c / 2a)",
        "current_limit": "E1 peak pulse 50 kV/m with rise time < 2.5 ns requires continuous welded 12-gauge steel to achieve >= 100 dB shielding.",
        "theoretical_limit": "Zero internal field inside an ideal, continuous superconducting closed conductor.",
        "gap_opportunity": "Waveguide-beyond-cutoff honeycomb ventilation ducts and dielectric non-metallic optical penetrations eliminating all conductor penetrations."
    }
]

NEW_CHALLENGES = [
    {
        "id": "chal_rf_spectrum_saturation_and_blindness",
        "target": "tech_vicsek_lyapunov_swarm_mesh",
        "challenge_type": "Physical & Electromagnetic Kill Condition",
        "steel_man": "Adversary wideband cognitive jammers broadcasting 10 kW barrages across all tactical RF frequencies will sever swarm mesh coordination and blind omnidirectional receivers.",
        "destruction_argument": "Tactical RF is dead on arrival in near-peer conflict; any drone that radiates is geolocated and intercepted, and any drone that listens has its receiver front-end saturated.",
        "severity": 9,
        "survival_condition": "Complete reliance on passive Factor-Graph VIO, directional 60 GHz oxygen-blocked links, optical LiFi, and spool-fed micro-fiber-optic physical strands."
    },
    {
        "id": "chal_swarm_saturation_economic_inversion",
        "target": "comp_rtx_raytheon",
        "challenge_type": "Economic & Supply Chain Kill Condition",
        "steel_man": "Firing $4.5M Patriot PAC-3 interceptors to destroy $20,000 loitering munitions creates an unsustainable 225:1 economic loss ratio that bankrupts sovereign defenders and empties missile magazines within 72 hours.",
        "destruction_argument": "Industrial-era cost-plus primes cannot manufacture missiles at the scale or cost curve required to survive massed autonomous drone salvos.",
        "severity": 10,
        "survival_condition": "Rapid transition to solid-state GaN HPM ($0/shot), spectral fiber lasers ($5/shot), and reusable VTOL interceptors ($2,500/abort)."
    }
]

COMP_BUILDS_TECH_MAP = [
    ("comp_anduril_industries", "tech_anduril_roadrunner_m_vtol"),
    ("comp_anduril_industries", "tech_vicsek_lyapunov_swarm_mesh"),
    ("comp_epirus", "tech_epirus_leonidas_gen2_gan_hpm"),
    ("comp_spacex_starshield", "tech_starshield_optical_isl_mesh"),
    ("comp_shield_ai", "tech_vio_neuromorphic_terminal_homing"),
    ("comp_rtx_raytheon", "tech_rtx_coyote_block2c_rm"),
    ("comp_rtx_raytheon", "tech_augmented_proportional_navigation_apn"),
    ("comp_rafael_advanced_defense", "tech_spectral_combining_fiber_laser_dew"),
]

CONSTRAINS_MAP = [
    ("phys_dielectric_breakdown_cmos", "tech_epirus_leonidas_gen2_gan_hpm"),
    ("phys_dielectric_breakdown_cmos", "tech_jetson_thor_ruggedized_t5000"),
    ("phys_laser_thermal_blooming_and_diffraction", "tech_spectral_combining_fiber_laser_dew"),
    ("phys_swarm_packet_loss_percolation_threshold", "tech_vicsek_lyapunov_swarm_mesh"),
    ("phys_hemp_e1_induced_field_coupling", "tech_mil_std_188_125_datacenter_container"),
]

DEPENDS_ON_MAP = [
    ("tech_augmented_proportional_navigation_apn", "tech_vio_neuromorphic_terminal_homing"),
    ("tech_vicsek_lyapunov_swarm_mesh", "tech_vio_neuromorphic_terminal_homing"),
    ("tech_anduril_roadrunner_m_vtol", "tech_augmented_proportional_navigation_apn"),
    ("tech_mil_std_188_125_datacenter_container", "tech_jetson_thor_ruggedized_t5000"),
    ("tech_mil_std_188_125_datacenter_container", "tech_starshield_optical_isl_mesh"),
]

async def main():
    logger.info("Initializing GraphEngine in write mode...")
    engine = get_safe_engine(read_only=False)

    try:
        # 1. Ingest Domain
        check_dom = await engine.cypher("MATCH (d:Domain {id: $id}) RETURN d.id", {"id": NEW_DOMAIN["id"]})
        if not check_dom:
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
            check_t = await engine.cypher("MATCH (tech:Technology {id: $id}) RETURN tech.id", {"id": t["id"]})
            if not check_t:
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

            # Connect TECH_IN_DOMAIN (to primary domain and dom_defense)
            for target_dom in [t["domain"], "dom_defense"]:
                rel_check = await engine.cypher(
                    "MATCH (tech:Technology {id: $id})-[:TECH_IN_DOMAIN]->(dom:Domain {id: $dom_id}) RETURN tech.id",
                    {"id": t["id"], "dom_id": target_dom}
                )
                if not rel_check:
                    rel_q = """
                    MATCH (tech:Technology {id: $id}), (dom:Domain {id: $dom_id})
                    CREATE (tech)-[:TECH_IN_DOMAIN]->(dom)
                    """
                    await engine.cypher(rel_q, {"id": t["id"], "dom_id": target_dom})
                    logger.info(f"Connected TECH_IN_DOMAIN: {t['id']} -> {target_dom}")

        # 3. Ingest Companies
        for c in NEW_COMPANIES:
            check_c = await engine.cypher("MATCH (comp:Company {id: $id}) RETURN comp.id", {"id": c["id"]})
            if not check_c:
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

            # Connect COMP_IN_DOMAIN (to primary domain and dom_defense)
            for target_dom in [c["domain"], "dom_defense"]:
                rel_check = await engine.cypher(
                    "MATCH (comp:Company {id: $id})-[:COMP_IN_DOMAIN]->(dom:Domain {id: $dom_id}) RETURN comp.id",
                    {"id": c["id"], "dom_id": target_dom}
                )
                if not rel_check:
                    rel_q = """
                    MATCH (comp:Company {id: $id}), (dom:Domain {id: $dom_id})
                    CREATE (comp)-[:COMP_IN_DOMAIN]->(dom)
                    """
                    await engine.cypher(rel_q, {"id": c["id"], "dom_id": target_dom})
                    logger.info(f"Connected COMP_IN_DOMAIN: {c['id']} -> {target_dom}")

        # 4. Ingest Predictions
        for p in NEW_PREDICTIONS:
            check_p = await engine.cypher("MATCH (pred:Prediction {id: $id}) RETURN pred.id", {"id": p["id"]})
            if not check_p:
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

            # Connect PRED_IN_DOMAIN
            for target_dom in [p["domain"], "dom_defense"]:
                rel_check = await engine.cypher(
                    "MATCH (pred:Prediction {id: $id})-[:PRED_IN_DOMAIN]->(dom:Domain {id: $dom_id}) RETURN pred.id",
                    {"id": p["id"], "dom_id": target_dom}
                )
                if not rel_check:
                    rel_q = """
                    MATCH (pred:Prediction {id: $id}), (dom:Domain {id: $dom_id})
                    CREATE (pred)-[:PRED_IN_DOMAIN]->(dom)
                    """
                    await engine.cypher(rel_q, {"id": p["id"], "dom_id": target_dom})
                    logger.info(f"Connected PRED_IN_DOMAIN: {p['id']} -> {target_dom}")

        # 5. Ingest PhysicsConstraints
        for pc in NEW_PHYSICS_CONSTRAINTS:
            check_pc = await engine.cypher("MATCH (p:PhysicsConstraint {id: $id}) RETURN p.id", {"id": pc["id"]})
            if not check_pc:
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

            # Also populate Constraint table if exists
            check_c_table = await engine.cypher("MATCH (c:Constraint {name: $name}) RETURN c.name", {"name": pc["constraint_name"]})
            if not check_c_table:
                try:
                    await engine.cypher("CREATE (c:Constraint {name: $name, domain: $domain})", {"name": pc["constraint_name"], "domain": pc["domain"]})
                    logger.info(f"Created Constraint node: {pc['constraint_name']}")
                except Exception as e:
                    logger.warning(f"Could not create Constraint node: {e}")

        # 6. Ingest Challenges
        for ch in NEW_CHALLENGES:
            check_ch = await engine.cypher("MATCH (c:Challenge {id: $id}) RETURN c.id", {"id": ch["id"]})
            if not check_ch:
                insert_ch = """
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
                await engine.cypher(insert_ch, ch)
                logger.info(f"Created Challenge: {ch['id']}")
            else:
                logger.info(f"Challenge {ch['id']} already exists, skipping.")

        # 7. Connect COMP_BUILDS_TECH
        for comp_id, tech_id in COMP_BUILDS_TECH_MAP:
            rel_check = await engine.cypher(
                "MATCH (comp:Company {id: $c})-[:COMP_BUILDS_TECH]->(tech:Technology {id: $t}) RETURN comp.id",
                {"c": comp_id, "t": tech_id}
            )
            if not rel_check:
                rel_q = """
                MATCH (comp:Company {id: $c}), (tech:Technology {id: $t})
                CREATE (comp)-[:COMP_BUILDS_TECH]->(tech)
                """
                await engine.cypher(rel_q, {"c": comp_id, "t": tech_id})
                logger.info(f"Connected COMP_BUILDS_TECH: {comp_id} -> {tech_id}")

        # 8. Connect CONSTRAINS
        for pc_id, tech_id in CONSTRAINS_MAP:
            rel_check = await engine.cypher(
                "MATCH (p:PhysicsConstraint {id: $p})-[:CONSTRAINS]->(tech:Technology {id: $t}) RETURN p.id",
                {"p": pc_id, "t": tech_id}
            )
            if not rel_check:
                rel_q = """
                MATCH (p:PhysicsConstraint {id: $p}), (tech:Technology {id: $t})
                CREATE (p)-[:CONSTRAINS]->(tech)
                """
                await engine.cypher(rel_q, {"p": pc_id, "t": tech_id})
                logger.info(f"Connected CONSTRAINS: {pc_id} -> {tech_id}")

        # 9. Connect DEPENDS_ON
        for src_tech, dst_tech in DEPENDS_ON_MAP:
            rel_check = await engine.cypher(
                "MATCH (s:Technology {id: $s})-[:DEPENDS_ON]->(d:Technology {id: $d}) RETURN s.id",
                {"s": src_tech, "d": dst_tech}
            )
            if not rel_check:
                rel_q = """
                MATCH (s:Technology {id: $s}), (d:Technology {id: $d})
                CREATE (s)-[:DEPENDS_ON]->(d)
                """
                await engine.cypher(rel_q, {"s": src_tech, "d": dst_tech})
                logger.info(f"Connected DEPENDS_ON: {src_tech} -> {dst_tech}")

        # Checkpoint graph
        await engine.cypher("CHECKPOINT;")
        logger.info("KùzuDB checkpoint completed successfully.")

    finally:
        engine.close()
        logger.info("Engine closed cleanly.")

if __name__ == "__main__":
    asyncio.run(main())
