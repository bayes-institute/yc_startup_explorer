# Investment Memo: SalesPatriot

**Batch:** W25 | **Stage:** Seed | **Location:** San Francisco, CA | **Team Size:** 15
**Raised:** $5M Seed (Oct 2025) | **YC Partner:** Jared Friedman

---

## 1. Executive Summary

SalesPatriot is building an AI-powered operating system for distributors and OEMs embedded in defense and industrial supply chains. The company deploys engineers on-site to build custom AI workflows that automate procurement, request-for-quote (RFQ) processing, and purchase order management -- replacing the fragmented patchwork of email, ERP, CRM, and spreadsheets that governs these operations today. Early results are compelling: a five-person DLA distributor (Echelon Supply and Service) increased bid volume by 1,098 units per week (+283%) with zero additional headcount after a three-week deployment. The team is technically distinguished, the market is defensively positioned within national-security supply chains, and the go-to-market model (embedded engineering plus platform) creates durable switching costs. Risk centers on the bespoke deployment model's scalability and the inherently long sales cycles in defense contracting.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2024 |
| Batch | W25 (Winter 2025) |
| Website | salespatriot.com |
| Tagline | AI powered operating system for distributors and OEMs |
| Core Industries | Defense supply chain, aerospace distribution, DLA/DoD procurement |
| Business Model | SaaS platform + embedded engineering services |

SalesPatriot targets a specific and underserved node in the U.S. industrial economy: the distributors and OEMs acting as intermediaries between the Department of Defense and manufacturers. These companies operate high-throughput, margin-sensitive businesses in which speed of quoting and supplier coverage are the primary competitive levers. Their operational reality -- data scattered across ERP, email, CAGE-code databases, marketplace portals such as DIBBS, and spreadsheets -- creates systematic inefficiency that SalesPatriot is purpose-built to resolve.

---

## 3. Problem & Market Opportunity

**The Problem**

Defense supply chain intermediaries face a structurally broken workflow. Government solicitations arrive continuously through portals like DIBBS, require manual review, supplier identification via CAGE codes, bespoke outreach emails, quote collation, and bid submission -- all within tight windows. At Echelon Supply and Service, this meant a team starting at 4am to process solicitations by hand, with no single source of truth across systems. Supplier coverage was incomplete because identification depended on tribal knowledge. Margin visibility was non-existent.

Core dysfunction: data lives in twelve systems, none talking to each other, and the humans bridging them are the bottleneck.

**Market Opportunity**

- DLA/DoD distributor market: Thousands of small-to-mid-size distributors participate in DLA contracting, representing tens of billions in annual solicitation volume.
- OEM supply chain operations: Large defense OEMs and Tier-1 primes manage complex procurement and subcontractor RFQ workflows with similar fragmentation challenges.
- Broader industrial distribution: The model generalizes beyond defense to commercial aerospace, industrial MRO, and government-adjacent supply chains.

U.S. defense budgets remain at historic highs, and domestic supply chain resilience is a bipartisan policy priority. SalesPatriot's focus on enabling manufacturers to win DoD RFQ solicitations aligns with this tailwind.

---

## 4. Solution & Product

SalesPatriot operates in two integrated layers:

**Platform Layer**

A unified data and workflow platform aggregating inputs from ERP, email, marketplace portals, and supplier databases. Key capabilities:
- Automated RFQ ingestion and parsing from government procurement portals
- CAGE code mapping and supplier identification using historical sourcing data
- AI-drafted supplier outreach emails, context-aware and contract-specific
- Bid preparation and submission workflow
- Executive dashboards for bid pipeline, margin, and supplier health visibility

**Embedded Engineering Layer**

SalesPatriot engineers are deployed on-site at customer facilities in the first weeks of engagement. The team maps workflows handoff by handoff, integrates with existing ERP and email infrastructure, cleans fragmented supplier data, and builds the platform around the customer's actual operational reality. This is not off-the-shelf software; it is co-built with the customer.

**Differentiation**

The embedded model creates deep switching costs: the platform incorporates institutional knowledge (supplier relationships, historical bid data, operational quirks) that is expensive and time-consuming to replicate.

---

## 5. Business Model & Monetization

SalesPatriot operates on a platform-plus-services model:
- Recurring SaaS fees for the platform license
- Implementation fees for the embedded engineering engagement

Customers achieve rapid, measurable ROI -- Echelon's 283% bid volume increase validates high willingness-to-pay. The embedded model creates a natural land-and-expand path as customers onboard more workflows. Gross margins on the platform layer should be high; embedded services create the lock-in that sustains the platform.

The critical scaling question is whether the embedded-engineering-first GTM can be productized over time to reduce per-customer deployment cost.

---

## 6. Traction & Metrics

| Metric | Data Point |
|---|---|
| Funding | $5M seed (Oct 2025) |
| Notable Customers | FDH Aero (global aerospace), Echelon Supply and Service (DLA) |
| Team Size | 15 |
| Echelon Bid Volume | +1,098 bids/week vs. baseline (zero headcount change) |
| Echelon Supplier Emails | +3.3x per day (fully automated pipeline) |
| Echelon Vendor Quotes | +2.3x per week |
| Strategic Partnerships | Maven Engineering Corporation |
| Events | Farnborough International Airshow 2026; Tinker and The Primes 2026 |

The Echelon case study is the most data-rich signal available. A five-person team moved from a manual 4am morning ritual to a fully automated sourcing pipeline -- deployed in three weeks -- and increased weekly bid submissions by more than 1,000. FDH Aero's global expansion is a significant proof point that the platform generalizes to large enterprise aerospace distributors worldwide.

---

## 7. Team

**Nelson Ray -- Co-Founder**

Sales and full-stack engineering background. Focused on helping manufacturers win DoD RFQ solicitations. Domain-specific GTM focus suggests deep familiarity with the buyer persona and buying process.

**Benjamin Rhodes-Kropf -- Co-Founder & CTO**

Began programming at age nine. Researched LLM quantization at MIT's Han Lab. Conducted synthetic data research in collaboration with DARPA. Founded prior company Trace. Direct family ties to the Air Force (grandfather and great-grandfather were Air Force pilots), lending authentic mission alignment to the defense focus.

**Maciej Szymczyk -- Co-Founder**

Full scholarship to UC Berkeley for EECS, Business Administration, and Mathematics via the MET program. Perfect IB score (45/45). Pre-college ML research at the Human Brain Project; data/AI work at InPost, Poland's largest logistics network.

**Assessment:** The founding team combines domain-specific commercial instinct (Nelson), world-class ML and systems research credentials with DARPA exposure (Ben), and applied quantitative rigor (Maciej). Team composition is appropriate for a product requiring deep technical credibility in defense-adjacent markets.

---

## 8. Competitive Landscape

| Competitor Type | Example | SalesPatriot Differentiation |
|---|---|---|
| General ERP | SAP, Oracle | SalesPatriot works on top of existing ERPs; far faster deployment |
| General CRM/Sales tools | Salesforce, HubSpot | Not built for procurement, RFQ, or DLA-specific workflows |
| Horizontal AI workflow tools | Various LLM wrappers | No defense domain expertise, no embedded deployment model |
| Defense-specific ERP | LTMS, specialized solutions | SalesPatriot is AI-native and supply-chain-specific |
| DIY AI | Internal GPT implementations | Lack of pre-built integrations, supplier data network, and domain-specific training |

The strongest competitive moat combines: (a) proprietary supplier relationship data accumulated across customers, (b) domain-specific knowledge of DoD procurement workflows (DIBBS, DLA, CAGE codes, ITAR), and (c) switching costs created by embedded deployment.

---

## 9. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Embedded deployment model does not scale | High | Deployment time should compress as platform matures; FDH Aero global expansion suggests this is already occurring |
| Long enterprise sales cycles in defense | Medium | Echelon case study provides rapid ROI proof; defense budget tailwinds sustain demand |
| Data security and ITAR compliance | High | Company must demonstrate FedRAMP-readiness or equivalent for defense supply chain customers |
| Team concentration risk | Medium | Three founders with 15-person team; key-person risk in Ben (technical) and Nelson (commercial) |
| Competitive response from larger players | Medium | Palantir or Booz Allen could move down-market; SalesPatriot SMB-distributor focus offers near-term insulation |
| Dependency on DoD budget cycles | Medium | Bipartisan support for defense spending and domestic supply chain investment reduces near-term risk |

---

## 10. Investment Thesis

SalesPatriot is well-positioned at the intersection of three powerful structural trends: the U.S. policy push for domestic supply chain resilience, the rapid maturation of AI workflow automation, and the chronic underinvestment in technology at the SMB defense distributor level.

The embedded deployment model is counterintuitively strong: it looks operationally expensive, but it creates the institutional knowledge lock-in that sustains high NRR and pricing power in enterprise software. The Echelon case study demonstrates a 3-week deployment cycle producing measurable, compounding operational improvements -- a selling motion that should close quickly once the ROI story is understood by operators who live the 4am pain daily.

At $5M seed, the company is pre-scale but post-validation. The key inflection point: can SalesPatriot sign 20-30 distributors in the next 18 months and demonstrate that per-customer deployment costs decline as the platform matures? If yes, this is a durable, defensible business in a market with strong secular tailwinds and limited credible competition.

---

## 11. Recommendation

**Conviction Level: High**

SalesPatriot merits a close look at the Series A. Near-term diligence priorities: (1) ARR and NRR data across the current customer cohort, (2) FDH Aero contract structure and expansion trajectory, (3) evidence that deployment time-per-customer is compressing, and (4) ITAR/compliance posture. This is a category-defining opportunity in a market segment where being first-to-scale creates lasting competitive advantage.

---

## 10 Questions for the Founders

1. **What is your current ARR, and what does the revenue breakdown look like between platform fees and embedded services?** The embedded model is capital-intensive early; understanding the trajectory toward higher-margin platform revenue is critical.

2. **How long does a typical deployment take today, and how has that changed from your first customer to your most recent?** Compression in deployment time is the key leading indicator of whether the GTM model can scale without proportional headcount growth.

3. **What is FDH Aero's contract value, and what triggered their decision to expand globally?** Understanding what made them move from pilot to global expansion reveals your enterprise readiness.

4. **What compliance certifications do you hold or are pursuing -- ITAR, CMMC, FedRAMP?** Defense supply chain customers increasingly require formal compliance certifications; your current posture is critical to the enterprise sales motion.

5. **How do you protect customer data and prevent supplier intelligence from one customer benefiting competitors?** Distributors who compete against each other may be reluctant to share a platform that pools their supplier relationships.

6. **What is the current ACV range across your customer base?** Understanding whether you are selling $30K/year deals to small DLA shops or $300K+ deals to large OEMs clarifies the capital efficiency of the business at scale.

7. **How do you think about the path from defense distributors to prime contractors or Tier-1 OEMs?** Is the long-term vision to move up-market into the primes, or to dominate the SMB distributor tier at scale?

8. **What is your churn rate, and have you lost any customers?** In a market where you embed engineers and build deeply customized systems, churn should be very low; any exceptions reveal weaknesses in product-market fit or deployment quality.

9. **Ben's DARPA relationship -- is that a channel you are actively leveraging for customer introductions or contract opportunities?** DARPA relationships can accelerate trust-building with procurement officers and create novel customer acquisition pathways.

10. **What does your hiring plan look like for the next 12 months, and what is the critical path hire?** At 15 people and $5M raised, understanding where the bottlenecks are reveals execution risk on both the embedded deployment model and the platform development roadmap.
