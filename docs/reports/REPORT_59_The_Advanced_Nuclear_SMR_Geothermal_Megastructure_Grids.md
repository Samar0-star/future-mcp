# REPORT 59: THE ADVANCED NUCLEAR SMR & UTILITY-SCALE GEOTHERMAL REVOLUTION: HYPERSCALER BASELOAD, CRANE CLEAN ENERGY CENTER, MOLTEN SALT, HIGH-TEMPERATURE GAS & EGS GEOBLOCKS (2026–2038)
## Comprehensive Technical Audit: Constellation 835 MW Three Mile Island Unit 1 Restart, Google 500 MW Kairos Power Flibe/TRISO Master Agreement, Amazon 5 GW X-energy Xe-100 Deployment, and Fervo Cape Station "First Power" Grid Synchronization
*Future OS Energy Megastructures Series — Compiled September 2026*

---

### Executive Summary: The Zero-Carbon Baseload Breakthrough

In September 2026, the global AI datacenter energy dilemma reached an inflection point. While natural gas combined-cycle (NGCC) generation provided the initial bridge across the 2024–2026 grid queue crisis (as audited in Report 58), hyperscalers (Microsoft, Google, Amazon, Meta) have finalized multi-gigawatt, 20-year capital commitments into **advanced fission, small modular reactors (SMRs), and enhanced geothermal systems (EGS)**.

Four milestone achievements establish the new paradigm:
1. **Constellation Energy & Microsoft (Crane Clean Energy Center)**:
   - On September 20, 2024, Constellation Energy announced a binding 20-year power purchase agreement (PPA) with Microsoft to restart the 835 MW **Three Mile Island Unit 1** nuclear reactor in Pennsylvania, renamed the **Crane Clean Energy Center (CCEC)**.
   - Backed by a $1.0 billion Department of Energy (DOE) loan guarantee and capital investments exceeding $1.6 billion, regulatory and engineering work progressed ahead of schedule in 2025–2026, setting commercial power export for **mid-2027**.
2. **Google & Kairos Power Master Development Agreement (500 MW)**:
   - The world's first corporate multi-deployment agreement for advanced Generation IV non-light-water reactors: Google committed to purchasing 500 MW of power from Kairos Power's **Fluoride Salt-Cooled High-Temperature Reactors (FHR)**.
   - Utilizing spherical **TRISO (TRi-structural ISOtropic)** fuel pebbles and liquid **Flibe** coolant (molten lithium fluoride and beryllium fluoride salt), the first 50 MW commercial unit (Hermes 2) deploys in Oak Ridge, Tennessee by 2030, scaling to 500 MW by 2035.
3. **Amazon & X-energy 5 GW Commercial Alliance**:
   - In October 2024, Amazon led a $500M Series C-1 financing for X-energy, establishing an aggressive target to deploy more than **5.0 GW of SMR capacity across the United States by 2039**.
   - Anchor deployment: The **Cascade Advanced Energy Facility** with Energy Northwest in Richland, Washington—deploying four 80 MWe (320 MWe total) **Xe-100 high-temperature gas-cooled pebble-bed reactors (HTGR)**, expandable to 12 reactors (960 MWe). Supported by an April 2026 $1B+ IPO, a $1B DOE award in August 2026, and consortium partnerships with Korea Hydro & Nuclear Power (KHNP) and Doosan Enerbility.
4. **Fervo Energy Cape Station EGS "First Power" (September 24, 2026)**:
   - On September 24, 2026, Fervo Energy officially synchronized **Cape Station** (Beaver County, Utah) to the electrical grid, achieving **"First Power"** as the world's first utility-scale Enhanced Geothermal System (EGS).
   - Delivering 100 MW in Phase I via three 33 MW GeoBlocks, Fervo proved the oil-and-gas horizontal drilling playbook: drilling depths reaching 19,448 feet with 7,500-foot horizontal laterals into >400°F granite in 21 days (a 143% rate improvement), dropping well costs from $9.4M to $4.8M. On September 1, 2026, Google expanded its offtake with a **396 MW PPA** at Cape Station.

---

### 1. The Crane Clean Energy Center: Three Mile Island Unit 1 Engineering Audit

```mermaid
flowchart LR
    subgraph TMI1["Crane Clean Energy Center (Three Mile Island Unit 1)"]
        PWR["835 MWe Pressurized Water Reactor (PWR)<br/>Babcock & Wilcox 2-Loop Design"]
        STEAM["Once-Through Steam Generators (OTSG)<br/>Superheated Steam Cycle"]
        TURB["Main Turbine-Generator (1,800 RPM)"]
        GRID["PJM 500 kV Transmission Substation"]
        PWR --> STEAM --> TURB --> GRID
    end

    subgraph FIN["Commercial & Regulatory Architecture"]
        MSFT["Microsoft 20-Year PPA (100% Offtake)<br/>Estimated $110 - $115 / MWh"]
        DOE["$1.0B DOE Title 17 Clean Energy Loan"]
        NRC["NRC License Reinstatement & Environmental Review<br/>Target COD: Mid-2027 (Ahead of 2028 Schedule)"]
        MSFT --> TMI1
        DOE --> TMI1
        NRC --> TMI1
    end
```

#### 1.1 Technical & Nuclear Systems Separation
* **Absolute Physical Isolation from Unit 2**: TMI Unit 1 is a completely distinct, undamaged nuclear island located adjacent to the decommissioned Unit 2 (which suffered a partial core meltdown in March 1979). Unit 1 operated safely with world-class capacity factors (>92%) for 45 years until it was shut down in September 2019 purely due to subsidized natural gas and renewable market price suppression.
* **Reactor Core & Primary Loop**:
  - Babcock & Wilcox 2-loop Pressurized Water Reactor rated at **2,568 MWth** generating **837 MWe net**.
  - Primary operating pressure: $15.2\text{ MPa}$ ($2,200\text{ psig}$); reactor inlet temperature: $292^\circ\text{C}$ ($557^\circ\text{F}$); outlet temperature: $318^\circ\text{C}$ ($604^\circ\text{F}$).
  - Coolant flow rate: $61,000\text{ m}^3/\text{hr}$ ($268,000\text{ gpm}$).
* **Refurbishment Scope & Critical Path**:
  - Full inspection and eddy-current non-destructive evaluation (NDE) of 30,000+ Inconel 690 alloy steam generator tubes.
  - Main transformer rewinding and high-pressure turbine rotor replacement to ensure a 30-year operational life extension through 2054.
  - Digital instrumentation and control (I&C) modernization, upgrading analog safety busses to fault-tolerant digital logic.

#### 1.2 The Economic & Grid Arbitrage
* **Baseload Reliability**: Delivers **7.3 TWh per year** of 99.5% capacity-factor power directly into the **PJM Interconnection**, the most congested AI datacenter corridor in the world (Northern Virginia Data Center Alley / Loudoun County).
* **Pricing Economics**: The Microsoft 20-year PPA is indexed at an estimated **\$110–\$115 per MWh**, representing a premium over PJM wholesale spot pricing (\$35–\$55/MWh) that Microsoft willingly absorbs to achieve hourly matched, zero-carbon, non-intermittent compute compliance for its Azure OpenAI and GPT-6 superclusters.

---

### 2. Advanced Generation IV SMR Architectures: Kairos Power & X-energy

```mermaid
flowchart TD
    subgraph KAIROS["1. Kairos Power: Fluoride Salt-Cooled High-Temperature Reactor (FHR)"]
        K_FUEL["TRISO Fuel Pebbles (19.75% HALEU)<br/>Triple-Coated Ceramic Matrix (SiC, PyC)"]
        K_COOL["Liquid Flibe Molten Salt Coolant (2LiF-BeF2)<br/>Atmospheric Pressure (< 1 atm), Boiling Point > 1,430°C"]
        K_TURB["Open-Air Combined-Cycle Gas Turbine Integration<br/>Thermal Efficiency > 45%"]
        K_DEAL["Google Master Agreement: 500 MWe by 2035<br/>First Deployment: Hermes 2 (50 MWe, Oak Ridge) by 2030"]
        K_FUEL --> K_COOL --> K_TURB --> K_DEAL
    end

    subgraph XENERGY["2. X-energy: High-Temperature Gas-Cooled Reactor (HTGR)"]
        X_FUEL["TRISO-X Fuel Pebbles (15.5% HALEU)<br/>Uranium Oxycarbide (UCO) Kernel"]
        X_COOL["High-Pressure Helium Gas Coolant (Helium @ 5.6 MPa)<br/>Outlet Temperature: 750°C"]
        X_CORE["Xe-100 Modular 80 MWe Reactor<br/>Passive Decay Heat Conduction (Meltdown-Proof)"]
        X_DEAL["Amazon 5 GW Target (2039)<br/>Cascade Facility (Energy Northwest, 320 - 960 MWe)"]
        X_FUEL --> X_COOL --> X_CORE --> X_DEAL
    end
```

#### 2.1 Kairos Power FHR Technology & The Google Master Agreement
* **Thermodynamic Principles**: The Kairos Power reactor couples low-pressure liquid molten salt cooling with high-temperature coated ceramic pebble fuels:
  - **Flibe Coolant ($2\text{LiF}\cdot\text{BeF}_2$)**: Operates at near-atmospheric pressure with an operating temperature of $550^\circ\text{C}\text{--}650^\circ\text{C}$. Because Flibe's boiling point exceeds **$1,430^\circ\text{C}$**, the primary loop has a **$780^\circ\text{C}+$ margin to boiling**, completely eliminating the risk of high-pressure pipe ruptures or catastrophic explosive depressurization seen in light-water reactors.
  - **Volumetric Heat Capacity**: Flibe possesses a volumetric heat capacity of $4,540\text{ kJ/m}^3\text{K}$, nearly identical to water ($4,180\text{ kJ/m}^3\text{K}$) and $4\times$ greater than liquid sodium, allowing compact piping without high pressures.
* **TRISO Fuel Architecture**:
  - $19.75\%$ enriched High-Assay Low-Enriched Uranium (HALEU) encapsulated in a spherical kernel, coated by porous carbon, inner pyrolytic carbon (IPyC), silicon carbide (SiC), and outer pyrolytic carbon (OPyC).
  - Silicon carbide layer acts as a miniature pressure vessel retaining 100% of fission products up to **$1,600^\circ\text{C}\text{--}1,800^\circ\text{C}$**, far above any conceivable transient accident temperature. Meltdown is physically impossible under laws of thermodynamics.
* **Google Master Agreement Specs**:
  - 500 MW fleet deployment contracted in October 2024.
  - Phase 1: Hermes 2 demonstration reactor (Oak Ridge, TN) delivering 50 MWe by 2030.
  - Modular deployment of standard commercial blocks (140 MWe paired units) through 2035 directly connected to hyperscaler transmission substations.

#### 2.2 X-energy Xe-100 & The Amazon 5 GW Alliance
* **Reactor Core Specifications**:
  - **Xe-100**: Modular 200 MWth / **80 MWe** high-temperature gas-cooled reactor (HTGR).
  - Coolant: Chemically inert Helium gas operating at $5.6\text{ MPa}$ ($812\text{ psi}$) with a core outlet temperature of **$750^\circ\text{C}$**.
  - Fuel: 220,000 TRISO pebbles per core, continuously cycled through the pebble bed (multi-pass fueling scheme, ~6 passes per pebble until target burnup of $160\text{ GWd/tU}$ is achieved).
* **Passive Safety Physics**:
  - **Negative Temperature Coefficient of Reactivity**: As core temperature rises, Doppler broadening of Uranium-238 resonance absorption capture increases exponentially, automatically shutting down the chain reaction without human or computer intervention.
  - **Decay Heat Rejection**: Passive conduction and radiation through the reactor pressure vessel into the Reactor Cavity Cooling System (RCCS) dissipate decay heat indefinitely without AC power or auxiliary cooling water.
* **Amazon Commercial Footprint**:
  - Cascade Advanced Energy Facility (Richland, Washington): Initial 4-unit cluster (320 MWe) with Energy Northwest, expandable to 12 units (960 MWe).
  - Strategic consortium with Korea Hydro & Nuclear Power (KHNP) and Doosan Enerbility to establish serial reactor forging production, mobilizing up to \$50B in capital.

---

### 3. Fervo Energy & Enhanced Geothermal Systems (EGS): The Subterranean Baseload

```mermaid
flowchart TD
    subgraph EGS["Fervo Energy EGS Architecture: Cape Station, Utah"]
        FRAC["Horizontal Multi-Stage Fracturing<br/>Oil & Gas Rig Playbook in Hard Crystalline Granite"]
        INJECT["Injection Well (Cold Water @ High Pressure)<br/>Depth: 19,448 ft (5,927 m), Lateral: 7,500 ft (2,286 m)"]
        FRACTURES["Subterranean Stimulated Fracture Network<br/>Rock Temperature: > 400°F (204°C)"]
        PROD["Production Well (Superheated Geothermal Brine)<br/>Flow Rate: 107 kg/s per Well Pair (> 10 MWe / pair)"]
        ORC["Binary Organic Rankine Cycle (ORC) Power Plant<br/>Working Fluid: Isobutane / Isopentane"]
        GRID_EGS["PacifiCorp / Utah Grid & Google 396 MW PPA"]

        FRAC --> INJECT --> FRACTURES --> PROD --> ORC --> GRID_EGS
    end
```

#### 3.1 The Engineering Milestone: "First Power" (September 24, 2026)
* **First Power Synchronization**: On September 24, 2026, Fervo Energy connected Cape Station Phase I (GeoBlock 1, 33 MWe) to the Western US electrical grid, marking the first time in human history that artificial hydraulic fracturing of deep basement granite has delivered commercial utility-scale electricity.
* **Drilling Physics & The Wright's Law Cost Curve**:
  - *Well "Sawtooth 7"*: Drilled to a measured total depth of **19,448 feet (5,927 meters)** with a **7,500-foot (2,286-meter) horizontal lateral** in crystalline igneous granite in just **21 days**.
  - *Drilling Penetration Rate*: Rate of Penetration (ROP) increased by **143%** between early 2024 and mid-2026 through the use of polycrystalline diamond compact (PDC) bits, downhole turbine mud motors, and specialized high-temperature drilling muds.
  - *Cost Deflation*: Well completion costs plummeted from **\$9.4 million** for early horizontal wells down to **\$4.8 million per well**, demonstrating a steep empirical learning curve.
* **Thermodynamic Cycle**:
  - Reservoir rock temperature: **$400^\circ\text{F}\text{--}425^\circ\text{F}$ ($204^\circ\text{C}\text{--}218^\circ\text{C}$)**.
  - Binary Organic Rankine Cycle (ORC): Geothermal brine passes through heat exchangers to vaporize low-boiling-point isopentane, driving an expansion turbine with zero atmospheric steam release and 100% closed-loop fluid reinjection.
  - Flow rate: **$107\text{ kg/s}$**, generating over **$10.2\text{ MWe}$ net** from a single production-injection well pair.

#### 3.2 The Hyperscaler Offtake Matrix
* **Google 396 MW PPA (September 1, 2026)**: Expands Google's original 2021 Project Red pilot into a foundational baseload anchor for Rocky Mountain and Pacific Northwest Google datacenter clusters.
* **Total Cape Station Capacity**: Phase I (100 MW by Jan 2027) + Phase II (400 MW by 2028) + Phase III, totaling **900 MW** of fully contracted baseload power.

---

### 4. Technical Comparison: The Next-Gen Clean Baseload Matrix

| Metric | Pressurized Water (TMI-1 / CCEC) | FHR Molten Salt (Kairos Hermes) | HTGR Gas-Cooled (X-energy Xe-100) | Enhanced Geothermal (Fervo Cape Station) |
| :--- | :--- | :--- | :--- | :--- |
| **Net Electric Output** | **835 MWe** | **140 MWe (Paired)** | **80 MWe (Module)** | **100–500 MWe (Cluster)** |
| **Thermal Efficiency ($\eta$)** | 33% | **45%** | 40% | 15–18% (Low enthalpy ORC) |
| **Coolant Fluid** | Light Water ($\text{H}_2\text{O}$) @ 15.2 MPa | Molten Flibe ($2\text{LiF-BeF}_2$) @ 0.1 MPa | Helium ($\text{He}$) @ 5.6 MPa | Superheated Brine (Closed Loop) |
| **Coolant Outlet Temp** | $318^\circ\text{C}$ | **$650^\circ\text{C}$** | **$750^\circ\text{C}$** | $204^\circ\text{C}$ ($400^\circ\text{F}$) |
| **Fuel / Energy Source** | $\text{UO}_2$ Pellets (4.5% U-235) | TRISO Pebbles (19.75% HALEU) | TRISO Pebbles (15.5% HALEU) | Deep Granite Crust Radiogenic Heat |
| **Safety Architecture** | Active Emergency Core Cooling | Passive Salt Convection | Passive Doppler + RCCS | Non-nuclear, Zero Meltdown Risk |
| **Capital Cost / kW** | **~$1,900 / kW** (Restart capex) | ~$4,500 / kW (Target fleet) | ~$4,800 / kW (Target fleet) | **~$3,800 / kW** (Drilling deflating) |
| **Commercial Operation** | **Mid-2027** | **2030 (Hermes 2)** | **2029–2030 (Cascade)** | **Achieved (Sept 24, 2026)** |
| **Hyperscaler Partner** | **Microsoft** | **Google** | **Amazon** | **Google** |

---

### 5. Synthesis & Strategic Implications for Independent Operator

1. **The Fission & Deep Heat Monopoly**: The narrative that renewable intermittency alone powers the AGI future has been dismantled by the trillion-dollar hyperscaler balance sheets. In 2026, **firm, synchronous, dispatchable zero-carbon baseload** is recognized as Hard Currency #1.
2. **First-Mover Supply Chain Bottlenecks**:
   - *HALEU Enrichment*: TRISO fuels require High-Assay Low-Enriched Uranium (up to 19.75% U-235). With Russian imports banned under the Prohibiting Russian Uranium Imports Act, US Centrus Energy and European Urenco represent the ultimate upstream choke.
   - *Heavy Forgings & Specialized Alloys*: Reactor pressure vessels and Hastelloy-N / Inconel salt piping require scarce heavy foundry capacity (Doosan, Japan Steel Works).
3. **Founder Positioning**:
   - Track the capital flowing from software margins to subterranean and atomic hardware.
   - Anchor sovereign computing operations around high-reliability local hardware and direct access to unshakeable, non-intermittent power corridors.
