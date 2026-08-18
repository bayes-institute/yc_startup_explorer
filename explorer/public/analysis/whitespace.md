# Investment Memo: Whitespace

**Batch:** YC S26
**Stage:** Pre-Seed / Seed
**Location:** London, United Kingdom
**Team Size:** 2
**Industries:** Artificial Intelligence, SaaS, B2B, Supply Chain
**Website:** https://whitespacehq.ai

---

## 1. Industry Reality and Underlying Pain

Wholesale distribution is a multi-trillion dollar global industry operating on razor-thin margins - typically 2-5% net - where operational efficiency is existential. The core workflow of a wholesale distributor involves continuous decisions: how much stock to hold of each SKU, when to reorder from suppliers, how to respond to unusual demand signals, what to do with slow-moving inventory, and how to quote customers quickly.

Most mid-market distributors (typically $10M-$500M in annual revenue) run on a patchwork of legacy ERPs (Sage, Epicor, NetSuite, SAP Business One), spreadsheets, and email inboxes. The planning process is manually intensive: a buyer reviews historical sales, adds a gut-feel adjustment for seasonality, checks open purchase orders, and places a manual reorder. This process is slow, error-prone, and does not scale when the number of SKUs grows - a typical distributor may carry 2,000-50,000 active SKUs, each requiring individual attention.

The consequences are well-documented and costly: stockouts translate directly to lost sales and damaged customer relationships; excess stock ties up working capital and generates carrying costs (warehousing, obsolescence, insurance). A McKinsey study estimated that poor inventory management costs distributors 1.5-3% of revenue annually - on a $100M distributor, that is $1.5-3M per year in preventable loss.

Customer support adds a second layer of pain. Sales reps and customer service teams spend significant time manually processing orders received via email or phone, answering stock availability questions, and chasing supplier updates - all work that could theoretically be automated if the right data were accessible.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge to make this problem newly solvable:

First, LLM-powered agents can now read unstructured data (emails, PDFs, spreadsheets, supplier catalogs) and take structured actions on them. The inbox-to-ERP workflow that previously required human interpretation and manual data entry can now be automated end-to-end.

Second, ERP integration has become far more accessible. Modern API connectors allow software to sit on top of legacy ERPs without requiring full data migration - critical for a market where distributors have invested heavily in existing systems and will not rip them out for a new vendor.

Third, the AI agent paradigm - software that does not just analyze data but takes actions - is now commercially credible. Customers who would have rejected automated procurement in 2022 are now open to AI-driven reorder recommendations and even autonomous order placement, because the underlying models have demonstrated sufficient reliability in adjacent use cases.

The wholesale distribution market is also underserved by software. The SaaS ecosystem has built primarily for e-commerce retailers, manufacturers, and large enterprise supply chains. Mid-market distributors are left with legacy tools that were not designed for AI.

---

## 3. What Customers Did Before

Without Whitespace, a mid-market wholesale distributor manages inventory planning through:

- **Manual spreadsheet models** - buyers build Excel models with formulas tied to historical sales, manually updated each week or month. Error-prone, not scalable, and dependent on individual institutional knowledge
- **ERP native reporting** - legacy ERPs offer basic stock reports (days of supply, reorder point alerts) but no demand forecasting, no lead time intelligence, no financial impact prioritization
- **Demand planning software** (Blue Yonder, Kinaxis, o9 Solutions) - enterprise-grade tools priced for Fortune 500 manufacturers; typically $200K-$1M+ annual contracts; require months of implementation; inaccessible to mid-market distributors
- **Manual order entry** - customer orders received by email are manually keyed into the ERP by an order desk; a full-time job function at many distributors
- **Relationships and gut feel** - experienced buyers carry years of institutional knowledge about seasonal patterns, supplier reliability, and customer behavior; this knowledge walks out the door when they retire

The status quo is inefficient but good enough until the business grows too fast, loses a key employee, or faces a competitive threat from a more digitally capable competitor.

---

## 4. Product Mechanics

Whitespace operates as a three-layer system:

1. **Data integration and knowledge base** - the platform connects to the distributor's existing ERP, email inbox, supplier portals, and other data sources to build what Whitespace calls a living model of the business. This knowledge base continuously updates as new data flows in. The onboarding is described as taking weeks, not months.

2. **AI agents** - pre-built agents execute specific workflows on top of the knowledge base:
   - **Demand planning agent:** Forecasts demand from sales history with built-in intelligence for seasonality, demand quality indicators, forecast confidence intervals, and unusual demand pattern detection
   - **Inventory replenishment agent:** Recommends optimal order quantities against forward orders and open purchase orders, incorporating supplier lead times and dynamic min/max reorder points, with prioritization by urgency and financial impact
   - **Inventory analytics agent:** Flags slow-moving stock and suggests remediation (promotions, substitutions, transfers); feeds learnings back into future inventory decisions
   - **Order entry and customer support agent:** Processes orders from email, answers availability questions

3. **Human oversight interface** - customers can review agent recommendations, approve or override actions, and configure agent behaviors. The platform appears designed for human-in-the-loop operation rather than fully autonomous execution, at least initially.

---

## 5. Key Wedge and Differentiation

The wedge is inventory planning for wholesale distributors - a well-defined, high-pain, immediately measurable workflow. Unlike generic AI platform plays, Whitespace is making a specific vertical bet: build the deepest possible intelligence for wholesale distribution workflows, starting with the single highest-ROI problem (inventory).

The differentiation from general demand planning software:
- **Mid-market pricing and implementation speed** - weeks, not months; no $200K minimum commitment; accessible to distributors with $10M-$200M in revenue
- **Agent-first architecture** - the system takes actions (draft purchase orders, flag slow movers, generate order confirmations), not just generates reports; this is fundamentally different from dashboard-focused BI tools
- **Inbox integration** - reading and acting on emails is a genuinely novel capability that existing ERPs and demand planning tools do not have

The differentiation from horizontal AI agent platforms (Zapier AI, Make, Microsoft Copilot):
- **Domain-specific intelligence** - a generic agent does not understand MOQ constraints, supplier lead time variability, seasonal demand patterns in food service wholesale, or the economics of carrying excess stock in a cold storage facility

---

## 6. Customer Profile

**Ideal customer profile:**
- Annual revenue $10M-$300M
- 1,000-50,000 active SKUs
- 3-20 person purchasing and operations team
- Running an ERP (NetSuite, Sage, Epicor, QuickBooks Enterprise) with at least 2+ years of sales history
- Experiencing pain from stockouts, excess inventory, or manual order entry volume

**Sector examples:**
- Food and beverage distribution
- Industrial and MRO distribution
- Building materials and construction supplies
- Healthcare and medical supplies distribution
- Electrical and HVAC wholesale

**Geographic focus:** UK initially (London-based team); likely expanding to U.S. given market size.

---

## 7. Business Model and Pricing

Not publicly disclosed. Standard SaaS models for this category:

- **Monthly/annual subscription** based on annual revenue, number of users, or number of SKUs managed
- **Outcome-based pricing** - a percentage of measured inventory reduction or stockout rate improvement
- **Implementation fee plus ongoing subscription** - one-time setup charge plus recurring SaaS fee

For context, mid-market demand planning software typically runs $2,000-$10,000 per month. If Whitespace can land at $1,000-$5,000 per month, it would be priced well below enterprise alternatives.

Given the team size of 2, the company is almost certainly pre-revenue or in early pilot stage.

---

## 8. Competitive Landscape

- **Blue Yonder, Kinaxis, o9 Solutions** - enterprise demand planning; too expensive and complex for mid-market; not a direct competitive threat for the ideal customer profile
- **NetSuite, Epicor, Sage** - ERP native modules for inventory management; basic, not AI-native, but deeply embedded in customer workflows; the risk is ERP vendors adding AI features that satisfy basic demand planning needs
- **Inventory Planner by Brightpearl** - SMB-focused demand planning for e-commerce and retail; closest pricing analog; not wholesale-specific; acquired by Sage
- **Linnworks, Cin7, DEAR Systems** - multi-channel inventory management; more retail-focused; not wholesale distribution specialists
- **Relex Solutions** - mid-market demand planning for grocery and consumer goods; not agent-driven; strong in Nordics
- **Pactum AI, Coupa** - procurement automation; complementary rather than competitive

The white space is the mid-market wholesale distributor who is too small for Blue Yonder and too complex for basic ERP reporting - a segment that is genuinely underserved.

---

## 9. Expansion Path

1. **Phase 1 (current):** Land first 10 paying customers in a single sub-vertical (e.g., food and beverage distribution in the UK). Prove the demand forecasting and replenishment agent delivers measurable inventory reduction.
2. **Phase 2:** Productize order entry and customer support automation. Add the second and third agents beyond inventory planning. Expand within existing customers (land and expand).
3. **Phase 3:** Expand geographically into the U.S. market, likely starting with one sub-vertical that has established networks (HVAC distribution, industrial MRO).
4. **Phase 4:** Build the living model of the business into a platform that goes beyond inventory - supplier performance analytics, customer profitability analysis, pricing optimization. Each new agent deepens the data moat and increases switching costs.
5. **Long-term:** Become the operating system for wholesale distribution - the platform on which distributors run their core business workflows, with AI agents handling an increasing share of routine decisions.

---

## 10. What Is Missing from Public Data

- **No customers disclosed publicly** - for a S26 company this is expected, but there is no evidence of even a design partner or pilot
- **ERP integration depth** - connecting to legacy ERPs is technically complex; the claim of weeks to go live requires validated connector infrastructure that is unproven at this stage
- **Demand forecasting accuracy** - the quality of the demand planning agent is entirely unvalidated; how the model handles sparse data (new SKUs, seasonality with limited history) is unknown
- **Team of 2 needs to hire** - Alex Tung background (BCG, Ankar scale-up) is strong for go-to-market; Leon Yao background (InstaDeep RL, UCL ML) is strong for technical build; but the company needs engineers, sales, and integrations hires urgently
- **UK vs. U.S. market choice** - the UK wholesale distribution market is significantly smaller than the U.S.; it is unclear whether the UK is a deliberate wedge or simply where the founders are based
- **Agent reliability and error rates** - autonomous agents making inventory decisions can cause real financial damage if they err; the trust-building process with conservative distributor customers is uncharted

---

## 11. Founder Interview Questions

1. You describe going live in weeks - what does that implementation actually look like? Which ERPs have you built integrations for, and what does data quality look like in a typical mid-market distributor system?

2. Do you have any paying customers today, or design partners actively using the product? If so, walk me through one specific customer before-and-after story - what metrics improved and by how much?

3. The demand forecasting agent is the core of your value proposition. What model architecture are you using, how do you handle SKUs with limited history or highly intermittent demand, and what are your accuracy metrics on held-out test data?

4. Inventory decisions have real financial consequences - a wrong reorder recommendation can tie up working capital or cause a stockout. How do distributors trust the agent recommendations initially, and what does the human oversight interface look like?

5. Who is writing the ERP integration code and building the agent infrastructure right now - is it just the two of you, and what is the plan to hire?

6. The company was founded in 2026 and is in S26. What specifically led you to wholesale distribution as the vertical? Did you come from this industry, talk to a hundred distributors, or find a specific wedge customer?

7. Your index page mentions inbox integration for order entry. How complex is reading and interpreting customer purchase orders from email in practice - what is the error rate on order extraction, and how are disputes handled?

8. The UK wholesale distribution market is much smaller than the U.S. Is the UK your permanent base or a temporary wedge? What is the geographic expansion timeline?

9. NetSuite, Sage, and Epicor all have large app ecosystems and will eventually build or acquire AI demand planning features. What is your 3-year moat before the ERPs compete directly?

10. What does success look like in 18 months - how many customers, what ARR target, and what specific product milestones would give you confidence that the business is on track for a strong Series A?
