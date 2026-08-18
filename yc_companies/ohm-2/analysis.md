# Investment Memo: Ohm (YC W23)

**Company:** Ohm
**Slug:** ohm-2
**Batch:** Winter 2023
**Stage:** Early (active, 6-person team)
**Location:** San Francisco, CA
**Website:** https://www.ohm.ai
**Tagline:** Frontier AI for the world's engineering test labs

---

## 1. Industry Reality and Underlying Pain

Hardware engineering exists at the intersection of immense capital expenditure and deeply archaic process infrastructure. A Fortune 100 automaker building an electric vehicle battery pack may run thousands of test cycles across dozens of prototype variants before locking a design. Each cycle consumes expensive lab equipment, skilled engineers time, and physical materials that cannot be recovered. The testing of wearable biosensors, EV powertrain systems, and lithium-ion battery chemistries involves enormous datasets — impedance curves, thermal gradients, cycle-life decay measurements — that engineering teams typically analyze manually or through brittle, bespoke scripts written years ago.

The core dysfunction is that data is abundant but insight is slow. Hardware test labs generate terabytes of structured and semi-structured time-series data. The people who understand that data best — systems engineers and test engineers with domain expertise — spend a disproportionate fraction of their time wrangling files, re-running analyses, and hunting for failures across test logs rather than making engineering decisions. There is no Salesforce for hardware test data. There is no GitHub for test program design. The industry runs on Excel, MATLAB scripts, and institutional memory stored in the heads of engineers who will retire.

The result: development cycles that should shrink as AI tools proliferate remain stubbornly long. A wearable device that could launch in 18 months takes 30. An EV battery chemistry that could be validated in 6 months requires 12. The cost of delay is measured in billions of dollars of deferred revenue and market share ceded to faster competitors.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged in 2023-2025 to make Ohm timing plausible:

First, frontier LLMs can now interpret domain-specific time-series data with reasonable competence when given appropriate context. The ability to ask a model "why did this cell fail at cycle 247?" and receive a grounded answer — cross-referencing temperature profiles, charge rates, and historical baselines — was not practically achievable before GPT-4-class models.

Second, the EV and wearable markets have driven significant standardization of hardware test infrastructure. CAN bus, JTAG, battery cyclers from Arbin and Maccor, and HIL (Hardware-in-the-Loop) systems have created predictable data schemas that a software layer can target. Unlike general-purpose industrial equipment, the domains Ohm targets have enough standardization to make a horizontal AI layer viable.

Third, Fortune 100 hardware companies are under acute pressure to compress timelines. The EV market cost wars (driven by BYD vertical integration and Tesla manufacturing velocity) have made R&D cycle time a competitive weapon, not merely an operational metric.

---

## 3. What Customers Did Before

Before Ohm (previously operating as Byterat, per a 2023 TechCrunch article noting a $4M seed for battery data analytics), Fortune 100 engineering test labs relied on:

- **Custom MATLAB and Python scripts** written by individual engineers, often not version-controlled, frequently broken by software updates, and unintelligible to new team members
- **Manual log review**: engineers scrolling through raw test output files to identify anomalies
- **Excel and LabVIEW dashboards** built bespoke for individual test rigs with no cross-program intelligence
- **Engineering intuition and tribal knowledge**: experienced test engineers as the primary AI layer, with the associated attrition and knowledge-loss risk
- **External consultants and lab service firms** brought in for specific test programs at high cost and slow turnaround

The cost of this approach is not merely inefficiency. It is systematic inability to learn across programs. Knowledge from battery testing for Program A does not propagate to Program B.

---

## 4. Product Mechanics

Ohm platform serves as an AI layer on top of hardware test data, integrating with existing lab infrastructure to ingest test program outputs, analyze performance trends, and surface actionable insights to engineering teams. Based on available information, the platform operates through:

- **Data ingestion connectors** to common hardware test equipment (battery cyclers, environmental chambers, HIL systems) and existing data stores
- **AI-powered test program analysis**: identifying failure modes, anomalies, and performance degradation patterns across large test datasets
- **Development cycle compression tools**: recommending test parameter optimization, highlighting redundant test cases, and flagging early-failure signatures before a full test campaign completes
- **Cross-program learning**: aggregating anonymized learnings across test programs to improve recommendation accuracy over time

The platform launched in 2025 and targets Fortune 100 teams in wearables, EVs, and batteries — large enterprises capable of paying meaningful contract values and tolerating early-stage software in demanding environments.

---

## 5. Key Wedge and Differentiation

Ohm primary wedge is founder domain expertise combined with enterprise access. Penelope Jones PhD in Physics from Cambridge provides genuine credibility with engineering teams who are skeptical of software vendors with no hardware background. This is a meaningful moat in a technical buying environment where test engineers probe deeply on whether the software actually understands their domain.

The secondary wedge is data network effects. If Ohm can aggregate anonymized test data across multiple Fortune 100 customers in the same vertical, the platform pattern-recognition improves with each new customer. A late entrant without this data flywheel faces a compounding disadvantage.

The company is also differentiated by its narrow focus on specific, high-value verticals (wearables, EVs, batteries) where test methodologies are well-understood and customers are large, reducing competition from horizontal platforms.

---

## 6. Customer Profile

**Primary buyer:** Director or VP of Engineering / Head of Test Engineering at a Fortune 100 manufacturer in automotive (EV), consumer electronics (wearables), or energy (batteries).

**End users:** Test engineers, hardware systems engineers, and program managers who own test execution and data analysis.

**Buying dynamic:** Long enterprise sales cycles (6-18 months) with significant procurement and IT security review, requiring a land-and-expand motion — start with one program or product line, prove ROI, then expand to the broader organization.

**Customer size:** The Fortune 100 positioning indicates intentionally large initial customers, implying high ACV potential but longer time to revenue.

---

## 7. Business Model and Pricing

No public pricing is available. Based on the enterprise focus, likely business model structures include:

- **Annual SaaS license** with per-seat or per-program pricing, structured around the number of active test programs or data volume processed
- **Platform fee plus usage** for AI inference costs on large test datasets
- **Professional services and integration fees** for initial deployment and connector configuration with customer test infrastructure

Given Fortune 100 buyers and the productivity value of compressing hardware development cycles (which can run to hundreds of millions of dollars per program), ACV is likely in the $100K-$1M range per customer. At 6 FTEs, the company is likely in early customer traction with a handful of design partners or paying pilots rather than at scale.

---

## 8. Competitive Landscape

- **Palantir AIP for Manufacturing**: General-purpose AI for industrial operations. Well-capitalized but not hardware-test-specific; requires heavy customization. Ohm competes on depth vs. breadth.
- **National Instruments (NI, now Emerson)**: Controls significant hardware test infrastructure (LabVIEW, TestStand) and moving into software analytics. Deeply entrenched in the lab but culturally hardware-first and slow to ship software innovation.
- **Samsara / Sight Machine**: Industrial IoT analytics oriented toward production monitoring, not R&D test programs.
- **Voltaiq / Battery Data Hub**: Battery-specific analytics platforms that likely overlapped with the earlier Byterat positioning.
- **Internal tools**: The biggest competitive force is inertia — large companies investing in internal data teams and building proprietary tooling. Ohm must demonstrate ROI clearly enough to win build-vs-buy arguments.

---

## 9. Expansion Path

The natural expansion sequence for Ohm is:

1. **Deepen within verticals** — battery chemistry to full EV powertrain; wearable sensors to full consumer electronics test programs — before broadening to new industries
2. **Cross-sell within enterprise accounts**: Once embedded in one product line at a Fortune 100, expand to adjacent programs and business units
3. **Vertical expansion**: Aerospace and defense (high-value test programs, similar data structures), medical devices (FDA validation testing), semiconductor (wafer-level testing data)
4. **Platform play**: As data accumulates, launch benchmarking and competitive analytics products allowing customers to understand their test efficiency relative to industry norms
5. **Prescriptive AI**: Move from descriptive analytics (what happened) to prescriptive recommendations (what test program to run next) — the highest-value capability and strongest retention driver

---

## 10. What Is Missing from Public Data

- **Revenue and customer count**: No disclosed ARR, customer logos, or growth metrics. The Fortune 100 claim is unverifiable from public data.
- **Rebrand story**: The Byterat-to-Ohm evolution is opaque. Was this a full pivot, a rebrand, or a product evolution? Whether core battery analytics IP carries forward matters significantly for competitive positioning.
- **Integration depth**: How tightly does Ohm integrate with existing lab infrastructure? Are there certified connectors for major equipment vendors (Arbin, Maccor, NI TestStand) or does each deployment require significant custom engineering?
- **Data retention and IP model**: Does Ohm retain customer test data? How is cross-customer learning managed without IP leakage concerns — a significant barrier for Fortune 100 customers in competitive industries.
- **Regulatory considerations**: Battery and EV test data may be subject to ITAR or other export control regimes.
- **Go-to-market motion**: Is Ohm selling direct or leveraging channel partners such as equipment vendors or system integrators?

---

## 11. Founder Interview Questions

1. You went from Byterat (battery-focused, $4M seed in Oct 2023) to Ohm with a broader hardware testing platform. Walk us through what changed — what did you learn from customers that drove the expansion, and what, if anything, was left behind?

2. How does the data model work when you serve Fortune 100 customers in the same vertical — battery manufacturers who are direct competitors of each other? What commitments have you made about data isolation, and how does that affect your ability to build cross-customer pattern recognition?

3. You have 6 people and are targeting Fortune 100 buyers with what are likely 12-18 month enterprise sales cycles. What does your current ARR look like, and what does the pipeline tell you about your path to sustainable unit economics?

4. Your founder background is in physics — how deeply does Ohm AI understand hardware test semantics vs. treating it as generic time-series data? Can you walk through a specific example where domain physics knowledge meaningfully changes the recommendation the platform makes?

5. How do you win against National Instruments, which controls the test execution infrastructure and is building out analytics layers? What is the technical barrier to NI shipping a competitive feature set?

6. Test engineers at Fortune 100 companies are notoriously skeptical of software vendors with no lab experience. How does your sales motion address this credibility gap, and who is your actual champion within these organizations?

7. What does the integration process look like for a new customer? How long does onboarding take, how many engineering hours does it require from the customer side, and what are the most common deployment blockers?

8. Battery and EV test data can be subject to ITAR and other export controls. Have you encountered this in your customer base, and how does your data architecture handle regulated test programs?

9. The EV industry is consolidating rapidly — some of your likely customers may be acquired or restructured. How do you protect the business from customer concentration risk when selling to a small number of large accounts?

10. Where is the platform weak today in a way that is honestly not obvious from the outside — what capability gap do you know exists that could be exploited by a better-funded competitor in the next 18 months?
