# Investment Memo: LeadGenius

**Batch:** S11 | **Status:** Active | **Team Size:** ~50 | **Location:** San Francisco, CA
**Website:** leadgenius.com | **Founders:** Anand Kulkarni (CEO), Prayag Narula, Philipp Gutheim (COO), Dave Rolnitzky (CPO)

---

## 1. Industry Reality and Underlying Pain

B2B sales and marketing teams run on contact data, but contact data has a structural problem: it decays. People change jobs, get promoted, shift roles, and move between companies at a pace that renders static databases stale within months. Industry estimates put annual contact data decay at 25-30%, meaning a list purchased in January is substantially degraded by Q3. Yet most data vendors sell access to fixed, pre-compiled databases refreshed infrequently, leaving sales development reps to discover bad data only after wasted dials and bounced emails.

The problem compounds at the margins. Standard databases skew toward large U.S. enterprise contacts in common job titles. SMBs, international markets (EMEA, LATAM, APAC), brick-and-mortar businesses, and niche buyer personas are chronically underrepresented. Sales teams targeting these segments hit coverage walls, reverting to manual research that does not scale. The result: entire addressable markets left un-contacted because no vendor has indexed them.

A secondary pain is the quality-versus-speed tradeoff. Automated scraping produces volume but degrades precision for complex signals - intent data, behavioral cues, actual decision-making authority, technographic depth. Human research produces quality but does not scale. Most vendors pick one side of this tradeoff and live with the limitation.

---

## 2. Why This Problem Deserves a Company Now

Several tailwinds converged to make this a fundable category in 2011 and a durable business through 2026. First, account-based marketing became the dominant enterprise GTM motion, raising the value of precision data dramatically - a bad contact in ABM wastes an entire campaign sequence, not just one dial. Second, global expansion of B2B sales teams created demand for non-U.S. data that incumbents (ZoomInfo, D&B) served poorly. Third, the rise of remote work and distributed research infrastructure made it economical to operate a global human-in-the-loop workforce at scale. Fourth, compliance requirements (GDPR, CCPA) raised the cost of non-compliant data sourcing, penalizing vendors who cut corners and creating defensible moat for those who invest in compliant collection pipelines.

LeadGenius was early to this combination. Founding in 2011 (YC S11) positioned them to build operational infrastructure - global researcher networks, ML pipelines, compliance frameworks - before the category became crowded.

---

## 3. What Customers Did Before

Before LeadGenius, sales teams cobbled together data from several sources, each with its own limitations:

- **ZoomInfo / Dun and Bradstreet / LinkedIn Sales Navigator:** Large static databases with good U.S. enterprise coverage but poor SMB, international, and niche segment coverage; sold to every competitor simultaneously; data freshness unreliable.
- **Manual SDR research:** High accuracy for specific accounts but does not scale; expensive in labor cost; inconsistent methodology across reps.
- **Offshore BPO list-building:** Low cost but highly variable quality; no ML augmentation; difficulty producing behavioral or technographic signals.
- **Web scraping tools:** Fast and cheap but surface-level; struggle with accurate contact attribution and compliance.
- **Intent data vendors (Bombora, G2):** Signal-based rather than contact-based; complement but do not replace a contact data layer.

None of these solutions offered real-time, custom, globally-sourced contact data for specific buyer personas at enterprise scale. Customers accepting this constraint either over-paid for generic lists or under-invested in sales coverage of valuable but hard-to-reach segments.

---

## 4. Product Mechanics

LeadGenius operates a hybrid AI + human-in-the-loop (HITL) data platform. The architecture has several distinct layers:

**Custom data sourcing:** Rather than querying a pre-built database, LeadGenius researchers (distributed global workforce) conduct ongoing, custom research to supply contacts matching a customer's specific ICP. This means every customer receives data unique to their target persona - not a shared extract from a common pool.

**AI augmentation:** Machine learning handles scale and efficiency across the research pipeline - deduplication, contact enrichment, job-change detection, pattern recognition for buyer signals - while humans handle the judgment-intensive tasks that automated systems fail on.

**Signal layers:** Beyond raw contact data, the platform surfaces:
- Contact Behavioral Intel: buyer personality and communication style signals
- Advanced Contact Tags: skills, experience, and technographic data beyond standard job titles
- Contact Social Tracking: social engagement signals from target accounts and competitors
- Contact Monitoring: role changes, promotions, and champion movement tracking

**Contact Activation:** Converts passive data into opted-in, in-market contacts by delivering content to decision-makers, creating a warm lead channel on top of the data layer.

**Compliance architecture:** Data is sourced and managed to comply with GDPR, CCPA, and other global privacy regulations - increasingly a hard requirement for enterprise procurement.

The product is delivered as a managed data service rather than a self-serve database query tool, which supports both a premium pricing position and a high-touch customer relationship.

---

## 5. Key Wedge and Differentiation

LeadGenius's core wedge is custom, on-demand B2B data for segments that commodity databases cannot reach. This is structural, not merely a marketing claim: a static database can only contain what was indexed at build time, whereas a human-in-the-loop workflow can target any persona in any geography on demand.

Specific differentiation levers:
- **Geographic depth:** EMEA, LATAM, and APAC coverage where ZoomInfo and competitors fall short
- **Segment depth:** SMBs, brick-and-mortar, and non-standard verticals underrepresented in standard databases
- **Signal richness:** Behavioral intelligence and contact social tracking go beyond standard firmographic and technographic fields
- **Compliance-first sourcing:** Enterprise legal teams increasingly require verifiable compliance chains; LeadGenius's managed sourcing model provides this; scraping-based competitors cannot
- **Freshness:** On-demand research produces live data; static databases require customers to account for decay
- **Non-commodity positioning:** Because data is custom-sourced per customer, it is not identical to what every competitor receives from the same database - reducing the "everyone has the same list" problem

The HITL model is simultaneously the differentiator and the cost constraint. It is difficult to replicate quickly but also harder to scale infinitely than a pure-software model.

---

## 6. Customer Profile

Primary buyers are VP/Director of Sales and VP/Director of Marketing at mid-market to enterprise B2B companies. The ICP clusters around several use cases:

- **Outbound-heavy sales organizations** running SDR programs at scale where list quality directly impacts pipeline
- **ABM practitioners** requiring full buying committee coverage at named accounts
- **International expansion teams** entering EMEA, LATAM, or APAC markets where U.S.-centric databases fail
- **Regulated industries** (fintech, healthcare, enterprise software) where data compliance is a procurement requirement
- **Companies in niche segments** (roofing contractors, regional manufacturers, franchise operators) not well-indexed in standard databases

The company reports 150+ customers. Given the team size (~50) and the managed-service nature of the product, average contract value is likely significant - this is not a self-serve PLG motion. Customer concentration risk should be evaluated.

---

## 7. Business Model and Pricing

LeadGenius operates on a B2B SaaS / managed service model. Public pricing is not disclosed, and customers are directed to connect with a strategist - indicating a consultative, deal-by-deal sales motion typical of enterprise data vendors.

Revenue likely comes from a combination of:
- **Annual contract subscription** for ongoing data delivery against a defined ICP
- **Volume-based components** tied to contact records delivered or campaigns activated
- **Potential services layer** given the white-glove, custom-sourcing nature of delivery

The HITL model has meaningful COGS relative to pure-software competitors, which constrains gross margins. However, the premium positioning and compliance value prop support higher ASPs than commodity database access. The economic question is whether revenue per customer scales faster than the research labor required to serve them - the degree to which ML handles routine enrichment while humans address only the judgment-intensive work determines margin trajectory.

---

## 8. Competitive Landscape

**Direct competitors:**
- **ZoomInfo:** Dominant incumbent in B2B contact data; massive database, strong brand, aggressive sales motion; weakness in international markets, SMBs, and compliance-sensitive environments
- **Apollo.io:** Large self-serve database with aggressive pricing; competes on volume and affordability; weaker on custom segmentation and compliance
- **Lusha / Seamless.AI:** Smaller, lower-cost database tools; primarily SMB and mid-market; limited international and compliance sophistication
- **LinkedIn Sales Navigator:** Strong for social selling; does not provide exportable contact data at scale; complementary rather than purely competitive

**Adjacent and emerging:**
- **Clay:** Workflow automation for GTM data enrichment; aggregates multiple data sources; increasingly competitive for custom enrichment use cases
- **Cognism:** EMEA-focused compliant B2B data; direct competitor for the European market
- **Bombora / G2 Buyer Intent:** Intent data vendors; complement LeadGenius rather than replacing it

LeadGenius's durable differentiation relative to this field is the combination of custom sourcing + global coverage + compliance architecture. Pure-database competitors cannot replicate custom on-demand research. However, the competitive environment has intensified significantly since 2011, and the company must demonstrate that its differentiation translates into durable retention and pricing power against well-funded incumbents.

---

## 9. Expansion Path

Natural expansion vectors include:

- **Deeper signal layers:** Expanding Contact Behavioral Intel and social tracking into richer intent and engagement signals creates upsell opportunity on top of core contact data
- **Activation capabilities:** The Contact Activation product - converting data into opted-in warm leads - represents a move up the value chain from raw data vendor toward demand generation platform
- **International markets:** Geographic expansion of the researcher network to cover additional emerging markets (Southeast Asia, Middle East, Africa) as global sales teams extend reach
- **Vertical specialization:** Deep vertical packages for regulated industries (financial services, healthcare, manufacturing) with compliance documentation and vertical-specific signals
- **Platform integrations:** Deeper embedding into CRM (Salesforce, HubSpot) and MAP (Marketo, Pardot) workflows to increase switching costs and daily usage
- **AI agent-driven enrichment:** As AI agent technology matures, the opportunity to automate more of the HITL research workflow could significantly expand margins without sacrificing data quality

The 15-year operating history (S11) means LeadGenius is not a typical YC early-stage company. The expansion question is less about finding product-market fit and more about growing revenue per customer and achieving margin expansion in a more competitive data landscape.

---

## 10. What Is Missing from Public Data

Several material questions cannot be answered from public information:

- **Revenue and growth rate:** No public ARR, MRR, or growth trajectory data; critical for understanding if the business is growing, stagnating, or declining in a crowded market
- **Gross margins:** The HITL model makes margin structure opaque; understanding how ML automation has improved COGS over time is essential
- **Customer retention and NPS:** In a data business, churn is the key health metric; no public retention data available
- **Competitive win/loss rates:** How LeadGenius performs in competitive evaluations against ZoomInfo, Apollo, Clay, and Cognism is unknown
- **Data coverage metrics:** Actual database size, refresh cadence, international contact volume, and accuracy benchmarks are not disclosed
- **Founder evolution:** Prayag Narula is noted as ex-CEO, suggesting at least one co-founder departure or role transition; the current leadership team and cap table dynamics require diligence
- **Cap table and prior funding:** Crunchbase lists the company under "MobileWorks" (its original name), suggesting a significant pivot; the full funding history and investor roster require investigation

---

## 11. Founder Interview Questions

1. LeadGenius has been operating since 2011 - what does the current revenue and growth trajectory look like, and how has the competitive dynamic shifted in the last three years as Apollo, Clay, and Cognism have scaled?

2. The business started as MobileWorks, a crowdsourcing platform. Walk me through the strategic pivot to B2B lead data - what caused it, what was the hardest thing to rebuild, and what institutional knowledge from the crowdsourcing era still powers your researcher network today?

3. Your HITL model is both your core differentiator and a margin constraint. What percentage of the research workflow has been automated by ML, and what is your current gross margin versus three years ago?

4. With 150+ customers and a ~50-person team, what is your average contract value and net dollar retention, and how have those metrics trended over the past two years?

5. Prayag Narula is described as ex-CEO - what prompted the leadership transition, and how is the current founding team structured in terms of equity and day-to-day decision authority?

6. The compliance narrative (GDPR, CCPA) is central to your positioning. Walk me through your actual data sourcing methodology - specifically how you verify consent or legitimate interest for contacts across EMEA, and what your legal exposure would be in a GDPR enforcement scenario.

7. Clay has emerged as a powerful competitor in the custom enrichment space by aggregating data from multiple sources through an automation layer. How do you think about competing with or complementing Clay, and are there customers who have switched from LeadGenius to Clay?

8. Your Contact Activation product appears to move you up the value chain toward demand generation. What is the revenue contribution from Activation today, and do you see it becoming the primary product or remaining an upsell to core data?

9. What does international coverage actually look like at the contact level for Germany, Brazil, and Japan - can you share specific coverage depth, freshness, and accuracy benchmarks versus ZoomInfo for those markets?

10. Given that you are a 15-year-old YC company, what is the current investor situation and cap structure, and what is the next milestone that would unlock either a meaningful growth investment or a liquidity event for existing shareholders?
