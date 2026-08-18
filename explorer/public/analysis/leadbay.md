# Leadbay Investment Memo

**Batch:** F25 | **Stage:** Early-Growth | **Team:** 8 | **Location:** San Francisco, CA
**Tagline:** Qualified leads for agentic workflows
**Website:** https://leadbay.ai/

---

## 1. Industry Reality and Underlying Pain

B2B sales is a prospecting problem before it is a closing problem. In most industries (especially those serving SMBs and mid-market companies in fragmented sectors), the first and most expensive challenge is not converting a qualified lead; it is finding and qualifying the right companies to talk to in the first place.

The structural difficulty lies in the data gap. LinkedIn, ZoomInfo, Apollo, and traditional B2B databases were built around digital-first companies: those with websites, public filings, social media presence, and detectable behavioral signals (funding announcements, job postings, technology stack signals). These databases cover the "digitally visible" universe well.

But the real economy is largely invisible to these systems. The 99% of SMBs that do not appear in LinkedIn company pages with meaningful headcount data. The plumbing supplier in Lyon. The tile distributor in Toulouse. The regional building materials company with no website, no LinkedIn presence, and no digital footprint, but a real need for Nespresso B2B machines or Gerflor USA flooring products. These companies exist, buy actively, and represent enormous aggregate purchasing power, but they cannot be found by conventional data providers.

The result: B2B sales reps waste 70% of their time on leads that will never close, because their prospecting tools cannot distinguish between likely buyers and irrelevant noise.

---

## 2. Why This Problem Deserves a Company Now

**The SMB data gap is not a data quantity problem; it is a data intelligence problem.** ZoomInfo has 100M+ company records. The problem is that most SMBs leave insufficient public signals for traditional AI systems to score their purchase likelihood. What has changed is that frontier LLMs can now make inferences from sparse, indirect signals (trade associations, local government registrations, industry classifications, geographic proximity, supplier patterns) in ways that rule-based or early ML systems could not.

**Agentic workflows are creating a new demand category.** The rise of Claude, ChatGPT, and Copilot as enterprise work surfaces means companies are now building agentic prospecting workflows: AI agents that continuously discover, qualify, and engage prospects. These agents need structured, scored lead data as their input. Leadbay is positioning as the qualification layer that feeds these agentic systems.

**Traditional sales tools are failing field reps.** The dominant sales tech stack (Salesforce plus LinkedIn Sales Navigator plus Clay) was designed for inbound and outbound digital sales motions. Field sales reps visiting distributors, contractors, retailers, and manufacturers in person have no tool built for their reality.

---

## 3. What Customers Did Before

Before Leadbay, B2B sales teams handling SMB and fragmented markets used:

- **LinkedIn Sales Navigator:** Strong for companies with meaningful LinkedIn presence but misses the majority of SMBs. Behavioral signals are irrelevant for companies that are not active on the platform.
- **ZoomInfo / Apollo / Cognism:** Comprehensive contact databases excellent for mid-market and enterprise prospecting. Coverage degrades significantly below 50 employees and is particularly poor for non-digital-native sectors (construction, distribution, manufacturing, food service, retail).
- **Clay:** Powerful data enrichment tool but requires significant technical setup and still only enriches companies you have already identified; it does not discover unknown prospects. Leadbay notes that "10 minutes on Leadbay beats 6 months with Clay and a GTM agency."
- **GTM agencies and outsourced SDR firms:** $3,000–$20,000/month to outsource prospecting. Expensive, slow, and generates inconsistent quality.
- **Google Maps plus manual research:** The actual workflow for field reps in non-digital industries. Driving through a territory, googling companies, calling directories. Slow, unscalable, no scoring.
- **Industry directories and trade associations:** Sector-specific lists of member companies, but no purchase intent scoring, no contact information, no prioritization logic.

---

## 4. Product Mechanics

Leadbay is a web and mobile application (mobile launch confirmed in March 2025) with three core functional layers:

**1. Discovery (Discover):** Leadbay surfaces companies in a user's target market that traditional databases miss. The mechanism relies on proprietary AI models trained on sparse and indirect signals, described as delivering "3x more SMBs than LinkedIn." The data infrastructure uses waterfall enrichment from 20+ databases.

**2. Qualification (Score):** Leadbay's core differentiation: a domain-specific AI model that scores companies by "potential" in markets where there are no detectable signals. This is the hard technical problem the CTO (Milan Stankovic, PhD from Sorbonne, 60+ publications on information-poor AI) has spent his career on.

**3. Pipeline Monitoring (Monitor):** Tracks the user's existing pipeline, scoring accounts and surfacing changes in priority as new signals emerge.

**4. Agentic integration (MCP layer):** As of June 2026, Leadbay launched an MCP integration that delivers qualified leads directly inside Claude and ChatGPT. AI agents can query Leadbay's scoring API in real time as part of autonomous prospecting workflows.

**5. Enterprise deployment:** Land with an engineer model: a Forward-Deployed Engineer wires Leadbay to the customer's CRM, ERP, and data lakes on day one, tunes the qualification model on the customer's historical won/lost deals, and proves 5x prospecting impact on one team and one market before expanding.

---

## 5. Key Wedge and Differentiation

**The key wedge is SMB discovery and qualification in low-signal markets.** This is a technically distinct capability from anything Clay, LinkedIn, or ZoomInfo offers. Those tools work well when a company has digital footprints; Leadbay's claim is that it works when there are no detectable signals, a capability rooted in Milan Stankovic's academic work on AI under data poverty.

**Domain-specific AI vs. generalist enrichment.** Clay and Apollo are generalist enrichment tools. Leadbay's differentiation is a proprietary qualification model trained on the customer's specific won/lost deal history, calibrated to their specific ICP. This creates model specificity that generalist tools cannot replicate.

**MCP integration as a strategic moat.** By building native MCP integration with Claude and ChatGPT, Leadbay is positioning as the qualification data layer for the agentic economy. Companies that become native data sources for AI agents will have structural distribution advantages.

**European SMB market expertise.** Leadbay has demonstrable traction with European B2B brands (L'Oréal, Saint-Gobain, Gerflor, Nespresso) targeting fragmented SMB markets, a segment where US-centric tools are weakest.

---

## 6. Customer Profile

**Current customers (from available data):**
- L'Oréal (B2B channel)
- Saint-Gobain
- Gerflor USA
- Corgi
- Nespresso B2B

These are large enterprises selling through B2B channels into fragmented SMB buyer markets: exactly the scenario where traditional databases fail.

**Target customer profile:**
- Large enterprises with field sales teams targeting SMBs and regional/local businesses
- Companies where the prospect universe is fragmented, location-dependent, and not digitally visible
- Sectors: food service equipment, building materials, cleaning products, professional supplies, distribution, industrial goods
- Geographic sweet spot: European and US markets with high SMB density

**Emerging customer segment:**
- Sales teams using Claude, ChatGPT, or Copilot for prospecting workflows: Leadbay as a native data enrichment layer for AI-first sales operations

---

## 7. Business Model and Pricing

**Public pricing (partially disclosed):**

- **Free tier:** Daily best opportunities, unlimited usage (with daily quotas), approximately 5 companies with contact information per week
- **More tier:** 10x daily quotas, approximately 50 companies with contacts per week
- **Much more tier:** 60x daily quotas, approximately 300 companies with contacts per week
- **Large/Enterprise:** Custom pricing; "3x your addressable market: a self-improving GTM system." Forward-Deployed Engineer included on day one.

**Enterprise model:** The FDE-led deployment for enterprise is a land-and-expand play. Land on one team and one market at a pilot price, prove the 5x prospecting claim with hard data, then expand to new regions, teams, and segments.

**Revenue geography:** French-language content dominates the blog, and the listed enterprise customers are European, suggesting the core revenue base is currently European with US expansion underway.

---

## 8. Competitive Landscape

**Data enrichment and prospecting:**
- **Clay:** The dominant enrichment workflow tool. Strong with technically sophisticated sales teams. Requires the user to already know what companies to enrich; it does not discover unknown prospects. Clay is the explicit comparison Leadbay makes.
- **LinkedIn Sales Navigator:** Dominant for professional services and tech sales. Minimal SMB coverage in non-digital sectors. No field sales mobile experience.
- **ZoomInfo / Apollo / Cognism:** Broad contact databases. Best for mid-market and enterprise. Coverage quality degrades dramatically below 50 employees in fragmented sectors.

**AI-native prospecting:**
- **Persana AI / Instantly / Keyplay:** AI-powered lead scoring and sequencing tools. Generally built on the same underlying databases (Apollo, LinkedIn) and do not solve the invisible SMB discovery problem.

**The gap Leadbay fills:** No current tool offers discovery and qualification of companies that leave no detectable digital signals, with a domain-specific model trained on the customer's historical deal data.

---

## 9. Expansion Path

**Phase 1 (Current):** Land with European enterprise brands targeting SMB markets. Prove discovery and qualification quality. Build French-speaking customer base as initial reference market.

**Phase 2:** US market expansion via YC network and SF presence. Gerflor USA is an early US beachhead. Target US enterprises in similar sectors (food service distribution, building products, industrial supply).

**Phase 3:** Deepen MCP/API integration with AI agent platforms. As Claude, ChatGPT, and Copilot become primary work surfaces for sales teams, Leadbay embedded in those platforms is the distribution play for the agentic era.

**Phase 4:** Expand the qualification model to new verticals: healthcare, insurance, government services. Any sector where the buyer universe is large, fragmented, and not fully digitally visible is addressable.

**Phase 5:** Build a proprietary buyer intent signal layer. As Leadbay's agents track qualification changes across millions of SMBs over time, the longitudinal dataset of SMB purchase behavior becomes a proprietary intelligence asset.

**The compounding data moat:** Each won/lost deal a customer feeds back into Leadbay's model makes the qualification model more accurate for that customer. Across thousands of customers and millions of data points, Leadbay builds a proprietary dataset of SMB purchase behavior that no generalist database can replicate.

---

## 10. What Is Missing from Public Data

- **Quantified revenue metrics:** No disclosed MRR, ARR, or growth rate. The "3x addressable market" and "10x qualified leads" customer claims are compelling but unaudited.
- **Model performance benchmarks:** The qualification model's accuracy rate, false positive/negative rates, and how it is validated against actual sales outcomes are not publicly disclosed.
- **Customer retention and expansion data:** Whether enterprise customers renew and expand after the initial FDE deployment is unknown.
- **The MCP integration traction:** The June 2026 MCP launch is recent. How many enterprises are actively using the Claude/ChatGPT integration in production workflows is unknown.
- **Competitive defense against Clay:** Clay has announced plans to expand its prospecting capabilities beyond enrichment into discovery.
- **Unit economics of the FDE model:** Forward-Deployed Engineers are expensive. The cost per enterprise deployment and the margin profile of the enterprise motion are unknown.
- **Data sourcing legality in GDPR jurisdictions:** The underlying data sourcing for the 20+ databases in the waterfall enrichment needs careful review, particularly for European SMB contact data.

---

## 11. Founder Interview Questions

1. The core claim is that your AI can qualify companies in markets with no detectable signals. Can you walk me through a concrete example of how the model qualifies a company like an independent tile distributor with no website or LinkedIn, and what training data underlies that inference?

2. You describe 3x more SMBs than LinkedIn and 10x more qualified leads. What is the actual measurement methodology behind those claims, and have any customers independently validated the ROI with before-and-after conversion rate data?

3. The FDE-led enterprise deployment is a high-touch model. How many FDEs do you currently have, what is the fully-loaded cost of one enterprise deployment, and at what ACV does the enterprise motion become profitable on a per-customer basis?

4. Milan's academic work on AI with limited data is central to your differentiation. How directly does his published research translate to the production qualification model, and is the core IP defensible through patents or is it trade-secret-dependent?

5. Clay is the most direct comparison you make in your positioning. As Clay expands into prospecting and discovery beyond enrichment, what specifically is the technical or data asset that prevents them from replicating your SMB qualification capability within 18 months?

6. The MCP integration with Claude and ChatGPT launched in June 2026. How many enterprise customers are actively using that integration in production agentic workflows, and what does a typical agent workflow using Leadbay data actually look like in practice?

7. Your customer list is concentrated in European brands (L'Oréal, Saint-Gobain, Nespresso, Gerflor). What is the status of your US expansion, how different is the US SMB data environment from the European one, and have you validated that your qualification model generalizes across geographies?

8. You mention speaking to 200 B2B sales reps before building the product. What were the 3 most surprising insights from those conversations that directly shaped the product in ways competitors without that research are likely to get wrong?

9. The blog content is heavily French-language, and your initial customers are European enterprises. As you raise capital from US investors and expand into the US, how do you think about the cultural and operational challenges of building a European-rooted company in the American enterprise sales market?

10. What does Leadbay look like in 5 years: is it a prosumer sales tool, an enterprise data platform, the qualification intelligence layer for autonomous sales agents, or something else, and what early evidence in your current customer behavior points toward that future?
