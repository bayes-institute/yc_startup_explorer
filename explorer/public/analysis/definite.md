# Investment Memo: Definite

**Prepared:** August 2026
**Batch:** YC S26
**Stage:** Pre-Seed / Seed
**Location:** San Francisco, CA
**Website:** https://www.usedefinite.com

---

## 1. Executive Summary

Definite is building controlled financial workflow automation for back-office finance teams, starting with reconciliation and control workflows. The product connects ERP systems, spreadsheets, documents, and approval platforms into a single live financial data model, then encodes the back-office team's existing procedures into deterministic workflows that run automatically while routing exceptions to human reviewers. The key architectural insight: instead of using LLMs to do financial math (which introduces unacceptable non-determinism), Definite splits the job — AI reads and interprets, a deterministic engine does the calculation — and every result is evidence-linked for audit.

The founding team — three University of Waterloo CS graduates who interned at Meta, Optiver, and BitGo — identified the core problem directly from hands-on experience: at Optiver's n8n hackathon, existing automation tools failed because they could not talk to the financial systems that mattered, not because the automation logic was too hard.

**Preliminary View:** Strong Early Conviction. Definite is one of the most intellectually precise approaches to the back-office automation problem reviewed here. The positioning (read-only, deterministic calculations, evidence-linked, exception-first) is exactly what risk-averse finance and audit teams need to trust an AI product with their processes.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2026 |
| Batch | YC S26 |
| Team Size | 3 |
| Funding | YC Standard ($500K) |
| YC Partner | Ankit Gupta |
| Key Customers | Not publicly disclosed |

Definite is one of the newest companies in this cohort (founded 2026, YC S26). The three founders met in their first year of computer science at the University of Waterloo. The YC launch is titled "Turn weeks of regulatory reports into hours," indicating the initial wedge is in compliance/regulatory reporting workflows.

---

## 3. Problem and Market Opportunity

**The Problem:** Back-office financial operations — reconciliation, close processes, regulatory reporting, vendor payment controls — are among the most repetitive, high-stakes, and labor-intensive workflows in any company. Three compounding dimensions:

1. **Data heterogeneity:** Finance teams work across ERPs (NetSuite, SAP, Oracle), reconciliation platforms, spreadsheets, PDFs, bank statements, email approvals, and internal reports. No single system of record exists.

2. **Tool gap:** Automation tools like n8n, Workato, and Zapier assume clean, joined data. In finance, data is never clean and joined. The prerequisite data plumbing work falls on engineers who each solve the same integration problem from scratch.

3. **AI trust gap:** Generic AI tools cannot be trusted for financial calculations because they do not guarantee deterministic outputs, cannot trace their reasoning to source documents, and provide no audit trail.

**The Market:**
- Finance and accounting BPO services: $100B+ globally — the total spend on manually doing the work Definite automates
- Finance automation software market (RPA + workflow): $15-25B growing at 20%+ CAGR
- Regulatory reporting and compliance software: $5-8B segment
- Target customers: mid-market to enterprise companies with dedicated finance teams, particularly those with multi-entity or multi-ERP complexity

**Why Now:** The agentic AI moment has created real appetite for "agents in finance" — but enterprise buyers are discovering that most agent platforms fail because they assume clean data inputs. First movers who solve the data layer will own the agent layer that sits on top.

---

## 4. Product and Technology

**The Compiler (Core Differentiator):**
- Ingests data from ERP/ledger, reconciliation platforms, BI reports, spreadsheets, PDFs, email, and policy documents
- Cleans, matches, and joins heterogeneous financial data into a unified live model of transactions, invoices, vendors, and payments
- Updates as money moves daily — not a one-time ETL, but an ongoing live financial model
- Handles entity mapping, account mapping, and source system identifier reconciliation

**Controlled Execution Engine:**
- LLMs read and interpret documents, extract structured data, understand context
- A deterministic calculation engine handles all accounting math, matching logic, threshold checks, and validation rules
- Same inputs always produce same outputs — no stochastic financial math
- When a feed is missing or late, results return "Cannot verify" rather than estimating — a fail-closed design

**Evidence Architecture:**
- Every conclusion traces to source records, documents, and rules
- Each record links to the one before it (tamper-evident chain)
- Exception queues route items requiring human judgment with the case already built
- Output artifacts: Excel workbooks, testing templates, annotated documents, draft journal entries, evidence packages

**Read-Only Design:** Definite is never granted write access to any system of record. It never moves money, never writes to the ledger, never initiates payments — the strongest possible trust anchor for a financial AI system.

---

## 5. Business Model and Monetization

Based on available information, Definite's likely business model is:
- **Annual contract value (ACV) software license:** Per workflow or per entity licensing, likely with a configuration/implementation fee for the initial workflow setup
- **Expansion revenue:** Each workflow deployed creates infrastructure (entity mappings, source connections, procedure encodings) that dramatically lowers the cost of adding adjacent workflows — strong NRR potential
- **Professional services (initial):** The "we configure the first workflow with your team" language suggests white-glove onboarding that may be monetized early, transitioning to self-serve over time

Given the target customer (finance teams at mid-market to enterprise companies) and the high-value, high-risk nature of reconciliation and compliance workflows, ACV is likely $20K-$100K+ per entity or per workflow bundle.

**Revenue Expansion Logic:** Each new source system connected, entity mapped, and procedure encoded becomes reusable across future workflows. This creates a powerful cross-sell motion: land with one reconciliation workflow, expand to the full close process, then regulatory reporting, then audit preparation.

---

## 6. Traction and Validation

**Green Flags:**
- YC S26 admission for a company founded in 2026: strong signal
- Product design sophistication visible on the website (fail-closed design, evidence chains, deterministic vs. LLM separation) is unusual for a company less than 12 months old — suggests deep customer discovery
- Security posture (July 2026): a detailed, technically accurate security page published six weeks before this memo indicates the company is already talking to enterprise security teams
- Launch framing "Turn weeks of regulatory reports into hours" is a concrete, quantified value proposition

**Concerns:**
- Very early stage: no disclosed customers, revenue, or pilot references
- Team is pre-career: all three founders are university students/early-career with co-op backgrounds
- Implementation complexity: the product requires significant configuration per workflow, which could be a sales friction point
- Enterprise finance buyers are among the most conservative in software procurement

---

## 7. Competitive Landscape

**Legacy Tools:**
- **Blackline, Trintech, Floqast:** Established reconciliation platforms serving mid-market to enterprise. Workflow-based but require clean data and lack AI generation/interpretation capabilities
- **Workiva:** Regulatory reporting and compliance platform; enterprise-heavy, expensive, limited automation
- **SAP/Oracle/NetSuite (native):** ERP vendors building more workflow automation natively — but siloed within their own ecosystems

**Automation Platforms:**
- **n8n, Workato, MuleSoft:** General workflow automation — specifically called out by Definite as failing for finance because they assume clean data
- **UiPath, Automation Anywhere:** RPA tools that handle UI-level automation but are brittle and lack financial context

**AI-Native Finance Entrants:**
- Various startups attacking bookkeeping and month-end close with AI (e.g., Basis, Truewind) — narrower scope than Definite

**Definite Differentiation:**
- The only solution specifically designed around the premise that data heterogeneity is the primary blocker
- Evidence chain architecture and fail-closed design are unique in the market
- Read-only, deterministic math engine removes the AI trust barrier that prevents enterprise adoption of generic AI tools
- Multi-source, multi-entity data model as foundational infrastructure — not a point solution

---

## 8. Team Assessment

**Gurshabd Singh Varaich (CEO):** University of Waterloo CS. Interned at BitGo (pre-execution wallet policy and approval controls). BitGo's core product is a multi-party approval system for digital asset custody — exactly the kind of deterministic, evidence-linked approval workflow Definite is building for traditional finance.

**Mazin Al-Ani:** University of Waterloo CS. Interned at Optiver (quantitative trading systems) and Boosted.ai (agentic AI platform for financial analysts). Optiver experience means direct exposure to the speed and precision demands of financial data systems.

**Farhan Ur Rehman:** University of Waterloo Statistics. Interned at Meta (Instagram Reels recommendation). Statistics background brings quantitative rigor; Meta experience provides ML infrastructure expertise at scale.

**Assessment:** For a company founded in 2026, this team is remarkably well-suited. The BitGo internship (building approval controls for financial systems) is the most relevant experience — it is essentially the same product problem in a different domain. The Optiver experience created direct exposure to the "clean financial data" problem that n8n/Workato failed to solve. The risk is raw experience: these are interns-turned-founders, not seasoned enterprise software executives.

---

## 9. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Team experience gap (early-career founders selling to CFOs) | High | Product sophistication compensates; YC network provides introductions; design-led sales possible |
| Implementation complexity slows customer acquisition | High | White-glove onboarding model; "configure once, run forever" value prop justifies investment |
| Enterprise finance sales cycles (6-18 months) | High | Land with small finance team at mid-market vs. targeting Fortune 500 initially |
| Data integration breadth required before product works | Medium | ERP connectors are the hard work; focus on NetSuite/Xero/QuickBooks to cover 70% of mid-market |
| BlackLine or Workiva adds AI-native capabilities | Medium | Data compiler moat; evidence architecture requires rethinking from scratch, not feature addition |
| Fail-closed design limits automation rate (many "Cannot verify" results) | Low | This is a feature for compliance; customers who care about reliability value this property |

---

## 10. Investment Thesis

**Bull Case:** Definite's financial data compiler becomes the standard infrastructure layer for back-office automation — the same way Plaid became infrastructure for consumer fintech. Every workflow encoded on the platform compounds the data model, creates switching costs, and expands automatable work. The company expands from reconciliation to full financial close, audit preparation, and regulatory reporting, becoming the operating system for the finance team. Outcome: $500M-$2B acquisition by Workiva, Oracle, BlackLine, or ServiceNow — or $100M+ ARR standalone.

**Bear Case:** Implementation complexity prevents scaling beyond 10-15 customers in the first two years. A larger, better-resourced competitor replicates the data compiler concept before Definite reaches scale. The enterprise finance procurement cycle defeats a small team without a seasoned sales organization. Outcome: distressed sale or wind-down after seed capital is exhausted.

**Key Variables to Monitor:** First paying customer announcement and reference case; Series A raise and investor quality; onboarding model (self-serve vs. white-glove) at 6 months post-launch; expansion from initial customers (workflow count per customer); SOC 2 Type II certification.

---

## 11. Recommendation

**Rating:** HIGH INTEREST — Lead Seed Consideration

Definite is one of the most carefully reasoned approaches to back-office financial automation reviewed here. The founders correctly diagnosed why existing tools fail (data heterogeneity, not automation logic), built an architecture that resolves the AI trust problem (deterministic math engine plus evidence chains), and designed a product that speaks the language of the finance and audit buyer (fail-closed, read-only, exception-first review).

**Recommended Action:** Schedule a working session to see a live demo of a configured workflow, understand current customer discovery (how many CFOs/Controllers have they demoed to, what objections are they hearing), and evaluate whether the team can execute enterprise sales effectively. If the demo is compelling and founders demonstrate strong enterprise buyer empathy, consider leading the seed.

---

## Founder Questions

1. How many finance teams (CFOs, Controllers, VP Finance) have you demoed the product to, and what is the most common objection you hear — data integration, trust in AI, implementation complexity, or budget?

2. How long does it take to configure a single reconciliation workflow from first conversation to production deployment, and what does that process look like on your side vs. the customer side?

3. The Optiver n8n hackathon is the origin story — have you gone back to Optiver or other quantitative trading firms as potential early customers, and if so, what was the result?

4. Your architecture separates LLM interpretation from deterministic calculation — how do you handle cases where the LLM misinterprets a document (e.g., misreads a PDF bank statement format) and the deterministic engine runs on incorrect inputs?

5. What ERP integrations do you support today, and what is your prioritization logic for the next three to add — driven by customer concentration or specific customer requests?

6. Regulatory reporting is in your YC launch title — what specific regulatory workflows are you targeting first (bank call reports, SEC filings, other), and have you talked to compliance officers at regulated institutions?

7. The website says "we never write back and we never move money" — is this a permanent architectural commitment or a go-to-market safety position that might evolve as trust is established?

8. How do you think about pricing — is it per workflow, per entity, per user, or consumption-based, and what ACV do you expect from your first five paying customers?

9. What is your go-to-market motion — selling directly to finance teams (bottoms-up through Controllers), going through accounting firms or advisors (channel), or selling top-down to CFOs?

10. Five years from now, if Definite is the back-office automation platform for 5,000 finance teams, what does the product look like — have you expanded into moving money, writing to ERPs, or built out a broader financial intelligence layer?
