import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

MEMOS = {}

MEMOS["slicker"] = r"""# Slicker — VC Investment Memo

**Batch:** S23 | **Stage:** Early (2-person team) | **HQ:** London, UK | **Founded:** 2023

---

## 1. Industry Reality and Underlying Pain

Subscription businesses lose between 20% and 40% of revenue to involuntary churn from failed payments — not because customers want to leave, but because a card expires, a bank declines on a technicality, or a balance sits temporarily short. Payment networks issue soft declines, hard declines, insufficient funds flags, and issuer-specific quirks that generic billing systems cannot interpret or act on intelligently. Stripe, Chargebee, and Recurly all include basic retry logic, but their retry schedules are static — retry on day 3, day 7, day 14 — without reading the actual failure signal or the customer behavioral context. For a SaaS company with a $500 ACV and 10,000 subscribers, even a 2% involuntary churn rate represents $1M+ of annual revenue leaving without a single cancellation click.

The problem compounds globally. A corporate Amex in Singapore declined for velocity limits behaves completely differently from a consumer debit card in Germany hitting an overdraft. Rule-based systems apply one playbook to all of them.

---

## 2. Why This Problem Deserves a Company Now

**Machine learning is mature enough for meaningful retry models.** Payment networks expose granular decline codes (insufficient funds vs. do-not-honor vs. card lost) that an ensemble ML model can parse with far higher precision than human-defined schedules. Until recently, there was not enough normalized training data or compute efficiency to build this economically for smaller subscription businesses.

**Subscription economy has scaled into a massive installed base.** Hundreds of thousands of SaaS, media, health, and e-commerce subscription businesses now process recurring payments. The aggregate failed payment volume is enormous — creating rich model training signal and a very large serviceable market.

**Performance-based pricing removes adoption friction.** Slicker earns only when revenue is recovered. This aligns incentives perfectly with the customer and eliminates the usual SaaS adoption objection.

---

## 3. What Customers Did Before

Before solutions like Slicker, subscription businesses had four options:

1. Accept native retry logic from their billing provider — coarse, calendar-based, not personalized to failure type.
2. Hire dunning email vendors (Churnbuster, Stunning) — these send reminder emails but cannot touch retry timing or interpret decline reasons.
3. Build in-house retry logic — expensive, distracts engineering from core product, rarely sophisticated enough to beat static schedules.
4. Accept the loss — the majority wrote off involuntary churn as a cost of doing business without measuring it rigorously.

The baseline is largely passive: companies retry 2-3 times over two weeks and send a card-update email. Slicker's AABB testing framework makes this comparison explicit and auditable.

---

## 4. Product Mechanics

Slicker operates in four layers:

**Monitor:** Connects via native integrations to payment processors (Stripe, Chargebee, etc.) and ingests every failed transaction with its associated decline code and contextual metadata.

**Decide:** An ensemble of ML models evaluates each failure and answers three questions — whether to retry, when to retry, and how to communicate. Models incorporate network-level decline messages, gateway error codes, customer behavioral history, issuer-specific quirks, regional rules, and public holiday calendars. A corporate Amex velocity block gets a same-day retry; an insufficient-funds consumer card waits for likely paycheck timing.

**Act:** Slicker triggers a smart retry through existing payment rails or sends a hyper-personalized dunning email with a one-click payment link — only when customer action is the only viable recovery path. Communications are tailored by failure reason, sequence stage, and engagement history.

**Prove:** The evaluation layer runs AABB crossover testing — the same methodology used in clinical drug trials — to establish a statistically valid control group vs. treatment group. Slicker charges only when it demonstrably outperforms the baseline.

A payments analytics dashboard harmonizes one-time and recurring data across providers, with an AI assistant that answers plain-English questions about payment performance.

---

## 5. Key Wedge and Differentiation

**Statistical rigor as a sales tool.** The AABB crossover methodology is rare in the industry. Competitors claim recovery rates but cannot prove causality cleanly. Slicker runs a clinical-trial-style proof of value before charging — a powerful trust-builder that creates a contractual commitment to performance.

**Failure-type intelligence.** The model distinguishes between failure classes in a way rule-based systems cannot. A consumer debit hitting a balance limit needs entirely different treatment than a corporate Amex with a velocity block. This is genuinely differentiated when the model is trained on sufficient labeled data.

**Founder pedigree in payments infrastructure.** CEO Dani Penev built global bank transfer solutions at Stripe and Thought Machine — direct knowledge of issuer behavior, network rules, and retry economics that most founders lack.

---

## 6. Customer Profile

**Primary:** B2B and B2C SaaS companies, subscription media, subscription health/wellness, and DTC e-commerce with recurring billing. Sweet spot is businesses with $1M-$50M ARR — large enough to have meaningful failed payment volume, small enough that building in-house tooling is not justified.

**Secondary:** Any business using Stripe, Chargebee, Recurly, or Braintree for recurring billing with card-on-file.

**Geographic focus:** UK and US initially, with European expansion plausible given the London base and Penev's background at Stripe and Thought Machine.

---

## 7. Business Model and Pricing

**Performance-based pricing** — Slicker earns a percentage of recovered revenue, with no fee if it fails to outperform baseline. Zero-risk trial for the customer means very short sales cycles and high conversion once the evaluation is complete.

The risk-reward is favorable: recovered payments are incremental revenue, not a transfer from existing revenue. At scale, a blended SaaS + performance model would improve revenue predictability.

**Gross margin profile:** Software-driven recovery with no capital at risk. COGS is primarily cloud compute and payment API costs. Gross margins should approach 70-80% at scale.

---

## 8. Competitive Landscape

| Competitor | Approach | Limitation |
|---|---|---|
| Churnbuster / Stunning | Dunning emails only | Cannot touch retry timing; no ML on decline codes |
| Stripe Revenue Recovery | Native to Stripe; basic smart retries | Tied to one processor; limited customization |
| Chargebee / Recurly native | Calendar-based retries | No failure-type intelligence; no cross-processor view |
| Paddle | Merchant of record model | Only for Paddle customers; no transparency into retry logic |

Slicker's cross-processor architecture and clinical-proof evaluation model are meaningful differentiators versus both billing-native tools (processor-specific) and dunning-only tools (no retry control).

Primary moat risk: Stripe could build this natively with their own data advantage. Slicker's defense must be (a) cross-processor unification — something Stripe cannot offer — and (b) the third-party analytics layer that aggregates across the full payment stack.

---

## 9. Expansion Path

**Near-term:** Deepen recovery across more processor integrations (GoCardless for ACH/BACS, Adyen for enterprise) and expand dunning communications with SMS and WhatsApp.

**Medium-term:** The analytics dashboard — with harmonized data across all payment providers — expands naturally into broader payments intelligence: churn prediction, payment method optimization recommendations, and fraud signal identification.

**Long-term:** Payment orchestration. With cross-processor visibility, Slicker could recommend or execute automatic routing to the processor most likely to succeed for a given transaction — a much larger market than recovery alone.

**Geographic:** US expansion is the priority given market size, followed by EU (strong SaaS concentration in UK, Netherlands, Germany).

---

## 10. What Is Missing from Public Data

- Actual recovery rates achieved — all claims are directional; no audited case studies with specific percentages are published.
- Revenue and customer count — with a 2-person team and no disclosed funding beyond YC, current ARR and live customer count are entirely unknown.
- Processor coverage breadth — which payment processors are natively integrated today versus on the roadmap is not disclosed.
- Model training data volume — the quality of ML models depends heavily on labeled failure data; unclear how much proprietary training data has been accumulated.
- Take rate — the exact percentage of recovered revenue charged is undisclosed; this is the single biggest lever on unit economics.
- Customer retention — whether subscription businesses stay long-term or churn after the initial evaluation is unknown.

---

## 11. Founder Interview Questions

1. What is your current ARR, and how many subscription businesses are actively live on the platform today — and what is the average recovery rate lift versus baseline you have achieved across those customers?

2. Walk me through the AABB testing methodology in concrete terms: how long does a typical evaluation run, what statistical significance threshold do you require before declaring a win, and have you ever had an evaluation where Slicker did not outperform baseline?

3. Which payment processors and billing platforms are you natively integrated with today, and what is the technical lift to add a new processor — weeks of engineering or days?

4. The take rate on recovered revenue is the core unit economics lever: what is it, and have you experimented with moving toward a hybrid SaaS plus performance model to improve revenue predictability?

5. Stripe has a smart retry product built natively. For a Stripe-native SaaS business, why should they use Slicker rather than enabling Stripe Revenue Recovery — and what is the concrete head-to-head recovery rate difference you have measured?

6. Your ML models interpret decline codes and issuer behavior — how much labeled training data do you have, from how many processors, and how does the model perform on processors you have only recently integrated versus ones with deep historical data?

7. What does the sales motion look like today — who is the buyer, what is the typical sales cycle length, and what is the conversion rate from evaluation to paid contract?

8. Have you seen any indication that Stripe, Chargebee, or Recurly could replicate your AABB evaluation methodology? What stops them from simply copying the clinical-proof framing?

9. You are a 2-person team. What does the next 12 months look like in terms of hiring — where do the first 3-5 headcount go, and how does that change the product roadmap?

10. The payments analytics dashboard covering one-time and recurring data across providers sounds like a second product. Is that a strategic land-and-expand motion or a retention feature — and how much of current customer usage time is spent in analytics versus the recovery workflow?
"""

MEMOS["slope"] = r"""# Slope — VC Investment Memo

**Batch:** S21 | **Stage:** Growth | **HQ:** San Francisco, CA | **Founded:** 2021 | **Team:** 16

---

## 1. Industry Reality and Underlying Pain

Small and medium business lending is a $700B+ annual originations market in the US alone, yet it remains one of the most capital-inefficient segments of financial services. The core problem is data: banks and fintech lenders underwrite SMBs using consumer credit models (FICO scores built on consumer payment behavior), manual review processes that take days or weeks, stale quarterly financials, and thin-file situations where businesses simply lack conventional credit history. This mismatch causes two simultaneous failures — lenders reject creditworthy businesses they cannot see clearly, and they approve higher-risk borrowers they cannot model accurately.

SMB bank transaction data is the richest available signal, but it is notoriously difficult to use: transactions arrive unlabeled (a $4,200 ACH credit could be revenue, a business-to-business transfer, a loan disbursement, or a tax refund), business names are cryptic abbreviations, categorization schemas built for consumers do not map to B2B commerce patterns, and cash flows are volatile in ways that consumer income models do not account for. The result: most lenders skip this data or process it with crude heuristics, leaving enormous underwriting alpha on the table.

---

## 2. Why This Problem Deserves a Company Now

**LLMs have made business transaction understanding tractable.** The categorization problem — interpreting what an unlabeled SMB transaction means in context — is precisely the kind of semi-structured language task where transformer models excel. Slope Transformer, described as the first LLM specifically trained on SMB transaction dialects, represents a qualitative leap over rule-based or consumer-model approaches.

**Open banking and data aggregation infrastructure has matured.** Plaid, Finicity, and direct bank APIs now provide programmatic access to transaction history for a broad set of SMBs. The raw data pipeline that was manual or fragmented five years ago is now accessible via API in near-real-time.

**Embedded lending demand is accelerating.** Vertical SaaS platforms — e-commerce, wholesale distribution, field service, construction — increasingly want to offer working capital to their business customers as a retention and monetization feature. Slope's embedded credit infrastructure directly addresses this demand.

**Strategic validation from J.P. Morgan and Sam Altman.** Raising from J.P. Morgan in 2024 and from Sam Altman in 2023 signals both fintech credibility (JPM is a top SMB lender and understands the underwriting problem intimately) and AI credibility (Altman's participation validates the LLM-native approach).

---

## 3. What Customers Did Before

**Banks and traditional lenders** relied on: (1) manual underwriting using tax returns and bank statements processed by human analysts, (2) FICO scores as a primary filter that excludes many viable SMBs, and (3) quarterly or annual financial statements that are stale by the time a credit decision is needed. Approval timelines of days to weeks were standard.

**Newer fintech lenders** (OnDeck, Kabbage, Fundbox) built proprietary transaction models but still struggled with categorization accuracy and largely relied on proprietary data lakes rather than transferable underwriting infrastructure.

**Vertical SaaS platforms** that wanted to add embedded lending either built their own credit infrastructure (expensive, requires a lending license) or partnered with balance-sheet lenders who brought rigid underwriting criteria not calibrated to their specific merchant base.

---

## 4. Product Mechanics

Slope operates across two interlinked products:

**Slope Transformer — the SMB Transaction LLM:** Raw bank transaction data is fed into a transformer model fine-tuned on SMB transaction patterns. The model performs: (a) merchant identification and disambiguation, (b) transaction categorization with a proprietary business-specific taxonomy, (c) revenue vs. COGS vs. expense classification, (d) recurring vs. non-recurring income identification, and (e) entity resolution to detect connected accounts, inflated volumes, or duplicate accounts. Output: clean, structured financials derived directly from transactions — revenue, COGS, gross margin, operating expenses — reconstructed without manual input. Accuracy claimed: 99% in major categories including income, revenue, and debt.

**SlopeScore — the SMB Cashflow Risk Score:** A single predictive score derived from transaction-level financials. Designed to work alongside (not replace) FICO/bureau data. The score is FCRA-compliant and explainable, dynamically updated as cash flow conditions change, calibrated for business-specific seasonality and volatility, and validated against $500M+ in SMB loan originations Slope has made with its own capital.

**Embedded Credit Module:** For platforms wanting to offer working capital to business customers, Slope provides full credit infrastructure — application flow, underwriting, line of credit decisioning — powered by SlopeScore.

**Key proof point:** A top-10 bank case study citing $868M in new profitable originations, +14% increase in approval rate, and $5M reduction in losses.

---

## 5. Key Wedge and Differentiation

**Domain-specific LLM trained on SMB transaction data.** Consumer-facing LLMs or generic categorization models cannot handle the dialectical complexity of business transaction data — abbreviations, B2B-specific payment patterns, ACH batch naming, industry-specific terminology. A model trained on millions of labeled SMB transactions has a data moat that compounds with every new lender.

**First-party capital deployment as model validation.** Having deployed $500M+ in originations using their own capital is an extraordinary proof point. Slope's models are battle-tested against real credit losses, not just backtested on historical data. This is a fundamental trust signal for institutional lender customers.

**Dual revenue model.** Slope generates returns as a data/infrastructure provider (SlopeScore licensing) and as a capital deployer (embedded credit). The data business is capital-light and scalable; the credit business validates the models in real-time. This is a structural advantage over pure data vendors who cannot prove their scores work.

**Network effect via data flywheel.** Every lender using SlopeScore exposes Slope to more transaction data, more credit outcomes, and more model feedback — making the score progressively more accurate over time.

---

## 6. Customer Profile

**Primary — Institutional lenders:** Banks, credit unions, and fintech lenders with SMB loan portfolios who want to improve approval rates and reduce losses. Decision-maker: Chief Credit Officer or Head of SMB Lending.

**Secondary — Vertical SaaS platforms:** E-commerce platforms, wholesale distribution software, construction management tools — any vertical SaaS with business customers who need working capital. Decision-maker: VP Product or Chief Revenue Officer.

**Tertiary — B2B marketplaces:** Two-sided marketplaces where suppliers need working capital against receivables. Lawrence's family background in wholesale may mean early traction in distribution verticals.

---

## 7. Business Model and Pricing

**SaaS/API licensing:** Lenders pay per transaction enrichment call or per SlopeScore pull. This is the scalable, capital-light revenue stream.

**Revenue share / interest income:** On the embedded credit product, Slope may earn a portion of the interest rate spread or a fee on originations.

**Capital deployment:** Slope has deployed $500M+ with its own capital — suggesting a balance sheet component that generates interest income directly.

The combination of data licensing (recurring, scalable) plus capital income (higher yield) is a powerful structure, but it introduces balance sheet risk that pure software businesses avoid. The strategic direction of maximizing the data/infrastructure business while using the balance sheet primarily for model validation seems right.

---

## 8. Competitive Landscape

| Competitor | Approach | Limitation |
|---|---|---|
| Plaid / Finicity | Transaction aggregation only | No SMB-specific categorization or scoring |
| Nova Credit | Cross-border credit bureau | Consumer focus; no SMB transaction model |
| Ocrolus | Document processing (bank statements) | OCR/extraction focus; no LLM-level categorization |
| Kabbage (Amex) | Proprietary SMB credit model | Internal only; not a data/infrastructure product |
| Codat | B2B financial data APIs | Aggregation layer; no scoring or risk model |

Slope's combination — purpose-built LLM + FCRA-compliant score + first-party capital validation — creates a defensible position. The primary threat is a large data aggregator (Plaid) or credit bureau (Equifax, Experian) deciding to build SMB-specific categorization models. Both have data advantages but would face the same model training challenges Slope has already solved.

---

## 9. Expansion Path

**Near-term:** Deepening SlopeScore adoption among banks and credit unions — the institutional lender market is vast and underpenetrated. The JPM relationship could be a reference that unlocks mid-tier bank conversations.

**Medium-term:** International expansion — SMB lending data challenges are universal. UK, Canada, Australia, and Germany all have open banking frameworks that would allow Slope's transaction enrichment to work with local bank data.

**Long-term:** Continuous portfolio monitoring — once a lender has SlopeScore at origination, Slope has a natural upsell into continuous monitoring (detecting deteriorating cash flow before default), covenant monitoring, and early warning systems. This is a stickier, higher-value product than one-time scoring.

**Platform expansion:** The same transaction intelligence powering SMB credit decisions could power SMB accounting automation, tax preparation, or cash flow forecasting — a broader financial operations play.

---

## 10. What Is Missing from Public Data

- SlopeScore pricing — the per-score or per-enrichment economics are not disclosed; critical to modeling the data business at scale.
- Balance sheet details — how the $500M in originations was funded and what credit losses look like are undisclosed.
- Revenue split — the proportion of revenue from data licensing vs. capital deployment vs. embedded credit is unknown; the margin profile differs significantly.
- Customer concentration — if revenue is highly concentrated in a single top-10 bank, the retention risk is meaningful.
- Model accuracy on diverse SMB types — the 99% accuracy claim needs context: what industries, geographies, transaction volumes?
- Regulatory posture — the ECOA/fair lending validation methodology for the AI model is not discussed publicly.

---

## 11. Founder Interview Questions

1. The case study cites $868M in new profitable originations for a top-10 bank — what is the full ROI calculation, including implementation cost, integration timeline, and how long it took to achieve those results from go-live?

2. SlopeScore is described as FCRA-compliant and explainable — how do you handle adverse action notices when the score is derived from an LLM, and have you had any fair lending examination or regulatory challenge on the model?

3. You have deployed $500M+ in originations with your own capital. What is the credit loss rate on that portfolio, and how does it compare to the baseline bank rates you are trying to improve on?

4. What does the Slope Transformer training data look like — how many distinct SMBs, what industries, what geographies, and how does model accuracy hold up on industries with irregular or seasonal cash flows like construction or agriculture?

5. J.P. Morgan is an investor and presumably a potential customer — are they a live SlopeScore customer, and if so, is the $868M case study JPM? If not, what is the conversion path from strategic investor to paying customer?

6. What is the unit economics of the SaaS/API business — what is the average contract value for a lender using SlopeScore, what does the sales cycle look like with a bank, and what is the net dollar retention once a lender is live?

7. The biggest competitive risk is Plaid, Experian, or Equifax building a purpose-built SMB scoring model. What data or technical advantage do you have that would prevent them from replicating SlopeScore in 18 months if they decided to?

8. Lawrence's family background in wholesale inspired the company — do you have meaningful traction in wholesale distribution verticals specifically, and is there a playbook to dominate a single vertical before expanding broadly?

9. How do you handle thin-file SMBs with limited bank transaction history — is SlopeScore useful for a business with only 3 months of transaction data, or does model accuracy require a longer lookback window?

10. What is the 36-month vision: are you primarily a data and infrastructure business (SlopeScore used by thousands of lenders), an embedded finance platform (powering lending programs across vertical SaaS), or do you intend to become a direct lender at scale? The capital allocation strategy differs significantly depending on the answer.
"""

MEMOS["smarthelio"] = r"""# SmartHelio — VC Investment Memo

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
"""

MEMOS["snapcalorie"] = r"""# SnapCalorie — VC Investment Memo

**Batch:** S21 | **Stage:** Early Growth | **HQ:** New York City, NY | **Founded:** 2021 | **Team:** 5

---

## 1. Industry Reality and Underlying Pain

Nutrition tracking is one of the most evidence-backed behavioral interventions for weight management and metabolic health — study after study shows that people who track what they eat consume fewer calories and achieve better health outcomes. And yet, fewer than 5% of people who start calorie tracking stick with it for more than a few weeks. The reason is not motivation: it is the friction of the tracking act itself.

Manual food logging in apps like MyFitnessPal or Lose It requires typing in each ingredient, estimating portion sizes, searching through databases of millions of food entries, and assembling a meal from component parts — a process that takes 3-10 minutes per meal for anything more complex than a packaged food with a barcode. This is cognitively demanding and disruptive to the eating experience. The dropout rate is not a product failure; it is the inevitable result of asking humans to perform clerical data entry three times a day indefinitely.

The downstream problem is significant: obesity affects 40%+ of US adults, metabolic syndrome is epidemic, and GLP-1 medications (Ozempic, Wegovy, Mounjaro) are creating a massive new cohort of patients who need precise nutritional tracking to optimize their drug effectiveness and prevent muscle loss.

---

## 2. Why This Problem Deserves a Company Now

**Computer vision has crossed the accuracy threshold.** SnapCalorie's team previously published a CVPR paper demonstrating the first algorithm to outperform a professional nutritionist at calorie counting from photos. This is the technical foundation — not an aspirational claim but a peer-reviewed, conference-validated result. The founders co-built Google Lens and the Cloud Vision API.

**GLP-1 adoption is creating a new clinical nutrition market.** The explosive growth of semaglutide and tirzepatide prescriptions (tens of millions of patients) is creating unprecedented demand for precise nutrition tracking. Patients on GLP-1s need to optimize protein intake, monitor muscle mass preservation, and track macronutrients — not just calories. This shifts nutrition tracking from a wellness behavior to a clinical necessity.

**Multimodal AI has dramatically improved food recognition.** Modern vision-language models can identify dishes, estimate portion sizes in 3D, and reason about ingredient composition in ways that were technically impossible 3-4 years ago.

---

## 3. What Customers Did Before

**Manual food logging in database apps (MyFitnessPal, Cronometer, Lose It):** Users search for each food, select from a database, estimate portion size, and repeat for every component. Studies show MyFitnessPal users consistently underestimate caloric intake by 20-30% because the friction causes them to skip meals or under-report.

**Photo logging with manual portion estimation:** Apps like Noom allow users to photograph meals but still require manual entry to log them. The photo is for accountability, not automatic tracking.

**Working with a registered dietitian:** Accurate but expensive ($100-$300/session) and requires self-reporting which introduces the same friction and bias.

**Giving up:** The majority of people who want to track nutrition simply do not, because the friction outweighs the motivation within days or weeks of starting.

---

## 4. Product Mechanics

SnapCalorie's core workflow is three steps: take a photo of the meal, receive an instant calorie and nutrition estimate, and optionally confirm or adjust. The AI identifies individual food items in the photo, estimates portion sizes from visual cues (plate size, food volume, relative scale), and queries a nutrition database to return macronutrient information.

Key technical differentiators:

**Portion size estimation from single photos.** This is the hardest problem in food photography. SnapCalorie's team has specifically worked on 3D volume estimation from 2D images — the same geometric reasoning that underlies Google Lens.

**Mixed dish decomposition.** A plate of chicken tikka masala cannot be looked up in a food database as a single entry — it must be decomposed into rice, chicken, sauce, cream, and spices with their respective weights. This is a classification plus reconstruction problem that the team's CVPR work directly addresses.

**Accuracy claim: 2x a trained nutritionist.** A trained nutritionist achieves roughly 80% accuracy on calorie estimates; 2x would imply 95%+ accuracy — sufficient for clinical-grade use.

Stated metrics: 100K+ active users, profitable.

---

## 5. Key Wedge and Differentiation

**Founding team is uniquely credentialed.** Wade Norris co-led the 100+ researcher Mobile Vision team at Google AI, co-founded Google Cloud Vision API and Google Lens, and published the specific CVPR paper that beat professional nutritionist accuracy at calorie counting. Scott Baron brings 12 years of aerospace systems engineering with advanced data science applications.

**Published peer-reviewed accuracy benchmark.** Having a CVPR paper to point to is a scientific moat that takes years and significant research investment to replicate. It signals that the team thinks rigorously about ground truth and measurement.

**Profitable with 100K+ active users.** Profitability at this scale, with a 5-person team, implies very efficient distribution and either strong organic growth or very low customer acquisition cost.

**Existing track record across multiple companies.** Wade Norris also co-founded The Spaghetti Detective (the most popular paid software in 3D printing) — demonstrating the ability to build and grow a consumer software business from scratch.

---

## 6. Customer Profile

**Primary — Health-conscious consumers:** People actively trying to manage weight, improve athletic performance, or track nutrition for health reasons. This is the mass-market tier, served by the free app with freemium conversion.

**Secondary — GLP-1 patients:** A rapidly growing clinical cohort with medically-motivated need for precise macro tracking. These users have higher willingness to pay. A B2B2C partnership with GLP-1 prescribers or digital health platforms could be a significant distribution channel.

**Tertiary — Dietitians and nutrition coaches:** Professionals who want to assign food logging to clients and receive accurate data without requiring clients to perform manual entry.

**Geographic:** NYC-based, likely US-focused, but food photo tracking has particularly strong cultural adoption in East Asia (Japan, Korea, China).

---

## 7. Business Model and Pricing

**Consumer freemium:** The core app is described as free. The primary distribution model is free user acquisition with conversion to premium features — meal planning, detailed macro tracking, integration with health apps (Apple Health, Garmin, Oura).

**Premium subscription:** Presumed to be the primary monetization vehicle — monthly or annual subscription for advanced features, unlimited photo logging, detailed nutrition breakdown, meal planning, and export capabilities.

**B2B/Clinical:** Undisclosed but natural expansion — selling to GLP-1 digital health platforms, corporate wellness programs, registered dietitian practices, or hospital nutrition departments.

**Profitable with 5 people and 100K+ active users** suggests either a meaningful premium conversion rate or effective B2B revenue, or both.

---

## 8. Competitive Landscape

| Competitor | Approach | Limitation |
|---|---|---|
| MyFitnessPal (Under Armour) | Manual food database logging | Photo feature exists but does not auto-log; relies on manual search |
| Lose It | Manual + barcode scanning | No meaningful computer vision for portion estimation |
| Noom | Photo for accountability; coaching model | Manual logging; photo not auto-analyzed |
| Calorie Mama / Bitesnap | Early food photo recognition | Accuracy not peer-validated; limited portion estimation |
| ChatGPT / GPT-4V | Generic multimodal LLM | Can estimate calories from photos; not a tracked-history app |

The key competitive dynamic to watch: Apple, Google, and Samsung all have strong incentives to build food photo tracking natively into their health platforms. This is the primary existential risk for SnapCalorie as a standalone app.

SnapCalorie's defense is accuracy (peer-reviewed, validated vs. general-purpose models), depth of nutrition analysis (macros, micronutrients, meal planning), and the longitudinal history/habit layer that a one-off LLM query cannot provide.

---

## 9. Expansion Path

**Near-term:** GLP-1 patient market is the most compelling near-term expansion. A B2B2C partnership with a digital health platform serving GLP-1 patients (Ro, Noom, Form Health) could drive large-scale distribution without high consumer CAC.

**Medium-term:** API/SDK for nutrition tracking — selling the computer vision accuracy layer to other health apps that want to add photo-based food logging without building the model themselves.

**Long-term:** Longitudinal nutrition intelligence — a large dataset of real-world meal photos with verified caloric content is an extraordinarily valuable training asset. At scale, SnapCalorie could build the definitive food recognition dataset.

**International:** Japan and South Korea have high smartphone penetration, strong health consciousness, and distinctive cuisines that existing food databases serve poorly.

---

## 10. What Is Missing from Public Data

- Revenue and monetization structure: The app is described as free, but the business is described as profitable — the monetization mechanism is not disclosed.
- Accuracy breakdown by cuisine and meal type: The 2x nutritionist accuracy claim is not validated publicly by a third party across diverse real-world meal types.
- Active vs. MAU distinction: Different sources cite 100K+ active users and 500K+ MAUs — the actual retained user base definition matters greatly.
- GLP-1 strategy: Whether the team has thought specifically about clinical market positioning is not disclosed.
- Competitive technical moat: As GPT-4V and Gemini Vision improve, the gap between SnapCalorie's specialized model and general-purpose multimodal LLMs may narrow.
- B2B revenue: Whether there is any existing B2B or enterprise revenue beyond the consumer app is undisclosed.

---

## 11. Founder Interview Questions

1. The business is described as profitable with 5 people and 100K+ active users — what is the monetization structure, and what is the approximate ARR or monthly revenue that makes this profitable at this team size?

2. The 2x nutritionist accuracy benchmark is the cornerstone product claim — how was that measured, on what dataset, and how does the accuracy hold up on diverse real-world meals (restaurant food, mixed-cuisine dishes, portion estimation for liquids and sauces) versus the controlled conditions of a CVPR paper?

3. GLP-1 adoption is creating a massive new clinical need for precise nutrition tracking — do you have a specific strategy to address this market, and have you had any conversations with GLP-1 digital health platforms or prescribers about integration or partnership?

4. Apple Health, Google Fit, and Samsung Health all have the technical capability to build photo-based food logging natively into their OS health platforms. How do you think about that existential risk, and what is your defensibility if one of the big platforms ships a native food logging feature?

5. You have built and monetized two prior software businesses (Google Lens co-founder, The Spaghetti Detective founder) — what specifically did you learn from The Spaghetti Detective about consumer software monetization that you are applying to SnapCalorie?

6. What is the user retention curve — what percentage of new users who log their first meal are still actively logging 30 days later, and 90 days later? This is the key metric for a behavior-change app.

7. The API/SDK model — selling your food recognition accuracy layer to other health apps — seems like a natural B2B expansion. Have you explored this, and if not, what is the strategic reasoning for staying consumer-only at this stage?

8. International expansion, particularly East Asia, seems compelling given food photo culture. What is the current geographic split of your user base, and have you noticed organic traction in any non-US markets that would inform an international strategy?

9. Regulatory: If you pursue clinical positioning (e.g., marketing to GLP-1 patients through clinical channels), what is your understanding of the FDA regulatory pathway, and have you had any guidance from the FDA on whether accurate calorie-counting claims would trigger medical device classification?

10. The longitudinal meal photo dataset you are building is potentially an extraordinary training asset. Have you thought about the data strategy — how you might license or monetize the dataset itself — and what your data use and privacy policies are regarding training on user-uploaded photos?
"""

MEMOS["snapmagic"] = r"""# SnapMagic — VC Investment Memo

**Batch:** S15 | **Stage:** Mature Early-Stage | **HQ:** San Francisco, CA | **Team:** 23

---

## 1. Industry Reality and Underlying Pain

Electronics design is one of the most painstaking, detail-intensive professions in engineering. The process of designing a printed circuit board (PCB) requires selecting electronic components from millions of options, obtaining accurate CAD models (schematic symbols and PCB footprints) for each selected part, placing and routing those components on a board, and validating the design against electrical, thermal, and manufacturing constraints. The component CAD model step — creating or finding an accurate schematic symbol and PCB footprint for a specific part — is a notorious time sink that can take hours per component when done from scratch.

The problem is structural: there are millions of distinct electronic components from thousands of manufacturers, each with slightly different pin configurations, package sizes, and tolerances. Component manufacturers historically did not provide standardized digital CAD models; instead, engineers had to read datasheets (PDFs with tables and diagrams) and manually translate them into their CAD tool's proprietary format. There are over 20 major PCB design tools on the market (Altium, KiCad, Eagle, OrCAD, EasyEDA, Fusion 360, etc.), each with incompatible file formats. Engineers at Apple, McLaren, and SpaceX are solving the same tedious translation problem as a hobbyist working on an Arduino project.

---

## 2. Why This Problem Deserves a Company Now

**AI has unlocked automatic CAD model generation.** SnapMagic's AI-assisted design tool uses computer vision and OCR to interpret component datasheets and automatically generate schematic symbols and PCB footprints — a process that previously took hours per component can now take minutes.

**The component library network effect is now defensible at scale.** SnapMagic (formerly SnapEDA) has accumulated CAD models for millions of components, used by 1.5-2 million engineers globally, with 4 million+ CAD model downloads per year. This is a data moat that took a decade to build.

**LLM-based circuit design assistance is now technically feasible.** The company's Design 2 product — described as auto-completing circuit board designs with helpful recommendations and allowing engineers to interact with their design in natural language — represents the application of LLM capabilities to circuit design. This is analogous to GitHub Copilot for code, but for hardware.

**Semiconductor shortage created acute demand for component alternatives.** VentureBeat covered SnapEDA specifically helping manufacturers find alternate chips during the 2020-2023 shortage — demonstrating that the platform's value extends beyond initial design into supply chain resilience.

---

## 3. What Customers Did Before

**Manual datasheet interpretation:** Engineers read PDF datasheets, extracted pin numbers, tolerances, and package dimensions, and manually entered this data into their PCB design tool. Hours of work per new component; error-prone.

**OEM component portals:** Some manufacturers (Texas Instruments, Analog Devices) provide CAD models for their own components directly — but only for their own parts, in limited tool formats, with variable quality.

**Ultra Librarian, SamacSys:** Direct competitors — component library aggregators that provide CAD models. These services exist but have historically had coverage gaps and quality issues. SamacSys has been integrated into Mouser and DigiKey as an embedded library service.

**Internal component libraries:** Large companies (Apple, Lockheed, Boeing) have dedicated teams building and maintaining internal component libraries — extremely expensive, redundant with industry-wide effort.

**Waiting:** Engineers waiting for a critical component CAD model to be created, blocking the design from proceeding.

---

## 4. Product Mechanics

SnapMagic operates across three distinct product lines:

**SnapEDA (Part Selection and Library):** The original and flagship product. A search engine for electronic component CAD models — engineers search by part number, component type, or manufacturer, find the pre-made schematic symbol and PCB footprint, and download it directly into their PCB design tool. Covers millions of components, compatible with 20+ PCB tools.

**AI CAD Model Generation:** Using computer vision and OCR, SnapMagic reads a component datasheet and automatically generates the schematic symbol and PCB footprint. Described as saving hours compared to manual creation. A 24-hour custom model turnaround service also exists.

**Design 2 (AI Circuit Design Assistant):** Auto-completes circuit board designs with recommendations; allows engineers to interact with their design in natural language. Currently on a waiting list — not yet generally available.

**SnapMagic Store:** Pricing and availability data for electronic components across hundreds of distributors.

**SnapInsights (B2B Analytics for Component Suppliers):** A separate product line selling analytics to component manufacturers — showing how engineers are discovering their parts, which products are getting design-ins, and competitive benchmarking. Trusted by Vishay, TE Connectivity, Murata, TDK, Quectel, and others.

**Syndication:** Distributing component CAD models to distributors (DigiKey, Mouser), PCB design tools, and media sites.

---

## 5. Key Wedge and Differentiation

**Scale of the existing component library.** Having CAD models for millions of components, built over 10+ years, is a substantial data moat. New entrants face a cold-start problem.

**Network effects on both sides of a two-sided marketplace.** Engineers use SnapMagic because it has the parts they need; component suppliers pay for SnapInsights and syndication because SnapMagic has the engineers. This is a classic marketplace flywheel.

**Multi-tool compatibility.** Supporting 20+ PCB design tools means SnapMagic is the neutral infrastructure layer that no single tool vendor can replicate for competitive reasons.

**Design-in as the metric that matters.** Over 80% of engineers purchase the component they download from SnapMagic. Component manufacturers pay for this because a design-in is worth thousands of dollars in future revenue over the product's lifetime.

**Early mover in AI-assisted electronics design.** The pivot from SnapEDA to SnapMagic and the October 2023 TechCrunch article positions the company as the first significant AI player in electronics design. The brand recognition and distribution among 1.5M+ engineers means the AI product launches into a warm audience.

---

## 6. Customer Profile

**Free/Freemium — Engineers:** 1.5-2M engineers globally who use the component library to find and download CAD models. This includes professionals at Apple, McLaren Applied, and large aerospace/defense companies, as well as hobbyists and students.

**B2B — Component Suppliers (SnapInsights + Syndication):** Vishay, TE Connectivity, Murata, TDK, Quectel, Omron, Abracon — the world's major passive and active component manufacturers. Decision-maker: VP Marketing or Head of Product at component manufacturer.

**B2B — PCB Design Tool Vendors and Distributors:** Embedding SnapMagic's component library directly into PCB design tools or distributor sites (DigiKey, Mouser) as an integrated search experience.

**Emerging — Enterprise Design Teams:** Large companies with sophisticated PCB design teams who need AI-assisted design recommendations at scale.

---

## 7. Business Model and Pricing

SnapMagic operates a multi-sided monetization model:

**Freemium consumer (engineer side):** Free component library access with premium subscription for advanced features, priority model creation, and unlimited downloads.

**B2B supplier analytics (SnapInsights):** Annual subscription from component manufacturers for analytics on design-in activity. Given the named customers (Vishay, TE, Murata), these are likely $50K-$500K+ annual contracts.

**B2B syndication:** Fees for distributing component CAD models to distributors, PCB tools, and media sites.

**Custom model creation:** Per-model fees for custom schematic symbol and PCB footprint creation.

**Emerging — AI Design Tool:** The Design 2 product (currently waitlisted) will likely be a subscription product for professional engineers.

The business model is intelligently layered: the free library creates scale and data; the supplier-side B2B products monetize the data and distribution network; the AI design tool is the next high-value layer.

---

## 8. Competitive Landscape

| Competitor | Approach | Limitation |
|---|---|---|
| SamacSys | Component library aggregator; embedded in DigiKey/Mouser | Strong distributor integration; no AI design tool |
| Ultra Librarian | Component library with CAD downloads | Older platform; less consumer-facing; no AI |
| Altium 365 / Octopart | Altium-owned component search and management | Tied to Altium ecosystem; not tool-agnostic |
| PartQuest (Zuken) | Component search for Zuken tools | Niche; limited to Zuken ecosystem |

The most interesting competitive dynamic is whether a general-purpose AI coding tool (Cursor, Copilot) could expand into hardware design. Schematic and PCB design files are increasingly text-based (KiCad uses human-readable formats) — making LLM-based design assistance more tractable than it was when proprietary binary formats dominated.

The primary moat question: can SamacSys or a large distributor (DigiKey, Mouser) replicate SnapMagic's AI design capabilities? They have the component data, but SnapMagic has the engineer community, the AI development roadmap, and the neutral multi-tool positioning.

---

## 9. Expansion Path

**Near-term:** General availability of Design 2 (the AI circuit design assistant) is the highest-leverage near-term move. Converting the 1.5M engineer user base from passive library users to active AI design tool users would dramatically increase engagement and monetization.

**Medium-term:** Enterprise agreements with large EMS (electronics manufacturing services) companies and OEMs who are designing thousands of PCBs per year.

**Component alternatives and supply chain intelligence:** A Supply Chain Intelligence product — integrated with distributor pricing and availability data — could command premium pricing.

**Long-term:** Becoming the operating system for electronics design. If SnapMagic can establish Design 2 as the AI design tool that works across all PCB tools, the network effect of being the cross-tool neutral layer is enormous.

**International:** Electronics design is global — Japan, Korea, Taiwan, Germany, and Israel all have dense electronics engineering communities.

---

## 10. What Is Missing from Public Data

- Revenue breakdown between consumer (premium subscriptions), B2B supplier analytics, and custom model creation — the relative scale of each is undisclosed.
- Design 2 (AI circuit assistant) status: The product is on a waiting list; unclear whether any customers are live and what the monetization model will be.
- Competitive intensity from SamacSys: SamacSys is deeply embedded in DigiKey and Mouser. SnapMagic's response to this integration is not publicly discussed.
- Funding history and total capital raised: The YC S15 batch was over a decade ago. Whether the company has raised external capital since then is not disclosed.
- Natasha Baker (founder/CEO) background: Founder bio is not publicly available in scraped data.
- AI design tool accuracy and capability: The Design 2 product is described in aspirational terms; no benchmarks, accuracy claims, or user testimonials are available.

---

## 11. Founder Interview Questions

1. SnapMagic has been operating since S15 (2015) — can you walk through the revenue trajectory over the last 10 years, including when the business became profitable (if it has), what the current ARR is, and how the shift from SnapEDA to SnapMagic has affected revenue mix?

2. SamacSys has deeply embedded its component library into DigiKey and Mouser — the two largest electronics distributors in the world. How do you think about that distribution advantage, and what is your strategy to maintain or grow the engineer user base relative to a competitor embedded in the default download experience?

3. Design 2 (the AI circuit design assistant) is the most exciting new product — what is the current status, how many engineers are on the waiting list, what does the product actually do today in concrete terms, and what is the pricing model you are testing?

4. Over 80% of engineers purchase the component they download from SnapMagic — this is an extraordinary design-in rate. How do you measure this, and how does this insight influence your monetization strategy with component suppliers?

5. The SnapInsights product (analytics for component suppliers) is trusted by Vishay, Murata, TE Connectivity, and others — what is the average contract value, how many paying supplier customers do you have, and what is the net revenue retention as suppliers experience the ROI of design-in analytics?

6. AI coding tools (Cursor, GitHub Copilot) are becoming the standard for software engineering. What is the equivalent for electronics design — and specifically, how does SnapMagic's AI circuit assistant differ from what an engineer could already do by pasting their schematic file into Claude or GPT-4o?

7. The component library took 10+ years to build. How does your AI model generation product change the supply-side economics — can you now generate accurate CAD models for new components in minutes rather than days, and if so, does that erode or strengthen your moat?

8. Your Crunchbase profile and the S15 batch suggest external fundraising history. What is your current funding status, total capital raised, and how much runway do you have?

9. The electronics design ecosystem is global — Japan, Korea, Taiwan, and Germany all have significant engineering communities. What is the geographic breakdown of your 1.5M users, and are there specific markets where SnapMagic has strong organic traction that you have not yet formally pursued?

10. If you look 5 years out, what does SnapMagic look like: is the primary value proposition the component library (expanded by AI generation), the AI design tool (Design 2), the supplier analytics platform (SnapInsights), or something new that you have not publicly announced yet?
"""

for slug, content in MEMOS.items():
    path = os.path.join(BASE, slug, "analysis.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.lstrip("\n"))
    char_count = len(content)
    print(f"Written: {slug}/analysis.md ({char_count:,} chars)")

print("All done.")
