# Investment Memo: ProSights

**Batch:** W24 | **Stage:** Early Growth | **Location:** New York City, NY | **Team:** 14 | **Founded:** 2024

---

## 1. Industry Reality and Underlying Pain

Private equity portfolio company management is a data-intensive discipline that remains predominantly manual in its analytical workflows. A typical PE firm holds 10-30 portfolio companies simultaneously, each generating monthly financial packages, operational KPIs, board decks, and management reports in inconsistent formats across incompatible systems. Associates and analysts spend a disproportionate share of their time on data normalization, report assembly, and ad-hoc analysis -- work that is a poor use of the firm most expensive human capital.

The pain intensifies at the portco level. PE-backed companies operate under a performance scrutiny regime unlike any other: monthly reporting cycles, 100-day plan tracking, EBITDA bridge analysis, working capital optimization, and continuous benchmarking against portfolio peers. Finance teams at these companies are often lean, inherited from pre-buyout operations, and ill-equipped for the data rigor that PE sponsors demand.

---

## 2. Why This Problem Deserves a Company Now

The PE data problem is newly solvable. LLMs with strong reasoning and code-generation capabilities combined with enterprise-grade data connectors can now ingest messy financial data (Excel models, ERP exports, PDF board packages) and normalize, analyze, and present it at a quality level that previously required a dedicated FP and A analyst. What was $150K per year of analyst labor per portco can increasingly be automated.

PE market structure creates a concentrated, high-LTV customer base. There are roughly 4,000 PE firms globally, with the top 1,000 controlling over $7 trillion in assets. Each firm has a defined set of portcos that are captive customers for value-creation tooling. Selling one GP relationship unlocks access to every portco in the portfolio.

Both Justin Wu and Aaron Guo worked at Permira, one of the largest consumer-tech PE firms. They have lived the portco reporting problem from the buy-side and have the relationship network to open doors at peer firms.

---

## 3. What Customers Did Before

PE firms and portcos have historically relied on Excel-heavy manual workflows where associates build bespoke reporting models for each portco. Business intelligence tools like Tableau or Power BI require clean structured data and dedicated BI engineers. ERP-native reporting cannot produce cross-portco, sponsor-specific views. Outsourced finance teams add cost without eliminating latency. Portfolio monitoring platforms like Dynamo, Cobalt, and Allvue are designed for LP reporting and deal flow tracking rather than portco operational transformation.

---

## 4. Product Mechanics

ProSights is described as an AI-native workflow automation platform for financial institutions and a data and AI transformation partner to PE-backed portcos. The platform layer automates finance workflows including data ingestion from disparate ERP and accounting systems, automated reporting (P&L, balance sheet, KPI dashboards), and workflow orchestration (month-end close, variance analysis, board package assembly).

The services layer is implied by the transformation partner framing -- ProSights likely delivers implementation, data normalization, and ongoing support. The trust center at security.prosights.co signals SOC 2 compliance infrastructure, which is table stakes for regulated financial environments.

---

## 5. Key Wedge and Differentiation

Domain specificity over horizontal tooling: The PE and portco use case is narrow enough that a purpose-built solution can be significantly better than generic BI tools. Financial language models tuned on PE memo formats, EBITDA bridge templates, and management report conventions outperform general-purpose tools.

Founder network as distribution: Two founders from Permira with Goldman and Citi backgrounds have warm relationships with dozens of PE funds and portco CFOs. In a market where trust is the primary purchase criterion, this network is a legitimate competitive asset.

Data flywheel across portcos: As ProSights processes more portcos, it accumulates benchmarking data across sectors, cost structures, and operational patterns. This data becomes a value-added layer (peer benchmarking, anomaly detection, sector intelligence) that no individual portco could build alone.

---

## 6. Customer Profile

Primary customer: Finance teams (CFO, VP Finance, Controller) at PE-backed portfolio companies with $50M-$2B in revenue, typically 2-10 person finance teams, under performance pressure from their sponsor to produce better data faster.

Secondary buyer: Operating partners and value creation teams at PE firms who are accountable for portco performance and have budget to fund tooling that accelerates it.

Tertiary expansion: The workflow automation logic could extend to hedge funds, family offices, and corporate development teams that share similar data normalization burdens.

---

## 7. Business Model and Pricing

Not publicly disclosed. Likely structure: SaaS platform fee as an annual contract per portco or per PE fund, priced on seats or data volume, with industry comparables suggesting $50K-$250K ACV per portco. Implementation services revenue is common at early stage but eventually needs to become a smaller proportion of total revenue. PE sponsor master agreements -- a single contract covering all portcos with per-portco expansion fees -- represent the highest-value commercial structure.

With 14 employees and W24 vintage, the company is likely in the $1M-$5M ARR range, though unconfirmed.

---

## 8. Competitive Landscape

Direct competitors include Visible.vc, Allvue, and Cobalt, which are portfolio monitoring tools focused on LP reporting and deal tracking rather than portco-level operational workflow automation. Mosaic, Pigment, and Runway are modern FP and A platforms that automate financial planning with broader market focus. Big 4 consulting firms offer digital transformation services to PE portcos at much higher cost and slower pace.

Indirect competitors include general-purpose AI tools like Microsoft Copilot for Finance and Workday Illuminate that could commoditize the automation layer.

The durable advantage will be the PE-specific data corpus and sponsor relationship network, which take years to build.

---

## 9. Expansion Path

Phase 1 (current): Land PE portcos through sponsor relationships. Deliver immediate ROI on reporting automation and month-end close.

Phase 2: Build the sponsor-level product -- a unified portfolio dashboard that aggregates KPIs across all portcos, surfaces anomalies, and enables operating partner decision-making at the portfolio level.

Phase 3: Cross-portco benchmarking as a product. The data accumulated from dozens of portcos in similar sectors becomes a proprietary intelligence layer comparable to what PitchBook offers for deal comps, but for operational benchmarks.

Phase 4: Platform extension to adjacent financial institutions -- hedge funds, family offices, corporate development teams -- that share the same data normalization problem.

---

## 10. What Is Missing from Public Data

ARR and customer count: No public disclosure. The size of the installed base relative to 14 employees would indicate whether this is pre-PMF or post-PMF.

Revenue split between platform and services: A services-heavy model creates revenue quality concerns for Series A investors.

Sponsor vs. portco as primary buyer: Whether ProSights is sold top-down through PE sponsors or bottom-up through portco finance teams materially affects sales cycle, ACV, and churn dynamics.

NRR: Net revenue retention from initial contracts is the most important leading indicator of whether the product is truly embedded in portco operations.

Competitive win rate: The share of evaluated deals won against alternatives, and which competitors they lose to most frequently.

---

## 11. Founder Interview Questions

1. What is the primary job ProSights gets hired to do -- reducing analyst hours on reporting, improving data quality for sponsor decisions, or enabling analytics the portco could not do before?
2. How do you handle the data heterogeneity problem -- portcos running SAP vs. QuickBooks vs. NetSuite -- at the ingestion layer without custom professional services for each?
3. What is your current revenue mix between platform subscription and professional services, and how do you plan to shift that ratio over the next 24 months?
4. Do you sell to the PE sponsor first or the portco CFO first, and which path converts faster?
5. What does a typical expansion path look like within a PE fund -- from initial portco pilot to full portfolio deployment?
6. How are you thinking about the risk that Microsoft Copilot for Finance or Workday Illuminate commoditizes the workflow automation layer you are building?
7. What is your NRR from your first cohort of portco customers, and what is the primary driver of expansion?
8. What proprietary data asset is ProSights accumulating that would be difficult for a new entrant to replicate in 12 months?
9. How do you handle confidentiality and data isolation when a PE firm uses ProSights across multiple portcos that are competitors in the same sector?
10. What is the 100-day plan deliverable that you promise a new portco customer, and what does success look like?
