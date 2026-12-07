# The State of Quantum Computing & Post-Quantum Cryptography (September 2026 Baseline; Dec 2026 Update)
## Error Correction Engineering Reality, Modality Shootouts, and the Federal Cryptographic Migration

**Author:** Future OS Frontier Research  
**Date:** September 2026 Baseline — Reconciled & Updated: December 1, 2026  
**Classification:** Deep Technical & Strategic Intelligence Report (REPORT 19)  
**Status:** Canonical Foundation  

---

## Executive Summary: The Threshold Crossing

By its September 2026 baseline (updated below through December 1, 2026), the quantum information science ecosystem crossed a monumental historical inflection point: the decisive transition from the **Noisy Intermediate-Scale Quantum (NISQ)** era to the era of **Fault-Tolerant Quantum Computing (FTQC) with demonstrable error suppression**. For three decades, quantum computing was plagued by the theoretical specter that adding physical qubits to an error-correcting lattice would inject more environmental noise than the error-correcting code could suppress. That dilemma has now been resolved experimentally.

Leading the superconducting front, **Google Quantum AI’s Willow processor (105 physical superconducting qubits)** has conclusively demonstrated **exponential error suppression below the surface code threshold**, proving that increasing the code distance ($d=3 \rightarrow d=5 \rightarrow d=7$) cuts the logical error rate by a factor of approximately two per scaling step. Concurrently, in trapped-ion architectures, **Quantinuum’s System Model H2**, operating in conjunction with **Microsoft’s Qubit Virtualization System**, has achieved **48+ verified fault-tolerant logical qubits** with two-qubit gate fidelities exceeding **99.914%** and logical error rates **800 times lower than the underlying physical baseline**. In silicon photonics, **PsiQuantum** has accelerated construction of commercial-scale facilities in Brisbane, Australia, and Chicago, Illinois, backed by over **USD 1.4 Billion in sovereign and state capital**, taping out 300mm wafer runs at GlobalFoundries to bypass cryogenic dilution ceilings entirely.

Simultaneously, the global cryptographic landscape is undergoing its most radical transformation in fifty years. With the National Institute of Standards and Technology (NIST) finalizing the foundational post-quantum cryptography standards—**FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), and FIPS 205 (SLH-DSA)**—the clock is ticking toward strict federal deadlines. Under the NSA’s **Commercial National Security Algorithm Suite 2.0 (CNSA 2.0)**, all national security systems must support and prefer quantum-resistant algorithms by **2030**, reaching mandatory full migration by **2033** to neutralize the existential threat of adversary **"Harvest Now, Decrypt Later" (HNDL)** intelligence campaigns.

This intelligence report evaluates the September 2026 baseline and November–December 2026 verified updates across quantum error correction engineering, the modality shootout across competing physical substrates, and systemic post-quantum cryptographic migration across enterprise and sovereign defense networks.

---

## 1. Quantum Error Correction (QEC): The Engineering Reality

```text
The Surface Code Scaling Breakthrough (Google Willow)
┌─────────────────────────────────────────────────────────────────────────────────┐
│ Code Distance Scaling vs. Logical Error Rate (Below-Threshold Operation)       │
├──────────────────────────┬──────────────────────────┬───────────────────────────┤
│ Distance-3 Surface Code  │ Distance-5 Surface Code  │ Distance-7 Surface Code   │
│ • Lattice: 17 Qubits     │ • Lattice: 49 Qubits     │ • Lattice: 105 Qubits     │
│ • Suppresses 1 error     │ • Suppresses 2 errors    │ • Suppresses 3 errors     │
│ • Logical Error: ~1.2%   │ • Logical Error: ~0.61%  │ • Logical Error: ~0.31%   │
├──────────────────────────┴──────────────────────────┴───────────────────────────┤
│ Result: Logical Error Rate drops exponentially with physical qubit overhead!    │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### The Below-Threshold Milestone: Google Willow
For three decades, the central open question in quantum computing was whether a physical quantum processor could operate below the theoretical fault-tolerance threshold ($p < p_{th} \approx 1\%$). Above this threshold, adding more physical qubits to an error-correcting lattice increases the overall system error rate because the physical components introduce more noise than the code can extract.

In December 2024, Google Quantum AI unveiled **Willow**, a 105-qubit superconducting processor that decisively settled this question:
- **Exponential Error Suppression:** Willow demonstrated that as the surface code lattice scale increases from distance $d=3$ (17 physical qubits) to $d=5$ (49 physical qubits) to $d=7$ (105 physical qubits), the logical error rate decreases monotonically. Each increment in code distance suppresses the logical error rate by a factor of approximately **two** ($2\times$).
- **Beyond-Breakeven Operation:** Willow achieved the "beyond breakeven" operational regime, where the coherent lifetime of the encoded logical qubit exceeds that of any constituent physical qubit in the array.
- **Real-Time Syndrome Decoding:** Willow demonstrated real-time error decoding at microsecond clock intervals, measuring stabilizer operators ($X$ and $Z$ parity checks) continuously without collapsing the quantum superposition of the encoded data qubits.
- **Random Circuit Sampling (RCS) Benchmark:** Running an RCS benchmark, Willow executed a computational sequence in **under 5 minutes** that would require approximately **$10^{25}$ years (10 septillion years)** on the world's most powerful classical exascale supercomputers (e.g., Frontier, Aurora).

### The Physical-to-Logical Overhead Problem
While Willow proves that surface-code error correction works physically, the **physical-to-logical qubit overhead** remains a primary industrial engineering challenge:
- **Surface Code Overhead:** Standard planar surface codes with local nearest-neighbor 2D coupling require between **1,000 and 10,000 physical qubits per fault-tolerant logical qubit** to achieve the $10^{-12}$ to $10^{-15}$ logical error rates necessary to execute Shor's algorithm on RSA-2048.
- **Quantum Low-Density Parity-Check (qLDPC) Codes:** To break free from this 1,000:1 overhead trap, academic and commercial labs (IBM, QuEra, Harvard) are developing **qLDPC codes**. By introducing non-local long-range interconnects between qubits, qLDPC codes allow multiple logical qubits to be encoded into a single block of physical qubits, slashing overhead by **10x to 50x** (requiring only 20 to 100 physical qubits per logical qubit). However, qLDPC requires multi-layer 3D superconducting routing or optical reconfigurability, which introduces severe fabrication complexity.

---

## 2. Modality Shootout: The Architectural Battle for Dominance

Five primary physical modalities are competing to scale from dozens of logical qubits to millions of fault-tolerant operations. Each modality embodies distinct physical trade-offs across gate speed, physical fidelity, operating temperature, and interconnect scalability.

```text
Quantum Hardware Modality Trade-Off Landscape
┌────────────────────┬───────────────┬────────────────┬────────────────┬────────────────┐
│ Modality           │ 2-Qubit Gate  │ Gate Execution │ Operating      │ Scalability    │
│                    │ Fidelity      │ Speed          │ Temperature    │ Mechanism      │
├────────────────────┼───────────────┼────────────────┼────────────────┼────────────────┤
│ Superconducting    │ 99.5% - 99.8% │ Fast (~20-50ns)│ ~10-15 mK      │ Modular Cryo   │
│ (Google, IBM)      │               │                │ (Dilution Fr.) │ Cables / Waveg.│
├────────────────────┼───────────────┼────────────────┼────────────────┼────────────────┤
│ Trapped Ion        │ 99.9% - 99.95%│ Slow (~10-100µs│ Room Temp / 4K │ QCCD Shuttling │
│ (Quantinuum, IonQ) │               │ (Laser pulses) │ (Ultra-Vacuum) │ Photonic Links │
├────────────────────┼───────────────┼────────────────┼────────────────┼────────────────┤
│ Silicon Photonics  │ N/A (Fusion / │ Ultra-Fast     │ ~2-4 Kelvin    │ 300mm Fab CMOS │
│ (PsiQuantum)       │ Measurement)  │ (Picoseconds)  │ (SNSPD Detect.)│ Fiber Routing  │
├────────────────────┼───────────────┼────────────────┼────────────────┼────────────────┤
│ Neutral Atoms      │ 99.0% - 99.5% │ Medium (~1-5µs)│ Micro-Kelvin   │ 2D/3D Optical  │
│ (QuEra, Pasqal)    │               │ (Rydberg)      │ (Laser Tweez.) │ Tweezer Arrays │
├────────────────────┼───────────────┼────────────────┼────────────────┼────────────────┤
│ Topological        │ Theoretical   │ Medium (~100ns)│ ~20 mK         │ Braiding Nano- │
│ (Microsoft)        │ High Protection│ (Braiding)    │ (Cryogenic)    │ wire Networks  │
└────────────────────┴───────────────┴────────────────┴────────────────┴────────────────┘
```

### A. Superconducting Transmons: Google Quantum AI & IBM Quantum
Superconducting quantum processors leverage macroscopic artificial atoms formed by superconducting LC resonators interrupted by non-linear Josephson junctions:
- **IBM Quantum Strategy:** IBM has pivoted its roadmap toward modular, utility-scale architectures:
  - **Condor (1,121 physical qubits):** Proved that monolithic superconducting dies with >1,000 qubits could be fabricated and cooled inside a single cryostat, but suffered from high frequency crowding, two-level system (TLS) dielectric defects, and microwave crosstalk.
  - **Heron (133 physical qubits):** The commercial workhorse of IBM Quantum System Two. Heron introduces tunable couplers and multi-layer bump bonding, achieving a **5x error reduction** over Eagle, with two-qubit gate fidelities exceeding 99.7%.
  - **Quantum System Two:** A modular cryogenic computing node uniting multiple Heron/Flamingo processors inside hexagonal dilution cryostats interconnected via cryogenic microwave coaxial and waveguide links.
- **The Dilution Refrigerator Thermal Wall:** The fundamental physical bottleneck of superconducting circuits is thermodynamics. Dilution refrigerators provide only **15 to 30 microwatts of cooling power at their 10 mK base stage**. Each coaxial control line running from room-temperature electronics down to the mixing chamber introduces conductive and radiative thermal dissipation. Scaling to 100,000+ physical transmon qubits requires thousands of cables, threatening to thermally saturate the cryostats. Industry leaders are attempting to mitigate this by developing cryogenic CMOS control ASICs (operating at 4K) and multi-core optical fiber feeds.

### B. Trapped Ions: Quantinuum & IonQ
Trapped-ion systems isolate individual ionized atoms (Ytterbium-171 or Barium-137) in ultra-high vacuum chambers using radiofrequency Paul traps:
- **Naturally Identical Qubits:** Unlike human-fabricated superconducting circuits—where every qubit has microscopic geometric variations—every atom of $^{171}\text{Yb}^+$ is identical by quantum mechanics, resulting in zero intrinsic manufacturing variability.
- **Quantinuum System Model H2 & Microsoft QEC:**
  - Quantinuum employs the **Quantum Charged Coupled Device (QCCD)** architecture, shuttling individual ions between storage, interaction, and readout zones.
  - Integrating **Microsoft’s Qubit Virtualization System** with H2, the team demonstrated **48 reliable logical qubits** operating with two-qubit gate fidelities of **99.914%**, executing end-to-end quantum chemistry simulations where the logical circuits achieved error rates **800 times lower than physical hardware**.
- **IonQ Tempo & Algorithmic Qubit (#AQ) Scaling:**
  - IonQ’s **Tempo** platform features 100 physical barium ions, achieving an algorithmic qubit score of **#AQ 64**.
  - IonQ’s commercial strategy relies on barium ions (which operate at visible laser wavelengths rather than UV), enabling the use of standard fiber optics and commercial telecommunications modulators, with an aggressive roadmap targeting modular photonic links to connect multiple QPUs into an 80,000 logical qubit datacenter array by 2030.
- **The Speed Bottleneck:** The critical liability of trapped ions is execution latency. While superconducting gates execute in **20 to 50 nanoseconds**, trapped-ion laser gates and mechanical ion shuttling require **10 to 100 microseconds**—making trapped ions approximately **1,000 times slower**.

### C. Silicon Photonics: PsiQuantum
PsiQuantum has adopted an uncompromising, contrarian strategy: bypass NISQ machines entirely and construct only utility-scale, fault-tolerant million-qubit systems:
- **Semiconductor Foundry Integration:** PsiQuantum manufactures its photonic quantum chips on standard 300mm wafer lines at **GlobalFoundries (Malta, NY and Dresden, Germany)**. By leveraging existing semiconductor photolithography and wafer-scale manufacturing, PsiQuantum avoids custom boutique cleanrooms.
- **Fusion-Based Quantum Computing (FBQC):** Information is encoded in single photons traversing silicon nitride waveguides. Computation is performed not via complex multi-qubit physical gates, but by generating small entangled resource states and fusing them via measurement using beam-splitters and single-photon detectors.
- **Sovereign Capital War Chest:** Backed by **AUD 620 Million (USD 410M) from the Australian Federal and Queensland governments** to build a commercial quantum facility at Brisbane Airport, alongside **USD 500 Million from the State of Illinois** for a quantum utility campus in Chicago, PsiQuantum has secured over **USD 1.4 Billion in dedicated capital**.
- **Cryogenic Realities:** While photons travel at room temperature, high-efficiency detection requires **Superconducting Nanowire Single-Photon Detectors (SNSPDs)**, which must be cooled to ~2 to 4 Kelvin. However, cooling at 4K provides **watts** of cooling power—orders of magnitude more forgiving than the 10 mK dilution fridges required by superconducting transmons.

### D. Neutral Atom Arrays: QuEra Computing & Pasqal
Neutral atom systems trap hundreds to thousands of uncharged atoms (Rubidium, Cesium, Strontium) in 2D and 3D optical tweezer arrays created by spatial light modulators:
- **Extreme Physical Density:** Optical tweezers can hold thousands of individual atoms spaced just a few micrometers apart in a millimeter-sized vacuum cell.
- **Rydberg State Interactions:** When illuminated with resonant laser pulses, atoms are excited into high-principal-quantum-number **Rydberg states**, creating massive dipole moments that induce the **Rydberg blockade effect**, enabling high-speed multi-qubit entangling gates.
- **Dynamic Reconfigurability:** Optical tweezers can physically shuttle atoms mid-circuit without losing quantum coherence, enabling non-local interactions ideal for implementing low-overhead qLDPC error-correcting codes. QuEra (in collaboration with Harvard and MIT) has demonstrated transverse logical entangling gates on dozens of logical qubits.

### E. Topological Quantum Computing: Microsoft
Microsoft continues to pursue the highest-risk, highest-reward path: constructing **topologically protected Majorana Zero Modes (MZMs)**:
- **Physical Concept:** Storing quantum information non-locally across paired zero-energy quasiparticle states localized at the ends of semiconductor-superconductor nanowires (Indium Arsenide / Aluminum).
- **Inherent Hardware Protection:** Information is encoded in the parity of non-Abelian anyons. Local thermal fluctuations, charge noise, and magnetic perturbations cannot flip the qubit state because the quantum information is distributed non-locally. Logical gate operations are performed by braiding anyons in 2D space.
- **Current Status:** While Microsoft has experimentally verified topological phase transitions and conductance quantization, braiding demonstrations and scalable multi-qubit topological circuits remain in the foundational R&D phase (TRL 4).

---

## 3. Post-Quantum Cryptography (PQC) & Federal Migration

While quantum computers are being engineered to unlock revolutionary advances in materials and drug discovery, their emergence presents an immediate existential threat to global cryptographic security: **the total collapse of public-key cryptography**.

```text
The Shor's Algorithm Threat to Public-Key Cryptography
┌──────────────────────────────────────┬──────────────────────────────────────┐
│ Classical Asymmetric Algorithms      │ Impact of Fault-Tolerant Quantum     │
│ (Vulnerable to Quantum Decryption)   │ Computing (Shor's Algorithm)         │
├──────────────────────────────────────┼──────────────────────────────────────┤
│ • RSA-2048 / RSA-4096 (Factoring)    │ ❌ TOTAL COLLAPSE (Polynomial Time)  │
│ • ECDSA / P-256 / P-384 (Elliptic)   │ ❌ TOTAL COLLAPSE (Polynomial Time)  │
│ • ECDH (Diffie-Hellman Key Exchange) │ ❌ TOTAL COLLAPSE (Polynomial Time)  │
├──────────────────────────────────────┼──────────────────────────────────────┤
│ Classical Symmetric Algorithms       │ Impact of Fault-Tolerant Quantum     │
│ (Resistant via Key Doubling)         │ Computing (Grover's Algorithm)       │
├──────────────────────────────────────┼──────────────────────────────────────┤
│ • AES-128                            │ ⚠️ Security halved to 64-bit level   │
│ • AES-256                            │ ✅ SECURE (Provides 128-bit security) │
│ • SHA-256 / SHA-384 / SHA-3          │ ✅ SECURE (Provides 128+ bit security)│
└──────────────────────────────────────┴──────────────────────────────────────┘
```

### The "Harvest Now, Decrypt Later" (HNDL) Reality
Hostile foreign intelligence services and non-state actors are actively intercepting and archiving petabytes of encrypted sovereign diplomatic communications, classified defense telemetry, commercial intellectual property, and critical infrastructure traffic. Even though current quantum hardware cannot crack RSA-2048, adversaries anticipate that **fault-tolerant quantum decryption will be operational in the 2030s**. Any encrypted asset with a confidentiality lifespan exceeding 10 to 15 years is already compromised if protected only by legacy RSA/ECC.

### NIST Finalized PQC Standards (August 2024 / Validated 2026)
In August 2024, NIST officially published its first three finalized Federal Information Processing Standards (FIPS), establishing the definitive post-quantum algorithms for global commercial and governmental deployment:

1. **FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM)**
   - *Original Algorithm:* CRYSTALS-Kyber.
   - *Mathematical Foundation:* Module Learning with Errors (M-LWE) over polynomial rings.
   - *Primary Application:* Secure symmetric key establishment across public networks (replacing ECDH and RSA key exchange).
   - *Parameter Sets:* ML-KEM-512 (NIST Level 1), ML-KEM-768 (NIST Level 3, the universal commercial standard), and ML-KEM-1024 (NIST Level 5, high-security defense standard).

2. **FIPS 204: Module-Lattice-Based Digital Signature Algorithm (ML-DSA)**
   - *Original Algorithm:* CRYSTALS-Dilithium.
   - *Mathematical Foundation:* Module Learning with Errors and Short Integer Solution (SIS) problems.
   - *Primary Application:* General-purpose digital authentication, PKI certificates, and software code signing (replacing RSA signatures and ECDSA).
   - *Parameter Sets:* ML-DSA-44, ML-DSA-65 (primary workhorse), ML-DSA-87.

3. **FIPS 205: Stateless Hash-Based Digital Signature Algorithm (SLH-DSA)**
   - *Original Algorithm:* SPHINCS+.
   - *Mathematical Foundation:* Cryptographic hash functions (SHA-256, SHAKE-256) organized in hypertree structures (XMSS/WOTS+).
   - *Primary Application:* Conservative backup digital signature standard. Because it relies exclusively on the collision resistance of standard hash functions rather than lattice mathematics, SLH-DSA serves as a failsafe if structural mathematical vulnerabilities are ever discovered in lattice theory.

4. **FIPS 206: Fast-Fourier Lattice-Based Digital Signature (FN-DSA)**
   - *Original Algorithm:* Falcon.
   - *Mathematical Foundation:* NTRU lattices using trapdoor fast Fourier orthogonalization.
   - *Primary Application:* Constrained bandwidth environments requiring ultra-compact signature sizes.

### Federal and Defense Migration Timelines (CNSA 2.0 Mandates)
The migration to post-quantum cryptography is backed by strict executive and statutory deadlines established by the White House (National Security Memorandum 10 - NSM-10) and the National Security Agency:

```text
United States Federal Cryptographic Migration Milestones
┌─────────────────────────────────────────────────────────────────────────────────┐
│ Commercial National Security Algorithm Suite 2.0 (CNSA 2.0) Timeline           │
├─────────────┬───────────────────────────────────────────────────────────────────┤
│ 2025 - 2026 │ • Mandatory agency-wide cryptographic inventory and risk mapping   │
│             │ • Software and firmware updates must support CNSA 2.0 algorithms  │
│             │ • Web browsers / cloud gateways deploy hybrid classical+PQC modes │
├─────────────┼───────────────────────────────────────────────────────────────────┤
│ Dec 31 2030 │ • MANDATORY: Federal key establishment must support/prefer ML-KEM │
│             │ • Legacy RSA/ECC deprecated for all new software/hardware builds  │
├─────────────┼───────────────────────────────────────────────────────────────────┤
│ Dec 31 2031 │ • MANDATORY: All federal digital signatures must utilize ML-DSA   │
├─────────────┼───────────────────────────────────────────────────────────────────┤
│ 2033        │ • MANDATORY: Full migration across all National Security Systems  │
│             │ • All legacy algorithms disallowed for national security data     │
├─────────────┼───────────────────────────────────────────────────────────────────┤
│ 2035        │ • Complete global disallowance of legacy RSA/ECC across civilian  │
│             │   government and regulated financial infrastructure               │
└─────────────┴───────────────────────────────────────────────────────────────────┘
```

### Engineering Challenges in PQC Deployment
Migrating from classical to post-quantum cryptography is not a simple drop-in software update; it alters network packet sizes and memory footprints:
- **Ciphertext and Key Expansion:**
  - Standard ECC P-256 public keys are **32 bytes**, and ciphertexts are **64 bytes**.
  - In contrast, ML-KEM-768 public keys are **1,184 bytes**, and ciphertexts are **1,088 bytes**.
  - Digital signatures expand even more dramatically: ML-DSA-65 signatures are **3,309 bytes** (compared to 64 bytes for ECDSA).
- **Network MTU Fragmentation:** In TLS handshake handshakes, transmitting large post-quantum public keys and digital certificate chains frequently exceeds the standard Maximum Transmission Unit (MTU) of **1,500 bytes**, forcing IP packet fragmentation. This can introduce latency spikes, packet drops, and break legacy middleboxes and firewalls.
- **Hardware Acceleration:** To prevent server CPUs from bottlenecking during massive TLS connection handshakes, semiconductor vendors are integrating dedicated hardware accelerators for the **Number Theoretic Transform (NTT)**—the core polynomial multiplication operation underpinning lattice cryptography—into smartNICs and server processors.

---

## 4. Quantum Resource Sizing: The Shor’s Horizon for RSA-2048

To accurately evaluate when classical public-key cryptography will fail, algorithm optimizations must be coupled with physical error correction models:

```text
Physical Qubit Requirements to Break RSA-2048 (Factoring 2048-Bit Integers)
┌────────────────────────┬─────────────────────┬──────────────────┬──────────────┐
│ Benchmark Paper        │ Algorithm Approach  │ Logical Qubits   │ Physical QCs │
├────────────────────────┼─────────────────────┼──────────────────┼──────────────┤
│ Shor (1994, Baseline)  │ Standard Modular    │ ~4,096 Logical   │ ~1 Billion   │
│                        │ Exponentiation      │                  │ (NISQ Noise) │
├────────────────────────┼─────────────────────┼──────────────────┼──────────────┤
│ Fowler et al. (2012)   │ Surface Code        │ ~4,096 Logical   │ ~20 Million  │
│                        │ Standard Compilation│                  │ (10^-3 noise)│
├────────────────────────┼─────────────────────┼──────────────────┼──────────────┤
│ Gidney & Ekerå (2021)  │ Windowed Arithmetic │ 4,098 Logical    │ ~20 Million  │
│                        │ & Adder Optimization│ (Run time: ~8h)  │ (Surface)    │
├────────────────────────┼─────────────────────┼──────────────────┼──────────────┤
│ Modern qLDPC Optim.   │ Non-Local Intercon. │ ~4,000 Logical   │ ~100k - 500k │
│ (Theoretical 2026)     │ Block Architecture  │ (Run time: ~4h)  │ (Advanced)   │
└────────────────────────┴─────────────────────┴──────────────────┴──────────────┘
```

The Gidney-Ekerå optimization established that factoring an RSA-2048 key requires approximately **4,098 logical qubits and $10^9$ Toffoli gates**, executable in approximately **8 hours** on a surface-code quantum computer with physical error rates of $10^{-3}$ and microsecond cycle times. 

Given current hardware progression—where Google, IBM, and Quantinuum are doubling logical qubit counts and fidelity metrics annually—the **Shor's horizon for RSA-2048 resides between 2033 and 2035**. This precisely aligns with the NSA's CNSA 2.0 deadline of 2033 for complete disallowance of legacy public-key encryption.

---

## 5. Comprehensive Quantum Hardware Evaluation Matrix (September 2026 Baseline)

| Architectural Parameter | Google Quantum AI (Willow) | IBM Quantum (System Two / Heron) | Quantinuum (H2-1 w/ Microsoft) | IonQ (Tempo) | PsiQuantum (Utility Platform) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Physical Qubit Modality** | Superconducting Transmon | Superconducting Transmon | Trapped $^{171}\text{Yb}^+$ Ions | Trapped $^{133}\text{Ba}^+$ Ions | Silicon Photonics (FBQC) |
| **Physical Qubit Count** | 105 Physical | 133 (Heron) / 1,121 (Condor) | 56 Trapped Ions | 100 Physical Ions | Targeting 1,000,000+ |
| **Verified Logical Qubits** | 1 Logical (Distance-7) | Multiple Subsystem Demos | 12 to 48 Reliable Logical | Algorithmic #AQ 64 | Fault-Tolerant Only |
| **2-Qubit Physical Gate Fidelity** | 99.7% | 99.7% | **99.914%** | 99.9% | Fusion Success Rate ~98% |
| **Logical Error Suppression** | **2x per distance step** | Early qLDPC Testing | **800x below physical** | Modular Scaling | Architectural Design |
| **Gate Execution Speed** | ~20 - 40 ns | ~30 - 50 ns | ~50 - 100 µs | ~100 µs | Picosecond Optical |
| **Operating Temperature** | ~15 Millikelvin | ~15 Millikelvin | Room Temp Trap / Cryo UHV | Room Temp Trap / Cryo UHV | ~2 - 4 Kelvin (SNSPDs) |
| **Cryogenic Technology** | Dilution Refrigerator | Dilution Refrigerator | Custom Cryo Vacuum Chamber | Cryogenic Vacuum Enclosure | Closed-Cycle He Cryocooler |
| **Primary Physical Bottleneck** | Thermal load of coaxial cables | Coaxial cabling & TLS defects | Slow shuttling clock speed | Optical interconnect routing | Waveguide insertion loss |
| **Manufacturing Partner** | Internal Cleanrooms | Yorktown Heights Cleanrooms | Honeywell Aerospace Fab | Commercial Specialty Foundry | **GlobalFoundries 300mm Fab** |

---

## 6. Strategic Outlook: 2026–2035 Quantum Supremacy Roadmap

```text
The Quantum Trajectory (2026 - 2035)
┌────────────────────────────────────────────────────────────────────────────────┐
│ 2026 - 2028: The Logical Qubit Demonstration Wave                              │
│ • Commercial quantum machines scale from 50 to 500 fault-tolerant logical qubits│
│ • Real-time syndrome decoding becomes standard across cloud quantum services   │
│ • Mandatory deployment of hybrid classical-PQC (ML-KEM-768) across web gateways│
├────────────────────────────────────────────────────────────────────────────────┤
│ 2029 - 2031: First Commercial Quantum Advantage in Molecular Chemistry        │
│ • Quantum chemistry simulation surpasses classical supercomputers for catalysts│
│ • PsiQuantum and modular trapped-ion QPUs begin utility-scale trials          │
│ • Federal civilian agencies enforce full FIPS 203/204 compliance              │
├────────────────────────────────────────────────────────────────────────────────┤
│ 2032 - 2035: The Cryptographic Cryptanalytic Threshold (RSA Collapse)          │
│ • Fault-tolerant quantum supercomputers reach 4,000+ logical qubits            │
│ • RSA-2048 and classical ECC broken in polynomial time via Shor's algorithm    │
│ • Complete global disallowance of legacy public-key algorithms under CNSA 2.0  │
└────────────────────────────────────────────────────────────────────────────────┘
```

### Strategic Recommendations for Enterprise & Sovereign Leadership
1. **Initiate Zero-Trust Cryptographic Inventory Immediately:** Organizations cannot migrate what they do not know they have. Every enterprise must immediately deploy automated cryptographic discovery tools to map every instance of RSA, ECDSA, and Diffie-Hellman embedded in source code, TLS endpoints, VPN gateways, and data-at-rest encryption.
2. **Mandate Hybrid Key Exchange (X25519 + ML-KEM-768):** To neutralize the ongoing "Harvest Now, Decrypt Later" threat, organizations should immediately enforce hybrid post-quantum key exchange on all external facing web properties and enterprise VPNs. Hybrid mode guarantees that even if a mathematical flaw is discovered in lattice cryptography, classical elliptic-curve security remains intact.
3. **Focus Capital on Modality Hardware Bottlenecks:** Investors and sovereign funds evaluating quantum hardware should ignore raw physical qubit vanity metrics and focus ruthlessly on **error-correction suppression factor ($\Lambda$), two-qubit gate fidelities (>99.9%), and physical-to-logical overhead efficiency**. The ultimate winner of the quantum race will not be the company with the most noisy physical qubits, but the first architecture capable of reliably executing a billion continuous fault-tolerant gates.

---

## November–December 2026 Verified Update

Between September and December 1, 2026, fault-tolerant quantum milestones and federal post-quantum enforcement solidified across modalities (for deep circuit/microarchitecture qLDPC and cryo-CMOS analysis, cross-reference `REPORT_106_Quantum_Error_Correction_Logical_Qubits_Late2026.md`):
- **Quantinuum `Helios` Trapped-Ion Logical Memory Record `[V]`:** Advancing beyond System Model H2, Quantinuum's 98-qubit ($^{137}\text{Ba}^+$) **Helios** processor demonstrated a **99.9995% logical memory fidelity (0.0005% failure rate)** without post-selection ([Quantinuum Press Release, 2026](https://www.quantinuum.com/press-releases/quantinuum-breaks-error-correction-world-record-by-10x-validating-its-leading-path-to-fault-tolerant-quantum-computing-by-2029); [IEEE Event Summary, 2026](https://events.vtools.ieee.org/m/593225)).
- **PsiQuantum Supply-Chain & Leadership Anchoring `[L]`:** PsiQuantum finalized a **USD 100M U.S. Department of Commerce CHIPS R&D award** on September 8, 2026 ([The Quantum Insider, 2026-09-08](https://thequantuminsider.com/2026/09/08/psiquantum-finalizes-100m-us-government-award-quantum-computing-rd/)) and installed semiconductor veteran Victor Peng as CEO to execute commercial optical-switch and GlobalFoundries wafer scaling ([Quantum Zeitgeist, 2026](https://quantumzeitgeist.com/psiquantum-quantum-computing-quantum-deployment/)).
- **Neutral-Atom `qLDPC` Roadmap (`QuEra Libra`) `[L]`:** QuEra formalized its fault-tolerant roadmap past *Aquila*/*Gemini* toward **Libra (256 error-corrected logical qubits targeted for 2028)**, leveraging qLDPC codes that shrink physical-to-logical ratios toward low single digits ([QuEra Roadmap, 2026](https://www.quera.com/our-quantum-roadmap)).
- **CNSA 2.0 Enforcement Clock `[L]`:** U.S. federal and National Security System procurement reaches its **December 31, 2026** acquisition transition gate requiring CNSA 2.0 quantum-resistant readiness ahead of 2030 software/firmware cutoffs ([Axelspire PQC Mandates, 2026](https://axelspire.com/business/pqc-timeline-mandates/)).
- **AI Formal Verification Convergence `[V]`:** AI-assisted formal proof and RTL verification tools—such as **Harmonic Aristotle** expanding to C/Rust/Verilog (Oct 28, 2026; [ET CIO, 2026-10-28](https://cio.economictimes.indiatimes.com/news/artificial-intelligence/harmonic-ai-expands-aristotle-model-for-software-and-chip-design-verification/135249646)) and **Anthropic Claude Fable 5.2** (Nov 9, 2026; [Anthropic, 2026-11-09](https://www.anthropic.com/claude-fable-and-mythos-5-2))—accelerate error-correcting decoder and post-quantum cryptographic implementation auditing across distributed cloud clusters.

---

## Cross-Domain Patterns & Anomalies

1. **Logical Fidelity Outpaces Clock Speed & Algorithmic Utility `[V]`:** While trapped-ion (`Helios`, 99.9995% logical memory fidelity) and neutral-atom systems dominate qubit-overhead ratios, microsecond/millisecond gate and shuttling latency still leaves practical quantum chemistry and Shor factoring gated on 10x–100x faster classical syndrome decoders and cross-module photonic links.
2. **PQC Migration Friction Hits AI & Edge Networks Before Q-Day `[L]`:** Expanding TLS certificates and handshakes from 64-byte ECDSA signatures to **3,309-byte ML-DSA-65** signatures triggers IP MTU fragmentation across legacy middleboxes and telco gateways years before cryptographic-relevant quantum computers exist—creating immediate latency anomalies for distributed AI agent meshes.
3. **Semiconductor CapEx Cannibalization Crossover `[V]`:** Wafer and cleanroom competition from AI accelerators (e.g., HBM4 3:1 wafer reallocation doubling consumer DRAM spot prices in Q3–Q4 2026, per [IDC, 2026](https://www.idc.com/resource-center/blog/global-memory-shortage-crisis-market-analysis-and-the-potential-impact-on-the-smartphone-and-pc-markets-in-2026/)) competes for specialty CMOS packaging (cryo-CMOS control ASICs, 300mm photonics interposers) and helium/cryogenic supply chains.

---

## Calibrated Predictions & Falsification Ledger

| Claim | Probability (%) | Resolution Date | Measurable Falsification Trigger | Evidence Tag |
| :--- | :--- | :--- | :--- | :--- |
| At least one fault-tolerant neutral-atom or trapped-ion platform demonstrates >=200 error-corrected logical qubits running non-trivial chemistry or phase-estimation circuits. | 62% | 2028-12-31 | Zero neutral-atom (QuEra Libra) or trapped-ion platforms publish peer-reviewed/technical benchmarks with >=200 logical qubits executing multi-layer non-Clifford algorithms by 2028-12-31. | `[S]` (anchored on `[V]` Helios & `[L]` QuEra roadmap) |
| Over 50% of top-20 global cloud/CDN providers default to hybrid classical+ML-KEM-768 TLS key exchange while >=15% of enterprise legacy cellular/VPN middleboxes experience ML-DSA handshake fragmentation drops. | 78% | 2027-12-31 | Fewer than 40% of top-20 cloud/CDN endpoints enable hybrid ML-KEM-768 by default, OR enterprise packet audits record <5% ML-DSA TLS handshake failure rates through 2027-12-31. | `[S]` (anchored on `[L]` NIST FIPS 203/204 & CNSA 2.0 clock) |
| No physical quantum processor factors an unassisted 2048-bit RSA modulus before end of 2031 despite rising logical qubit demonstrations. | 92% | 2031-12-31 | Publicly verified, reproducible quantum factorization of a standard non-backdoored 2048-bit RSA modulus prior to 2031-12-31. | `[S]` (anchored on `[V]` Gidney-Ekerå 4,098 logical qubit bound) |
| AI-verified RTL/formal verification pipelines (e.g., Lean 4 / Aristotle-class Verilog checkers) become standard in >=30% of commercial cryo-CMOS QEC decoder and PQC hardware accelerator tape-outs. | 58% | 2029-06-30 | Survey/disclosure of major QEC decoder ASICs and PQC smartNICs shows <15% using formal LLM-assisted proof/RTL verification tools by mid-2029. | `[S]` (anchored on `[V]` Harmonic Aristotle Oct 2026) |
