# RealPact -- VC Investment Memo

**Batch:** YC Summer 2026 | **Stage:** Pre-seed | **Sector:** AI / Real Estate / PropTech | **Location:** San Francisco, CA | **Team:** 3 | **Founded:** 2025

---

## 1. Industry Reality and Underlying Pain

Real estate transactions are among the most paperwork-intensive processes in American commercial life. A single residential transaction involves a purchase and sale agreement, property disclosures, title commitments, deed, deed of trust or mortgage, settlement statement, and often dozens of addenda -- all of which must be populated with property-specific data, buyer and seller information, and transaction terms that are unique to each deal.

The specific pain that RealPact targets is the disconnect between the data sources that describe a property (MLS listings, county deed records, tax records, parcel data, permits) and the documents that need that data populated. An agent preparing a purchase contract must manually look up the parcel number in the county assessor database, copy the legal description from the deed, verify the tax assessed value from the treasurer database, and retype all of this into the contract form. For a single contract, this takes 30-40 minutes. For an agent sending approximately 400 contracts per year, that is over 200 hours annually -- more than five full work weeks -- spent on data re-entry.

The technology landscape for real estate transactions has not meaningfully improved in a decade. Dotloop, the dominant transaction management platform handling roughly 50% of U.S. real estate transactions, launched over a decade ago. Its core functionality -- electronic forms, e-signatures, and document storage -- is unchanged from its original design. It does not fetch property data. It does not auto-fill contracts. It does not understand the structure of a real estate transaction. It is an electronic version of the paper-based workflow, not an intelligent replacement for it.

---

## 2. Why This Problem Deserves a Company Now

**AI capability maturity.** The ability to parse county deed registries, reconcile MLS data structures, and apply parsed data to populate specific fields in jurisdiction-specific contract templates became commercially viable only in 2023-2024. OCR and structured data extraction from county records, natural language understanding of property descriptions, and reliable form filling across heterogeneous contract templates all require the AI infrastructure that has recently matured.

**MLS API accessibility.** MLS data -- the richest source of property transaction information -- has historically been locked behind fragmented, poorly documented APIs managed by local MLS organizations. Vendor agreements and API access have become more standardized, making it technically feasible to build a product that integrates with MLS data programmatically at scale.

**NAR settlement and commission changes.** The 2024 NAR settlement changed the commission structure for buyer agents, creating financial pressure on agents to operate more efficiently. Agents who can handle higher transaction volume without proportional increases in administrative time are better positioned in this environment.

**Industry readiness.** Post-pandemic digital adoption in real estate (remote signings, digital closings, e-notarization) has made the industry more receptive to technology-driven workflow changes than at any prior point.

---

## 3. What Customers Did Before

- **Manual data entry into Dotloop or similar platforms** -- agents open the MLS listing in one browser tab, the county assessor database in another, and the contract form in a third; they copy data field by field, making errors and spending 30-40 minutes per contract
- **Transaction coordinators** -- agents who outsource administrative work to transaction coordinators (TCs) who specialize in contract preparation; TCs typically charge 00-00 per transaction
- **Brokerages with support staff** -- larger brokerages employ staff to handle transaction coordination, representing a fixed cost not available to independent agents
- **Legacy transaction platforms (Zipforms, SkySlope, dotloop)** -- electronic forms with e-signature capability but no intelligent data population; agents still enter all data manually

The industry has accepted manual data entry as inherent to the process. RealPact insight is that this acceptance is wrong -- the data already exists in MLS and public records; it simply has not been connected to the contract forms.

---

## 4. Product Mechanics

RealPact is an AI agent platform for real estate transaction document automation.

**Automatic data fetching.** Given a property address, the system pulls deed, property record, tax assessment, permit, parcel data, and MLS listing information from authoritative sources -- county assessors, deed registries, and MLS APIs. This is the core data plumbing that eliminates manual lookups.

**AI-driven contract population.** Machine learning maps fetched data to the correct fields in jurisdiction-specific contract templates (listing agreements, purchase and sale agreements, deeds, disclosures). The system learns from each completed contract to improve field mapping accuracy over time.

**Voice agent.** An agent finishing a showing can speak a command into their phone; the system fetches data, populates the contract, and returns a ready-to-review document within minutes. This addresses the 15-minute post-showing window in which buyers are most likely to commit.

**Compliance features.** Built-in compliance with state real estate laws, RESPA, fair housing requirements, MLS display rules, e-signature laws (ESIGN Act, UETA), and electronic audit trail requirements. Automated compliance checks flag missing required fields before contracts are sent.

**Template flexibility.** Brokerages can upload their specific contract templates; the AI recognizes and fills required fields in brokerage-specific forms in addition to standard state forms.

**Early customers.** Already deployed at Next Homes, Black House Real Estate, and Sotheby (Four Seasons Sotheby International Realty in the Northeast, which committed after a successful pilot and is sponsoring vendor MLS access). Additional intent contracts totaling 2K ARR.

---

## 5. Key Wedge and Differentiation

**MLS + public records integration is the hard technical problem.** Building reliable data pipelines from MLS organizations (each with different API specifications and data models) and county-level public records databases (which are heterogeneous, inconsistently formatted, and often require vendor agreements) is a significant engineering investment. MLS compliance (display rules, copyright, data freshness requirements) adds operational complexity. This data infrastructure creates a moat that is difficult to replicate quickly.

**Contract field mapping intelligence.** The intelligence required to map property data to the correct fields in any brokerage contract template -- across different jurisdictions, different form types, and different field naming conventions -- is a learning system that improves with each completed contract. It is not a one-time engineering problem; it is a continuously improving model that gets better as transaction volume grows.

**Voice-first mobile workflow.** The voice agent for immediate post-showing contract initiation addresses a specific, high-value moment in the agent workflow that no competitor has focused on. First-mover advantage in this interaction pattern creates a product experience that is qualitatively different from incumbent tools.

**Brokerage-level lock-in.** By becoming the platform through which all of a brokerage agents prepare contracts, RealPact becomes embedded in brokerage operations at the organizational level, not just the individual agent level. Brokerage platform decisions are stickier than individual agent tool choices.

---

## 6. Customer Profile

**Primary buyers:** Real estate brokerages ranging from regional boutiques to large franchises. The primary champion within a brokerage is the broker/owner or managing broker who controls technology purchasing decisions for the office.

**Agent-level champions.** Individual agents who experience the time savings directly become internal advocates for brokerage-level adoption. Agents who process high transaction volumes (top producers handling 50+ deals/year) have the most acute pain and the highest ROI from automation.

**Beachhead market.** Currently selling in New Hampshire with traction at Four Seasons Sotheby (Northeast), Next Homes, and Black House Real Estate. Geographic expansion to adjacent markets with similar regulatory environments (Massachusetts, Vermont, Connecticut) is the near-term path.

**Agency size target.** Mid-size regional brokerages (50-500 agents) are the most attractive early segment -- large enough to represent meaningful contract value, small enough to make technology decisions quickly without enterprise procurement processes.

---

## 7. Business Model and Pricing

Based on early traction data:

**Annual subscription model.** The Four Seasons Sotheby pilot is converting to a committed contract. The 0K Sotheby reference and 0K-2K smaller brokerage references suggest pricing tiers based on agent count or transaction volume. Total ARR in intent: 2K from named brokerages.

**Per-agent or per-transaction pricing.** The most natural pricing metric is either per licensed agent in the brokerage or per transaction processed -- both align cost with value delivered and allow revenue to scale with brokerage growth.

**Replacement of legacy software.** RealPact positions as replacing existing transaction management platforms (dotloop, Zipforms) that brokerages currently pay for. The Four Seasons Sotheby case of replacing 0K/year in legacy software spend is the clearest ROI framing.

**Projected ARR potential.** At 0K-0K per brokerage annually, a portfolio of 100 brokerages represents M-M ARR. The U.S. has approximately 100,000 real estate brokerages -- the TAM for this pricing model is substantial.

---

## 8. Competitive Landscape

**Direct competitors:**
- dotloop (Zillow Group): dominant transaction management platform; no AI or auto-population; Zillow ownership creates potential conflict of interest with brokerages; updating a decade-old product is slow
- SkySlope: transaction management with some workflow automation; no intelligent data population from public records
- Zipforms/zipLogix: standard forms platform; essentially electronic PDFs with no automation
- Glide: focused on disclosure automation; not full contract population

**Well-capitalized adjacents:**
- Compass: building proprietary technology for its own agents; not a third-party platform
- CoStar (which owns Homes.com): has data assets but not focused on transaction workflow automation
- PropTech players (Endpoint, States Title): focused on title and closing, not transaction management

**Incumbents advantage:** The incumbents have deep brokerage relationships, MLS integrations already built, and established brand recognition. Their weakness is product stagnation -- they have not fundamentally improved the core transaction workflow in a decade.

**Incumbents response capability:** Zillow/dotloop has the resources to build AI features but has not prioritized this; the Zillow real estate platform strategy creates alignment conflicts with broker partners that limit aggressive feature development.

---

## 9. Expansion Path

**Near-term (0-18 months):** Expand from New Hampshire across the Northeast U.S. -- markets with similar regulatory environments and existing brokerage relationships through Sotheby network. Build to 00K ARR from regional brokerage concentration.

**Medium-term (18-36 months):** Expand nationwide, building state-specific contract template libraries and MLS vendor agreements in each state. Add CRM functionality to consolidate client relationship management alongside transaction management.

**Long-term:** Become the AI-native operating system for real estate brokerages -- the central platform managing the entire agent workflow from lead to close and post-close. This means integrating with mortgage pre-approval, title, escrow, and showing scheduling to create a truly unified platform.

**Data monetization.** Transaction data aggregated across thousands of brokerages and millions of contracts represents valuable market intelligence. Anonymized data on transaction terms, time-to-close, and market activity could support a data products business alongside the SaaS platform.

**Adjacent expansion.** Commercial real estate transactions have similar data entry problems at much higher deal values, representing a higher-ACV expansion opportunity after the residential market is established.

---

## 10. What Is Missing from Public Data

- Current ARR -- the vision document mentions 2K ARR in intent; unclear what is contracted and recurring vs. pipeline
- Agent vs. brokerage count -- how many individual agents are using the product day-to-day vs. how many brokerages have signed up
- MLS coverage -- which specific MLS organizations have vendor agreements in place; MLS access is essential and each new state requires new agreements
- Accuracy rates -- how often does the AI correctly populate all required contract fields on the first pass; error rates matter because a wrong field in a real estate contract can be legally problematic
- Competitive positioning against dotloop specifically -- whether Sotheby pilot replaced dotloop or supplemented it is important for understanding the go-to-market motion
- Fundraising details -- the pre-seed amount is not disclosed; runway and burn rate are unknown
- Founder real estate domain expertise -- both founders are Dartmouth students who built an AI course advisor; their real estate domain knowledge came from discovery interviews with 50+ professionals, not personal industry experience

---

## 11. Founder Interview Questions

1. Your founding story involved 50 customer discovery interviews. After actually building and deploying the product, what turned out to be different from what those interviews suggested -- what was wrong about your initial thesis, and how has the product evolved?

2. MLS access is the critical dependency. How many MLS organizations do you have active vendor agreements with today, and what does the process and timeline look like to add a new state? Have any MLS organizations refused your vendor application?

3. The Four Seasons Sotheby pilot has committed to switching. Is that contract signed and active, or still in negotiation? What was the specific workflow or feature that convinced them to commit?

4. Contract field population accuracy is essential -- an error in a real estate contract can expose agents and brokerages to liability. What is your current accuracy rate on first-pass field population across your active customers, and how do you handle errors when they occur?

5. Both founders are Dartmouth students who recently graduated. Do you have any real estate industry advisors or experienced operators in the cap table or advisory board who can open brokerage relationships in new states?

6. dotloop is owned by Zillow, which creates a potential conflict of interest in the brokerage market -- some brokers avoid dotloop precisely because they distrust Zillow. Are you positioning against Zillow/dotloop alignment problem as a wedge, and is that resonating?

7. The voice agent for post-showing contract initiation is a compelling feature. What percentage of contracts are currently being initiated via voice vs. the standard interface, and what does agent adoption of the voice feature look like in practice?

8. You describe a vision of becoming an AI operating system for brokerages -- CRM, transaction management, market intelligence. What is the product sequence beyond contract automation, and what validation do you have that brokerages want a consolidated platform rather than best-of-breed point tools?

9. The pre-seed round includes YC, Leap Year, Dartmouth Venture Studio, and real estate angels. Who are the real estate angels, and are they active network connectors or purely financial backers?

10. The 0K annual contract for a brokerage the size of Four Seasons Sotheby seems low relative to the value delivered -- you are replacing a 0K legacy software contract, which implies zero net savings for the brokerage. What is your pricing theory, and how are you thinking about pricing power as you expand?
