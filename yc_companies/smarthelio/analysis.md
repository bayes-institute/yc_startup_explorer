# SmartHelio — VC Investment Memo

**Batch:** W22 | **Stage:** Growth | **HQ:** Lausanne, Switzerland | **Founded:** 2019 | **Team:** 25

---

## 1. Industry Reality and Underlying Pain

Solar power is the fastest-growing energy source on the planet, with installed capacity expected to surpass 5 terawatts globally within this decade. But the economics of solar assets are fundamentally dependent on uptime and performance. A single 50MW utility-scale solar plant generating $4M annually can lose $400,000-$800,000 per year to underperformance — soiling, shading, inverter faults, module degradation, string-level failures, and clipping losses — that goes undetected or unresolved for months at a time.

The operational reality is grim: most solar operators and asset managers rely on SCADA dashboards designed for initial commissioning, not intelligent fault diagnosis or predictive maintenance. Alarm floods — hundreds of alerts per day at large plants — overwhelm O&M teams who lack the domain expertise to triage intelligently. Maintenance crews are dispatched reactively, arriving on-site to address faults that have already caused significant generation loss.

Battery Energy Storage Systems (BESS) add another layer of complexity. As solar-plus-storage projects proliferate, operators now need to simultaneously optimize solar generation output, battery state of charge, charge/discharge cycling, and grid response commitments — a multi-dimensional optimization problem no SCADA system is designed to solve.

---

## 2. Why This Problem Deserves a Company Now

**The installed base has reached the scale where software ROI is undeniable.** SmartHelio claims $200K additional income per plant on $10K software spend — a 20x ROI that is compelling enough to sell without discounting.

**AI and physics-based modeling are now strong enough to decouple fault types.** The technical challenge in solar diagnostics is separating interacting causes of underperformance. ML models trained on current, voltage, and meteorological data can now perform this separation in software using data already collected at most utility-scale plants.

**BESS complexity demands automated intelligence.** Being early in the BESS diagnostics market — while solar operators are still defining their workflows — is a significant timing advantage.

**Climate capital is accelerating deployment globally, especially in Asia.** SmartHelio's expansion into Japan reflects a major growth market where solar deployment is accelerating and operational sophistication demand is high.

---

## 3. What Customers Did Before

Before SmartHelio and comparable platforms, solar asset managers operated with disconnected tools:

**SCADA dashboards** — real-time monitoring of raw sensor data, but with no intelligence layer to interpret faults, no predictive capability, and no cross-asset benchmarking.

**Manual data collection and spreadsheet analysis** — engineers pulled data exports and ran Excel-based analyses to identify underperforming strings or inverters. This works only for small portfolios.

**Periodic on-site inspections** — drone thermal imaging, IV curve tracers, and electroluminescence cameras identify faults, but are expensive, logistically complex, and provide point-in-time snapshots rather than continuous monitoring.

**OEM inverter monitoring portals** — SMA, Huawei, and Fronius provide proprietary monitoring software for their own inverters, but each platform is siloed.

**Reactive O&M dispatch** — most operators dispatched maintenance crews in response to sustained alarms, meaning the fault had already cost days or weeks of generation before it was addressed.

---

## 4. Product Mechanics

SmartHelio operates across two core products and two complementary modules:

**Autopilot — Core Platform:** Ingests live data streams (current, voltage, irradiance, temperature, wind speed) from plants via APIs, SCADA integrations, and direct inverter connections. Runs physics-based and ML diagnostics to identify fault types, quantifies generation loss attributable to each fault, and generates prioritized work orders for O&M teams. Key claimed output: detecting and preventing 700 faults per year per plant.

**GAIA — AI Operations Agent:** Operates as an autonomous AI agent that continuously monitors the portfolio, auto-generates maintenance tickets, creates performance reports, surfaces the highest-impact actions across the portfolio, and integrates with existing workflows (ticketing systems, CMMS).

**Fast Plant Diagnostic:** A one-time service for developers and investors who need a rapid performance assessment.

**Climate Risk and Resource Assessment:** For developers and investors underwriting new projects. Uses long-term climate trend data to assess solar resource uncertainty over 20-25 year asset lifetimes.

Data scale claimed: 25+ billion data points from 3 GW+ of solar assets, covering 40+ solar developers in Europe and Asia.

---

## 5. Key Wedge and Differentiation

**Physics-based models as the foundation.** Unlike pure ML approaches that produce black-box outputs, SmartHelio uses physics-based models grounded in electrical engineering and PV science to separate fault types. This is critical for operator trust.

**No additional hardware required.** The platform works entirely from data that already exists at the plant. This eliminates a major barrier to adoption and allows deployment in weeks rather than months.

**BESS coverage alongside solar.** As solar-plus-storage becomes the dominant new project format, being the platform that handles both is a significant structural advantage.

**Geography and regulatory specificity.** Japan, Switzerland, and emerging Asian markets require localized understanding of grid regulations, curtailment rules, and utility requirements. SmartHelio's physical presence in Lausanne and active Japan expansion gives it context that US-based competitors would take years to build.

**B Corporation certification.** Signals authentic climate alignment and may matter to European institutional investors who conduct ESG due diligence on their software vendors.

---

## 6. Customer Profile

**Primary — C&I and Utility-Scale Solar Operators:** Companies managing commercial/industrial rooftop solar fleets or utility-scale ground-mount plants — IPPs (Independent Power Producers), asset managers, and O&M contractors.

**Secondary — Solar Developers:** Development-stage companies needing performance modeling, climate risk assessment, and diligence tools.

**Tertiary — Financial Investors and Banks:** Infrastructure funds and project finance banks that underwrite long-term solar asset loans and need climate risk and resource assessment data over 20-25 year time horizons.

**Geographic concentration:** Europe (Switzerland, Netherlands, Germany, UK) and Asia (Japan confirmed; India and South Korea plausible given founder backgrounds).

---

## 7. Business Model and Pricing

SmartHelio offers three distinct pricing models:

**SaaS (recurring subscription):** Annual or multi-year license per MW or per plant. Core model for operators with established portfolios wanting continuous monitoring.

**Pay-Per-Fault:** Customers pay only when SmartHelio identifies and verifies a fault. A performance-aligned model that eliminates upfront risk — a strong land-and-expand wedge.

**One-Time Diagnostics:** A project-based fee for the Fast Plant Diagnostic service. Top-of-funnel for recurring SaaS conversion.

The multi-model structure allows SmartHelio to compete across customer segments without being locked into a single pricing logic. The risk is commercial complexity — managing three different motions with a 25-person team is operationally demanding.

---

## 8. Competitive Landscape

| Competitor | Approach | Limitation |
|---|---|---|
| Greenbyte (Bravida) | Solar and wind monitoring SaaS | Strong in Nordics; limited Asia presence; no BESS focus |
| PlantPredict (DNV) | Energy production modeling | Pre-construction focus; not O&M intelligence |
| SolarEdge Monitoring | Inverter-native monitoring | Single-brand; no cross-manufacturer view |
| Raptor Maps | Drone + thermal imaging analytics | Hardware-dependent; point-in-time, not continuous |
| Prescinto | AI-based solar monitoring | India-focused; strong in emerging markets; direct overlap |

SmartHelio's differentiation is the combination of (a) physics-based fault decoupling, (b) BESS coverage alongside solar, (c) multi-geography presence (Europe + Japan), and (d) no hardware dependency.

---

## 9. Expansion Path

**Near-term:** Japan appears to be the priority growth market. Japan's solar market is large, grid complexity is high (strict curtailment rules), and the market is underserved by sophisticated diagnostics tooling.

**Medium-term:** India and Southeast Asia. India is adding solar capacity at a rate that will make it one of the largest installed bases in the world within 5 years. The founders' backgrounds give SmartHelio authentic credibility in the Indian market.

**BESS expansion:** Building depth in BESS analytics (degradation modeling, cycling optimization, capacity fade prediction) is a significant near-term opportunity.

**Financial product adjacency:** The climate risk and resource assessment product could expand into insurance underwriting data or green bond reporting.

---

## 10. What Is Missing from Public Data

- Revenue and customer count: 40+ customers disclosed, but ARR, average contract value, and net revenue retention are unknown.
- Specific customer names: No named customer testimonials are visible in public data.
- QuantumEDGE Ventures investment details: The funding round is mentioned but no amount is disclosed.
- BESS product maturity: The depth of BESS diagnostics vs. solar diagnostics is not clear from public data.
- Gross margin structure: The interplay between SaaS, Pay-Per-Fault, and One-Time Diagnostic pricing makes blended gross margin opaque.
- ROI claim validation: The $200K income on $10K software spend claim needs population-level validation.

---

## 11. Founder Interview Questions

1. The $200K additional income per plant on $10K software spend is a remarkable claim — can you walk through the methodology, including how many plants it is based on, how you measure counterfactual generation, and whether this is the median or a top-decile result?

2. GAIA is positioned as an AI agent rather than a monitoring dashboard — what specifically does GAIA do autonomously versus what requires human approval, and have any customers deployed GAIA in a fully autonomous mode without human review of its work orders?

3. Japan appears to be a significant focus — what is the commercial status there today (pilot, paid contracts, named customers), and what specifically makes Japan more attractive for SmartHelio than India or Germany at this stage?

4. The pricing model includes SaaS, Pay-Per-Fault, and One-Time Diagnostics — what percentage of current ARR comes from each model, and what is the conversion rate from Pay-Per-Fault or One-Time Diagnostic engagements to recurring SaaS contracts?

5. BESS diagnostics is highlighted prominently — how mature is that product today versus the solar monitoring core? Are there paying customers using SmartHelio primarily for BESS rather than solar, and what is the unique technical capability you have built for storage degradation and optimization?

6. You have 25 billion data points from 3 GW of solar assets — how does your model performance on fault detection compare to the industry baseline on plants where ground-truth fault data is available, and what is the false positive rate on the fault alerts you generate?

7. Prescinto and other AI-based solar analytics platforms are targeting similar customers in Asia. Where have you directly competed, and what has been the outcome — wins and losses — and why?

8. The founders bring a physics background from Switzerland and Indian government experience in sustainable energy. How does that translate into competitive advantages in specific geographies or customer segments today?

9. You are a 25-person team that has been operating since 2019 — what does the revenue trajectory look like, and are you currently profitable or approaching profitability given the 20x ROI you are delivering to customers at $10K software spend?

10. The long-term vision seems to extend beyond operational monitoring into investment risk assessment and potentially insurance underwriting data — is that a deliberate platform strategy, and what would the ideal business look like in 5 years?
