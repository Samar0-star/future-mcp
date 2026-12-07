# REPORT 117: WORLD MODELS, PHYSICAL AI & HARDWARE CONSOLIDATION (NOV 2026)

**Effective Date:** December 1, 2026 (Verified Coverage through November 30, 2026)  
**Primary Sources:** Audited Dossiers `03`, `05`, `06` & `00_VERIFIED_NOV2026_FACT_SHEET.md`  
**Core Thesis:** Between August and November 2026, stand-alone video/world-model startups collapsed into semiconductor and hyperscaler empires (**Sora killed; World Labs sold to AMD for USD 8.2B; Decart sold to Amazon for reported USD 7.5B**), while **China captured 90%–95%+ of physical humanoid production** as Western robotics, AV fleets, and custom silicon hit hard mechanical, regulatory, and foundry constraints.

---

## 1. THE WORLD MODEL SHAKEOUT: FROM SORA'S DEATH TO SILICON M&A

By November 2026, generative pixel video proved structurally unprofitable as a standalone consumer app, triggering violent consolidation around hardware, optimization stacks, and latent JEPA architectures:
- **OpenAI Killed Sora (`410 Gone`) `[V]`:** Burn rates reported at **USD 1M–15M/day** forced OpenAI to shut down Sora web (Apr 26) and API (`Sep 24`, returning `410 Gone`), collapsing its **USD 1B Disney licensing agreement** ([LA Times, 2026-03-24](https://www.latimes.com/entertainment-arts/business/story/2026-03-24/openai-will-shut-down-sora-why-what-to-know), [OpenAI Sora Discontinuation](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation), [80.lv](https://80.lv/articles/sora-was-reportedly-costing-openai-usd1-million-per-day)).
- **AMD Bought World Labs (`USD 8.2B`, Nov 16) `[V]`:** AMD completed its acquisition of Fei-Fei Li's spatial-intelligence pioneer **World Labs** to co-design next-gen Instinct/world-model silicon; Marble sunsets Jan 8, 2027 into Atlas ([AMD IR, 2026-11-16](https://ir.amd.com/news-events/press-releases/detail/1306/amd-completes-acquisition-of-world-labs), [Futurum Group](https://futurumgroup.com/insights/amd-acquires-world-labs-for-82-billion-to-design-silicon-around-world-models/), [Marble Sunset](https://marble.worldlabs.ai/)).
- **Amazon Bought Decart's Stack (`Reported USD 7.5B`, Late Nov) `[V]`:** Amazon acquired Decart's real-time world-model and inference-optimization stack/team (`[About Amazon, Nov 2026](https://www.aboutamazon.com/news/company-news/amazon-decart-ai-optimization)`, [Dealroom, Nov 2026](https://dealroom.co/news/175080-amazon-buys-decart-s-ai-chip-tech-for-reported-7-5b-after-anthropic-walk/), [Calcalist](https://www.calcalistech.com/ctechnews/article/5vfuvprn2)).
- **Latent & Interactive World Models `[V]`:** **DeepMind `Genie 4`** rolled out Nov 18 (announced Oct 27; interactive audio-visual simulation at **720p up to 24 fps** `[V]`, [Blog Google, 2026-10-27](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-genie-4/), [DeepMind Genie 4](https://deepmind.google/models/model-cards/genie-4/)); **NVIDIA `Cosmos 3`** entered live warehouse operations Nov 30 with Sereact at BestSecret ([GlobeNewswire, 2026-11-30](https://www.globenewswire.com/news-release/2026/11/30/3411665/0/en/sereact-ms-direct-and-bestsecret-start-live-operations-of-nvidia-powered-dual-arm-returns-handling-program-for-fashion.html)); **AMI Labs** (Yann LeCun, **USD 1.03B seed** at USD 3.5B pre-money) published **Fork-JEPA (`arXiv:2611.28350`)** and Counterfactual World Models (`arXiv:2611.24778`, +14% over LeWM) ([AMI Labs](https://amilabs.xyz/), [arXiv:2611.28350](https://arxiv.org/abs/2611.28350)); alongside `Kling 4.0` (4K/HDR) and `Runway Gen-4.5` ([Kling Blog](https://kling.ai/blog/ai-video-generation-news), [Runway Changelog](https://docs.dev.runwayml.com/changelog/)).

---

## 2. HUMANOID REALITY CHECK, AV FLEETS & EDGE/SILICON CONSOLIDATION

```mermaid
flowchart LR
    WM["World Models and Physical AI Stack"] --> SIM["Simulation and World Models"]
    WM --> ROB["Humanoid Hardware and Policies"]
    WM --> SIL["Silicon and Edge Execution"]

    SIM --> M1["AMD World Labs USD 8.2B"]
    SIM --> M2["Amazon Decart USD 7.5B"]
    SIM --> M3["Genie 4 + Cosmos 3 + Fork-JEPA"]

    ROB --> R1["China 90%-95%+ H1 Shipments: AgiBot and Unitree"]
    ROB --> R2["Western Lags: Optimus Hundreds/Wk and BMW 2-Unit Pilot"]
    ROB --> R3["Splat2Act 0% Zero-Shot Pickup -> Tactile and MERLoc"]

    SIL --> S1["NVDA Rubin R100 on N3P + TSMC A16->A14 Bypass"]
    SIL --> S2["Edge Tier: Gemma 4 + Apple M6 + Wear Elite + Elastic Cloud"]
```

- **China vs. West Humanoid Gap `[V]`:** H1 2026 global humanoid shipments reached **~22k–25k units (USD 740M IDC)**, **90%–95%+ shipped from China** (`AgiBot` #1 at 8.6k–9.7k; `Unitree` #2 at 5k–7k+, whose Aug 19 IPO popped +629% before falling **-53%**; `UBTECH` Walker S3 unveiled Nov 29) ([Counterpoint H1 2026](https://counterpointresearch.com/en/insights/global-humanoid-robot-shipments-soar-nearly-300-percent-yoy-in-h1-2026), [Forbes/IDC, 2026-09-30](https://www.forbes.com/sites/johnkoetsier/2026/09/30/humanoid-robot-shipments-jump-432-china-has-95-market-share/), [The Robot Report](https://www.therobotreport.com/unitree-shares-down-53-from-ipo-debut/)). By contrast, **Tesla Optimus** remains at *"several hundred/week"* internally with **zero external sales until late 2027** due to hand bottlenecks (moving to buy German gearmaker EMAG, [AI Business VC, 2026-10-21](https://aibusiness.vc/robots/tesla-optimus-production-starts-q3-2026-results-when-you-can-buy-one), [Dealroom EMAG](https://dealroom.co/news/176772-tesla-files-to-buy-german-gear-maker-emag-to-unblock-optimus/)), **Figure AI** confirmed its BMW Fig 02 pilot was `2` units before Fig 03 (June 30, [Figure AI, 2026-06-30](https://www.figure.ai/news/f-03-at-bmw)), **1X NEO** relies on remote human *"Expert Mode"* teleoperation ([1X Factory](https://www.1x.tech/discover/neo-factory)), **Agility** closed a USD 465M SPAC (Nov 5), and **Skild AI** raised USD 1.4B at >USD 14B. Research papers `MERLoc` (`arXiv:2611.34932`) and `DexLink` (`arXiv:2611.34936`) landed Nov 26 after `Splat2Act` (`arXiv:2610.13945`) showed **0% unadapted $\pi_{0.5}$ pickup** in raw real camera scenes.
- **Autonomous Vehicles Hit Freeway Friction `[V]`:** **Waymo** surpassed 500k weekly rides and signed a Toyota Japan pact (Oct 30, [Toyota Newsroom, 2026-10-30](https://newsroom.toyota.eu/toyota-and-waymo-advance-autonomous-driving-collaboration-for-safer-streets-and-freedom-of-movement-for-all/)), then hit a **Nov 11 CA DMV freeway ban** and **Nov 19 ~4,500-vehicle NHTSA recall** over 11 closed-lane/officer-gesture errors ([TechCrunch, 2026-11-17](https://techcrunch.com/2026/11/17/waymo-suspends-freeway-rides-nationwide-after-california-dmv-order/), [Gizmodo, 2026-11-24](https://gizmodo.com/waymo-recalls-vehicles-after-11-robotaxis-entered-closed-freeway-lanes-2000844815)). **Zoox** went live on Uber Las Vegas (Nov 16, [Uber IR, 2026-11-16](https://investor.uber.com/news-events/news/press-release-details/2026/Zoox-Is-Now-Available-on-Uber-in-Las-Vegas/default.aspx)), and **Tesla Cybercab** initiated Dallas rides (~Nov 19–20, [TestMiles](https://testmiles.com/tesla-cybercab-hits-dallas-no-wheel-now-with-starlink/)).
- **Silicon Consolidation & Edge Reality `[V]`:** NVIDIA **Vera Rubin (`R100` NVL72)** shipped on **TSMC `N3P`** (288 GB HBM4, ~USD 20B Q3 rev, [NVIDIA IR, 2026-11-17](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/)), TSMC customers **bypassed `A16` to `A14`** (Nov 24), **Intel `18A` hit 70% yield** + Microsoft EMIB, **Etched `Sohu`** reached USD 21B valuation (Aug 18, [TechCrunch, 2026-08-18](https://techcrunch.com/2026/08/18/etcheds-valuation-doubles-to-21b-in-a-month/)), **AWS** announced external late-2027 `Trainium4` sales, **Rain AI collapsed Aug 2026**, and **EnCharge `EN100`** brought analog-CIM to M.2. On personal/edge silicon, **Gemma 4 E2B/E4B**, **Apple M6** (shipped Nov 6), **Snapdragon Wear Elite** (2B NPU), and **Meta Ray-Ban Display + sEMG Neural Band** scaled locally—while `microsoft/BitNet` (`bitnet.cpp`) ARM64/macOS build friction confirmed local workstation nodes serve strictly as an optional edge tier behind **elastic cloud orchestration** ([GitHub BitNet Issues](https://github.com/microsoft/BitNet/issues)).

---

## November–December 2026 Verified Update

*Verified Ground Truth Synthesis (Dec 1, 2026):*
- **Capital & M&A Summary `[V]`:** Standalone world-model labs without hyperscaler/chipmaker distribution ceased to clear privately: `AMD` (**USD 8.2B** World Labs), `Amazon` (**reported USD 7.5B** Decart), `OpenAI` (**Sora shutdown**, Disney USD 1B deal voided), and `Nvidia` (**Cosmos 3** warehouse launch Nov 30) consolidated the entire interactive-world-model stack inside silicon and cloud primes.
- **Memory & Edge BOM Tax `[V]`:** HBM4 3:1 wafer reallocation propelled SK hynix (`80%` op margin) and Samsung while **doubling DRAM spot prices (>2x YoY)**, adding **USD 90–165** to PC/smartphone BOMs ([IDC, 2026](https://www.idc.com/resource-center/blog/global-memory-shortage-crisis-market-analysis-and-the-potential-impact-on-the-smartphone-and-pc-markets-in-2026/)) and constraining cheap local hardware expansion.

---

## Cross-Domain Patterns & Anomalies

- **Simulation Wins Where Hardware Is Bottlenecked (`[V]`):** Why did chipmakers pay USD 15.7B combined for `World Labs` and `Decart` right as Western humanoids stalled? Because high-rate 3D spatial simulation (`Genie 4`, `Cosmos 3`, `Atlas`) unlocks synthetic reinforcement learning for **vertical dual-arm/factory manipulators** (`Sereact` BestSecret) years before general-purpose 22-DoF bipedal hands survive factory shifts.
- **Teleoperation Illusion (`[V]`):** Consumer/industrial humanoids (`1X NEO` Expert Mode; `Figure` 2-unit BMW Fig 02) mirror early AVs—appearing autonomous while leaning heavily on remote human operators and narrow scripted cells.

---

## Calibrated Predictions & Falsification Ledger

| Claim | Probability (%) | Resolution Date | Measurable Falsification Trigger | Evidence Tag |
| --- | --- | --- | --- | --- |
| <=2 independent non-hyperscaler/non-semi world-model labs raise standalone equity >USD 5B in 2027 | 80% | 2027-12-31 | >=3 independent world-model startups not owned by hyperscalers/chipmakers raise >USD 5B standalone rounds | `[V]` |
| Chinese humanoid OEMs retain >=75% global unit share of audited CY2027 shipments | 86% | 2027-12-31 | Non-Chinese OEMs capture >25% of IDC/Counterpoint CY2027 audited global humanoid shipments | `[V]` |
| Tesla Optimus external non-affiliate customer sales remain <1,000 paid units prior to Jul 1, 2027 | 82% | 2027-07-01 | Tesla discloses >=1,000 paid Optimus deliveries to external customers before Jul 1, 2027 | `[V]` |
| Waymo resumes commercial freeway passenger operations in California before Q3 2027 after recall patch | 78% | 2027-09-30 | CA DMV freeway suspension stays active past Sep 30, 2027 without commercial freeway resumption | `[V]` |
| Specialized warehouse dual-arm manipulators deploy >5x faster in revenue units than bipedal humanoids in 2027 | 84% | 2027-12-31 | Bipedal humanoids surpass fixed/mobile dual-arm non-bipedal manipulators in audited 2027 enterprise revenue | `[V]` |
| Consumer `sEMG` neural bands outsell invasive cortical BCI implants >500:1 through 2028 | 93% | 2028-12-31 | Cumulative human cortical implants exceed 1% of cumulative consumer sEMG wearable shipments by end-2028 | `[V]` |
