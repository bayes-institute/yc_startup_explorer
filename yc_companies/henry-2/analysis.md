# Henry — VC Investment Memo

**Company:** Henry (henry.ai)
**Batch:** YC Summer 2024 (S24)
**Stage:** Seed ($4.3M raised, per Commercial Observer, Feb 2025)
**Sector:** Generative AI / Commercial Real Estate SaaS
**Location:** New York City, NY
**Founders:** Sammy Greenwall (CEO), Adam Pratt (CTO)
**Team Size:** 20

---

## 1. Industry Reality and Underlying Pain

Commercial real estate brokerage is a relationship-intensive, transaction-driven business where the quality and speed of deal materials can determine whether a broker wins or loses a listing mandate. At the heart of every CRE transaction — whether an investment sale, a lease, or a refinancing — is a package of documents: broker opinion of value (BOV), offering memorandum (OM), pitch deck, financial model, comp analysis, and market overview. These materials are the physical manifestation of a broker expertise, local knowledge, and market positioning.

The problem is that producing these materials is extraordinarily labor-intensive and largely manual. A single BOV or offering memorandum requires pulling data from multiple disconnected sources: internal deal history, CoStar or CBRE proprietary databases, publicly available transaction records, market research reports, demographic data, and the broker own institutional memory. This data must then be synthesized, formatted, and assembled into a polished presentation — a process that consumes 20+ hours per week across multiple departments for a mid-size brokerage.

This creates a structural bottleneck: the brokers who can close more deals are limited not by their deal flow or client relationships but by the time required to produce the materials that advance each deal to execution. At most brokerages, the pitch deck and financial model for a deal take days of analyst time to produce — time that could be spent sourcing the next opportunity.

The financial stakes are real. CRE brokerage is a commission-based business; every day of delay in producing deal materials is a day of slippage in the transaction timeline, with compounding risk that the client loses patience or a competing broker moves faster.

---

## 2. Why This Problem Deserves a Company Now

The convergence of three trends makes 2024 the right moment:

**LLMs can now synthesize heterogeneous data into coherent, formatted documents.** The ability to ingest structured data (financial models, comp tables, property records) and unstructured data (market narratives, brokerage memos, analyst reports) and produce a polished, brand-consistent output document is a capability that did not exist at production quality until 2023-2024. Prior AI attempts at document generation produced generic outputs that required heavy manual editing, negating the time savings.

**CRE data infrastructure has matured.** The proliferation of APIs and data partnerships with CoStar, MSCI Real Capital Analytics, and other data providers means an AI system can now access the comparable transaction data, market statistics, and property records that were previously only available through expensive proprietary terminals or manual research.

**The CRE market is emerging from a down cycle.** Transaction volumes dropped sharply in 2022-2023 as interest rates rose. As the market normalizes in 2024-2026, deal flow is recovering and brokers who can operate faster and with higher output will disproportionately capture commission revenue.

**Founder-market fit:** Sammy Greenwall co-founded and scaled Lev (a CRE fintech platform) from zero to Series B and $10M+ run rate as CRO, giving him deep relationships with CRE brokers and direct knowledge of the workflow friction Henry addresses.

---

## 3. What Customers Did Before

Before Henry, CRE brokers produced deal materials through a combination of:

**Analyst manual labor:** Junior analysts spend days pulling comps from CoStar, building Excel financial models from scratch, and assembling PowerPoint presentations using brokerage templates. This work is highly repetitive and commoditized at the analyst level, yet requires specialized CRE knowledge to do correctly.

**Template re-use:** Most brokerages maintain libraries of PowerPoint templates and Excel models from prior deals. Analysts clone prior deals and update data fields manually — a process prone to error (wrong deal data left in from the prior template) and not faster than a clean build.

**Outsourcing:** Some brokerages use offshore research teams or specialized CRE production firms to handle document assembly. This introduces communication overhead, quality control requirements, and turnaround time measured in days.

**Proprietary tools:** Larger brokerage platforms (CBRE, JLL, Cushman and Wakefield) have in-house technology teams that have built internal automation tools. These are not available to independent brokerages or smaller regional firms.

None of these approaches solve the core problem: the fastest a competent analyst can produce a quality BOV or OM is 4-8 hours of focused work, and most take 1-3 days when accounting for review cycles and data gathering.

---

## 4. Product Mechanics

Henry is an AI copilot that integrates a brokerage internal data with external sources to produce deal materials. The functional capabilities include:

**Deal Deck Generation:** The core product — producing pitch decks, BOVs, and offering memoranda by combining internal deal data with external comps and market data. The system pulls comparable transactions, structures the financial narrative, and formats the output in the brokerage visual identity. The headline claim is that a task requiring 20+ hours per week is reduced to seconds of generation time.

**Underwriting and Financial Modeling:** Running property-level financial models (NOI analysis, cap rate derivation, debt coverage modeling) using market data and the brokerage own comp database. This allows brokers to run deal economics rapidly without building a model from scratch.

**Comp Ranking and Analysis:** Querying and ranking comparable transactions from the brokerage historical deal data and external sources, identifying the most relevant comps for a given property based on asset class, geography, size, and vintage.

**Internal Data Integration:** A key technical differentiator — Henry ingests the brokerage own proprietary deal history, client contacts, and internal research, making it possible to leverage institutional knowledge that does not exist in any public database.

**AI Deal Platform Positioning:** The product has evolved from a pitch deck generator to a full deal platform covering underwriting, comp analysis, and presentation — a broader workflow than a single document output tool.

---

## 5. Key Wedge and Differentiation

Henry primary wedge is the internal data integration. Any AI document generator can pull from CoStar and produce a generic market analysis. What Henry does that a generic tool cannot is incorporate the brokerage own proprietary data: their historical transaction prices, client relationships, market knowledge, and deal-specific intelligence accumulated over years.

This creates a two-part value proposition:
1. **Speed:** The obvious benefit — what took a day takes seconds.
2. **Institutional intelligence:** The output reflects the brokerage own expertise, not generic market data. A BOV produced by Henry for a firm that has done 200 deals in a specific submarket will reflect that expertise in a way that a generic AI output cannot.

The internal data flywheel is also the primary moat: the more historical data a brokerage uploads to Henry, the more accurate and differentiated the outputs become, increasing switching cost over time.

A secondary differentiator is founder credibility. Sammy Greenwall background at Lev gives him direct access to CRE brokers who trust his understanding of the workflow. The early sales motion for CRE software is disproportionately influenced by industry reputation.

---

## 6. Customer Profile

**Primary buyer:** Mid-size to large independent CRE brokerage firms with 10-200 brokers. These firms have sufficient deal volume to make automation valuable, have their own internal data worth integrating, and lack the in-house technology resources of the national platforms.

**Secondary buyer:** Teams within larger brokerages that have the autonomy to adopt third-party tools. Individual top producers at CBRE, JLL, or Marcus and Millichap who control their own deal workflow and want to outpace their peers.

**Decision maker:** Typically the managing director, principal, or operations lead of the brokerage. The evaluation cycle is short (weeks, not months) because the value proposition is immediately legible — produce a deal deck faster — and the price point is within discretionary budget.

**Reference customers surfaced from public data:** Grandstone (BOV production), American South Capital Partners (investment decisions), Farbman Group (institutional deal materials), TexSun (deal marketing) — a geographically diverse mix spanning investment sales and leasing contexts.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed in detail. Based on positioning and the CRE software market:

**SaaS subscription per seat or per firm:** The most likely model is a monthly or annual recurring subscription, priced per broker seat or per firm with a seat cap. CRE-specific SaaS tools typically price in the $500-$2,000/month range for a team of brokers, with enterprise agreements for larger shops.

**Usage-based component:** Deal volume-based pricing is plausible — charging per deck generated or per deal opened. This aligns cost with value delivery and may be more acceptable to brokerages with variable deal pipelines.

**Professional services for data integration:** Ingesting a brokerage historical deal database is a one-time integration project that likely commands a setup fee or included professional services engagement.

**Seed round context:** The $4.3M seed raise at team size 20 suggests Henry is in aggressive hiring mode. A 20-person team burning at SaaS-typical ratios implies $3-5M annual burn, meaning the seed runway is 12-18 months. Revenue traction from published case studies suggests paying customers are in market, but ARR quantum is unknown.

---

## 8. Competitive Landscape

**Generic AI document tools:** ChatGPT, Claude, and Gemini can produce deal memos given sufficient prompting but have no internal data integration, no CRE-specific data access, and no formatting templates. They represent the baseline alternative rather than a direct competitor.

**CRE-specific AI entrants:** This is the most relevant competitive space. Several startups are building AI tools for CRE document production and analysis, though few have Henry breadth of integration. Specific named competitors are not publicly identifiable from available data, but the category is active.

**PropTech data platforms:** CoStar, Cherre, Reonomy — data providers, not document automation tools. Potential partners or acquirers rather than competitors.

**Internal brokerage technology:** CBRE, JLL, and Cushman have announced AI initiatives for deal documentation. Threats to the enterprise segment but historically slow deployment timelines and unavailable to independent brokerages.

**Generalist AI presentation tools:** Tome, Beautiful.ai, Gamma — presentation generation tools with no CRE domain specificity and no data integration capability.

Henry moat against all of these is the internal data integration combined with domain-specific fine-tuning on CRE document structure and terminology.

---

## 9. Expansion Path

**Phase 1 (Current):** Win independent CRE brokerages through the deal deck generation use case. Establish reference accounts across asset classes (multifamily, office, industrial, retail) and transaction types (investment sales, leasing, debt).

**Phase 2:** Expand the product from document generation into full deal workflow management — pipeline tracking, client communication, transaction milestones. Once Henry becomes the system of record for deal materials, expanding into adjacent workflow is natural.

**Phase 3:** Move up-market into regional and national brokerage platforms (Colliers, Marcus and Millichap, Avison Young) with enterprise contracts. These firms have the scale to justify enterprise-level integration projects and the volume to generate meaningful ARR.

**Phase 4:** Expand into adjacent CRE services — property management, lending, equity placement — where similar document-heavy workflows exist.

**Data network effects:** As Henry processes more deals across more brokerages, the model understanding of market-specific comp values, typical deal structures, and pricing benchmarks improves. This data advantage compounds over time.

---

## 10. What Is Missing from Public Data

- **ARR and growth rate:** The $4.3M seed was announced February 2025. Current revenue traction and growth rate are unknown. At team size 20, the burn rate is significant and revenue expectations for Series A are high.
- **Deal deck quality:** The core product claim is that AI-generated decks are good enough to go directly to clients. Whether customers actually send Henry outputs without significant editing is unknown.
- **Data integration depth:** How deeply does Henry actually integrate with a brokerage internal data? Is this a structured database sync or a document upload process?
- **Retention:** Given the case studies exist but are sparse in detail, churn risk is unknown.
- **Competitive win rate:** The CRE-specific AI market is forming rapidly. Henry win rate against emerging competitors is unknown.
- **Enterprise motion:** Whether Henry can move into the national brokerage platforms is a major open question.
- **Pricing structure:** Without knowing ACV, it is difficult to assess revenue potential per customer or the unit economics of the sales motion.

---

## 11. Founder Interview Questions

1. The pitch is that a 20-hour-per-week task is reduced to seconds. In practice, how much time do brokers spend editing and correcting Henry output before it goes to a client, and is that number decreasing over time?

2. Walk me through exactly how a brokerage internal data gets integrated — what format does it need to be in, how long does the integration take, and what happens to the data quality if a brokerage historical records are inconsistent or incomplete?

3. You have published case studies with Grandstone, Farbman Group, American South Capital Partners, and TexSun. What is the average ACV across your current customer base and what does your best customer look like in terms of deal volume and usage?

4. Sammy, you scaled Lev to $10M+ run rate as CRO. How is selling Henry different from selling Lev, and what has surprised you about the buying behavior of CRE brokers when the product is AI rather than a fintech platform?

5. The national platforms — CBRE, JLL, Marcus and Millichap — are all investing in internal AI tools. How does that investment change your market opportunity: does it accelerate adoption or create competition?

6. What is the primary reason deals are lost in the sales process? Is it competing with another product, brokers who decide to keep doing things manually, or something else?

7. Adam, you previously built and sold Halligan, a fire department SaaS platform. What is the most important technical lesson from that build that you are applying to Henry architecture, particularly around data reliability and integration with external sources?

8. CRE brokerage is a cyclical business tied to transaction volume. How does your revenue model perform in a down market where deal flow contracts, and what is the floor on demand for AI deal materials when fewer deals are being transacted?

9. The internal data integration you have built creates switching cost — the more data a brokerage loads, the harder it is to leave. At what point in the customer lifecycle does that switching cost become material, and have you seen customers attempt to leave after initial onboarding?

10. What does your Series A look like — specifically, what milestones in ARR, retention, and product capability need to be true before you go out, and how long does current runway give you to hit those milestones?
