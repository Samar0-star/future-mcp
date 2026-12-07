# High-Temperature Superconducting (HTS) Magnets (REBCO) & Compact Commercial Fusion Tokamaks / Stellarators (Late 2026)

**Document ID**: `REPORT_109_HTS_Magnets_Commercial_Fusion_Late2026`  
**Classification**: Frontier Engineering, Applied Superconductivity & Plasma Physics Monograph  
**Target Domain**: High-Field Magnetics, Magnetohydrodynamics & Commercial Nuclear Fusion (`dom_hts_compact_fusion`)  
**Assessment Date**: Late October 2026 Baseline — Reconciled & Updated: December 1, 2026  
**System Ingestion Target**: Future OS / KùzuDB (`asi_graph_db`)  
**Monopoly Vector Link**: `vec_smr_power` (Decentralized Off-Grid SMR & Compact Fusion Power Infrastructure)  
**Compute & Simulation Envelope**: Elastic Cloud + Distributed Multi-Cluster Simulation (Optional local workstation/edge dev tier strictly for lightweight prototyping, never a scaling ceiling)  
**Author / Ingestion Authority**: Operator (Bootstrapped Baseline, Global / Remote, First-Principles STEM Track near-term milestone window, Nov 28 Path A deep-tech fellowships + execution co-founder Canon)

---

## 1. Executive Summary & The High-Field Fusion Revolution (Late 2026)

As of its late October 2026 baseline (updated below through **December 1, 2026**), the global nuclear fusion sector has permanently decoupled from the twentieth-century paradigm of monolithic, multi-decade, civil-works science experiments typified by the International Thermonuclear Experimental Reactor (ITER; $R_0 = 6.2\ \text{m}$, $V_{\text{plasma}} \approx 840\ \text{m}^3$, low-temperature superconducting $\text{Nb}_3\text{Sn}$ magnets operating at $4.2\ \text{K}$ and $B_0 \approx 5.3\ \text{T}$). The inflection point has been driven entirely by the industrialization of second-generation high-temperature superconducting (2G-HTS) Rare-Earth Barium Copper Oxide ($\text{REBa}_2\text{Cu}_3\text{O}_{7-\delta}$, or REBCO) coated conductor tape, capable of sustaining massive engineering critical current densities ($J_e > 1,000\ \text{A/mm}^2$) in magnetic fields exceeding $20\ \text{Tesla}$ at operationally robust cryogenic temperatures of $10\ \text{K}$ to $20\ \text{K}$.

Because the volumetric fusion power density of a magnetically confined deuterium-tritium (D-T) plasma scales with the fourth power of the magnetic field ($P_{\text{fusion}} / V \propto \beta^2 B^4$), doubling the on-axis toroidal magnetic field $B_0$ yields a sixteen-fold ($16\times$) increase in power density for an equivalent plasma beta ($\beta$). Conversely, achieving a target net fusion energy gain ($Q = P_{\text{fusion}} / P_{\text{heat}} \ge 10$) requires a plasma volume that scales inversely with the fourth power of the magnetic field:
$$V_{\text{plasma}} \propto \frac{1}{B^4}$$

This scaling collapse contracts the required physical volume of a net-energy fusion core by a factor of approximately forty ($40\times$). A $140\ \text{MW}_{\text{th}}$ net-energy tokamak reactor can now be housed inside a core with major radius $R_0 \approx 1.85\ \text{m}$ and plasma volume $V \approx 30\ \text{m}^3$ (Commonwealth Fusion Systems' SPARC), fabricated in modular factory cleanrooms rather than poured into multi-billion-dollar field-erected civil concrete foundations.

```
═════════════════════════════════════════════════════════════════════════════════════
               THE HIGH-FIELD REBCO FUSION ARCHITECTURAL DIVIDE (2026)
═════════════════════════════════════════════════════════════════════════════════════
         LOW-FIELD LTS PARADIGM (ITER / DEMO)       HIGH-FIELD 2G-HTS PARADIGM (SPARC / ARC)
─────────────────────────────────────────────────  ─────────────────────────────────────────────────
• Superconductor: Nb3Sn / NbTi (Brittle A15)        • Superconductor: REBCO (Coated YBCO/GdBCO)
• Operating Temp: 4.2 K (Liquid Helium)            • Operating Temp: 10 K - 20 K (Supercritical He)
• Peak Magnetic Field on Coil: B_peak ~ 11.8 T     • Peak Magnetic Field on Coil: B_peak >= 20.5 T
• Central Toroidal Field: B0 ~ 5.3 T               • Central Toroidal Field: B0 = 12.2 T
• Major Radius (R0): 6.2 m                         • Major Radius (R0): 1.85 m
• Plasma Volume: ~840 m³                           • Plasma Volume: ~30 m³  [40x Volumetric Collapse]
• Capital Cost to First Plasma: >USD 30 Billion    • Capital Cost to First Plasma: ~USD 2 Billion
• Development Cycle: 35+ Years                     • Development Cycle: 6 - 8 Years
═════════════════════════════════════════════════════════════════════════════════════
```

### The Civilizational Imperative: Off-Grid Sovereign Compute Infrastructure
In late 2026, the terrestrial expansion of Artificial Superintelligence (ASI) compute clusters is violently constrained by the Terrestrial Energy Wall. Regional transmission grids in North America (PJM, ERCOT, CAISO) and Europe require 5 to 8 years to provision multi-gigawatt interconnects. Furthermore, hyperscalers face strict carbon accounting, cooling water depletion quotas, and political pushback against centralized utility priority.

Compact commercial fusion cores—ranging from $50\ \text{MW}_{\text{e}}$ to $400\ \text{MW}_{\text{e}}$ per module—represent the singular thermodynamic escape hatch. By combining compact footprint, high energy density, zero carbon emissions, negligible proliferation risk, and the ability to operate off-grid in direct proximity to sovereign compute enclaves, compact fusion is not merely an alternative baseload power source; it is the physical power backbone of sovereign superintelligence.

---

## 2. Solid-State Physics of REBCO Coated Conductors & Magnetics

### 2.1 Perovskite Crystal Structure & Intrinsic Anisotropy
Second-generation HTS conductors utilize the orthorhombic perovskite cuprate structure $\text{REBa}_2\text{Cu}_3\text{O}_{7-\delta}$ (where RE is a rare-earth cation, typically Yttrium ($\text{Y}$), Gadolinium ($\text{Gd}$), or Samarium ($\text{Sm}$), and $\delta \approx 0.06 - 0.1$ for optimal superconducting hole doping). 

Superconductivity occurs almost exclusively within the two-dimensional copper-oxygen ($\text{CuO}_2$) planes oriented along the crystallographic $a$-$b$ axes. Charge transport along the $c$-axis is dominated by incoherent interlayer Josephson tunneling. Consequently, the material exhibits extreme electronic anisotropy:
$$\gamma = \sqrt{\frac{m_c^*}{m_{ab}^*}} = \frac{\xi_{ab}}{\xi_c} \approx 5 - 7$$
Where $m^*$ represents the effective quasiparticle mass and $\xi$ is the Ginzburg-Landau coherence length ($\xi_{ab} \approx 1.5 - 2.0\ \text{nm}$, while $\xi_c \approx 0.2 - 0.4\ \text{nm}$). Because $\xi_c$ is smaller than the lattice parameter along the $c$-axis ($c \approx 1.17\ \text{nm}$), superconductivity along the $c$-axis is quasi-two-dimensional, making the material highly sensitive to grain boundary misalignment and magnetic field orientation.

```
       ORTHORHOMBIC CRYSTAL LATTICE & FLUX PINNING IN REBCO COATED CONDUCTOR
                             ┌───────────────────────┐
                             │    BaO Barrier Layer  │
       c-axis (~1.17 nm)     ├───────────────────────┤ ◄─── CuO Chains (Charge Reservoir)
            ▲                │    BaO Barrier Layer  │
            │                ├───────────────────────┤
            │                │    CuO2 Plane (S=1/2) │ ◄─── Intrinsic Superconducting Transport
            │                ├───────────────────────┤
            │                │    RE (Y / Gd / Sm)   │ ◄─── Non-magnetic Rare Earth Spacer
            │                ├───────────────────────┤
            │                │    CuO2 Plane (S=1/2) │ ◄─── Intrinsic Superconducting Transport
            │                └───────────────────────┘
            └─────────────────────────► a-b planes (~0.38 nm)
       
       Flux Pinning: BaZrO3 (BZO) / BaHfO3 (BHO) self-assembled columnar nanorods 
       oriented parallel to the c-axis pin Abrikosov flux vortices against Lorentz force FL = J x B.
```

### 2.2 Artificial Pinning Centers (APC) & Vortex Dynamics
In external magnetic fields exceeding the lower critical field ($B \gg B_{c1} \approx 0.02\ \text{T}$), magnetic flux penetrates the REBCO matrix as quantized Abrikosov fluxons ($\Phi_0 = h / (2e) \approx 2.0678 \times 10^{-15}\ \text{Wb}$). When a macroscopic transport current density $\mathbf{J}$ passes through the superconductor, it exerts a Lorentz driving force per unit volume on the vortex line lattice:
$$\mathbf{F}_L = \mathbf{J} \times \mathbf{B}$$

Unless held stationary by an equal and opposite pinning force density $\mathbf{F}_p$, the vortices dissipate energy via viscous flux flow, inducing an electric field $\mathbf{E} = \mathbf{B} \times \mathbf{v}_L$ and destroying the zero-resistance state. 

The macroscopic critical current density $J_c$ is reached when the Lorentz force balances the maximum volume pinning force:
$$J_c(B, T, \theta) = \frac{F_{p,\text{max}}(B, T, \theta)}{B}$$

To maintain high $J_c$ at $B \ge 20\ \text{T}$ and $T = 20\ \text{K}$, manufacturers introduce Artificial Pinning Centers (APCs):
1. **Columnar Defects:** Self-assembled nanoscale rods of non-superconducting secondary phases, primarily Barium Zirconate ($\text{BaZrO}_3$, BZO) and Barium Hafnate ($\text{BaHfO}_3$, BHO), with diameters matching the vortex core diameter ($d \approx 2\xi_{ab} \approx 3 - 5\ \text{nm}$).
2. **Nanoparticles & Stacking Faults:** Yttrium-rich inclusions ($\text{Y}_2\text{O}_3$, $\text{Y}_2\text{BaCuO}_5$) and planar double-$\text{CuO}$ layer defects ($\text{Y}-124$) provide random isotropic 3D pinning, counteracting vortex thermal creep when the magnetic field vector tilts away from the crystallographic $c$-axis.

### 2.3 Architecture of Second-Generation (2G) Coated Conductors
Because grain boundary misorientations exceeding $\theta_{\text{mis}} \approx 3^\circ - 5^\circ$ cause exponential degradation of intergranular supercurrent transmission ($J_c(\theta) \approx J_{c0} \exp(-\theta / \theta_0)$), REBCO cannot be drawn into isotropic multifilamentary wires like copper or $\text{NbTi}$. It must be deposited as a biaxially textured epitaxial thin film atop a flexible metal substrate.

```
       CROSS-SECTIONAL ARCHITECTURE OF A HIGH-STRENGTH 2G-HTS TAPE (12 mm WIDTH)
┌─────────────────────────────────────────────────────────────────────────────────┐
│ Copper Stabilizer Overlayer (Electroplated, 20 µm - 50 µm)                      │
├─────────────────────────────────────────────────────────────────────────────────┤
│ Silver Capping Layer (Magnetron Sputtered, 1 µm - 2 µm)                         │
├─────────────────────────────────────────────────────────────────────────────────┤
│ Epitaxial REBCO Superconducting Layer (MOCVD / PLD, 1.2 µm - 2.5 µm)            │
├─────────────────────────────────────────────────────────────────────────────────┤
│ Buffer Stack (~200 nm): LaMnO3 / IBAD-MgO / Y2O3 / Al2O3                       │
├─────────────────────────────────────────────────────────────────────────────────┤
│ High-Strength Hastelloy C-276 / Inconel Substrate (Cold-rolled, 30 µm - 50 µm)  │
├─────────────────────────────────────────────────────────────────────────────────┤
│ Copper Stabilizer Underlayer (Electroplated, 20 µm - 50 µm)                     │
└─────────────────────────────────────────────────────────────────────────────────┘
 Total Thickness: ~65 µm - 120 µm | Yield Strength: >1,200 MPa | Width: 4 mm / 12 mm
```

#### Layer Breakdown & Physical Function:
* **Structural Substrate:** Hastelloy C-276 (nickel-chromium-molybdenum alloy, thickness $30 - 50\ \mu\text{m}$). Provides the mechanical foundation capable of withstanding tens of kilonewtons of tensile hoop stress. Yield strength exceeds $\sigma_y > 1,200\ \text{MPa}$ at $20\ \text{K}$, with a critical reversible tensile strain limit $\varepsilon_{\text{irr}} \approx 0.65\% - 0.8\%$.
* **Buffer Architecture:** Multi-layer dielectric stack deposited via Ion Beam Assisted Deposition (IBAD) and Atomic Layer Deposition (ALD):
  - $\text{Al}_2\text{O}_3$ ($30\ \text{nm}$): Amorphous chemical barrier preventing nickel diffusion from Hastelloy.
  - $\text{Y}_2\text{O}_3$ ($20\ \text{nm}$): Nucleation conditioning layer.
  - $\text{IBAD-MgO}$ ($5 - 10\ \text{nm}$): Biaxially oriented seed template aligning the crystal axis to within $3^\circ$ in-plane spread.
  - $\text{LaMnO}_3$ (LMO, $30 - 60\ \text{nm}$): Lattice parameter matching layer bridging to REBCO.
* **Superconducting Matrix:** $\text{REBa}_2\text{Cu}_3\text{O}_{7-\delta}$ ($1.2 - 2.5\ \mu\text{m}$) grown via Metal-Organic Chemical Vapor Deposition (MOCVD) or Pulsed Laser Deposition (PLD).
* **Interfacial & Protective Layers:**
  - Silver ($\text{Ag}$, $1 - 2\ \mu\text{m}$): Sputtered passivation layer ensuring low interfacial contact resistivity ($\rho_{\text{contact}} < 10\ \text{n}\Omega\cdot\text{cm}^2$).
  - Copper ($\text{Cu}$, $20 - 50\ \mu\text{m}$): Galvanic stabilizer providing an alternate electrical conduction path during localized quenches and thermal sink capacity.

### 2.4 Cable Architectures: VIPER, TSTC, and STARS
A single $12\ \text{mm}$-wide REBCO tape carries $I_c \approx 800 - 1,200\ \text{A}$ at $20\ \text{K}$ and $20\ \text{T}$. However, commercial fusion toroidal field coils require total operating currents of $40\ \text{kA}$ to $100\ \text{kA}$ to limit magnet inductance and dump voltages during rapid discharges. Consequently, individual tapes must be bundled into high-current composite cables:

| Cable Architecture | Configuration | Key Advantage | Mechanical Limit | Typical Developer |
| :--- | :--- | :--- | :--- | :--- |
| **VIPER** (CFS / MIT) | Twisted stacked tapes soldered into a central copper sleeve with external SS jacket & central He channel | Fully vacuum-pressure impregnated, high transverse load support ($>200\ \text{MPa}$) | Bending radius limited to $R_{\text{bend}} > 1.2\ \text{m}$ | Commonwealth Fusion Systems |
| **TSTC** (Twisted Stacked-Tape) | Co-twisted flat tape stacks without rigid solder locking | Low AC losses; isotropic flexible bending | Susceptible to tape edge shear under high Lorentz cycle | Tokamak Energy |
| **CORC** (Conductor on Round Core) | Helically wound tapes around a central copper or composite former tube | Superior mechanical isotropic flexibility; small bend radius ($<10\ \text{cm}$) | Low tape packing density; high tape length per meter cable | Advanced Conductor Tech / CERN |
| **STARS** (Stacked Tape Assembled in Rigid Structure) | Tapes stacked into spiral-grooved aluminum or copper structural channels | Extreme mechanical robustness; precise cooling channel integration | High manufacturing tooling cost; complex joint splicing | NIFS (Japan) / Stellarator Coils |

---

## 3. High-Field Electromechanics & Cryogenic Thermodynamics

### 3.1 Magnetic Energy Density & Lorentz Hoop Stress
The magnetic field energy stored in a compact tokamak is immense. The volumetric magnetic energy density $u_B$ and corresponding magnetic pressure $p_B$ acting on the conductor are:
$$u_B = p_B = \frac{B^2}{2\mu_0}$$
Where $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$. 

For a $20.0\ \text{Tesla}$ peak magnetic field:
$$p_B = \frac{(20.0)^2}{2 \times (4\pi \times 10^{-7})} = \frac{400}{2.51327 \times 10^{-6}} \approx 1.5915 \times 10^8\ \text{Pa} = \mathbf{159.2\ \text{MPa}}\ (\approx 1,570\ \text{atm})$$

In a toroidal field (TF) coil, this pressure exerts two primary mechanical loads:
1. **Radial Outward Bursting (Hoop Stress):** The net Lorentz force $\mathbf{F} = \mathbf{I} \times \mathbf{B}$ pushes the outer legs of the D-shaped coil outward. For a thin-shell approximation of a coil with mean radius $r_c$ and casing structural wall thickness $t_s$:
   $$\sigma_{\text{hoop}} \approx \frac{B^2}{2\mu_0} \cdot \frac{r_c}{t_s}$$
   In SPARC's TF coils ($r_c \approx 1.5\ \text{m}$, peak field $20.5\ \text{T}$), raw hoop tension on structural plates exceeds $600 - 800\ \text{MPa}$, demanding high-strength cryogenic nickel superalloys (Inconel 718, yield strength $\sigma_y > 1,400\ \text{MPa}$ at $20\ \text{K}$) or cryogenic-grade forged austenitic stainless steels (316LN, Nitronic 50).
2. **Inward Centering Force (Wedging / Bucking Stress):** The radial gradient of the toroidal field generates a massive net inward force driving all 18 TF coils toward the machine's central axis:
   $$F_{\text{inward}} = -\frac{1}{2} I_{\text{coil}} \cdot B_0 \cdot 2\pi R_0$$
   This force creates compressive wedging stresses exceeding $500\ \text{MPa}$ where the inner vertical coil legs meet in the central bucking cylinder, placing strict tolerances on non-conductive insulation and casing planarity.

```
                  TOROIDAL FIELD COIL STRESS PROFILE & FLUID FLOW
                                    Vault Outer Shell
                                    ┌──────────────┐
                                    │              │
                                    │   ████████   │ ◄── Tension Tie-Plate (Inconel 718)
                                   ╱    ██ REBCO █  │
     Net Inward Wedging Force     ╱     ██ CABLE █  │
     Finward ~ 400 MN            │      ████████    │
     ════════════════════►       │                  │
                                 │      Supercritical
                                 │      Helium Flow │ ◄── 15 K - 20 K @ 1.5 MPa
      Central Vault Wedge Area   │      (50 g/s)    │
     ┌───────────────────────┐   │                  │
     │ Compressive Stress    │   │      ████████    │
     │ σ_wedge > 550 MPa     │    ╲     ██ REBCO █  │
     └───────────────────────┘     ╲    ██ CABLE █  │
                                    │   ████████   │
                                    │              │
                                    └──────────────┘
                                    Outer Curved Leg (Hoop Stress σ_hoop > 750 MPa)
```

### 3.2 Cryogenic Refrigeration Thermodynamics: The 20 K Advantage
A central advantage of REBCO over low-temperature superconductors ($\text{NbTi}$, $\text{Nb}_3\text{Sn}$) is operating temperature. While LTS magnets must run in liquid helium at $4.2\ \text{K}$, REBCO coils can operate at $10\ \text{K} - 20\ \text{K}$ while retaining critical current densities $J_c > 1,000\ \text{A/mm}^2$ in $20\ \text{T}$ fields.

The Carnot efficiency of a refrigerator operating between a cold cryogenic reservoir $T_{\text{cold}}$ and an ambient rejection environment $T_{\text{ambient}} = 300\ \text{K}$ is:
$$\text{COP}_{\text{Carnot}} = \frac{T_{\text{cold}}}{T_{\text{ambient}} - T_{\text{cold}}}$$

The electrical compressor input power $P_{\text{elec}}$ required to remove a thermal heat load $Q_{\text{load}}$ (nuclear neutron heating, AC losses, and cryostat conduction) given an actual cryogenic plant efficiency $\eta_{\text{real}} \approx 0.25 - 0.30$ of Carnot is:
$$P_{\text{elec}} = \frac{Q_{\text{load}}}{\eta_{\text{real}} \cdot \text{COP}_{\text{Carnot}}} = Q_{\text{load}} \cdot \frac{T_{\text{ambient}} - T_{\text{cold}}}{\eta_{\text{real}} \cdot T_{\text{cold}}}$$

#### Cryogenic Input Power Comparison (Per Watt of Cold Heat Load):
* **At Liquid Helium Temperature ($T_{\text{cold}} = 4.2\ \text{K}$, $\eta_{\text{real}} = 0.25$):**
  $$P_{\text{elec}} = 1\ \text{W} \times \frac{300 - 4.2}{0.25 \times 4.2} = \frac{295.8}{1.05} \approx \mathbf{281.7\ \text{W}_{\text{elec}} / \text{W}_{\text{thermal}}}$$
* **At Supercritical Helium REBCO Temperature ($T_{\text{cold}} = 20.0\ \text{K}$, $\eta_{\text{real}} = 0.25$):**
  $$P_{\text{elec}} = 1\ \text{W} \times \frac{300 - 20.0}{0.25 \times 20.0} = \frac{280.0}{5.0} = \mathbf{56.0\ \text{W}_{\text{elec}} / \text{W}_{\text{thermal}}}$$

Operating at $20\ \text{K}$ delivers a **$5.03\times$ reduction in cryogenic electrical recirculating power**. For a commercial plant with $20\ \text{kW}$ of nuclear volumetric neutron heating in the TF coils:
* LTS at $4.2\ \text{K}$: $P_{\text{cryo}} = 20\ \text{kW} \times 281.7 = \mathbf{5.63\ \text{MW}_{\text{elec}}}$
* REBCO at $20\ \text{K}$: $P_{\text{cryo}} = 20\ \text{kW} \times 56.0 = \mathbf{1.12\ \text{MW}_{\text{elec}}}$

This difference directly decreases the plant's parasitic recirculating power fraction, moving the engineering breakeven threshold ($Q_{\text{eng}} > 1$) within closer operational reach.

---

## 4. Key Fusion Architectures: State of the Art (Late 2026)

### 4.1 Commonwealth Fusion Systems: SPARC & ARC Commercial Roadmap
Commonwealth Fusion Systems (CFS), spun out of the MIT Plasma Science and Fusion Center (PSFC), represents the most direct scale-up of classical tokamak physics into the 20-Tesla regime. Headquartered in Devens, Massachusetts, CFS completed the assembly and cryogenic proof-testing of its 18 Toroidal Field production coils in mid-2026, transitioning to full machine integration inside the cryostat vault.

```
                    SPARC PRODUCTION TOKAMAK CROSS-SECTION
                               Cryostat Vacuum Vessel
                          ┌──────────────────────────────┐
                          │    Poloidal Field Coils      │
                          │   ┌──────────────────────┐   │
                          │   │   Toroidal Field     │   │
                          │   │   20.5 T REBCO Coil  │   │
                          │   │   ┌──────────────┐   │   │
                          │   │   │  Vacuum      │   │   │
                          │   │   │  Vessel      │   │   │
                          │   │   │   ┌──────┐   │   │   │
                          │   │   │   │Plasma│   │   │   │
                          │   │   │   │Core  │   │   │   │
                          │   │   │   │Q ~ 11│   │   │   │
                          │   │   │   └──────┘   │   │   │
                          │   │   │   Divertor   │   │   │
                          │   │   │   Strike     │   │   │
                          │   │   └──────────────┘   │   │
                          │   │   Central Solenoid   │   │
                          │   └──────────────────────┘   │
                          └──────────────────────────────┘
```

#### SPARC Engineering & Plasma Parameters (Late 2026 Baseline):
* **Major Radius ($R_0$):** $1.85\ \text{m}$
* **Minor Radius ($a$):** $0.57\ \text{m}$ (Aspect ratio $A = R_0/a \approx 3.25$)
* **Elongation ($\kappa_{95}$):** 1.97 | **Triangularity ($\delta_{95}$):** 0.54
* **On-Axis Magnetic Field ($B_0$):** $12.2\ \text{Tesla}$
* **Peak Magnetic Field on Coil ($B_{\text{peak}}$):** $20.5\ \text{Tesla}$
* **Plasma Current ($I_p$):** $8.7\ \text{MA}$
* **Auxiliary Heating Power ($P_{\text{in}}$):** $14.2\ \text{MW}$ Ion Cyclotron Resonance Heating (ICRH; $120\ \text{MHz}$)
* **Fusion Thermal Output ($P_{\text{fusion}}$):** $140\ \text{MW}_{\text{th}}$
* **Fusion Energy Gain ($Q$):** $Q = \frac{140\ \text{MW}}{14.2\ \text{MW}} \approx \mathbf{9.86} \approx \mathbf{10 - 11}$
* **Pulse Duration:** $10\ \text{seconds}$ (Flattop limited by adiabatic heating of uncooled inner divertor components; SPARC is an experimental demonstration platform, not a steady-state power plant).

#### Evolution to ARC (Affordable, Robust, Compact Power Plant):
ARC scales SPARC's core physics into a steady-state $460\ \text{MW}_{\text{th}}$ / $200\ \text{MW}_{\text{e}}$ grid-connected generation facility:
1. **Molten Salt FLiBe Liquid Blanket:** The vacuum vessel is submerged inside a tank of liquid molten fluoroborate salt ($\text{Li}_2\text{BeF}_4$, FLiBe). FLiBe acts simultaneously as a neutron moderator, heat transfer fluid (operating at $600^\circ\text{C} - 700^\circ\text{C}$, matching high-efficiency supercritical $\text{CO}_2$ Brayton cycles with $\eta_{\text{th}} \approx 45\%$), and tritium breeding blanket:
   $$^6\text{Li} + n \to \alpha\ (2.05\ \text{MeV}) + T\ (2.73\ \text{MeV})$$
   ARC achieves a Tritium Breeding Ratio $\text{TBR} \approx 1.15$, ensuring fuel cycle self-sufficiency.
2. **Demountable TF Coil Joints:** Because REBCO tape exhibits planar mechanical interfaces, CFS designs ARC with demountable joints on the outer coil legs. Unbolting joints allows the upper TF coil segments to be removed like a lid, enabling crane access to replace the entire irradiated vacuum vessel within weeks, resolving a major operational availability bottleneck found in monolithic tokamak designs.

### 4.2 Helion Energy: Polaris & Direct Inductive Energy Recapture
Helion Energy (Everett, Washington) pursues a non-tokamak path: pulsed Magneto-Inertial Fusion (MIF) utilizing Field-Reversed Configurations (FRCs) with **direct inductive Faraday electricity recovery**, bypassing the thermodynamic steam cycle.

```
                  HELION POLARIS COMPRESSION & DIRECT RECOVERY CYCLE
 ┌──────────────────────┐                                      ┌──────────────────────┐
 │ Formation Injector A │                                      │ Formation Injector B │
 │ (Theta-Pinch Coil)   │                                      │ (Theta-Pinch Coil)   │
 └──────────┬───────────┘                                      └───────────┬──────────┘
            │                                                              │
            ▼                                                              ▼
    [ FRC Plasmoid A ] ══════►                            ◄══════ [ FRC Plasmoid B ]
     v > 300 km/s                                                  v > 300 km/s
                                         │
                                         ▼ Collision Point
                             ┌───────────────────────┐
                             │ Merged High-Beta Core │
                             │ B_compression > 15 T  │
                             │ T_ion > 150 Million °C│
                             └───────────┬───────────┘
                                         │ Fusion Occurs
                                         │ P·dV Expansion
                                         ▼
                             ┌───────────────────────┐
                             │ Direct Back-EMF Pulse │
                             │ dΦ/dt Induces Current │ ══════► Capacitor Bank Recapture
                             │ in Compression Coils  │         (η_recapture > 85%)
                             └───────────────────────┘
```

#### Physics of Field-Reversed Configurations (FRC):
An FRC is a closed-field toroidal plasma contained entirely inside an open-field linear solenoid. It possesses no central toroidal field coil; confinement is maintained by diamagnetic currents induced inside the plasma volume. This configuration allows an exceptionally high volume-averaged plasma beta:
$$\langle \beta \rangle = \frac{\langle p_{\text{plasma}} \rangle}{B^2 / (2\mu_0)} \approx 0.2 - 0.9$$
Tokamaks operate at $\beta \approx 0.03 - 0.06$. An FRC's high beta permits direct fusion expansion work against the magnetic field.

#### The Inductive Faraday Recovery Mechanism:
Unlike thermal power plants that rely on the sequence $\text{Fusion} \to \text{Neutron Heat} \to \text{Boiler} \to \text{Steam Turbine} \to \text{Generator}$ ($\eta \approx 33\% - 40\%$), Helion exploits the magnetic flux variation across the compression coil:
$$\mathcal{E} = -\frac{d\Phi_B}{dt} = -\frac{d}{dt} \left[ B \cdot (A_{\text{coil}} - A_{\text{plasma}}) \right]$$

1. **Compression Stage:** The high-voltage capacitor bank discharges millions of amperes into the central compression coils over a microsecond timescale, compressing the merged plasmoid to sub-meter diameters and boosting the magnetic field to $B > 15\ \text{T}$, heating ions past $T_i > 15\ \text{keV}$ ($>150\ \text{million}\ ^\circ\text{C}$).
2. **Burn & Expansion Stage:** The plasma initiates fusion. The energetic charged products ($\alpha$ particles and protons) deposit kinetic energy directly into the thermal plasma bulk, increasing internal plasma pressure $p$. The plasma expands radially outward against the confining magnetic field ($W = \int p\ dV$).
3. **Inductive Recapture:** As the conducting plasma expands, it forces magnetic field lines back through the coil windings. By Faraday's Law, this flux change induces a reverse current into the compression coils, pumping electrical energy back into the capacitor banks at an electromechanical conversion efficiency exceeding $\eta_{\text{direct}} \approx 85\% - 90\%$.

#### Fueling Strategy: Deuterium-Helium-3 ($D-^3\text{He}$):
Helion targets the primary aneutronic reaction:
$$D + \ ^3\text{He} \to \alpha\ (3.6\ \text{MeV}) + p\ (14.7\ \text{MeV}) \quad [Q = 18.3\ \text{MeV}]$$
* Both reaction products are charged ions, fully confined by magnetic fields and capable of driving direct inductive recapture.
* Minimal neutron production: Fast neutrons ($14.1\ \text{MeV}$) are absent; secondary parasitic $D-D$ reactions produce $2.45\ \text{MeV}$ neutrons, but account for $<5\%$ of total energy release, reducing radiation damage and eliminating the need for a thick breeding blanket.
* **Fuel Sourcing:** Because $^3\text{He}$ is scarce on Earth, Helion breeds it in-house via $D-D$ side reactions:
  $$D + D \to \ ^3\text{He}\ (0.82\ \text{MeV}) + n\ (2.45\ \text{MeV}) \quad [50\%]$$
  $$D + D \to T\ (1.01\ \text{MeV}) + p\ (3.02\ \text{MeV}) \quad [50\%]$$
  The synthesized Tritium ($T$) is separated and stored in uranium bed getters, decaying into $^3\text{He}$ via beta decay ($T \xrightarrow{t_{1/2}=12.32\ \text{yr}} \ ^3\text{He} + \beta^- + \bar{\nu}_e$).

In early 2026, Helion's seventh-generation prototype, **Polaris**, validated plasma temperatures of $150\ \text{million}\ ^\circ\text{C}$ in D-T/D-D validation runs, initiating the transition to full D-$^3\text{He}$ compression pulses toward its power purchase agreement with Microsoft (50 MW baseline off-grid compute power).

### 4.3 Type One Energy: Infinity One & Non-Planar HTS Stellarators
Type One Energy Group (Oak Ridge / Clinton, Tennessee) pursues an optimized stellarator architecture, applying advanced 3D magnetics to eliminate the fundamental operational hazard of the tokamak: the plasma current disruption.

```
       3D NON-PLANAR STELLARATOR VS. AXISYMMETRIC TOKAMAK GEOMETRY
   ┌────────────────────────────────┐    ┌────────────────────────────────┐
   │     AXISYMMETRIC TOKAMAK       │    │     OPTIMIZED STELLARATOR      │
   ├────────────────────────────────┤    ├────────────────────────────────┤
   │ • Planar D-shaped coils        │    │ • Complex 3D non-planar coils  │
   │ • High plasma current (Ip~10MA)│    │ • Zero plasma current (Ip = 0) │
   │ • Vulnerable to disruptions    │    │ • Disruption-free steady state │
   │ • Requires active current drive│    │ • Pure external magnetic twist │
   │ • Recirculating power high     │    │ • Recirculating power near zero│
   └────────────────────────────────┘    └────────────────────────────────┘
```

#### The Physics of Disruption Elimination:
Tokamaks generate helical magnetic field line pitch (the rotational transform $\iota = 1/q$) by driving a multi-mega-ampere toroidal electrical current $I_p$ through the plasma column via central solenoid transformer action. If the plasma density crosses the Greenwald limit ($n_G = I_p / (\pi a^2)$) or the safety factor drops below $q \le 2$, magnetohydrodynamic instabilities (kink and tearing modes) can grow nonlinearly within milliseconds:
1. Current profile flattens abruptly (Thermal Quench; core temperature drops from $10\ \text{keV}$ to $10\ \text{eV}$ in $<1\ \text{ms}$).
2. Magnetic energy stored in the plasma current collapses (Current Quench; $dI_p / dt \sim 1\ \text{MA/ms}$).
3. Massive inductive electric fields accelerate electrons to relativistic energies, creating a runaway electron beam ($I_{\text{runaway}} \sim 2 - 5\ \text{MA}$, $E \sim 20 - 50\ \text{MeV}$) capable of boring holes through the vacuum vessel wall.

Stellarators generate the entire rotational transform $\iota$ through externally positioned, geometrically twisted non-planar magnetic coils:
$$\iota = \frac{\text{Poloidal Flux}}{\text{Toroidal Flux}} = f(\text{Coil 3D Geometry})$$

Because $I_p = 0$, **stellarators are mathematically immune to current-driven disruption instabilities**. They operate natively in steady state without requiring external neutral beam current drive or RF bootstrap current alignment ($P_{\text{CD}} = 0$).

#### Modern Quasi-Symmetric Optimization:
Historically, stellarators suffered from severe neoclassical drift losses due to broken toroidal symmetry: helical magnetic field ripples trapped particles in banana-drift orbits, driving energetic ions out of the plasma core.

Type One Energy designs **Infinity One** using quasi-omnigenous and quasi-isodynamic magnetic field optimization (demonstrated on the Wendelstein 7-X project in Greifswald, Germany). By matching magnetic field strength variations $|\mathbf{B}|$ along field lines to an effectively symmetric toroidal coordinate, particle drift orbits are closed, matching or exceeding the neoclassical confinement times of equivalent-sized tokamaks.

#### 3D HTS Coil Manufacturing:
The primary historical bottleneck of the stellarator was the manufacturing complexity of its twisted non-planar coils. Type One Energy overcomes this by winding REBCO tape onto multi-axis CNC-machined and additive-manufactured (3D-printed) high-strength structural formers. Built at the TVA Bull Run Fossil Plant site in Clinton, Tennessee, Infinity One functions as a 30% scale engineering verification platform validating HTS non-planar coil winding tolerances and liquid metal divertor physics, targeting first plasma operations by late 2028.

### 4.4 Tokamak Energy: ST40 & Spherical Tokamaks
Tokamak Energy (Milton Park, Oxfordshire, UK) develops compact spherical tokamaks (STs). By reducing the aspect ratio from the standard $A = R_0/a \approx 3.0$ down to $A \approx 1.6 - 1.8$, a spherical tokamak takes the shape of a cored apple.

#### Spherical Tokamak Physical Advantages:
1. **High Geometric Beta ($\beta_T$):** The tight aspect ratio creates natural magnetic field curvature and strong poloidal magnetic field components, suppressing interchange and ballooning modes. STs routinely achieve volume-averaged betas $\beta_T \ge 15\% - 30\%$.
2. **Elevated Bootstrap Current Fraction ($f_{\text{bs}}$):** In a collisionless neoclassical plasma regime, radial pressure gradients generate a spontaneous, self-sustaining toroidal bootstrap current:
   $$j_{\text{bs}} \propto -\frac{\sqrt{\epsilon}}{B_{\text{pol}}} \frac{dp}{dr}$$
   Where $\epsilon = a/R_0 = 1/A$ is the inverse aspect ratio. In spherical tokamaks, $\epsilon \approx 0.6$ (versus $\epsilon \approx 0.3$ in classical tokamaks). This elevates the bootstrap current fraction:
   $$f_{\text{bs}} = \frac{I_{\text{bootstrap}}}{I_{\text{total}}} \approx C \cdot \sqrt{\epsilon} \cdot \beta_{\text{pol}} \ge 0.80 - 0.90$$
   With $85\%+$ of the plasma current driven passively by internal pressure gradients, the required external RF/beam current drive power drops by a factor of three ($3\times$).

#### ST40 & The Demo4 HTS Magnet Test Bed:
Tokamak Energy's **ST40** spherical tokamak achieved an ion temperature $T_i = 100\ \text{million}\ ^\circ\text{C}$ ($8.6\ \text{keV}$) using liquid nitrogen-cooled copper magnets. To transition this geometry to steady-state commercial viability (the ST-E1 pilot plant), the company built **Demo4**, an advanced test facility validating REBCO HTS pancake coils in tight-aspect-ratio spherical center-post geometries, reaching fields up to $18\ \text{T}$ in high-stress, non-insulated configurations.

---

## 5. Plasma Confinement Physics, Lawson Scaling & Stability Limits

### 5.1 The Lawson Triple Product Criterion
For a thermonuclear fusion plasma to reach energy breakeven ($Q = 1$) or self-sustaining ignition ($Q = \infty$), the energy generated by fusion must balance or exceed all thermal conduction, convection, and Bremsstrahlung radiation losses. This requirement is formalized by the **Lawson Triple Product**:
$$\mathcal{L} = n_i \cdot T_i \cdot \tau_E$$
Where $n_i$ is ion number density ($\text{m}^{-3}$), $T_i$ is ion temperature ($\text{keV}$), and $\tau_E$ is energy confinement time ($\text{seconds}$).

```
                  LAWSON TRIPLE PRODUCT TRAJECTORY TOWARD Q > 10
     n·T·τ_E (keV·s·m⁻³)
       10²² ┼                                              ▲ SPARC Target (Q ~ 11)
            │                                             ╱  (n·T·τ_E ~ 4.2 x 10²¹)
       10²¹ ┼────────────────────────────────────────────╱──────────────────────────
            │                                           ╱   ★ Ignition Boundary (Q = ∞)
       10²⁰ ┼                                          ╱    ▲ ITER Target (Q = 10)
            │                                  ───────┘     ▲ JET D-T Record (1997/2021)
       10¹⁹ ┼                           ──────┘             ▲ ST40 (Ion Temp > 8.6 keV)
            │                    ──────┘
       10¹⁸ ┼───────────────────┘                           ▲ TFTR / Alcator C-Mod
            ┼──────────┬──────────┬──────────┬──────────┬──────────►
           1970       1985       2000       2015       2026+
```

For a 50:50 Deuterium-Tritium plasma, the fusion cross section $\langle \sigma v \rangle_{\text{DT}}$ peaks at $T_i \approx 10 - 20\ \text{keV}$ ($116 - 232\ \text{million}\ ^\circ\text{C}$). In this thermal window:
* **Breakeven ($Q = 1$):** $n_i \cdot T_i \cdot \tau_E \ge 5 \times 10^{20}\ \text{keV}\cdot\text{s}\cdot\text{m}^{-3}$
* **Commercial Net Gain ($Q \ge 10$):** $n_i \cdot T_i \cdot \tau_E \ge 3 \times 10^{21}\ \text{keV}\cdot\text{s}\cdot\text{m}^{-3}$
* **Ignition ($Q \to \infty$):** $n_i \cdot T_i \cdot \tau_E \ge 5 \times 10^{21}\ \text{keV}\cdot\text{s}\cdot\text{m}^{-3}$

### 5.2 Energy Confinement Scaling: The IPB98(y,2) Law
Plasma energy confinement time $\tau_E$ does not follow simple classical diffusion due to anomalous turbulent transport driven by Ion Temperature Gradient (ITG) and Trapped Electron Modes (TEM). Decades of empirical tokamak confinement studies have converged on the standard H-mode scaling relation, **IPB98(y,2)**:
$$\tau_E^{\text{ELMy}} = 0.0562 \cdot I_p^{0.93} \cdot B_0^{0.15} \cdot P_{\text{loss}}^{-0.69} \cdot n_{e}^{0.41} \cdot M^{0.19} \cdot R_0^{1.97} \cdot \epsilon^{0.58} \cdot \kappa^{0.78}$$

Where:
* $I_p$: Plasma current in $\text{MA}$
* $B_0$: Toroidal magnetic field at $R_0$ in $\text{Tesla}$
* $P_{\text{loss}}$: Net heating loss power through the separatrix in $\text{MW}$
* $n_e$: Line-averaged electron density in $10^{19}\ \text{m}^{-3}$
* $M$: Average ion mass in atomic mass units ($M = 2.5$ for 50:50 D-T)
* $R_0$: Major radius in meters | $\epsilon = a/R_0$: Inverse aspect ratio
* $\kappa$: Elongation of the plasma cross-section

#### Impact of the 20-Tesla Field on Machine Size:
While $B_0$ appears with a weak direct exponent ($B_0^{0.15}$) in the scaling expression, its impact is indirect and dominant:
1. The maximum allowable plasma current $I_p$ is strictly constrained by the edge safety factor $q_{95} \ge 3.0$ to prevent external kink disruptions:
   $$q_{95} \approx \frac{5 a^2 B_0}{R_0 I_p} \left( \frac{1 + \kappa^2 (1 + 2\delta^2 - 1.2\delta^3)}{2} \right) \cdot f(\epsilon)$$
   Thus:
   $$I_p \propto \frac{a^2 B_0}{R_0} = \epsilon \cdot a \cdot B_0$$
2. Substituting $I_p \propto a \cdot B_0$ into the confinement equation yields $\tau_E \propto B_0^{1.08} \cdot a^{2.9}$.
3. High magnetic field allows the plasma to operate at high plasma current ($I_p = 8.7\ \text{MA}$ in SPARC) within a minor radius of only $a = 0.57\ \text{m}$. By contrast, ITER requires $a = 2.0\ \text{m}$ to support $I_p = 15\ \text{MA}$ at $B_0 = 5.3\ \text{T}$.

### 5.3 Operational Boundaries & Plasma Stability Limits

| Instability Mode | Mathematical Formulation | Physical Mechanism | Engineering Consequence |
| :--- | :--- | :--- | :--- |
| **Greenwald Density Limit** | $n_e \le n_G = \frac{I_p}{\pi a^2}\ [10^{20}\ \text{m}^{-3}]$ | Radiative edge cooling from Bremsstrahlung and line radiation contracts the current channel, triggering tearing modes. | Caps core plasma density; high field enables higher density by allowing higher $I_p$. |
| **Troyon Beta Limit** | $\beta_N = \beta_T \left(\frac{a B_0}{I_p}\right) \le 2.8 - 3.5$ | Core ballooning and kink modes driven by plasma pressure gradients destabilize at high $\beta$. | Limits maximum plasma pressure for a given magnetic field strength. |
| **Kink Stability ($q_{95}$ Limit)** | $q_{95} \ge 3.0$ | Surface helical field pitch matches rational magnetic surfaces ($m/n = 3/1, 2/1$), triggering unconfined global kink growth. | Enforces minimum toroidal field for a given plasma current. |
| **Vertical Displacement Event (VDE)** | $\kappa \le \kappa_{\text{crit}} \approx 2.0 - 2.2$ | Elongated plasmas are intrinsically unstable to vertical dipole displacement; feedback coil lag causes vertical impact into wall. | Induces multi-meganewton asymmetric structural impact loads on the vacuum vessel. |

---

## 6. Divertor Physics, Scrape-Off Layer (SOL) & Plasma-Facing Components

### 6.1 The Eich Scrape-Off Layer Heat Flux Width Scaling
The most critical engineering bottleneck in high-field compact fusion is heat exhaust handling. In a diverted magnetic configuration, field lines outside the closed core boundary (the Last Closed Flux Surface, or LCFS) are routed into a separate chamber—the divertor—where neutral ash (helium) and core heat exhaust strike target plates.

The width of this exhaust channel, termed the **Scrape-Off Layer (SOL) heat flux width ($\lambda_q$)**, does not scale with machine size. Empirical cross-machine regression (Eich scaling) demonstrates that $\lambda_q$ depends almost exclusively on the poloidal magnetic field at the outer midplane ($B_{\text{pol}}$):
$$\lambda_q \approx 0.63 \cdot B_{\text{pol}}^{-1.19}\ [\text{mm}]$$

```
               THE SCRAPE-OFF LAYER HEAT CONCENTRATION CRISIS
                         Last Closed Flux Surface (LCFS)
                                     │
                 Core Plasma         │   Scrape-Off Layer (SOL)
                 T > 10 keV          │   Width λ_q ~ 0.5 mm - 0.8 mm
               ──────────────────────┼──────────────────────
                                     │   Parallel Heat Flux:
                                     │   q_parallel > 1.5 GW/m²
                                     │   (Matches Rocket Exhaust)
                                     │
                                     ▼
                           ┌───────────────────┐
                           │ Divertor Target   │ ◄── Stationary Limit: < 15 MW/m²
                           │ (Tungsten Block / │
                           │  Liquid Lithium)  │
                           └───────────────────┘
```

In high-field compact devices, the poloidal field is exceptionally high. For SPARC:
$$B_{\text{pol}} = \frac{\mu_0 I_p}{2\pi a \sqrt{\frac{1+\kappa^2}{2}}} \approx \frac{(4\pi \times 10^{-7}) \times (8.7 \times 10^6)}{2\pi \times 0.57 \times \sqrt{\frac{1+1.97^2}{2}}} \approx \mathbf{1.98\ \text{Tesla}}$$
Applying the Eich formula:
$$\lambda_q \approx 0.63 \times (1.98)^{-1.19} \approx 0.63 \times 0.443 \approx \mathbf{0.28\ \text{mm} - 0.35\ \text{mm}}$$

With $P_{\text{exhaust}} \sim 30\ \text{MW}$ of thermal power streaming into a boundary layer only $\sim 0.3\ \text{mm}$ thick, the unmitigated parallel heat flux along magnetic field lines reaches:
$$q_{\parallel} \ge 1.0 - 2.0\ \text{GW/m}^2$$
This power density matches the surface heat flux of a chemical rocket nozzle throat or an atmospheric re-entry capsule.

### 6.2 Target Plate Geometry & Flux Expansion
No solid material can withstand $q_{\parallel} \sim 1.5\ \text{GW/m}^2$. The steady-state heat removal limit for water-cooled tungsten monoblock armor is:
$$q_{\text{solid, max}} \approx 10 - 15\ \text{MW/m}^2$$

To reduce surface heat flux below this destruction limit, reactor designs deploy magnetic and geometric flux expansion:
1. **Geometric Grazing Angle ($\alpha$):** The divertor armor plates are tilted at a shallow grazing angle relative to the incoming magnetic field line ($\alpha \approx 1.0^\circ - 1.5^\circ$):
   $$q_{\text{surface}} = q_{\parallel} \cdot \sin(\alpha) \approx q_{\parallel} \cdot \alpha_{\text{rad}}$$
   For $\alpha = 1.0^\circ$ ($0.0175\ \text{rad}$), a parallel flux $q_{\parallel} = 1.0\ \text{GW/m}^2$ is geometrically diluted to $q_{\text{surface}} \approx 17.5\ \text{MW/m}^2$.
2. **Magnetic Flux Expansion ($f_{\text{exp}}$):** Divertor poloidal field shaping coils manipulate field lines near the strike point, spreading the magnetic flux tube by a factor $f_{\text{exp}} \approx 4 - 8$.
3. **Detached Divertor Operation:** Noble gas or nitrogen impurity seeding ($\text{Ne}$, $\text{Ar}$, $\text{N}_2$) into the divertor chamber creates a localized high-density, low-temperature ($T_e < 5\ \text{eV}$) radiative zone. Thermal energy is converted into isotropic UV/soft X-ray photons, dispersing heat over the wider divertor chamber walls before plasma ions strike the plates.

```
       SOLID TUNGSTEN MONOBLOCK VS. CAPILLARY POROUS LIQUID LITHIUM DIVERTOR
┌──────────────────────────────────────────────┐┌──────────────────────────────────────────────┐
│       SOLID TUNGSTEN MONOBLOCK               ││     CAPILLARY POROUS LIQUID LITHIUM (CPS)    │
├──────────────────────────────────────────────┤├──────────────────────────────────────────────┤
│ • Heat flux ceiling: 10 - 15 MW/m²           ││ • Heat flux tolerance: >25 - 50 MW/m²        │
│ • Recrystallization embrittlement >1,300°C   ││ • Self-healing liquid surface (zero erosion) │
│ • Helium bubble fuzz formation (W-fuzz)      ││ • Evaporative vapor shielding dissipates heat│
│ • Sputtered high-Z tungsten quenches plasma  ││ • Low-Z lithium: 100x higher core tolerance  │
│ • Requires precise sub-millimeter alignment  ││ • Capillary pumping eliminates pump failure  │
└──────────────────────────────────────────────┘└──────────────────────────────────────────────┘
```

### 6.3 Advanced Divertor Solutions: Capillary Porous Liquid Lithium
Due to the erosion and thermal shock limitations of solid tungsten in compact high-field geometry, advanced designs (such as Tokamak Energy ST40 and Princeton/PPPL initiatives) increasingly utilize **Capillary Porous Systems (CPS) with Liquid Lithium (LL)**:
* A micro-porous mesh of refractory metal (tungsten or molybdenum, pore size $r_{\text{pore}} \approx 10 - 30\ \mu\text{m}$) is continuously wetted with liquid lithium at $250^\circ\text{C} - 400^\circ\text{C}$.
* Surface tension creates strong capillary pumping pressure:
  $$\Delta P_{\text{cap}} = \frac{2\gamma \cos\theta}{r_{\text{pore}}}$$
  Where $\gamma \approx 0.38\ \text{N/m}$ is the surface tension of liquid lithium, maintaining continuous liquid replenishment without mechanical pumps.
* **Vapor Shielding:** Under extreme transient ELM heat loads, surface lithium evaporates. The resulting localized, dense neutral lithium vapor cloud absorbs incoming plasma electrons, re-radiating heat isotropically and shielding the underlying substrate.
* **Low-Z Core Tolerance:** Sputtered tungsten ($Z = 74$) causes catastrophic core radiative collapse at concentrations as low as $n_W / n_e > 1 \times 10^{-4}$. By contrast, lithium ($Z = 3$) is fully stripped in the core, allowing concentrations up to $n_{\text{Li}} / n_e \sim 1\% - 2\%$ without quenching the fusion burn.

---

## 7. Global REBCO Tape Industrialization, Economics & Supply Chain Geopolitics

### 7.1 Global Production Capacity & Industrial Scaling
Between 2021 and 2026, global production capacity for 2G-HTS tape scaled from an artisanal laboratory output ($<1,500\ \text{km/year}$ worldwide) into an automated roll-to-roll chemical manufacturing industry.

```
           GLOBAL 2G-HTS REBCO ANNUAL PRODUCTION CAPACITY (2022–2028E)
     Kilometers / Year (12mm equivalent)
      30,000 ┼                                                     ▲ 2028 Projected
             │                                                    ╱
      25,000 ┼                                                   ╱
             │                                                  ╱  ▲ Shanghai Phase III
      20,000 ┼                                                 ╱
             │                                                ╱
      15,000 ┼                                               ╱
             │                                 ─────────────┘      ▲ Late 2026 Capacity
      10,000 ┼                  ──────────────┘                    (Fujikura + SST + SuperPower)
             │   ──────────────┘
       1,500 ┼──┘
           0 ┼────────────┬────────────┬────────────┬────────────┬────────────►
             2022         2024         2026         2027         2028
```

#### Major Manufacturers & Technical Production Baselines:
1. **Fujikura Ltd. (Japan):**
   * Manufacturing Line: Sakura Works, Chiba Prefecture.
   * Process: Ion Beam Assisted Deposition (IBAD) for MgO buffer alignment + Pulsed Laser Deposition (PLD) for GdBCO deposition.
   * Milestone: Signed a multi-thousand-kilometer master supply agreement with Commonwealth Fusion Systems for SPARC TF coils. In early 2026, Fujikura deployed a $\yen 5.6\ \text{billion}$ CapEx expansion to increase annual production toward $5,000 - 8,000\ \text{km/year}$.
   * Key Metric: High mechanical yield strength ($>1,300\ \text{MPa}$) and low defect splice rates.
2. **Shanghai Superconductor Technology (SST / China):**
   * Manufacturing Line: Shanghai Industrial Base.
   * Process: Magnetron sputtering for IBAD + reactive co-evaporation / MOCVD for YBCO.
   * Milestone: Completed Phase I ($2,000\ \text{km/year}$) in 2024; Phase II ($4,000\ \text{km/year}$) came online in late 2025; Phase III permit filed in 2026 targeting $20,000\ \text{km/year}$.
   * Market Impact: China's domestic fusion program (BEST and CFETR) is driving massive economies of scale, establishing SST as a high-volume, low-cost tape manufacturer.
3. **SuperPower Inc. (USA / Furukawa Electric Group):**
   * Manufacturing Line: Schenectady, New York.
   * Process: IBAD MgO + proprietary roll-to-roll Metal-Organic Chemical Vapor Deposition (MOCVD).
   * Milestone: Commissioned new M6/M7 advanced MOCVD reactors, doubling output to $240 - 350\ \text{km/year}$ (12 mm width equivalent), focusing on Artificial Pinning Center (APC) density for low-temperature, ultra-high-field ($4.2\ \text{K} - 20\ \text{K}$, $20 - 30\ \text{T}$) military and research applications.
4. **THEVA Dünnschichttechnik GmbH (Germany):**
   * Process: Inclined Substrate Deposition (ISD) + Thermal Evaporation. Eliminates the IBAD vacuum chamber, offering a simplified mechanical deposition process for $12\ \text{mm}$ and $80\ \text{mm}$ coated strips.
5. **SuNAM Co., Ltd. (South Korea):**
   * Process: Multi-turn Reactive Co-Evaporation Deposition and Reaction (RCE-DR), achieving fast linear deposition speeds ($>1\ \text{meter/minute}$).

### 7.2 Economics: The Price-Performance Curve (USD/kA-m)
In applied superconductivity, economics are governed by the metric **Cost per Kiloampere-Meter ($\text{USD}/\text{kA}\cdot\text{m}$)**:
$$\text{Metric} = \frac{\text{Tape Cost per Meter } (\text{USD/m})}{I_c\ (\text{kA}) \text{ at Specified } (T, B, \theta)}$$

```
                       REBCO PRICE-PERFORMANCE COST TRAJECTORY
       USD/kA-m (at 20K, 20T)
       250  ┼─── 2020 Baseline (USD 220/kA-m)
            │   ╲
       200  ┼────╲
            │     ╲
       150  ┼──────╲
            │       ╲
       100  ┼────────╲── 2024 Commercial Level (USD 110/kA-m)
            │         ╲
        50  ┼──────────╲─── Late 2026 Commercial Level (USD 45/kA-m)
            │            ╲
         0  ┼─────────────┴───────────┬───────────────┬───────────────►
                         2024        2026            2028 (Projected: USD 20/kA-m)
```

* **2020 Baseline:** $\text{USD }200 - 250 / \text{kA}\cdot\text{m}$ (evaluated at $20\ \text{K}, 20\ \text{T}$). At this cost, the 10,000 km of REBCO required for a SPARC-class machine represented an expenditure exceeding **USD 100 million** for raw conductor alone.
* **Late 2026 Status:** $\text{USD }40 - 50 / \text{kA}\cdot\text{m}$. Roll-to-roll automation, wide-web slit processing ($100\ \text{mm}$ wide parent substrates slit into eight $12\ \text{mm}$ tapes), and MOCVD precursor chemical recycling dropped costs by more than $75\%$.
* **2028–2030 Commercial Target:** $\text{USD }15 - 20 / \text{kA}\cdot\text{m}$. At this price level, the magnet conductor cost for a $200\ \text{MW}_{\text{e}}$ ARC commercial fusion power plant drops below **USD 25 million**, shifting fusion CapEx toward standard balance-of-plant components: cryostats, power supplies, heat exchangers, and civil foundations.

### 7.3 Supply Chain Chokepoints & Geopolitics
1. **Rare Earth Sourcing:** REBCO tape relies on heavy rare earth elements, primarily Gadolinium ($\text{Gd}_2\text{O}_3$), Yttrium ($\text{Y}_2\text{O}_3$), and Samarium ($\text{Sm}_2\text{O}_3$). China controls over $70\%$ of global rare-earth mining and $>90\%$ of separation refining capacity. Export restrictions or geopolitical sanctions represent a strategic supply vulnerability for Western fusion developers.
2. **Vacuum Deposition Capital Equipment:** MOCVD and IBAD deposition systems require high-vacuum processing chambers, multi-zone heating mandrels, and electron-beam evaporator sources manufactured by a limited set of global suppliers (Veeco Instruments, Applied Materials, ULVAC). Lead times for new reel-to-roll deposition reactors remain stretched at $18 - 24\ \text{months}$.
3. **Hastelloy C-276 Precision Foil Rolling:** The non-magnetic structural backing requires specialized precision cold-rolling down to $30\ \mu\text{m}$ thickness with surface roughness $R_a < 1\ \text{nm}$ across continuous multi-kilometer lengths. This precision rolling capacity is concentrated in a small number of specialty mills (Haynes International, Special Metals Corporation).

---

## 8. Failure Modes, Red-Team Destruction & Physics Constraints

### 8.1 Slow Normal Zone Propagation Velocity (NZPV) & Catastrophic Quench
A major failure mode in high-field HTS magnets is the **Slow Quench Hazard**. In classical Low-Temperature Superconductors ($\text{NbTi}$ or $\text{Nb}_3\text{Sn}$ at $4.2\ \text{K}$), the specific heat capacity $C_p$ of the metal lattice is extremely small ($C_p \propto T^3$). If a local point exceeds $T_c$, the local Joule dissipation ($\dot{q} = J^2 \rho$) rapidly heats adjacent conductor material. The Normal Zone Propagation Velocity (NZPV) in LTS is fast:
$$v_{\text{NZPV, LTS}} \approx 1.0 - 20.0\ \text{m/s}$$
Because the quench spreads quickly across the entire coil, the magnet's stored energy ($E_{\text{stored}} = \frac{1}{2} L I^2$) dissipates across a large volume, and the rapid voltage rise ($\Delta V \ge 100\ \text{mV}$) is readily detected by monitoring bridge circuits, triggering active energy dump resistors.

In REBCO at $20\ \text{K}$, the specific heat capacity of copper and Hastelloy is more than **two orders of magnitude higher** than at $4.2\ \text{K}$:
$$C_p(20\ \text{K}) \approx 50 - 100 \times C_p(4.2\ \text{K})$$

Consequently, the energy required to raise the conductor temperature is high, and the Normal Zone Propagation Velocity drops:
$$v_{\text{NZPV, HTS}} \approx 0.5 - 10.0\ \text{mm/s}\quad (\mathbf{1,000\times\text{ slower than LTS}})$$

```
                       THE HTS LOCALIZED HOT-SPOT QUENCH CRISIS
         Normal Zone Propagation: v_NZPV ~ 1 mm/s (Extremely Slow)
        ───────────────────────────────► ◄───────────────────────────────
       ┌───────────────────────┬───────────────┬───────────────────────┐
       │ Superconducting State │ HOT-SPOT ZONE │ Superconducting State │
       │ T = 20 K              │ T > 800 K     │ T = 20 K              │
       │ V = 0 V               │ Burn-Through  │ V = 0 V               │
       └───────────────────────┴───────────────┴───────────────────────┘
                                       ▲
                                       │ Local Joule Dissipation (q = J²·ρ)
                                       │ Inductive Voltage Rise < 1 mV (Undetected)
                                       │ Tape Delaminates / Core Melts
```

#### Catastrophic Failure Mechanism:
1. A microscopic defect or local cooling blockage initiates a normal zone over a $5\ \text{mm}$ segment.
2. Because $v_{\text{NZPV}}$ is only millimeters per second, the quench does not propagate along the coil. The entire transport current ($I_{\text{op}} = 40\ \text{kA}$) continues to crowd through the resistive silver/copper stabilizer of that localized $5\ \text{mm}$ zone.
3. The inductive voltage rise across such a short length is less than $1\ \text{mV}$, remaining hidden beneath inductive noise.
4. Within $500\ \text{milliseconds}$, the local temperature inside the defect zone spikes past $800^\circ\text{C}$, melting the solder, delaminating the REBCO thin film, and causing an explosive electrical arc driven by the gigajoule stored magnetic field ($E_{\text{stored}} > 3\ \text{GJ}$).

#### Mitigation Architecture:
* **Non-Insulated (NI) and Metal-Insulated (MI) Coils:** Eliminating conventional polyimide/Kapton electrical turn-to-turn insulation. If a local segment quenches, the current automatically bypasses the defect by traversing sideways into adjacent turns through the contact resistance, providing intrinsic self-protection without external dump triggers.
* **Fiber-Optic Distributed Sensing:** Rayleigh backscattering fiber-optic sensors embedded along the VIPER cable jacket detect millikelvin thermal anomalies in real time with sub-centimeter spatial resolution.

### 8.2 Fast Neutron Lattice Damage & Superconducting Degradation
In a commercial D-T fusion reactor, each fusion reaction produces a $14.1\ \text{MeV}$ neutron. While the molten salt blanket moderates and absorbs the vast majority of neutrons, the inner vertical leg of the Toroidal Field coil sits in direct line of sight of high neutron fluxes:
$$\Phi_n \approx 10^{17} - 10^{18}\ \text{n} \cdot \text{m}^{-2} \cdot \text{s}^{-1}$$

Collisions with high-energy neutrons cause atomic Displacements Per Atom (DPA) in the REBCO crystal lattice:
1. Fast neutrons displace copper and oxygen atoms from their equilibrium positions in the $\text{CuO}_2$ planes, creating interstitial and vacancy point defects.
2. At low fluences ($\Phi_t < 10^{21}\ \text{n/m}^2$), point defects act as additional artificial pinning centers, temporarily increasing $J_c$ by $10\% - 20\%$.
3. Above the critical damage threshold ($\Phi_{\text{crit}} \approx 3 - 5 \times 10^{22}\ \text{n/m}^2$, corresponding to $\sim 0.05 - 0.1\ \text{dpa}$):
   * Superconducting transition temperature $T_c$ drops linearly.
   * Critical current density $J_c$ drops exponentially toward zero.
   * The electroplated copper stabilizer undergoes radiation embrittlement and transmutation, elevating its Residual Resistivity Ratio (RRR) and destroying its electrical bypass capability.

#### Inner Bore Shielding Thickness Penalty:
To guarantee a 10-year magnet operational lifetime without replacement, the TF coil inner legs must be protected by a minimum shield thickness:
$$\Delta x_{\text{shield}} \ge 60 - 80\ \text{cm}$$
Composed of dense tungsten carbide ($\text{WC}$), borated water, and stainless steel. In a compact tokamak ($R_0 = 1.85\ \text{m}$), allocating $0.7\ \text{m}$ to the inner blanket and shield leaves narrow radial real estate for the central solenoid, vacuum vessel, and plasma minor radius ($a \approx 0.57\ \text{m}$), pushing structural materials to their mechanical limits.

### 8.3 Transverse Tensile Delamination & $c$-Axis Cleavage
REBCO's perovskite crystal lattice exhibits an intrinsic mechanical flaw: **weak cleavage strength along the basal $a$-$b$ plane**. The transverse peel strength (tensile stress applied perpendicular to the tape surface along the $c$-axis) is low:
$$\sigma_{\text{tensile, } c} \approx 20 - 50\ \text{MPa}$$
By contrast, its longitudinal tensile yield strength along the Hastelloy substrate exceeds $\sigma_{\text{tensile, long}} > 1,200\ \text{MPa}$.

```
                 TRANSVERSE TAPE DELAMINATION FAILURE MODE
                                  ↑ ↑ ↑ F_radial (Lorentz Force)
                ┌───────────────────────────────────────────────┐
                │ Copper Stabilizer Overlayer                   │
                ├───────────────────────────────────────────────┤
                │ Silver Passivation Layer                      │
  ═══ CRACK ═══ ├ - - - - - - - - - - - - - - - - - - - - - - - ┤ ◄── Delamination Interface
                │ REBCO Superconducting Layer (Weak c-axis)      │     (σ_peel < 30 MPa)
                ├───────────────────────────────────────────────┤
                │ Hastelloy Substrate (High Strength >1200 MPa) │
                └───────────────────────────────────────────────┘
                                  ↓ ↓ ↓
```

During rapid cooldown and continuous electromagnetic pulsing:
1. **CTE Mismatch Stresses:** Hastelloy ($\alpha \approx 13.4 \times 10^{-6}\ \text{K}^{-1}$), copper ($\alpha \approx 16.5 \times 10^{-6}\ \text{K}^{-1}$), and REBCO ($\alpha \approx 11 \times 10^{-6}\ \text{K}^{-1}$) contract at different rates from soldering temperatures ($200^\circ\text{C}$) to cryogenic operation ($20\ \text{K}$), generating internal thermal residual shear stresses.
2. **Lorentz Radial Expansion:** In non-insulated or circular coils, radial magnetic forces can pull outer turns away from inner turns. If the local out-of-plane transverse tension crosses $30\ \text{MPa}$, the REBCO thin film delaminates mechanically from the silver/buffer interface. Supercurrent transport across the delaminated gap drops to zero, triggering an immediate coil arc.

---

## 9. Founder Canon & Sovereign Compute Integration (Operator / Ultron Architecture)

### 9.1 The Terrestrial Energy Bottleneck for Autonomous Superintelligence
Under the **Software-First Capital Bridge Thesis

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│              ELASTIC INFRASTRUCTURE & PHASE 2 ENERGY THESIS CANON               │
├─────────────────────────────────────────────────────────────────────────────────┤
│ • Compute Envelope: Elastic Cloud + Multi-Cluster (+ Optional Edge Dev Tier)    │
│ • Phase 1 Software Vehicle: Path A AI Software/Infra (>60% GM -> YC -> ARR/Exit)│
│ • Phase 2+ Reinvestment Target: Physical Monopoly Vectors (Energy / Hardware)   │
│ • Energy Chokepoint: Grid Interconnect Wall (PJM Jul 22 trip, 122 GW GEV queue) │
│ • Long-Horizon Physical Target: Off-Grid SMRs & 2G-HTS Compact Fusion Cores     │
└─────────────────────────────────────────────────────────────────────────────────┘
```

The compute scaling trajectory required to support autonomous recursive superintelligence demands gigawatt-scale, localized, uninterrupted electrical power. Centralized public utility grids cannot support this scale:
* Utility interconnect approval queues stretch 5 to 8 years across major load centers.
* High-voltage transformer supply chains face 4-year lead times.
* Public grids are vulnerable to geopolitical disruption, physical sabotage, and state regulatory intervention.

Compact commercial fusion systems based on high-field REBCO magnets (or pulsed MIF direct-conversion architectures) break this bottleneck. A 200 MW modular core occupies an area smaller than an acre, requires negligible refueling volume (kilograms of deuterium per year), and can be positioned on-site, adjacent to sovereign data centers.

### 9.2 Aetherix Direct-Drive Fusion Plasma Pulse Architecture
Within the Aetherix technology vector, Founder Operator designs the **Aetherix Direct-Drive Fusion-to-Compute Interface**:
* **Direct Inductive Bus Coupling:** Rather than converting fusion energy into high-pressure steam, running a turbine, driving an AC alternator, transforming to transmission voltage, and rectifying back to DC for datacenter power distribution:
  $$\text{Classical: } \text{Fusion} \xrightarrow{\eta=0.40} \text{Steam} \to \text{Turbine} \to \text{Alternator} \to \text{HV Grid} \to \text{PDU} \to \text{DC Buck} \implies \eta_{\text{net}} \approx 33\%$$
* The Aetherix direct-drive architecture leverages pulsed FRC inductive energy extraction (Helion-style Faraday recapture), delivering direct pulsed High-Voltage Direct Current (HVDC at $\pm 10\ \text{kV}$).
* This high-voltage DC charge feeds solid-state switched-capacitor buffer banks that down-convert directly to $48\ \text{V}$ or $380\ \text{V}$ DC datacenter server busbars:
  $$\text{Aetherix Direct: } \text{Fusion Pulse} \xrightarrow{\eta_{\text{direct}}=0.88} \text{Inductive Recapture} \to \text{HVDC Switched Bus} \to \text{48V DC Rack} \implies \eta_{\text{net}} \approx \mathbf{82\%}$$

This direct interface eliminates the turbine building, condenser cooling towers, boiler feedwater chemistry loops, and electrical switchyards, reducing generation footprint by $70\%$ and total plant CapEx by $60\%$.

```
═════════════════════════════════════════════════════════════════════════════════════
          AETHERIX DIRECT-DRIVE DC FUSION-TO-COMPUTE POWER TOPOLOGY
═════════════════════════════════════════════════════════════════════════════════════
   [ Pulsed FRC Fusion Core ]
   (D-3He Magneto-Inertial Compression)
              │
              │ Faraday Back-EMF Pulse (ΔΦ/Δt)
              ▼
   [ Fast Inductive Recapture Coils ]  (η > 88% Recovery)
              │
              │ Direct ±10 kV High-Voltage DC
              ▼
   [ Supercapacitor Solid-State Buffer Bank ]
              │
              │ Steady ±1.5 kV DC Rail (Zero Steam Turbines)
              ▼
   [ Cryogenic Solid-State DC-DC Converters ]
              │
              │ 48 V / 380 V Native Datacenter Busbar
              ▼
   [ Sovereign Compute Pods: 100,000 ASI Accelerator Clusters ]
═════════════════════════════════════════════════════════════════════════════════════
```

### 9.3 Distributed Multi-Cluster & Edge Surrogate Computational Physics
To evaluate compact fusion economics without unbudgeted supercomputer burn, Ultron executes reduced-order physics models across **elastic multi-cluster cloud nodes** (using portable local developer hardware strictly as a fast prototyping tier, never a scaling limit):
1. **Dimensionally Reduced MHD Solvers:** Running spectral Galerkin 1.5D transport codes (e.g., modified ASTRA / TRANSP formulations) combined with 2D Grad-Shafranov equilibrium solvers (e.g., FreeGS) on elastic cloud compute workers.
2. **GPU-Accelerated Biot-Savart & Vectorized JAX Magnetostatics:** Computing 3D magnetic field topologies and Lorentz force tensors across 10,000 turns of non-planar REBCO tapes using vectorized JAX kernels scaled across cloud GPU nodes (with compact 4 GB reduced-order previews available on portable dev workstations).
3. **Automated REBCO Global Supply Metrology:** Web-scraping and trade-flow monitoring agents tracking patent filings, MOCVD precursor shipments, and corporate CapEx expansions across Fujikura, SuperPower, and Shanghai Superconductor, identifying market timing windows for conductor supply agreements.

---

## 10. Quantitative Synthesis & Master Parameter Table

The following master parameter matrix synthesizes late-2026 technical specifications across leading magnetic confinement and pulsed MIF fusion platforms, benchmarked against ITER.

| Parameter | CFS SPARC | CFS ARC (Commercial) | Helion Polaris | Type One Infinity One | Tokamak Energy ST-E1 | ITER (Reference Baseline) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Concept / Geometry** | Compact High-Field Tokamak | Commercial Tokamak | Pulsed MIF (FRC Compression) | Optimized 3D Stellarator | Compact Spherical Tokamak | Monolithic Low-Field Tokamak |
| **Conductor Technology** | 2G-HTS (REBCO Tape) | 2G-HTS (REBCO Tape) | High-Voltage Litz / HTS Hybrid | 3D Non-Planar 2G-HTS | 2G-HTS (REBCO) | LTS ($\text{Nb}_3\text{Sn}$ / $\text{NbTi}$) |
| **Magnet Operating Temp**| $15 - 20\ \text{K}$ | $15 - 20\ \text{K}$ | Ambient / $77\ \text{K}$ Pre-cool | $15 - 20\ \text{K}$ | $20\ \text{K}$ | $4.2\ \text{K}$ (Liquid Helium) |
| **Peak Field on Coil ($B_{\text{peak}}$)**| **$20.5\ \text{Tesla}$** | $20.0\ \text{Tesla}$ | $12 - 15\ \text{Tesla}$ (Pulsed) | $14.0\ \text{Tesla}$ | $18.0\ \text{Tesla}$ | $11.8\ \text{Tesla}$ |
| **On-Axis Field ($B_0$)** | $12.2\ \text{Tesla}$ | $10.5\ \text{Tesla}$ | N/A (Linear Solenoid) | $3.5\ \text{Tesla}$ | $5.0\ \text{Tesla}$ | $5.3\ \text{Tesla}$ |
| **Major Radius ($R_0$)** | $1.85\ \text{m}$ | $3.30\ \text{m}$ | $0.6\ \text{m}$ (Compression Bore)| $2.50\ \text{m}$ | $1.60\ \text{m}$ | $6.20\ \text{m}$ |
| **Minor Radius ($a$)** | $0.57\ \text{m}$ | $1.10\ \text{m}$ | $0.25\ \text{m}$ (Compressed)| $0.35\ \text{m}$ | $0.90\ \text{m}$ | $2.00\ \text{m}$ |
| **Plasma Volume ($V$)** | **$\approx 30\ \text{m}^3$** | $\approx 140\ \text{m}^3$ | $\approx 0.15\ \text{m}^3$ | $\approx 12\ \text{m}^3$ | $\approx 25\ \text{m}^3$ | **$\approx 840\ \text{m}^3$** |
| **Plasma Current ($I_p$)** | $8.7\ \text{MA}$ | $12.5\ \text{MA}$ | N/A ($I_{\text{diamagnetic}}$) | **$0.0\ \text{MA}$ (Disruption-Free)**| $4.5\ \text{MA}$ | $15.0\ \text{MA}$ |
| **Primary Fuel Cycle** | Deuterium-Tritium (D-T) | Deuterium-Tritium (D-T) | Deuterium-Helium-3 ($D-^3\text{He}$) | Deuterium-Tritium (D-T) | Deuterium-Tritium (D-T) | Deuterium-Tritium (D-T) |
| **Tritium Breeding Blanket**| None (Adiabatic test) | Liquid FLiBe ($\text{TBR} \approx 1.15$)| In-Situ $D-D$ Breeding | Solid Ceramic / FLiBe | Liquid Lithium / Ceramic | Solid Test Modules Only |
| **Energy Conversion Mode**| None (Thermal heat dump)| Supercritical $\text{CO}_2$ Brayton | **Direct Inductive Faraday** | Steam / s$\text{CO}_2$ Turbine | Steam / s$\text{CO}_2$ Turbine | None (Research facility) |
| **Net Fusion Gain ($Q$)**| **$Q \approx 9 - 11$** | $Q_{\text{eng}} \approx 3 - 5$ | $Q_{\text{eng}} > 1$ (Pulse Target)| $Q \approx 5 - 10$ | $Q \approx 5 - 8$ | $Q = 10$ (Design target) |
| **Thermal Power Output** | $140\ \text{MW}_{\text{th}}$ | $460\ \text{MW}_{\text{th}}$ | $50\ \text{MW}_{\text{th}}$ (Equivalent) | $50\ \text{MW}_{\text{th}}$ | $200\ \text{MW}_{\text{th}}$ | $500\ \text{MW}_{\text{th}}$ |
| **Net Electrical Output**| $0\ \text{MW}_{\text{e}}$ | **$200\ \text{MW}_{\text{e}}$** | **$50\ \text{MW}_{\text{e}}$ (Direct)** | $0\ \text{MW}_{\text{e}}$ (Prototype) | $50 - 100\ \text{MW}_{\text{e}}$ | $-120\ \text{MW}_{\text{e}}$ (Parasitic) |
| **Primary Structural Hazard**| Hoop stress $>750\ \text{MPa}$ | High neutron DPA on inner leg | Fast flux coil breakdown | 3D non-planar stress shear | Tight center-post radiation | Monolithic size & cryo losses |
| **Status (Late 2026)** | Assembly in cryostat | Site evaluation (Virginia) | Polaris D-T validation complete| Groundbreaking preparations | Demo4 HTS coil validation | Assembly delays; re-baselined |

---

## 11. Strategic Synthesis & Roadmap to First Power (2027–2032)

```
═════════════════════════════════════════════════════════════════════════════════════
                 COMMERCIAL FUSION TIMELINE TO GRID/OFF-GRID POWER
═════════════════════════════════════════════════════════════════════════════════════
 2026 (Current)   • CFS completes SPARC 20T TF magnet installation in Devens, MA.
                  • Helion Polaris validates 150M °C D-T pulses; begins D-3He compression.
                  • Global REBCO industrialization surpasses 10,000 km/year.
─────────────────────────────────────────────────────────────────────────────────
 2027             • CFS SPARC achieves First Plasma; initiates ICRF auxiliary heating.
                  • Helion begins commissioning Orion commercial generation unit (Microsoft PPA).
                  • Type One Energy breaks ground on Infinity One stellarator at TVA Bull Run.
                  • REBCO tape cost falls below USD 35/kA-m; Chinese capacity reaches 15,000 km/yr.
─────────────────────────────────────────────────────────────────────────────────
 2028             • SPARC operates D-T campaign, targeting Q > 10 (Net Energy Gain).
                  • Tokamak Energy initiates ST80-HTS high-field spherical prototype assembly.
                  • First sovereign datacenter off-grid fusion pilot project formally contracted.
─────────────────────────────────────────────────────────────────────────────────
 2029–2030        • Helion Orion targets first grid/datacenter electricity (50 MWe D-3He).
                  • Type One Infinity One advances steady-state disruption-free HTS plasma.
                  • Construction advances on CFS ARC commercial fusion plant in Virginia.
─────────────────────────────────────────────────────────────────────────────────
 2031–2032        • Commercial deployment epoch: Multi-module compact fusion cores deployed
                    for off-grid sovereign AI compute pods and industrial electrification.
═════════════════════════════════════════════════════════════════════════════════════
```

### Strategic Conclusions:
1. **The Physical Scale Law is Decided:** Low-temperature superconducting fusion machines are obsolete for commercial power. High-field 2G-HTS REBCO conductors have won the architectural battle, shrinking reactors by $40\times$ in volume and shifting the engineering bottleneck from pure plasma physics to precision solid-state metallurgy, mechanical casing mechanics, quench detection, and divertor heat exhaust.
2. **Dual Technical Path Divergence:**
   * **The Thermal Steady-State Path (CFS Tokamak / Type One Stellarator):** Proven magnetic confinement scaling operating on D-T fuel with liquid FLiBe/lithium blankets driving supercritical $\text{CO}_2$ steam cycles. Robust physics with high engineering maturity, but saddled with balance-of-plant turbine infrastructure and neutron irradiation shielding challenges.
   * **The Direct Inductive Pulsed Path (Helion FRC):** Higher physical risk in reaching stable D-$^3\text{He}$ ignition, but offers high capital efficiency by eliminating the steam plant entirely via Faraday inductive energy recapture directly into high-voltage DC busbars.
3. **Founder Monopoly Positioning:** Under the **Software-First Capital Bridge Thesis.

---

## November–December 2026 Verified Update

Reconciling `REPORT_109` against verified external telemetry and energy developments through **December 1, 2026**:

* **Helion Polaris Milestones & Series G Financing `[L]`:** Helion Energy confirmed **Polaris** operational milestones—achieving 150 million °C D-T plasma temperatures alongside D-$^3\text{He}$ pulsing progress and USD 465M Series G backing toward Orion commercial delivery ([Helion Newsroom](https://www.helionenergy.com/newsroom/helion-achieves-new-fusion-energy-milestones); [Helion Home](https://www.helionenergy.com/)).
* **Formal Verification AI Enters Tokamak Control Software `[V]`:** On October 28, 2026, **Harmonic AI** expanded its **Aristotle** formal verification model from Lean 4 pure math into **C, Rust, and Verilog**, explicitly assisting the **DIII-D National Fusion Facility** in rebuilding and formally verifying tokamak reactor-control software ([ET CIO, 2026-10-28](https://cio.economictimes.indiatimes.com/news/artificial-intelligence/harmonic-ai-expands-aristotle-model-for-software-and-chip-design-verification/135249646); [Harmonic AI](https://www.harmonic.fun/about/)).
* **Near-Term AI Power Bridge Goes to Nuclear Restarts, HALEU & Gas Backlogs `[V]`:** While compact fusion plants remain pre-2029 commercial delivery, near-term AI gigawatt hunger shifted decisively toward fission uprates and turbines: **Google + Constellation** signed an **890 MW** nuclear uprate PPA (Oct 6) (`[L]`, [Constellation IR](https://investors.constellationenergy.com/news-releases/news-release-details/google-and-constellation-announce-landmark-agreement-bring-890)), **Meta** funded Oklo's USD 35M Centrus **HALEU** prepayment via escrow (Nov 11–12) ([Centrus PR, Nov 2026](https://investors.centrusenergy.com/static-files/fc33a309-c76e-48ed-9b1f-2c868ad704d1)), **GE Vernova** hit a **122 GW** gas turbine backlog/reservation wall ([Turbomachinery Mag, 2026-10-29](https://www.turbomachinerymag.com/view/ge-vernova-q3-2026-gas-power-backlog-122-gw-trench-acquisition)), and **PJM** filed Nov 16 **Fast Energization / Ride-Through** after July 22's ~4,000 MW Northern Virginia fault trip ([PJM Inside Lines, 2026-11-16](https://insidelines.pjm.com/pjm-proposal-would-cut-interconnection-process-time-in-half/)).

## Cross-Domain Patterns & Anomalies

1. **Software Verification Bridges Straight Into Plasma Control `[V]`:** Formal verification models (`Harmonic Aristotle` expanding to C/Rust/Verilog and assisting DIII-D reactor control) represent an immediate, capital-light software wedge into fusion engineering years before commercial D-T/D-$^3\text{He}$ electrons flow.
2. **2027–2029 Energy Scarcity Forces Credit-Wrapped Fission Before Fusion Arrives `[V]`:** Fusion remains a 2028+ net-energy / 2030s baseload asset, leaving hyperscalers fighting over a 122 GW gas turbine backlog, <5 MT/yr Western HALEU enrichment, and NY/WI/GA zoning moratoriums in 2026–2028.

## Calibrated Predictions & Falsification Ledger

| Claim | Probability (%) | Resolution Date | Measurable Falsification Trigger | Evidence Tag |
| :--- | :--- | :--- | :--- | :--- |
| CFS SPARC achieves magnetic confinement First Plasma operations (initial plasma shots prior to full Q>10 D-T power gain) before end of 2028. | 68% | 2028-12-31 | CFS fails to achieve documented first plasma in SPARC at Devens, MA by Dec 31, 2028. | `[S]` (anchored on `[L]` 2026 SPARC TF magnet assembly) |
| Neither CFS (D-T) nor Helion (D-$^3\text{He}$ Orion) exports net positive electricity (>=1 MWe sustained over >24h) onto a commercial grid or hyperscaler data center by Dec 31, 2028. | 84% | 2028-12-31 | Any private fusion company exports >=1 MWe continuous net-positive electricity to a utility grid or customer datacenter for 24h before Dec 31, 2028. | `[S]` (anchored on `[L]` Helion Polaris & Q>10 timelines) |
| Commercial REBCO 2G-HTS tape pricing (20K, 20T) drops below USD 35/kA-m on volume contracts above 1,000 km/yr as AI/fusion orders compound. | 65% | 2028-12-31 | Documented commercial 1,000+ km REBCO volume contracts remain >= USD 40/kA-m through Dec 31, 2028. | `[S]` (anchored on industrial MOCVD scaling trajectory) |
| Formal verification tooling (Lean 4 / C / Rust / Verilog automated theorem provers like Aristotle/Fable descendants) becomes adopted in >=3 national fusion or nuclear reactor control software pipelines. | 71% | 2028-06-30 | Fewer than 3 public national-lab fusion or licensed SMR/nuclear control teams adopt LLM+formal-verifier safety tooling by Jun 30, 2028. | `[S]` (anchored on `[V]` Harmonic Aristotle at DIII-D, Oct 2026) |

---

*End of Report 109. Reconciled and updated December 1, 2026.*
