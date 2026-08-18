
# Investment Memo: Taktile
**YC Batch:** S20 | **Founded:** 2020 | **Location:** Berlin, Germany (also NYC, London, Iasi) | **Team:** 150
**Website:** http://www.taktile.com | **Stage:** Growth
**Funding:** ~90M total (Index Ventures, Tiger Global, Balderton Capital, Goldman Sachs, YC)

---

## 1. Industry Reality and Underlying Pain

Financial institutions make thousands of high-stakes binary decisions every day -- approve or decline a loan, flag or clear a fraud transaction, onboard or reject a customer, escalate or resolve a compliance case. The hidden cost is enormous: a conservative credit model that rejects creditworthy applicants leaves revenue on the table; a permissive fraud model creates direct loss; a slow onboarding process loses customers to faster competitors. Until recently, automating these decisions meant either rigid rules engines (transparent but brittle and slow to adapt) or black-box ML models (adaptive but opaque and nearly impossible to audit for regulators). Neither path satisfied the fundamental requirement of financial services decision-making: fast, accurate, defensible, and compliant -- simultaneously. Manual review (human underwriters, fraud analysts) is expensive, slow, and does not scale.

## 2. Why This Problem Deserves a Company Now

Three forces converged to create the Taktile moment. First, LLM-based AI agents matured to the point where they could reliably execute multi-step reasoning tasks -- document review, data synthesis, rule application -- with enough consistency to trust in regulated contexts when properly constrained. Second, regulators in the EU (AI Act), UK (FCA), and US (OCC model risk guidance) began demanding explainability and human oversight in automated financial decisions, creating a compliance requirement that pure ML approaches struggle to satisfy but Taktile architecture addresses directly. Third, financial institutions under pressure to reduce cost bases became willing to invest in AI automation at a pace not seen before. The 90M in total funding reflects market timing and investor conviction that Taktile has found product-market fit at enterprise scale.

## 3. What Customers Did Before

Financial institutions used one of three approaches: (1) rules-based decision engines (Drools, Blaze Advisor, Pega) configured by business analysts -- fast and auditable but unable to adapt to complex patterns, (2) data science-built ML models (Python pipelines, Databricks, SageMaker) deployed after long development cycles and difficult to explain to regulators, or (3) human review teams -- underwriters, fraud analysts, compliance officers -- providing judgment at high cost, slow throughput, and inconsistent output. Most institutions used all three in combination, creating governance nightmares where a customer decision might touch a rules engine, a model, and a human reviewer with no unified audit trail. Taktile replaces this fragmented stack with a single platform where AI agents, business rules, and human review checkpoints operate under unified governance.

## 4. Product Mechanics

Taktile is an Agentic Decision Platform where specialist AI agents (designed by financial industry experts to replace specific manual tasks) are orchestrated alongside business rules and human review checkpoints within configurable decision workflows. The platform spans the customer lifecycle: onboarding and KYC, credit underwriting, AML and compliance screening, fraud detection, and claims processing. Key architectural capabilities include configurable guardrails (rules defining how agents operate to ensure outputs align with business policy), full chain-of-reasoning traceability (every AI-driven decision is explainable at the output level), continuous performance monitoring (real-time analytics on decision quality with drift detection), and best-in-class data connectivity (third-party data provider integrations without vendor lock-in). The platform deploys end-to-end solutions that a financial institution can configure and launch in weeks rather than months.

## 5. Key Wedge and Differentiation

The wedge is the combination of AI speed and regulatory-grade explainability within a single platform purpose-built for financial services. Generic AI automation platforms (Salesforce, ServiceNow, Microsoft Power Platform) can automate workflows but lack the financial services domain depth -- the pre-built specialist agents, the compliance guardrails, and the auditability for OCC, FCA, and BaFin review. Data science platforms (Databricks, H2O.ai) can build models but do not manage the human oversight layer. Taktile sits at the intersection: fast enough for real-time decisioning, explainable enough for regulatory audit, configurable enough for business teams to manage without full engineering cycles. With 200+ financial institution customers and Goldman Sachs as both investor and validation signal, Taktile has established clear product-market fit at enterprise scale.

## 6. Customer Profile

Primary: mid-market and large financial institutions -- regional banks, credit unions, fintechs, insurers, and payment processors -- who process high volumes of credit, fraud, compliance, or onboarding decisions and have either outgrown manual review or found their existing rules and ML systems too brittle. Geographic concentration in US, UK, Germany, and Eastern Europe. Typical buyer: Chief Risk Officer, Head of Credit, Head of Fraud and Financial Crime, or VP of Digital Transformation. Contract sizes for enterprise decision automation platforms in financial services typically range from 50,000 to M+ annually, with expansion driven by adding decision types or geographic markets.

## 7. Business Model and Pricing

Enterprise SaaS with annual contracts priced on decision volume, number of use cases deployed, or a platform license fee with usage-based components. At 150 employees and 90M raised, Taktile is almost certainly at 0M-0M+ ARR and growing. The Goldman Sachs investment in June 2026 signals a pre-IPO or high-growth institutional capital trajectory. The business model has strong retention characteristics: once a financial institution credit, fraud, and compliance decision workflows run through Taktile, switching cost is extremely high. The institutional knowledge encoded in configured agents and rules, the integration with core banking systems, and the regulatory audit trail all create deep entrenchment. Net revenue retention above 120% is likely as customers expand from one decision type to several.

## 8. Competitive Landscape

The decision intelligence and financial services AI automation market is contested at multiple levels. Direct competitors include Zest AI (credit underwriting AI, US-focused, well-funded), Provenir (cloud-native decisioning platform), Temenos (enterprise banking software with AI decisioning modules), and FICO (incumbent platform, rules-based with ML layers, deeply enterprise-installed). Emerging agentic platforms and risk-specific AI point solutions (Sardine for fraud, Unit21 for AML) compete at the use-case level. The key competitive questions are: can Taktile defend against FICO and Temenos who have existing customer relationships and can add AI features, and can it maintain superiority over nimble single-use-case AI players who go deeper in one specific decision type? Taktile answer is the breadth of the platform (all decisions, full lifecycle) combined with the governance layer that point solutions cannot replicate.

## 9. Expansion Path

Near-term: deepen penetration within existing customers by expanding the number of decision types automated -- if a customer started with credit, move to fraud, then AML, with each expansion generating incremental revenue at near-zero incremental CAC. Mid-term: geographic expansion -- the Iasi engineering office positions Taktile for Eastern European market penetration; the London office positions it for broader European financial services. The Goldman Sachs investment may also provide distribution access to Goldman financial institution network. Long-term: as the dataset of financial decisions accumulates across 200+ institutions, Taktile develops a proprietary benchmark and industry-intelligence layer that no point solution can replicate. Potential expansion into adjacent regulated industries (insurance, healthcare) where the same combination of AI speed and compliance oversight is required.

## 10. What Is Missing from Public Data

- Current ARR and net revenue retention -- with 90M raised and 150 employees the revenue base is material but not publicly disclosed
- Customer concentration -- are the 200+ institutions primarily smaller regional banks and fintechs, or does the customer base include major global banks validating true enterprise-grade deployment?
- Details on the Goldman Sachs relationship -- is Goldman a customer, a distribution partner, or purely a financial investor, and what does the arrangement entail?
- Competitive win and loss data against FICO and Temenos, which have legacy installed bases creating switching cost advantages in the other direction
- Specifics on the Iasi office scale and whether it is primarily engineering and R&D or also customer-facing delivery
- The founding team profile is thin in public data -- understanding leadership depth beyond the CEO is critical at 150 employees

## 11. Founder Interview Questions

1. What is your current ARR and net revenue retention, and how much of your growth is coming from new customer acquisition versus expansion within existing accounts?
2. The Goldman Sachs investment is notable -- is Goldman also a customer or distribution partner, and if so, what does that relationship look like in practice?
3. How do you think about the competitive threat from FICO and Temenos, who have deeply embedded existing relationships with the financial institutions you are selling to -- what is your strategy for displacing legacy decision systems?
4. Of your 200+ financial institution customers, how do they break down by institution size -- what percentage are large global banks versus mid-market regional institutions or fintechs?
5. What is the typical land-and-expand motion -- where does a new customer usually start (credit, fraud, compliance, onboarding), and how long does it take to expand to additional decision types?
6. AI Act compliance in the EU is creating new requirements for AI explainability in high-stakes decisions -- is Taktile positioned as a compliance enabler for European institutions, and has this regulatory tailwind accelerated European sales?
7. What is the functional breakdown of your 150-person team, and how much of the workforce is customer-facing (sales, implementation, customer success) versus product and engineering?
8. You claim deployment in weeks not months -- what does a typical implementation look like, and where do deals stall or implementations go slower than expected?
9. As AI agents become more capable and generic LLM platforms (Microsoft Copilot, Salesforce Einstein) add financial services modules, how do you maintain differentiation beyond the domain-specific agents you have already built?
10. What does the path to a public offering or major liquidity event look like -- what are the key milestones in ARR, NRR, and geographic diversification that you are targeting?
