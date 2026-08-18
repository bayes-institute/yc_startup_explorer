# Investment Memo: MarkIt

**Batch:** F25 | **Stage:** Pre-seed / YC | **Location:** Atlanta, GA | **Team:** 2 | **Founded:** 2025

---

## 1. Industry Reality and Underlying Pain

Global trade compliance is a maze of classification codes, duty rates, regulatory regimes, and enforcement mechanisms that has grown dramatically more complex -- and more consequential -- in the tariff environment of 2025. The Harmonized Tariff Schedule (HTS) for the United States contains over 17,000 product classifications, each with associated duty rates, statistical suffixes, special provisions, and Section 301 / 232 / 301 tariff overlays. Getting a classification wrong is not an administrative inconvenience; it can mean overpaying hundreds of thousands of dollars in duties, triggering customs penalties, or -- in the opposite direction -- underpaying and facing civil or criminal liability.

Trade compliance professionals -- customs brokers, import managers, trade compliance officers -- spend enormous amounts of time on classification research, document review, and audit preparation using tools that have not materially improved in twenty years: Excel spreadsheets, PDF-based tariff schedules, proprietary broker portals with 1990s-era UX, and manual ACE (Automated Commercial Environment) report reconciliation. The humans doing this work are skilled, but the work itself is largely information retrieval and rule application -- a domain that AI is well-suited to augment.

The tariff volatility of the 2025 environment has compounded this pain. Section 301 tariff lists, IEEPA actions, and reciprocal tariff regimes have created a dynamic compliance environment where yesterday duty rate may be wrong today. Companies that relied on static classification tables built 18 months ago are discovering that their tariff exposure has changed materially -- and often, they are discovering this during an audit rather than proactively.

---

## 2. Why This Problem Deserves a Company Now

Three factors make this the right moment:

**Tariff environment urgency:** The 2024-2025 tariff escalation created a wave of compliance re-evaluation that has not been fully addressed. Importers who classified goods under one regime are now reconsidering classification strategies, duty drawback opportunities, and first-sale valuation options. The demand for competent classification support has exceeded the supply of experienced customs brokers.

**AI reasoning capability applied to legal and regulatory text:** HTS classification is fundamentally a reasoning task over a complex, hierarchical legal text. Given a product description, the classifier must traverse headings, subheadings, section notes, chapter notes, binding rulings, and Explanatory Notes -- and apply the General Rules of Interpretation in sequence. This is exactly the structured legal reasoning task that frontier LLMs can now perform with useful accuracy, provided the right context is injected.

**Workflow integration opportunity:** Prior AI compliance tools required users to leave their existing workflows and use a new platform. MarkIt stated differentiator -- working inside Excel, PDFs, and broker portals -- reduces the behavior change barrier dramatically. Meeting users where they work, rather than demanding they work where the software is, is a meaningful GTM insight.

---

## 3. What Customers Did Before

- **Manual HTS research:** Customs brokers and compliance officers used USITC HTS search, various government databases, and prior ruling lookups on CBP CROSS database to research and defend classification decisions. This is slow (30 minutes to several hours per unfamiliar product) and quality is highly dependent on the individual researcher experience.
- **Legacy compliance software:** Platforms like MIC Customs, SAP GTS, and Oracle Global Trade Management provide HTS code databases and workflow management for large enterprises. These are expensive, slow to deploy, and designed for the largest importers. They do not provide AI-assisted classification reasoning.
- **Customs broker expertise:** Companies rely on their licensed customs broker relationships for classification guidance. Brokers are a bottleneck; the best ones are overloaded, and classification quality varies significantly.
- **ACE report reconciliation by hand:** Customs Entry Summary audits (reviewing ACE reports for classification errors, tariff savings, and compliance gaps) are done manually by senior trade professionals -- a time-intensive process that many companies defer or do incompletely.
- **Doing nothing:** Many mid-market importers under-invest in classification accuracy and only discover the cost when facing a CBP audit or a broker change that triggers re-classification.

---

## 4. Product Mechanics

MarkIt deploys AI agents across three core use cases:

**1. Defensible Classification:** AI-assisted HTS code determination for imported goods. The defensible framing implies the system generates classification with supporting rationale traceable to the legal hierarchy (heading notes, GRI analysis, prior rulings), not just a best-guess code match. This is essential for any classification that might face CBP challenge.

**2. ACE Report Auditing:** Automated review of Automated Commercial Environment import data for classification errors, duty overpayments, and compliance gaps. ACE audits historically uncover 5-15% duty savings on retrospective reviews, meaning a USD 10M duty-paying importer might recover USD 500K-1.5M in overpayments. The ROI justification for a software subscription is immediate.

**3. Self-Updating System of Record:** Maintains a company product classification library that updates automatically as tariff schedules and regulatory guidance change. This addresses the static-classification problem in a dynamic tariff environment.

**Workflow integration:** The product is described as working inside Excel, PDFs, and broker portals -- tools that trade professionals use daily. This reduces adoption friction significantly compared to asking users to migrate to a new platform.

**Free HTS lookup tool (hts.markittrade.com):** Publicly available, no account required. This is a classic PLG (product-led growth) motion: provide a useful free tool that generates inbound traffic from exactly the users who need the paid product, and use the free tool as a top-of-funnel conversion mechanism.

---

## 5. Key Wedge and Differentiation

**Primary wedge:** HTS classification with defensible rationale in the workflows trade professionals already use. This differs from existing tools in two ways: (1) AI reasoning that articulates the legal basis for a classification, not just returning a code; (2) in-workflow operation rather than requiring platform migration.

**Free HTS lookup tool as distribution:** The free tool creates organic SEO traffic from the exact search queries that trade professionals perform daily. This is a durable, low-CAC acquisition channel.

**ACE audit as initial value proof:** ACE audits have near-certain positive ROI for any importer paying more than USD 500K/year in duties. This creates a pay-for-itself-in-the-first-engagement narrative that is powerful for enterprise sales.

**Atlanta location:** Savannah recently became the 3rd-largest US container port. Atlanta is a logistics and supply chain hub with high density of relevant buyers -- suppliers, brokers, and import managers -- within driving distance.

---

## 6. Customer Profile

**Primary:** Licensed customs brokers and freight forwarders who classify goods professionally and are bottlenecked on classification research time. For them, MarkIt is a productivity multiplier -- each broker can handle more clients and classifications per day.

**Secondary:** In-house trade compliance teams at mid-to-large importers (manufacturers, retailers, distributors importing more than USD 10M/year). For them, MarkIt reduces dependency on broker judgment and creates an internally controlled, auditable classification record.

**Tertiary:** OEM manufacturers with complex product portfolios who need to manage first-sale valuation, Section 301 exclusion requests, and country-of-origin determinations.

**Decision-maker:** Licensed Customs Broker (LCB), Director of Trade Compliance, Import Manager, or CFO at companies where tariff costs are a material line item.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Likely models:

- **Per-seat SaaS subscription:** USD 200-500/month per broker or compliance professional
- **Per-classification or per-audit pricing:** Usage-based, aligning with broker billable event structure
- **Audit success sharing:** Percentage of recovered duties for retrospective ACE audits
- **Annual enterprise contracts:** Platform license with volume caps for large importers or brokerage firms

The free HTS lookup tool creates a PLG funnel with upgrade triggers around volume, classification complexity, or audit features.

---

## 8. Competitive Landscape

- **MIC Customs Solutions, SAP GTS, and Oracle GTM:** Enterprise incumbents. Expensive (USD 100K+/year), complex to deploy, limited AI capability. Not targeting brokers or mid-market.
- **Avalara and Zonos:** Duty calculation tools for e-commerce. Not AI-classification focused.
- **ImportGenius and Panjiva:** Trade intelligence. Adjacent but not classification-focused.
- **Emerging AI classification startups:** Several are emerging post-tariff shock. Differentiation will depend on accuracy, workflow depth, and defensibility of rationale.
- **Major customs broker firms (C.H. Robinson, UPS SCS, DHL):** Large brokers are building or buying classification technology. Partnership or acquisition path exists, but so does competitive threat.
- **CBP own tools (CROSS database, HTS search):** Free and authoritative but not AI-assisted.

---

## 9. Expansion Path

**Near term:** Penetrate the customs broker segment -- natural first buyer with clear economics (more classifications per broker-hour = more revenue per headcount), and brokers are the channel to their importer clients.

**Medium term:** Expand to duty drawback identification, country-of-origin determination under FTA rules, and Section 301 exclusion tracking. Each expands the billable surface area without requiring a new buyer relationship.

**Long term:** Build the trade compliance system of record for mid-market importers -- owning the classification library, tracking regulatory changes, generating CBP-defensible documentation, and managing binding ruling applications.

**International expansion:** EU customs nomenclature, UK Global Tariff, and ASEAN national tariff schedules present similar classification challenges. Each geography represents a new market with the same core pain.

---

## 10. What Is Missing from Public Data

- **Classification accuracy benchmarks:** No published data on how MarkIt AI-generated classifications compare to expert human classification or CBP binding rulings. This is the core product credibility question.
- **Customer count and names:** No disclosed customers. The product is very early.
- **Revenue:** Pre-revenue or very early revenue. No disclosed metrics.
- **Founder trade compliance experience:** Chanhyung Kim and Roland Saavedra have no detailed domain background published. How did they develop the domain knowledge?
- **Legal liability architecture:** If an AI-generated classification is wrong and results in a CBP penalty, who bears liability?
- **ACE integration depth:** Accessing ACE report data requires either direct CBP API integration or document parsing. The technical complexity is not disclosed.

---

## 11. Founder Interview Questions

1. Walk me through the technical architecture of your classification agent -- are you fine-tuning a base model on HTS text, doing RAG over the tariff schedule and CBP rulings, or using a different approach, and how do you handle the GRI (General Rules of Interpretation) reasoning requirement?

2. How do you address the legal liability question -- when MarkIt classification recommendation is wrong and results in a CBP penalty or duty underpayment, what is your contractual position?

3. What is your current classification accuracy, measured against binding rulings or expert human review, and what product category or import type gives your system the most trouble?

4. Chanhyung, what is your personal background in trade compliance -- how did you develop the domain expertise to build this, and who are the trade professionals in your network who validated the product?

5. How many paying customers do you have today, what segments are they in (brokers vs. in-house compliance teams vs. importers), and what is the revenue run rate?

6. The free HTS lookup tool is live. How many users has it attracted, and what is your conversion rate from free tool user to paid product inquiry?

7. CBP data access and ACE report integration -- how deeply integrated are you into the actual filing and audit workflows, versus working with exported documents?

8. The tariff environment drove urgency for this product. If the tariff situation stabilizes or reverses, how does that affect your market size and the urgency of customer conversations?

9. What is your plan to build defensibility -- network effects (shared ruling database), data flywheel advantages, or deep workflow integration that creates switching costs?

10. Atlanta is your base -- are you seeing strong inbound from Savannah port-adjacent logistics companies, and is there a geographic concentration strategy to go deep in the southeastern US supply chain ecosystem before expanding nationally?
